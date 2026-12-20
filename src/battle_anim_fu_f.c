// FU: eigen animatie-onderdelen voor de fysieke Cosmic-moves Gravity Assist, Barycenter en Liftoff
// (thema: sterk tegen snelle Pokémon). Scripts staan in data/battle_anim_scripts_fu_f.s.
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_f.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"

// Zichtbare schaal van de gebruiker na een beweging (0x100 = 1x, 0 = niet gezet); de terugkeer begint daarop.
// Geen geïnitialiseerde static: .data wordt door het linkerscript weggegooid.
static EWRAM_DATA s16 sFuFScale = 0;

// Partikel vanuit C aanmaken; telt mee voor waitforvisualfinish (opruimen met DestroyAnimSprite).
static u8 FuF_CreateAnimSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 subpriority)
{
    u8 spriteId;

    if (!TryLoadSpriteAssets(template))
        return MAX_SPRITES;
    gAnimVisualTaskCount++;
    spriteId = CreateSpriteAndAnimate(template, x, y, subpriority);
    if (spriteId == MAX_SPRITES)
        gAnimVisualTaskCount--;
    return spriteId;
}

// Zelfde, maar de callback draait pas volgende frame: data kan eerst worden ingevuld.
static struct Sprite *FuF_CreateLateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 subpriority)
{
    u8 spriteId;

    if (!TryLoadSpriteAssets(template))
        return NULL;
    spriteId = CreateSprite(template, x, y, subpriority);
    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    return &gSprites[spriteId];
}

// Zichtbare schaal zetten (SetSpriteRotScale wil de omgekeerde).
static void FuF_SetScale(u8 spriteId, s32 xScale, s32 yScale, u16 rot)
{
    if (xScale < 0x20)
        xScale = 0x20;
    if (yScale < 0x20)
        yScale = 0x20;
    SetSpriteRotScale(spriteId, 0x10000 / xScale, 0x10000 / yScale, rot);
}

// Perspectief: hoe lager op het scherm (dichter bij de camera), hoe groter. Een battler op de plek van
// de tegenstander is 2/3 zo groot, op de plek van de speler 4/3.
static s32 FuF_DepthScale(s32 homeY, s32 y)
{
    s32 a = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    s32 b = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s32 d = (a > b) ? a - b : b - a;

    if (d == 0)
        return 0x100;
    return 0x100 + (0x55 * (y - homeY)) / d;
}

// Gaat de gebruiker naar rechts (staat hij links van het doelwit)?
static bool32 FuF_GoesRight(void)
{
    return GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2)
         < GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
}

// ---------------------------------------------------------------------------
// Spoor: lichtbollen en sterretjes die blijven liggen en doven (geen affine: spaart OAM-matrices)
// ---------------------------------------------------------------------------

static const union AnimCmd sAnim_FuFTrailSparkle[] =
{
    ANIMCMD_FRAME(4, 3),    // sparkle_3: groot kruis, middel, klein
    ANIMCMD_FRAME(8, 3),
    ANIMCMD_FRAME(12, 3),
    ANIMCMD_END,
};

static const union AnimCmd *const sAnims_FuFTrailSparkle[] =
{
    sAnim_FuFTrailSparkle,
};

static void SpriteCB_FuFTrailSparkle(struct Sprite *sprite)
{
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

static const struct SpriteTemplate sFuFTrailSparkleSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .paletteTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuFTrailSparkle,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuFTrailSparkle,
};

static const union AnimCmd sAnim_FuFOrbBig[] = { ANIMCMD_FRAME(8, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuFOrbSmall[] = { ANIMCMD_FRAME(4, 1), ANIMCMD_END };

static const union AnimCmd *const sAnims_FuFOrb[] =
{
    sAnim_FuFOrbBig,
    sAnim_FuFOrbSmall,
};

// lichtbol: gaat na 6 frames knipperen, na 10 weg
static void SpriteCB_FuFTrailOrb(struct Sprite *sprite)
{
    sprite->data[0]++;
    if (sprite->data[0] > 6)
        sprite->invisible = sprite->data[0] & 1;
    if (sprite->data[0] >= 10)
        DestroyAnimSprite(sprite);
}

static const struct SpriteTemplate sFuFTrailOrbSpriteTemplate =
{
    .tileTag = ANIM_TAG_ORBS,
    .paletteTag = ANIM_TAG_ORBS,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuFOrb,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuFTrailOrb,
};

static void FuF_SpawnTrail(struct Sprite *mon, bool8 sparkle, u8 spread)
{
    FuF_CreateAnimSprite(&sFuFTrailOrbSpriteTemplate, mon->x + mon->x2, mon->y + mon->y2, mon->subpriority + 1);
    if (sparkle)
        FuF_CreateAnimSprite(&sFuFTrailSparkleSpriteTemplate, mon->x + mon->x2 + (Random() % (2 * spread + 1)) - spread,
                             mon->y + mon->y2 + (Random() % (2 * spread + 1)) - spread, mon->subpriority);
}

// ---------------------------------------------------------------------------
// Ringen (FU_COSMIC_RING): plat getrokken baan om het doelwit, pulsring om het zwaartepunt, zweefring
// args: plek (0 doelwit, 1 zwaartepunt tussen gebruiker en doelwit, 2 onder het doelwit, volgt het),
//       affine-anim, levensduur
// ---------------------------------------------------------------------------

static const union AffineAnimCmd sAffineAnim_FuFOrbitRing[] =
{
    AFFINEANIMCMD_FRAME(0x20, 0x0C, 0, 0),
    AFFINEANIMCMD_FRAME(0x20, 0x0A, 0, 12),     // tot 0x1A0 x 0x84: de baan om het doelwit
    AFFINEANIMCMD_FRAME(-0x04, -0x02, 0, 3),
    AFFINEANIMCMD_FRAME(0x04, 0x02, 0, 3),
    AFFINEANIMCMD_JUMP(2),
};

static const union AffineAnimCmd sAffineAnim_FuFCoreRing[] =
{
    AFFINEANIMCMD_FRAME(0x10, 0x08, 0, 0),
    AFFINEANIMCMD_FRAME(0x1C, 0x0A, 0, 12),     // golf over het vlak van de baan
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd sAffineAnim_FuFHoverRing[] =
{
    AFFINEANIMCMD_FRAME(0x20, 0x0C, 0, 0),
    AFFINEANIMCMD_FRAME(0x24, 0x08, 0, 8),      // tot 0x140 x 0x4C
    AFFINEANIMCMD_FRAME(0x08, 0x02, 0, 4),
    AFFINEANIMCMD_FRAME(-0x08, -0x02, 0, 4),
    AFFINEANIMCMD_JUMP(2),
};

static const union AffineAnimCmd sAffineAnim_FuFShockRing[] =
{
    AFFINEANIMCMD_FRAME(0x20, 0x20, 0, 0),
    AFFINEANIMCMD_FRAME(0x24, 0x24, 0, 8),      // schokgolf
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuFRing[] =
{
    sAffineAnim_FuFOrbitRing,
    sAffineAnim_FuFCoreRing,
    sAffineAnim_FuFHoverRing,
    sAffineAnim_FuFShockRing,
};

static void FuF_CorePos(s16 *x, s16 *y)
{
    *x = (GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) + GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2)) / 2;
    *y = (GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) + GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET)) / 2;
}

static void SpriteCB_FuFRing_Step(struct Sprite *sprite)
{
    if (sprite->data[0] == 2)
    {
        u8 spriteId = GetAnimBattlerSpriteId(ANIM_TARGET);
        if (spriteId != SPRITE_NONE)
        {
            sprite->x2 = gSprites[spriteId].x2;
        }
    }
    sprite->data[1]--;
    if (sprite->data[1] < 6)
        sprite->invisible = sprite->data[1] & 1;
    if (sprite->data[1] <= 0 || (sprite->affineAnimEnded && sprite->data[2]))
        DestroyAnimSprite(sprite);
}

static void SpriteCB_FuFRing(struct Sprite *sprite)
{
    sprite->data[0] = gBattleAnimArgs[0];
    if (gBattleAnimArgs[0] == 1)
    {
        FuF_CorePos(&sprite->x, &sprite->y);
    }
    else
    {
        sprite->x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
        sprite->y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
        if (gBattleAnimArgs[0] == 2)
            sprite->y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y) + 28;
    }
    StartSpriteAffineAnim(sprite, gBattleAnimArgs[1]);
    sprite->data[1] = gBattleAnimArgs[2];
    sprite->data[2] = (gBattleAnimArgs[1] == 1 || gBattleAnimArgs[1] == 3);  // eenmalige anims: weg aan het eind
    sprite->callback = SpriteCB_FuFRing_Step;
}

const struct SpriteTemplate gFuOrbitRingSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_RING,
    .paletteTag = ANIM_TAG_FU_COSMIC_RING,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuFRing,
    .callback = SpriteCB_FuFRing,
};

const struct SpriteTemplate gFuHoverRingSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_RING,
    .paletteTag = ANIM_TAG_FU_COSMIC_RING,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuFRing,
    .callback = SpriteCB_FuFRing,
};

// ---------------------------------------------------------------------------
// Zwaartepunt van Barycenter: een lichtbol die opbloeit, draait en klopt. arg0: levensduur
// ---------------------------------------------------------------------------

static const union AffineAnimCmd sAffineAnim_FuFCore[] =
{
    AFFINEANIMCMD_FRAME(0x08, 0x08, 0, 0),
    AFFINEANIMCMD_FRAME(0x08, 0x08, 6, 8),      // tot 0x48
    AFFINEANIMCMD_FRAME(0x04, 0x04, 6, 3),
    AFFINEANIMCMD_FRAME(-0x04, -0x04, 6, 3),
    AFFINEANIMCMD_JUMP(2),
};

static const union AffineAnimCmd sAffineAnim_FuFCoreEnd[] =
{
    AFFINEANIMCMD_FRAME(0x48, 0x48, 0, 0),
    AFFINEANIMCMD_FRAME(0x10, 0x10, 8, 3),      // laatste opflakkering
    AFFINEANIMCMD_FRAME(-0x0D, -0x0D, 8, 6),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuFCore[] =
{
    sAffineAnim_FuFCore,
    sAffineAnim_FuFCoreEnd,
};

static void SpriteCB_FuFCore_End(struct Sprite *sprite)
{
    if (sprite->affineAnimEnded)
        DestroyAnimSprite(sprite);
}

static void SpriteCB_FuFCore_Step(struct Sprite *sprite)
{
    if (--sprite->data[0] <= 0)
    {
        StartSpriteAffineAnim(sprite, 1);
        sprite->callback = SpriteCB_FuFCore_End;
    }
}

static void SpriteCB_FuFCore(struct Sprite *sprite)
{
    FuF_CorePos(&sprite->x, &sprite->y);
    sprite->data[0] = gBattleAnimArgs[0];
    sprite->callback = SpriteCB_FuFCore_Step;
}

const struct SpriteTemplate gFuBarycenterCoreSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_GLOW,
    .paletteTag = ANIM_TAG_FU_COSMIC_GLOW,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuFCore,
    .callback = SpriteCB_FuFCore,
};

// Ster in het hart van het zwaartepunt: draait rond en flitst (sparkle_4, grote witte ster). arg0: levensduur
static const union AnimCmd sAnim_FuFCoreStar[] = { ANIMCMD_FRAME(16, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuFCoreStar[] = { sAnim_FuFCoreStar };

static const union AffineAnimCmd sAffineAnim_FuFCoreStar[] =
{
    AFFINEANIMCMD_FRAME(0x10, 0x10, 0, 0),
    AFFINEANIMCMD_FRAME(0x18, 0x18, 12, 8),     // tot 0xD0
    AFFINEANIMCMD_FRAME(0x08, 0x08, 12, 3),
    AFFINEANIMCMD_FRAME(-0x08, -0x08, 12, 3),
    AFFINEANIMCMD_JUMP(2),
};

static const union AffineAnimCmd *const sAffineAnims_FuFCoreStar[] = { sAffineAnim_FuFCoreStar };

static void SpriteCB_FuFCoreStar_Step(struct Sprite *sprite)
{
    if (--sprite->data[0] < 8)
        sprite->invisible = sprite->data[0] & 1;
    if (sprite->data[0] <= 0)
        DestroyAnimSprite(sprite);
}

static void SpriteCB_FuFCoreStar(struct Sprite *sprite)
{
    FuF_CorePos(&sprite->x, &sprite->y);
    sprite->data[0] = gBattleAnimArgs[0];
    sprite->subpriority = 1;    // createsprite klemt op minstens 3: anders valt de ster achter de kern
    sprite->callback = SpriteCB_FuFCoreStar_Step;
}

const struct SpriteTemplate gFuBarycenterStarSpriteTemplate =
{
    .tileTag = ANIM_TAG_SPARKLE_4,
    .paletteTag = ANIM_TAG_SPARKLE_4,
    .oam = &gOamData_AffineDouble_ObjNormal_32x32,
    .anims = sAnims_FuFCoreStar,
    .images = NULL,
    .affineAnims = sAffineAnims_FuFCoreStar,
    .callback = SpriteCB_FuFCoreStar,
};

// ---------------------------------------------------------------------------
// Lanceerrook: wolken die van de voet van het doelwit opzij rollen en afremmen (gray_smoke, wit palet)
// data: 0 vx, 1 vy (1/16 px per frame), 2/3 opgeteld
// ---------------------------------------------------------------------------

static const union AnimCmd sAnim_FuFSmoke[] =
{
    ANIMCMD_FRAME(0, 4),
    ANIMCMD_FRAME(16, 5),
    ANIMCMD_FRAME(32, 6),
    ANIMCMD_FRAME(48, 7),
    ANIMCMD_FRAME(64, 8),
    ANIMCMD_END,
};

static const union AnimCmd *const sAnims_FuFSmoke[] =
{
    sAnim_FuFSmoke,
};

static void SpriteCB_FuFSmoke(struct Sprite *sprite)
{
    sprite->data[2] += sprite->data[0];
    sprite->data[3] += sprite->data[1];
    sprite->data[0] -= sprite->data[0] / 8;
    sprite->data[1] -= sprite->data[1] / 8;
    sprite->x2 = sprite->data[2] >> 4;
    sprite->y2 = sprite->data[3] >> 4;
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

const struct SpriteTemplate gFuLaunchSmokeSpriteTemplate =
{
    .tileTag = ANIM_TAG_GRAY_SMOKE,
    .paletteTag = ANIM_TAG_AIR_WAVE_2,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuFSmoke,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuFSmoke,
};

static void FuF_SpawnSmoke(s16 x, s16 y, s16 vx, s16 vy, u8 sub)
{
    struct Sprite *s = FuF_CreateLateSprite(&gFuLaunchSmokeSpriteTemplate, x, y, sub);
    if (s != NULL)
    {
        s->data[0] = vx;
        s->data[1] = vy;
    }
}

// ---------------------------------------------------------------------------
// Stroom (Barycenter): deeltje van a naar b over een boog. data: 0 t, 1 duur, 2..5 begin/eind, 6 boog
// ---------------------------------------------------------------------------

static void SpriteCB_FuFStream(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];
    s32 n = sprite->data[1];

    sprite->x = sprite->data[2] + ((sprite->data[4] - sprite->data[2]) * t) / n;
    sprite->y = sprite->data[3] + ((sprite->data[5] - sprite->data[3]) * t) / n - Sin((t * 128 / n) & 0xFF, sprite->data[6]);
    if (t >= n)
        DestroyAnimSprite(sprite);
}

static const struct SpriteTemplate sFuFStreamOrbSpriteTemplate =
{
    .tileTag = ANIM_TAG_ORBS,
    .paletteTag = ANIM_TAG_ORBS,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuFOrb,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuFStream,
};

static const union AnimCmd sAnim_FuFStreamSparkle[] =
{
    ANIMCMD_FRAME(4, 2),
    ANIMCMD_FRAME(8, 2),
    ANIMCMD_JUMP(0),
};

static const union AnimCmd *const sAnims_FuFStreamSparkle[] =
{
    sAnim_FuFStreamSparkle,
};

static const struct SpriteTemplate sFuFStreamSparkleSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .paletteTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuFStreamSparkle,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuFStream,
};

static void FuF_SpawnStream(const struct SpriteTemplate *template, u8 animNum, s16 sx, s16 sy, s16 ex, s16 ey, s16 dur, s16 arc, u8 sub)
{
    struct Sprite *s = FuF_CreateLateSprite(template, sx, sy, sub);
    if (s != NULL)
    {
        s->data[0] = 0;
        s->data[1] = dur;
        s->data[2] = sx;
        s->data[3] = sy;
        s->data[4] = ex;
        s->data[5] = ey;
        s->data[6] = arc;
        StartSpriteAnim(s, animNum);
    }
}

#define tSpriteId data[0]
#define tTimer    data[1]
#define tPhase    data[2]
#define tOffX     data[3]
#define tOffY     data[4]
#define tDir      data[5]
#define tTgtSub   data[6]
#define tBase     data[7]
#define tX        data[8]
#define tY        data[9]
#define tDur      data[10]
#define tArc      data[11]
#define tScale    data[12]

// ---------------------------------------------------------------------------
// Gravity Assist: de gebruiker scheert naar het doelwit, slingert er twee keer steeds sneller in een strakke
// boog omheen (achterlangs kleiner en achter het doelwit), zwaait naar buiten en knalt er vol op.
// Eindigt met de gebruiker op het doelwit; terug met AnimTask_FuFReturn.
// ---------------------------------------------------------------------------

#define GA_APPROACH 10
#define GA_ORBIT    40
#define GA_WINDUP   6
#define GA_SLAM     3
#define GA_R_START  52
#define GA_R_END    34
#define GA_R_FLING  74
#define GA_R_HIT    16  // eindigt tegen het doelwit aan, niet erbovenop

static void AnimTask_FuGravityAssistOrbit_Step(u8 taskId);

void AnimTask_FuGravityAssistOrbit(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u8 targetSpriteId;
    struct Sprite *mon;

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    targetSpriteId = GetAnimBattlerSpriteId(ANIM_TARGET);
    if (task->tSpriteId == SPRITE_NONE || targetSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    mon = &gSprites[task->tSpriteId];
    task->tOffX = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) - GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    task->tOffY = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) - GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    task->tDir = FuF_GoesRight() ? 1 : -1;
    task->tTgtSub = gSprites[targetSpriteId].subpriority;
    task->tBase = FuF_DepthScale(GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET),
                                 GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET));
    task->tTimer = 0;
    task->tPhase = 0;
    mon->subpriority = task->tTgtSub - 2;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    task->func = AnimTask_FuGravityAssistOrbit_Step;
}

static void AnimTask_FuGravityAssistOrbit_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 x, y, scale, r, k;
    u8 phi;
    u16 rot = 0;

    switch (task->tPhase)
    {
    case 0: // aanloop naar de baan, versnellend
        k = (t * t * 256) / (GA_APPROACH * GA_APPROACH);
        x = ((task->tOffX - task->tDir * GA_R_START) * k) / 256;
        y = (task->tOffY * k) / 256;
        scale = 0x100 + ((task->tBase - 0x100) * k) / 256;
        rot = (u16)(-task->tDir * ((0x800 * k) / 256));   // buigt de bocht in
        if (t & 1)
            FuF_SpawnTrail(mon, FALSE, 0);
        if (t >= GA_APPROACH)
        {
            task->tPhase++;
            task->tTimer = 0;
        }
        break;
    case 1: // twee rondes, steeds sneller en strakker
    {
        s32 a = (512 * t * (t + GA_ORBIT / 2)) / (GA_ORBIT * (GA_ORBIT + GA_ORBIT / 2));
        s32 depth;
        phi = a & 0xFF;
        r = GA_R_START - ((GA_R_START - GA_R_END) * t) / GA_ORBIT;
        x = task->tOffX - task->tDir * Cos(phi, r);
        y = task->tOffY + Sin(phi, r / 3);
        depth = Sin(phi, 256);
        scale = (task->tBase * (256 + depth / 6)) / 256;
        mon->subpriority = (depth >= 0) ? task->tTgtSub - 2 : task->tTgtSub + 2;
        // leunt in de bocht: draait mee met de baan
        rot = (u16)(-task->tDir * 0x800 + task->tDir * Sin(phi, 0x600));
        FuF_SpawnTrail(mon, t & 1, 10);
        if (t >= GA_ORBIT)
        {
            task->tPhase++;
            task->tTimer = 0;
        }
        break;
    }
    case 2: // zwaait naar buiten, uit de baan
        k = 256 - ((GA_WINDUP - t) * (GA_WINDUP - t) * 256) / (GA_WINDUP * GA_WINDUP);
        r = GA_R_END + ((GA_R_FLING - GA_R_END) * k) / 256;
        x = task->tOffX - task->tDir * r;
        y = task->tOffY - (6 * k) / 256;
        scale = (task->tBase * (256 + 24)) / 256;
        rot = (u16)(task->tDir * ((0x1800 * k) / 256));  // haalt uit
        FuF_SpawnTrail(mon, TRUE, 10);
        mon->subpriority = task->tTgtSub - 2;
        if (t >= GA_WINDUP)
        {
            task->tPhase++;
            task->tTimer = 0;
        }
        break;
    default: // en knalt erop
        k = (t * 256) / GA_SLAM;
        x = task->tOffX - task->tDir * (GA_R_HIT + ((GA_R_FLING - GA_R_HIT) * (256 - k)) / 256);
        y = task->tOffY - (6 * (256 - k)) / 256;
        scale = task->tBase;
        rot = (u16)(-task->tDir * 0x1000);
        FuF_SpawnTrail(mon, TRUE, 14);
        if (t >= GA_SLAM)
        {
            mon->x2 = x;
            mon->y2 = y;
            sFuFScale = scale;
            FuF_SetScale(task->tSpriteId, scale, scale, 0);
            DestroyAnimVisualTask(taskId);
            return;
        }
        break;
    }
    mon->x2 = x;
    mon->y2 = y;
    FuF_SetScale(task->tSpriteId, scale, scale, rot);
}

// ---------------------------------------------------------------------------
// Terugkeer: de gebruiker vliegt in een boog van waar hij is terug naar zijn plek, schaal terug naar 1x.
// arg0: duur, arg1: hoogte van de boog, arg2: salto (0/1)
// ---------------------------------------------------------------------------

static void AnimTask_FuFReturn_Step(u8 taskId);

void AnimTask_FuFReturn(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon;

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    mon = &gSprites[task->tSpriteId];
    task->tX = mon->x2;
    task->tY = mon->y2;
    task->tDur = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 1;
    task->tArc = gBattleAnimArgs[1];
    task->tPhase = gBattleAnimArgs[2];
    task->tScale = sFuFScale ? sFuFScale : 0x100;
    task->tDir = FuF_GoesRight() ? 1 : -1;
    task->tTimer = 0;
    mon->invisible = FALSE;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    task->func = AnimTask_FuFReturn_Step;
}

static void AnimTask_FuFReturn_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDur;
    s32 rest = n - t;
    s32 scale;

    if (t >= n)
    {
        mon->x2 = 0;
        mon->y2 = 0;
        mon->subpriority = GetBattlerSpriteSubpriority(gBattleAnimAttacker);
        sFuFScale = 0;
        ResetSpriteRotScale(task->tSpriteId);
        DestroyAnimVisualTask(taskId);
        return;
    }
    mon->x2 = (task->tX * rest) / n;
    mon->y2 = (task->tY * rest) / n - Sin((t * 128 / n) & 0xFF, task->tArc);
    scale = 0x100 + ((task->tScale - 0x100) * rest) / n;
    FuF_SetScale(task->tSpriteId, scale, scale, task->tPhase ? (u16)(-task->tDir * ((t * 0x10000) / n)) : 0);
}

// ---------------------------------------------------------------------------
// Uitval: de gebruiker schiet versnellend recht op het doelwit af, met spoor. arg0: duur
// ---------------------------------------------------------------------------

static void AnimTask_FuFDash_Step(u8 taskId);

void AnimTask_FuFDash(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u8 targetSpriteId;

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    targetSpriteId = GetAnimBattlerSpriteId(ANIM_TARGET);
    if (task->tSpriteId == SPRITE_NONE || targetSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    task->tOffX = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) - GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    task->tOffY = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) - GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    task->tBase = FuF_DepthScale(GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET),
                                 GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET));
    task->tDur = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 1;
    task->tDir = FuF_GoesRight() ? 1 : -1;
    task->tTimer = 0;
    gSprites[task->tSpriteId].subpriority = gSprites[targetSpriteId].subpriority - 2;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    task->func = AnimTask_FuFDash_Step;
}

static void AnimTask_FuFDash_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDur;
    s32 k = (t * t * 256) / (n * n);
    s32 scale = 0x100 + ((task->tBase - 0x100) * k) / 256;

    mon->x2 = (task->tOffX * k) / 256;
    mon->y2 = (task->tOffY * k) / 256;
    // rekt uit in de vaart
    FuF_SetScale(task->tSpriteId, (scale * 300) / 256, (scale * 220) / 256, (u16)(-task->tDir * 0x600));
    FuF_SpawnTrail(mon, TRUE, 8);
    if (t >= n)
    {
        sFuFScale = task->tBase;
        FuF_SetScale(task->tSpriteId, task->tBase, task->tBase, 0);
        DestroyAnimVisualTask(taskId);
    }
}

#undef tOffX
#undef tOffY
#undef tDir
#undef tTgtSub
#undef tBase
#undef tX
#undef tY
#undef tDur
#undef tArc
#undef tScale

// ---------------------------------------------------------------------------
// Barycenter: gebruiker en doelwit draaien om hun gezamenlijke zwaartepunt, als twee sterren in een
// dubbelstersysteem (ellips in het grondvlak, gezien van schuin boven). Wie voor staat is groter en
// staat vooraan. arg0: duur, arg1: totale hoek (256 = een ronde)
// ---------------------------------------------------------------------------

#define tTgtSpriteId data[2]
#define tDur         data[3]
#define tSweep       data[4]
#define tDx          data[5]
#define tDy          data[6]
#define tEx          data[7]
#define tEy          data[8]
#define tAttSub      data[9]
#define tTgtSub      data[10]
#define tMx          data[11]
#define tMy          data[12]

static void AnimTask_FuBarycenterSpin_Step(u8 taskId);

void AnimTask_FuBarycenterSpin(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s16 ax, ay, tx, ty, mx, my;

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    task->tTgtSpriteId = GetAnimBattlerSpriteId(ANIM_TARGET);
    if (task->tSpriteId == SPRITE_NONE || task->tTgtSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    ay = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    FuF_CorePos(&mx, &my);
    task->tMx = mx;
    task->tMy = my;
    task->tDx = ax - mx;
    task->tDy = ay - my;
    // loodrecht op de verbindingslijn in het grondvlak (y op het scherm 3x platgedrukt)
    task->tEx = 3 * task->tDy;
    task->tEy = -task->tDx / 3;
    if (task->tEy < 0)
    {
        task->tEx = -task->tEx;
        task->tEy = -task->tEy;
    }
    task->tDur = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 1;
    task->tSweep = gBattleAnimArgs[1];
    task->tAttSub = gSprites[task->tSpriteId].subpriority;
    task->tTgtSub = gSprites[task->tTgtSpriteId].subpriority;
    if (task->tAttSub == task->tTgtSub)
        task->tTgtSub++;
    task->tTimer = 0;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    PrepareBattlerSpriteForRotScale(task->tTgtSpriteId, ST_OAM_OBJ_NORMAL);
    task->func = AnimTask_FuBarycenterSpin_Step;
}

static void AnimTask_FuBarycenterSpin_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *att = &gSprites[task->tSpriteId];
    struct Sprite *tgt = &gSprites[task->tTgtSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDur;
    s32 u = (t * 256) / n;
    s32 a = (task->tSweep * (u * u * (3 * 256 - 2 * u) / 256)) / (256 * 256);   // smoothstep
    u8 phi = a & 0xFF;
    s32 c = Cos(phi, 256), s = Sin(phi, 256);
    s32 ox = (task->tDx * c + task->tEx * s) / 256;
    s32 oy = (task->tDy * c + task->tEy * s) / 256;
    s32 homeAy = task->tMy + task->tDy, homeTy = task->tMy - task->tDy;
    s32 sa, st;
    u8 lo = min(task->tAttSub, task->tTgtSub), hi = max(task->tAttSub, task->tTgtSub);

    att->x2 = ox - task->tDx;
    att->y2 = oy - task->tDy;
    tgt->x2 = -ox + task->tDx;
    tgt->y2 = -oy + task->tDy;
    sa = FuF_DepthScale(homeAy, task->tMy + oy);
    st = FuF_DepthScale(homeTy, task->tMy - oy);
    if (IsOnPlayerSide(gBattleAnimAttacker) == IsOnPlayerSide(gBattleAnimTarget))
        sa = st = 0x100;
    FuF_SetScale(task->tSpriteId, sa, sa, 0);
    FuF_SetScale(task->tTgtSpriteId, st, st, 0);
    if (oy >= 0)
    {
        att->subpriority = lo;
        tgt->subpriority = hi;
    }
    else
    {
        att->subpriority = hi;
        tgt->subpriority = lo;
    }
    // sporen: de gebruiker trekt goud, het doelwit paars
    if (t > 2 && t < n - 2)
    {
        FuF_CreateAnimSprite(&sFuFTrailOrbSpriteTemplate, att->x + att->x2, att->y + att->y2, att->subpriority + 1);
        if (t & 1)
            FuF_CreateAnimSprite(&sFuFTrailSparkleSpriteTemplate, tgt->x + tgt->x2, tgt->y + tgt->y2, tgt->subpriority + 1);
        else
            FuF_CreateAnimSprite(&sFuFTrailSparkleSpriteTemplate, tgt->x + tgt->x2 + (Random() % 17) - 8, tgt->y + tgt->y2 + (Random() % 17) - 8, tgt->subpriority + 1);
    }
    if (t >= n)
    {
        att->x2 = att->y2 = tgt->x2 = tgt->y2 = 0;
        att->subpriority = GetBattlerSpriteSubpriority(gBattleAnimAttacker);
        tgt->subpriority = GetBattlerSpriteSubpriority(gBattleAnimTarget);
        ResetSpriteRotScale(task->tSpriteId);
        ResetSpriteRotScale(task->tTgtSpriteId);
        DestroyAnimVisualTask(taskId);
    }
}

// De snelheid springt over: goud stroomt van het doelwit naar de gebruiker, paars van de gebruiker naar het
// doelwit, in twee bogen die elkaar kruisen. arg0: hoeveel frames er deeltjes vertrekken
static void AnimTask_FuBarycenterStream_Step(u8 taskId);

void AnimTask_FuBarycenterStream(u8 taskId)
{
    gTasks[taskId].data[0] = 0;
    gTasks[taskId].data[1] = gBattleAnimArgs[0];
    gTasks[taskId].func = AnimTask_FuBarycenterStream_Step;
}

static void AnimTask_FuBarycenterStream_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s16 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s16 ay = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    s16 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s16 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s16 j = (task->data[0] % 3) * 4 - 4;

    if (task->data[0] >= task->data[1])
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    FuF_SpawnStream(&sFuFStreamOrbSpriteTemplate, task->data[0] & 1, tx + j, ty - j, ax, ay, 16, 30 + j, 1);
    FuF_SpawnStream(&sFuFStreamSparkleSpriteTemplate, 0, ax - j, ay + j, tx, ty, 16, -26 + j, 1);
    task->data[0]++;
}

#undef tTgtSpriteId
#undef tDur
#undef tSweep
#undef tDx
#undef tDy
#undef tEx
#undef tEy
#undef tAttSub
#undef tTgtSub
#undef tMx
#undef tMy

// ---------------------------------------------------------------------------
// Liftoff
// ---------------------------------------------------------------------------

#define tOffX   data[3]
#define tOffY   data[4]
#define tDir    data[5]
#define tTgtSub data[6]
#define tBase   data[7]
#define tHeight data[8]
#define tHover  data[9]

// De gebruiker duikt in elkaar, scheert laag over de grond tot onder het doelwit en ramt het van onderen
// (uppercut, uitgerekt). Blijft onder het doelwit staan; terug met AnimTask_FuFReturn.
#define LO_CROUCH 6
#define LO_DASH   10
#define LO_UPPER  4

static void AnimTask_FuLiftoffUppercut_Step(u8 taskId);

void AnimTask_FuLiftoffUppercut(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u8 targetSpriteId;

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    targetSpriteId = GetAnimBattlerSpriteId(ANIM_TARGET);
    if (task->tSpriteId == SPRITE_NONE || targetSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    task->tOffX = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) - GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    task->tOffY = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) - GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    task->tBase = FuF_DepthScale(GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET),
                                 GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET));
    task->tDir = FuF_GoesRight() ? 1 : -1;
    task->tTgtSub = gSprites[targetSpriteId].subpriority;
    task->tTimer = 0;
    task->tPhase = 0;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    task->func = AnimTask_FuLiftoffUppercut_Step;
}

static void AnimTask_FuLiftoffUppercut_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 k, scale;
    s16 underY = task->tOffY + 36, hitY = task->tOffY + 10;

    switch (task->tPhase)
    {
    case 0: // in elkaar duiken
        FuF_SetScale(task->tSpriteId, 0x100 + t * 6, 0x100 - t * 7, (u16)(-task->tDir * t * 0x100));
        mon->y2 = t;
        mon->x2 = (t > 2) ? ((t & 1) ? 1 : -1) : 0;
        if (t >= LO_CROUCH)
        {
            task->tPhase++;
            task->tTimer = 0;
            mon->subpriority = task->tTgtSub - 2;
        }
        break;
    case 1: // laag over de grond naar onder het doelwit
        k = (t * t * 256) / (LO_DASH * LO_DASH);
        scale = 0x100 + ((task->tBase - 0x100) * k) / 256;
        mon->x2 = (task->tOffX * k) / 256;
        mon->y2 = LO_CROUCH + ((underY - LO_CROUCH) * k) / 256;
        FuF_SetScale(task->tSpriteId, (scale * 290) / 256, (scale * 200) / 256, (u16)(-task->tDir * 0xC00));
        FuF_SpawnTrail(mon, t & 1, 8);
        if (t % 3 == 0)
            FuF_SpawnSmoke(mon->x + mon->x2 - task->tDir * 12, mon->y + mon->y2 + 8, -task->tDir * 10, -6, mon->subpriority + 1);
        if (t >= LO_DASH)
        {
            task->tPhase++;
            task->tTimer = 0;
        }
        break;
    default: // uppercut: van onderen omhoog in het doelwit
        k = (t * 256) / LO_UPPER;
        mon->x2 = task->tOffX;
        mon->y2 = underY + ((hitY - underY) * k) / 256;
        FuF_SetScale(task->tSpriteId, (task->tBase * 210) / 256, (task->tBase * 330) / 256, 0);
        FuF_SpawnTrail(mon, TRUE, 6);
        if (t >= LO_UPPER)
        {
            sFuFScale = task->tBase;
            FuF_SetScale(task->tSpriteId, task->tBase, task->tBase, 0);
            DestroyAnimVisualTask(taskId);
        }
        break;
    }
}

// Lancering: het doelwit wordt platgedrukt, spat dan als een raket omhoog uit beeld met een lichtstraal eronder;
// lanceerrook rolt van de grond opzij. Blijft onzichtbaar boven het scherm; terug met AnimTask_FuLiftoffHover.
#define LO_SQUASH 5
#define LO_LAUNCH 22

static void AnimTask_FuLiftoffLaunch_Step(u8 taskId);

void AnimTask_FuLiftoffLaunch(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon;
    s16 fx, fy;
    u32 i;

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_TARGET);
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    mon = &gSprites[task->tSpriteId];
    task->tHeight = mon->y + 48;
    task->tTimer = 0;
    task->tPhase = 0;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    // lanceerrook aan de voet: naar links en rechts, de grootste wolken het verst
    fx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    fy = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y) + 20;
    for (i = 0; i < 3; i++)
        FuF_SpawnSmoke(fx + (i - 1) * 10, fy, (i - 1) * 6, -(28 + i * 6), mon->subpriority - 1);
    for (i = 0; i < 5; i++)
    {
        FuF_SpawnSmoke(fx - 4 - i * 2, fy - (i & 1) * 4, -(18 + i * 10), -(i * 3), mon->subpriority - 1);
        FuF_SpawnSmoke(fx + 4 + i * 2, fy - (i & 1) * 4, 18 + i * 10, -(i * 3), mon->subpriority - 1);
    }
    task->func = AnimTask_FuLiftoffLaunch_Step;
}

static void AnimTask_FuLiftoffLaunch_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;

    if (task->tPhase == 0)
    {
        // platgedrukt door de klap van onderen, trillend
        FuF_SetScale(task->tSpriteId, 0x100 + t * 14, 0x100 - t * 14, 0);
        mon->y2 = t;
        mon->x2 = (t & 1) ? 2 : -2;
        if (t >= LO_SQUASH)
        {
            task->tPhase++;
            task->tTimer = 0;
            mon->x2 = 0;
        }
    }
    else
    {
        s32 y = LO_SQUASH - (task->tHeight * t * t) / (LO_LAUNCH * LO_LAUNCH);
        s32 bottom;

        mon->y2 = y;
        FuF_SetScale(task->tSpriteId, 0xC8, 0x150, 0);    // uitgerekt in de vaart
        bottom = mon->y + y + 26;
        // lichtstraal/uitlaat onder het doelwit
        if (bottom < DISPLAY_HEIGHT && bottom > -8)
        {
            FuF_CreateAnimSprite(&sFuFTrailOrbSpriteTemplate, mon->x + (Random() % 9) - 4, bottom, mon->subpriority + 1);
            FuF_CreateAnimSprite(&sFuFTrailSparkleSpriteTemplate, mon->x + (Random() % 21) - 10, bottom + 6 + (Random() % 8), mon->subpriority + 1);
        }
        if (t >= LO_LAUNCH)
        {
            mon->invisible = TRUE;
            mon->y2 = -task->tHeight;
            FuF_SetScale(task->tSpriteId, 0x100, 0x100, 0);
            DestroyAnimVisualTask(taskId);
        }
    }
}

// Zweven: het doelwit daalt zacht uit de lucht tot het boven de grond blijft hangen, deint, met opstijgende
// sterretjes; zakt aan het eind terug op zijn plek. arg0: hoe lang het deint, arg1: hoe hoog het hangt
#define LO_DESCEND 22
#define LO_SETTLE  12

static void AnimTask_FuLiftoffHover_Step(u8 taskId);

void AnimTask_FuLiftoffHover(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon;

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_TARGET);
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    mon = &gSprites[task->tSpriteId];
    task->tHeight = -mon->y2;
    if (task->tHeight < 1)
        task->tHeight = 1;
    task->tHover = gBattleAnimArgs[0];
    task->tBase = gBattleAnimArgs[1];
    task->tTimer = 0;
    task->tPhase = 0;
    mon->invisible = FALSE;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    task->func = AnimTask_FuLiftoffHover_Step;
}

static void AnimTask_FuLiftoffHover_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 k;
    s32 hang = -task->tBase;

    switch (task->tPhase)
    {
    case 0: // zachte landing in de lucht (afremmend)
        k = 256 - ((LO_DESCEND - t) * (LO_DESCEND - t) * 256) / (LO_DESCEND * LO_DESCEND);
        mon->y2 = -task->tHeight + ((hang + task->tHeight) * k) / 256;
        // licht doorschieten en terugveren in de rek
        FuF_SetScale(task->tSpriteId, 0x100 - (LO_DESCEND - t), 0x100 + (LO_DESCEND - t) * 2, 0);
        if (t >= LO_DESCEND)
        {
            task->tPhase++;
            task->tTimer = 0;
        }
        break;
    case 1: // deinen en langzaam draaien
        mon->y2 = hang + Sin((t * 6) & 0xFF, 4);
        FuF_SetScale(task->tSpriteId, 0x100, 0x100, (u16)Sin((t * 4) & 0xFF, 0x700));
        if (t % 2 == 0)
        {
            s16 x = mon->x + (Random() % 41) - 20;
            s16 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y) + 28 + (Random() % 5) - 2;
            FuF_SpawnStream(&sFuFStreamSparkleSpriteTemplate, 0, x, y, x, y - 34, 16, 0, mon->subpriority - 1);
        }
        if (t >= task->tHover)
        {
            task->tPhase++;
            task->tTimer = 0;
            task->tHeight = mon->y2;
        }
        break;
    default: // zakt terug
        mon->y2 = task->tHeight - (task->tHeight * t) / LO_SETTLE;
        if (t >= LO_SETTLE)
        {
            mon->y2 = 0;
            ResetSpriteRotScale(task->tSpriteId);
            DestroyAnimVisualTask(taskId);
        }
        break;
    }
}

#undef tOffX
#undef tOffY
#undef tDir
#undef tTgtSub
#undef tBase
#undef tHeight
#undef tHover
#undef tSpriteId
#undef tTimer
#undef tPhase
