// FU: eigen animatie-onderdelen voor de fysieke Cosmic-moves Re-entry, Moonfall en Supernova.
// Scripts staan in data/battle_anim_scripts_fu_e.s.
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_e.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "util.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Partikel vanuit C aanmaken; telt mee voor waitforvisualfinish (opruimen met DestroyAnimSprite).
static u8 FuE_CreateAnimSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 subpriority)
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

static s32 FuE_Rand(s32 spread)
{
    return (s32)(Random() % (2 * spread + 1)) - spread;
}

static void FuE_BlendMon(struct Sprite *mon, u8 coef, u16 color)
{
    BlendPalette(OBJ_PLTT_ID(mon->oam.paletteNum), 16, coef, color);
}

// Gedeelde stand van de gebruiker tussen opeenvolgende taken (draaiing en omgekeerde schaal).
static u16 sFuERot;
static s16 sFuEScale;

// ---------------------------------------------------------------------------
// Algemeen partikel: vliegt vanaf een punt met beginsnelheid, zwaartekracht en remming, knippert aan het eind.
// data[0..1] positie (1/16 px), data[2..3] snelheid, data[4] zwaartekracht, data[5] resterende frames,
// data[6] remming (0 = geen; anders v -= v >> remming), data[7] begin van het knipperen
// ---------------------------------------------------------------------------
static void SpriteCB_FuEParticle_Step(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[3] += sprite->data[4];
    if (sprite->data[6] != 0)
    {
        sprite->data[2] -= sprite->data[2] >> sprite->data[6];
        sprite->data[3] -= sprite->data[3] >> sprite->data[6];
    }
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (--sprite->data[5] < sprite->data[7])
        sprite->invisible = sprite->data[5] & 1;
    if (sprite->data[5] <= 0)
        DestroyAnimSprite(sprite);
}

static void FuE_ParticleSetup(struct Sprite *sprite, u8 angle, s16 speed, s16 gravity, s16 duration, s16 drag)
{
    sprite->data[0] = 0;
    sprite->data[1] = 0;
    sprite->data[2] = Cos(angle, speed);
    sprite->data[3] = Sin(angle, speed);
    sprite->data[4] = gravity;
    sprite->data[5] = duration > 0 ? duration : 1;
    sprite->data[6] = drag;
    sprite->data[7] = duration / 3;
    sprite->callback = SpriteCB_FuEParticle_Step;
}

// Vanuit het script. arg0: battler (ANIM_ATTACKER/ANIM_TARGET), arg1/arg2: x/y t.o.v. het midden van de battler,
// arg3: hoek (0 = rechts, 64 = omlaag, 192 = omhoog), arg4: snelheid (1/16 px per frame), arg5: zwaartekracht,
// arg6: duur, arg7: remming
static void SpriteCB_FuEParticle(struct Sprite *sprite)
{
    u8 battler = gBattleAnimArgs[0] == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;

    sprite->x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2) + gBattleAnimArgs[1];
    sprite->y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[2];
    sprite->oam.priority = GetBattlerSpriteBGPriority(battler);
    FuE_ParticleSetup(sprite, gBattleAnimArgs[3], gBattleAnimArgs[4], gBattleAnimArgs[5], gBattleAnimArgs[6], gBattleAnimArgs[7]);
}

// Spawn vanuit C op een schermpositie.
static u8 FuE_SpawnParticle(const struct SpriteTemplate *template, s16 x, s16 y, u8 subpriority, u8 angle, s16 speed,
                            s16 gravity, s16 duration, s16 drag, u8 anim)
{
    u8 id = FuE_CreateAnimSprite(template, x, y, subpriority);

    if (id != MAX_SPRITES)
    {
        struct Sprite *s = &gSprites[id];
        // de template-callback heeft al gedraaid en de plek uit gBattleAnimArgs gehaald: terugzetten
        s->x = x;
        s->y = y;
        FuE_ParticleSetup(s, angle, speed, gravity, duration, drag);
        s->oam.priority = GetBattlerSpriteBGPriority(gBattleAnimAttacker);
        if (anim != 0)
            StartSpriteAnim(s, anim);
    }
    return id;
}

// --- templates ---

static const union AnimCmd sAnim_FuEDebris0[] = { ANIMCMD_FRAME(256, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuEDebris1[] = { ANIMCMD_FRAME(260, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuEDebris2[] = { ANIMCMD_FRAME(264, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuEDebris3[] = { ANIMCMD_FRAME(268, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuEDebris[] = { sAnim_FuEDebris0, sAnim_FuEDebris1, sAnim_FuEDebris2, sAnim_FuEDebris3 };

// maanbrokstuk (16x16, 4 vormen; vanuit het script vorm 0, vanuit C willekeurig)
const struct SpriteTemplate gFuEDebrisSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_MOON_CHUNK,
    .paletteTag = ANIM_TAG_FU_MOON_CHUNK,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuEDebris,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuEParticle,
};

// vonk/vlam (embers, flakkert)
const struct SpriteTemplate gFuEEmberSpriteTemplate =
{
    .tileTag = ANIM_TAG_SMALL_EMBER,
    .paletteTag = ANIM_TAG_SMALL_EMBER,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = gAnims_BasicFire,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuEParticle,
};

// vuurpluim
const struct SpriteTemplate gFuEFirePlumeSpriteTemplate =
{
    .tileTag = ANIM_TAG_FIRE_PLUME,
    .paletteTag = ANIM_TAG_FIRE_PLUME,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = gAnims_FirePlume,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuEParticle,
};

// stofwolk (grijze rook die opbolt)
const struct SpriteTemplate gFuEDustSpriteTemplate =
{
    .tileTag = ANIM_TAG_GRAY_SMOKE,
    .paletteTag = ANIM_TAG_GRAY_SMOKE,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = gOctazookaAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuEParticle,
};

static const union AnimCmd sAnim_FuESpark0[] = { ANIMCMD_FRAME(4, 3), ANIMCMD_FRAME(8, 3), ANIMCMD_FRAME(4, 3), ANIMCMD_JUMP(0) };
static const union AnimCmd sAnim_FuESpark1[] = { ANIMCMD_FRAME(8, 2), ANIMCMD_FRAME(12, 2), ANIMCMD_JUMP(0) };
static const union AnimCmd *const sAnims_FuESpark[] = { sAnim_FuESpark0, sAnim_FuESpark1 };

// kosmische vonk (sparkle_3, kosmisch palet)
const struct SpriteTemplate gFuESparkSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .paletteTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuESpark,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuEParticle,
};

// gele ster
const struct SpriteTemplate gFuEStarSpriteTemplate =
{
    .tileTag = ANIM_TAG_YELLOW_STAR,
    .paletteTag = ANIM_TAG_YELLOW_STAR,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuEParticle,
};

// ---------------------------------------------------------------------------
// Ring met vrije schaal: arg0 battler, arg1 y-offset, arg2 begin-schaal, arg3 eind-schaal (zichtbaar, 0x100 = 1x),
// arg4 y-verhouding (0x100 = rond, kleiner = platte schokgolf over de grond), arg5 duur
// ---------------------------------------------------------------------------
static void SpriteCB_FuERing_Step(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];
    s32 n = sprite->data[1];
    s32 s, f;

    // snel uit, langzaam uitlopend: f = 1 - (1-t/n)^2
    f = 256 - ((n - t) * (n - t) * 256) / (n * n);
    s = sprite->data[2] + ((sprite->data[3] - sprite->data[2]) * f) / 256;
    if (s < 8)
        s = 8;
    TrySetSpriteRotScale(sprite, FALSE, 0x10000 / s, (0x10000 / s) * 0x100 / sprite->data[4], 0);
    if (t > n - 6)
        sprite->invisible = t & 1;
    if (t >= n)
        DestroyAnimSprite(sprite);
}

static void SpriteCB_FuERing(struct Sprite *sprite)
{
    u8 battler = gBattleAnimArgs[0] == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;

    sprite->x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    sprite->y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[1];
    sprite->data[0] = 0;
    sprite->data[1] = gBattleAnimArgs[5] > 0 ? gBattleAnimArgs[5] : 1;
    sprite->data[2] = gBattleAnimArgs[2];
    sprite->data[3] = gBattleAnimArgs[3];
    sprite->data[4] = gBattleAnimArgs[4] > 0 ? gBattleAnimArgs[4] : 0x100;
    sprite->callback = SpriteCB_FuERing_Step;
    sprite->callback(sprite);
}

const struct SpriteTemplate gFuECosmicRingSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_RING,
    .paletteTag = ANIM_TAG_FU_COSMIC_RING,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuERing,
};

const struct SpriteTemplate gFuEThinRingSpriteTemplate =
{
    .tileTag = ANIM_TAG_THIN_RING,
    .paletteTag = ANIM_TAG_THIN_RING,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuERing,
};

// lichtbol (circle_of_light) met dezelfde vrije schaal: kosmisch wit-paars, of los te kleuren
const struct SpriteTemplate gFuECosmicGlowSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_GLOW,
    .paletteTag = ANIM_TAG_FU_COSMIC_GLOW,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuERing,
};

const struct SpriteTemplate gFuEGlowSpriteTemplate =
{
    .tileTag = ANIM_TAG_CIRCLE_OF_LIGHT,
    .paletteTag = ANIM_TAG_CIRCLE_OF_LIGHT,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuERing,
};

// ---------------------------------------------------------------------------
// Achtergrond dimmen tot AnimTask_FuEBgDimEnd: arg0 sterkte, arg1 frames tot volle sterkte, arg2 kleur
// (laat de kleur daarna staan; een volgende AnimTask_FuFlash op F_PAL_BG zet hem terug). Telt niet mee voor
// waitforvisualfinish, anders zou de eerste wachtregel eeuwig wachten.
// ---------------------------------------------------------------------------
static bool8 sFuEBgDimEnd;

static void AnimTask_FuEBgDim_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s32 coef;

    // telt niet mee voor waitforvisualfinish (zie init): zelf opruimen met DestroyTask
    if (sFuEBgDimEnd || !gAnimScriptActive)
    {
        DestroyTask(taskId);
        return;
    }
    if (task->data[3] < task->data[1])
        task->data[3]++;
    coef = (task->data[0] * task->data[3]) / task->data[1];
    BlendPalettes(UnpackSelectedBattlePalettes(F_PAL_BG), coef, (u16)task->data[2]);
}

void AnimTask_FuEBgDim(u8 taskId)
{
    struct Task *task = &gTasks[taskId];

    sFuEBgDimEnd = FALSE;
    gAnimVisualTaskCount--;     // loopt door over waitforvisualfinish heen
    task->data[0] = gBattleAnimArgs[0];
    task->data[1] = gBattleAnimArgs[1] > 0 ? gBattleAnimArgs[1] : 1;
    task->data[2] = gBattleAnimArgs[2];
    task->data[3] = 0;
    task->func = AnimTask_FuEBgDim_Step;
}

void AnimTask_FuEBgDimEnd(u8 taskId)
{
    sFuEBgDimEnd = TRUE;
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Uitbarsting: in één keer arg1 partikels in een cirkel rond het midden van een battler.
// arg0 battler, arg1 aantal, arg2 snelheid, arg3 spreiding snelheid, arg4 zwaartekracht, arg5 duur,
// arg6 soort (0 vonk, 1 stof, 2 maanbrok, 3 kosmische vonk, 4 ster, 5 vuurpluim), arg7 y-offset
// ---------------------------------------------------------------------------
static const struct SpriteTemplate *const sFuEBurstTemplates[] =
{
    &gFuEEmberSpriteTemplate,
    &gFuEDustSpriteTemplate,
    &gFuEDebrisSpriteTemplate,
    &gFuESparkSpriteTemplate,
    &gFuEStarSpriteTemplate,
    &gFuEFirePlumeSpriteTemplate,
};

void AnimTask_FuEBurst(u8 taskId)
{
    u8 battler = gBattleAnimArgs[0] == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;
    s16 x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    s16 y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[7];
    s32 count = gBattleAnimArgs[1];
    s16 speed = gBattleAnimArgs[2], spread = gBattleAnimArgs[3], grav = gBattleAnimArgs[4], dur = gBattleAnimArgs[5];
    u8 kind = gBattleAnimArgs[6];
    u8 sub = GetBattlerSpriteSubpriority(battler) - 2;
    s32 i;

    if (kind >= ARRAY_COUNT(sFuEBurstTemplates))
        kind = 0;
    for (i = 0; i < count; i++)
    {
        u8 angle = (i * 256) / count + FuE_Rand(6);
        u8 anim = (kind == 2) ? (Random() % 4) : (kind == 3 ? (i & 1) : 0);
        FuE_SpawnParticle(sFuEBurstTemplates[kind], x, y, sub, angle, speed + FuE_Rand(spread), grav,
                          dur + FuE_Rand(dur / 5), 0, anim);
    }
    DestroyAnimVisualTask(taskId);
}

// Stofwolken die over de grond naar beide kanten rollen. arg0 aantal per kant, arg1 snelheid, arg2 duur
void AnimTask_FuEGroundDust(u8 taskId)
{
    s16 x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s16 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + 20;
    u8 sub = GetBattlerSpriteSubpriority(gBattleAnimTarget) - 2;
    s32 i;

    for (i = 0; i < gBattleAnimArgs[0]; i++)
    {
        s16 sp = gBattleAnimArgs[1] * (i + 2) / (gBattleAnimArgs[0] + 1);
        FuE_SpawnParticle(&gFuEDustSpriteTemplate, x - 4, y + FuE_Rand(3), sub, 128 + FuE_Rand(4), sp, -1, gBattleAnimArgs[2], 4, 0);
        FuE_SpawnParticle(&gFuEDustSpriteTemplate, x + 4, y + FuE_Rand(3), sub, 0 + FuE_Rand(4), sp, -1, gBattleAnimArgs[2], 4, 0);
    }
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Squash and stretch van een battler (inslag of landing). arg0 battler, arg1 duur, arg2 sterkte (256 = vol)
// ---------------------------------------------------------------------------
#define tSpriteId data[0]
#define tTimer    data[1]
#define tDuration data[2]
#define tStrength data[3]

static void AnimTask_FuESquash_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = task->tTimer++;
    s32 n = task->tDuration;
    s32 k, s;

    if (t >= n)
    {
        mon->y2 = 0;
        ResetSpriteRotScale(task->tSpriteId);
        DestroyAnimVisualTask(taskId);
        return;
    }
    k = ((n - t) * task->tStrength) / n;
    s = (k * Cos((t * 24) & 0xFF, 256)) / 256;
    SetSpriteRotScale(task->tSpriteId, 0x100 - (0x50 * s) / 256, 0x100 + (0xB0 * s) / 256, 0);
    mon->y2 = (s > 0) ? (20 * s) / 256 : (6 * s) / 256;
}

void AnimTask_FuESquash(u8 taskId)
{
    struct Task *task = &gTasks[taskId];

    task->tSpriteId = GetAnimBattlerSpriteId(gBattleAnimArgs[0]);
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    task->tDuration = gBattleAnimArgs[1] > 0 ? gBattleAnimArgs[1] : 1;
    task->tStrength = gBattleAnimArgs[2];
    task->tTimer = 0;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    task->func = AnimTask_FuESquash_Step;
    AnimTask_FuESquash_Step(taskId);
}

#undef tSpriteId
#undef tTimer
#undef tDuration
#undef tStrength

// ---------------------------------------------------------------------------
// Re-entry
// ---------------------------------------------------------------------------

// Hitteschild om de neus van de vallende gebruiker (64x64, geen affine). data[0] sprite-id gebruiker,
// data[1..2] offset, data[3] opruimen
static void SpriteCB_FuEShield(struct Sprite *sprite)
{
    struct Sprite *mon = &gSprites[sprite->data[0]];

    sprite->x = mon->x + mon->x2 + sprite->data[1];
    sprite->y = mon->y + mon->y2 + sprite->data[2];
    sprite->x2 = FuE_Rand(1);
    sprite->invisible = mon->invisible;
    if (sprite->data[3] != 0)
        DestroyAnimSprite(sprite);
}

static const struct SpriteTemplate sFuEShieldSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_HEAT_SHIELD,
    .paletteTag = ANIM_TAG_FU_HEAT_SHIELD,
    .oam = &gOamData_AffineOff_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuEShield,
};

static u8 FuE_CreateShield(u8 monId, s16 dy)
{
    struct Sprite *mon = &gSprites[monId];
    u8 id = FuE_CreateAnimSprite(&sFuEShieldSpriteTemplate, mon->x + mon->x2, mon->y + mon->y2 + dy,
                                 mon->subpriority > 0 ? mon->subpriority - 1 : 0);

    if (id != MAX_SPRITES)
    {
        gSprites[id].oam.priority = mon->oam.priority;
        gSprites[id].data[0] = monId;
        gSprites[id].data[1] = 0;
        gSprites[id].data[2] = dy;
        gSprites[id].data[3] = 0;
    }
    return id;
}

#define tSpriteId data[0]
#define tTimer    data[1]
#define tDuration data[2]
#define tStartX   data[3]
#define tStartY   data[4]
#define tEndX     data[5]
#define tEndY     data[6]
#define tShieldId data[7]
#define tSubprio  data[8]
#define tHeight   data[9]
#define tDir      data[10]

// Lancering: inveren, gloeien, en recht omhoog uit beeld (daarna onzichtbaar). arg0 duur
static void AnimTask_FuEReEntryLaunch_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDuration;

    if (t <= 8)
    {
        SetSpriteRotScale(task->tSpriteId, 0x100 - t * 6, 0x100 + t * 12, 0);
        mon->y2 = t;
        mon->x2 = (t > 3) ? ((t & 1) ? 1 : -1) : 0;
        FuE_BlendMon(mon, t, RGB(31, 18, 4));
    }
    else if (t < n)
    {
        s32 k = t - 8, m = n - 8;
        mon->x2 = 0;
        SetSpriteRotScale(task->tSpriteId, 0x170, 0xC8, 0);
        mon->y2 = 8 - (task->tStartY * k * k) / (m * m);
        FuE_BlendMon(mon, 10, RGB(31, 24, 8));
        FuE_SpawnParticle(&gFuEEmberSpriteTemplate, mon->x + FuE_Rand(10), mon->y + mon->y2 + 24, mon->subpriority + 1,
                          64 + FuE_Rand(8), 24, 0, 10, 0, 0);
    }
    else
    {
        mon->invisible = TRUE;
        mon->y2 = -task->tStartY;
        mon->x2 = 0;
        SetSpriteRotScale(task->tSpriteId, 0x100, 0x100, 0);
        FuE_BlendMon(mon, 0, RGB_BLACK);
        DestroyAnimVisualTask(taskId);
    }
}

void AnimTask_FuEReEntryLaunch(u8 taskId)
{
    struct Task *task = &gTasks[taskId];

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    task->tTimer = 0;
    task->tDuration = gBattleAnimArgs[0] > 9 ? gBattleAnimArgs[0] : 18;
    task->tStartY = gSprites[task->tSpriteId].y + 48;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    task->func = AnimTask_FuEReEntryLaunch_Step;
}

// De close-up: de gebruiker stort met de neus omlaag midden in beeld door de dampkring, gehuld in een
// gloeiend hitteschild; vlammen razen omhoog langs, de hitte loopt op van oranje naar wit. arg0 duur
static void AnimTask_FuEReEntryBurn_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDuration;
    s32 heat, cx, cy, shake;
    u16 rot;

    if (t >= n)
    {
        if (task->tShieldId != MAX_SPRITES)
            gSprites[task->tShieldId].data[3] = 1;
        mon->invisible = TRUE;
        SetSpriteRotScale(task->tSpriteId, 0x100, 0x100, 0x8000);
        DestroyAnimVisualTask(taskId);
        return;
    }
    // valt licht naar beneden in beeld (van 40 naar 60) en schudt steeds harder
    shake = 1 + (t * 3) / n;
    mon->x2 = task->tEndX + FuE_Rand(shake);
    mon->y2 = task->tEndY + (t * 20) / n + FuE_Rand(shake);
    rot = 0x8000 + Sin((t * 10) & 0xFF, 0x500);
    sFuERot = rot;
    sFuEScale = 0xC0;
    SetSpriteRotScale(task->tSpriteId, 0xC0, 0xC0, rot);
    // hitte: oranje -> wit, flakkerend
    heat = 7 + (t * 7) / n + (t & 1) * 2;
    FuE_BlendMon(mon, heat, (t < n / 2) ? ((t & 2) ? RGB(31, 22, 6) : RGB(31, 14, 2)) : ((t & 2) ? RGB(31, 31, 24) : RGB(31, 24, 8)));
    if (task->tShieldId != MAX_SPRITES)
        gSprites[task->tShieldId].invisible = (t < 6) && (t & 1);
    // vlammen en plasma razen omhoog langs het schild
    cx = mon->x + mon->x2;
    cy = mon->y + mon->y2;
    {
        s32 side = (t & 1) ? 1 : -1;
        FuE_SpawnParticle(&gFuEEmberSpriteTemplate, cx + side * (20 + (Random() % 18)), cy + 34 + FuE_Rand(6),
                          (t & 2) ? mon->subpriority + 2 : 0, 192, 200 + FuE_Rand(30), 0, 7, 0, 0);
    }
    if ((t & 1) == 0)
        FuE_SpawnParticle(&gFuESparkSpriteTemplate, cx + FuE_Rand(30), cy + 10 + FuE_Rand(10), 0,
                          192, 160 + FuE_Rand(40), 0, 7, 0, Random() & 1);
    if ((t % 3) == 0)
        FuE_SpawnParticle(&gFuEEmberSpriteTemplate, cx + FuE_Rand(24), cy - 8, mon->subpriority + 2,
                          192, 90, 0, 10, 0, 0);
}

void AnimTask_FuEReEntryBurn(u8 taskId)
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
    task->tTimer = 0;
    task->tDuration = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 40;
    task->tEndX = DISPLAY_WIDTH / 2 - mon->x;
    task->tEndY = 40 - mon->y;
    task->tSubprio = mon->subpriority;
    mon->subpriority = 2;
    mon->invisible = FALSE;
    mon->x2 = task->tEndX;
    mon->y2 = task->tEndY;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    SetSpriteRotScale(task->tSpriteId, 0xC0, 0xC0, 0x8000);
    task->tShieldId = FuE_CreateShield(task->tSpriteId, 22);
    task->func = AnimTask_FuEReEntryBurn_Step;
}

// De klap: van boven buiten beeld recht omlaag op het doelwit, neus vooruit, met vuurstaart. arg0 duur
static void AnimTask_FuEReEntryPlunge_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDuration;
    s32 f = (t * t * 256) / (n * n);

    mon->x2 = task->tStartX + FuE_Rand(1);
    mon->y2 = task->tStartY + ((task->tEndY - task->tStartY) * f) / 256;
    FuE_BlendMon(mon, 12 + (t & 1) * 3, RGB(31, 27, 18));
    FuE_SpawnParticle(&gFuEEmberSpriteTemplate, mon->x + mon->x2 + FuE_Rand(10), mon->y + mon->y2 - 12,
                      mon->subpriority + 2, 192, 16, 0, 12, 0, 0);
    FuE_SpawnParticle(&gFuEEmberSpriteTemplate, mon->x + mon->x2 + FuE_Rand(20), mon->y + mon->y2 - 4 + FuE_Rand(8),
                      mon->subpriority + 2, 192 + FuE_Rand(10), 24, 0, 14, 0, 0);
    if (t >= n)
    {
        if (task->tShieldId != MAX_SPRITES)
            gSprites[task->tShieldId].data[3] = 1;
        DestroyAnimVisualTask(taskId);
    }
}

void AnimTask_FuEReEntryPlunge(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon;
    u8 targetId;
    s16 tx, ty;

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    mon = &gSprites[task->tSpriteId];
    tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    task->tStartX = tx - mon->x;
    task->tStartY = -48 - mon->y;
    task->tEndY = ty - 8 - mon->y;
    task->tDuration = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 10;
    task->tTimer = 0;
    targetId = GetAnimBattlerSpriteId(ANIM_TARGET);
    if (targetId != SPRITE_NONE)
        mon->subpriority = gSprites[targetId].subpriority - 4;
    mon->x2 = task->tStartX;
    mon->y2 = task->tStartY;
    mon->invisible = FALSE;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    sFuERot = 0x8000;
    sFuEScale = 0x100;
    SetSpriteRotScale(task->tSpriteId, 0x100, 0x100, 0x8000);
    task->tShieldId = FuE_CreateShield(task->tSpriteId, 10);
    task->func = AnimTask_FuEReEntryPlunge_Step;
}

// Terugslag: de gebruiker ketst van het doelwit af en tuimelt in een boog terug, nagloeiend van rood naar
// verkoold en weer normaal. arg0 duur, arg1 hoogte van de boog, arg2 aantal salto's (0 = niet draaien),
// arg3 verkoold (1 = donker nagloeien)
static void AnimTask_FuEBounceBack_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDuration;
    s32 rest = n - t;
    u16 rot;
    s32 scale;

    if (t >= n)
    {
        mon->x2 = 0;
        mon->y2 = 0;
        mon->subpriority = GetBattlerSpriteSubpriority(gBattleAnimAttacker);
        ResetSpriteRotScale(task->tSpriteId);
        if (task->tShieldId != 0)
            FuE_BlendMon(mon, 7, RGB(6, 3, 2));
        else
            FuE_BlendMon(mon, 0, RGB_BLACK);
        DestroyAnimVisualTask(taskId);
        return;
    }
    mon->x2 = (task->tStartX * rest) / n;
    mon->y2 = (task->tStartY * rest) / n - Sin((t * 128) / n, task->tHeight);
    rot = (u16)(((s16)sFuERot * rest) / n) + (u16)(task->tDir * ((t * 0x10000) / n));
    scale = 0x100 + ((sFuEScale - 0x100) * rest) / n;
    SetSpriteRotScale(task->tSpriteId, scale, scale, rot);
    if (task->tShieldId != 0)
    {
        // nagloeien: wit -> rood -> verkoold
        if (t < n / 3)
            FuE_BlendMon(mon, 12 - (t * 6) / (n / 3), RGB(31, 10, 4));
        else
            FuE_BlendMon(mon, 7, RGB(6, 3, 2));
        if ((t & 1) == 0)
            FuE_SpawnParticle(&gFuEDustSpriteTemplate, mon->x + mon->x2 + FuE_Rand(6), mon->y + mon->y2,
                              mon->subpriority + 1, 192, 8, 0, 14, 0, 0);
    }
}

void AnimTask_FuEBounceBack(u8 taskId)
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
    task->tStartX = mon->x2;
    task->tStartY = mon->y2;
    task->tDuration = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 20;
    task->tHeight = gBattleAnimArgs[1];
    // tuimelt achterover, weg van het doelwit
    task->tDir = (GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2)
                < GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2)) ? -gBattleAnimArgs[2] : gBattleAnimArgs[2];
    task->tShieldId = gBattleAnimArgs[3];   // hier: verkoold ja/nee
    task->tTimer = 0;
    mon->invisible = FALSE;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    task->func = AnimTask_FuEBounceBack_Step;
}

// Na de terugslag: de verkoolde kleur trekt langzaam weg. arg0 duur
static void AnimTask_FuECoolDown_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDuration;

    if (t >= n)
    {
        FuE_BlendMon(mon, 0, RGB_BLACK);
        DestroyAnimVisualTask(taskId);
        return;
    }
    FuE_BlendMon(mon, (7 * (n - t)) / n, RGB(6, 3, 2));
    if ((t % 5) == 0)
        FuE_SpawnParticle(&gFuEDustSpriteTemplate, mon->x + FuE_Rand(14), mon->y - 22 + FuE_Rand(6),
                          mon->subpriority + 1, 192 + FuE_Rand(6), 10, 0, 15, 0, 0);
}

void AnimTask_FuECoolDown(u8 taskId)
{
    struct Task *task = &gTasks[taskId];

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    task->tTimer = 0;
    task->tDuration = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 20;
    task->func = AnimTask_FuECoolDown_Step;
}

// ---------------------------------------------------------------------------
// Moonfall
// ---------------------------------------------------------------------------

// Waar de maan aan de hemel staat: hoog boven het doelwit, iets naar het midden.
static void GetMoonfallSkyPos(s16 *x, s16 *y)
{
    // links van het midden boven in beeld: daar staat in beide richtingen geen Pokémon
    *x = 100;
    *y = 22;
}

// De maan (Moonblast-maan) die aan de hemel verschijnt en tot de inslag blijft staan.
// data[0] timer, data[1] opruimen
static void SpriteCB_FuEMoon_Step(struct Sprite *sprite)
{
    sprite->data[0]++;
    sprite->y2 = Sin((sprite->data[0] * 4) & 0xFF, 2);
    if (sprite->data[1] != 0)
    {
        sprite->invisible = sprite->data[1] & 1;
        if (++sprite->data[1] > 12)
            DestroyAnimSprite(sprite);
    }
}

static void SpriteCB_FuEMoon(struct Sprite *sprite)
{
    GetMoonfallSkyPos(&sprite->x, &sprite->y);
    sprite->data[0] = 0;
    sprite->data[1] = 0;
    sprite->callback = SpriteCB_FuEMoon_Step;
}

// args: geen; opruimen met AnimTask_FuEMoonfallEnd
const struct SpriteTemplate gFuEMoonSpriteTemplate =
{
    .tileTag = ANIM_TAG_MOON,
    .paletteTag = ANIM_TAG_MOON,
    .oam = &gOamData_AffineOff_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuEMoon,
};

void AnimTask_FuEMoonfallEnd(u8 taskId)
{
    s32 i;

    for (i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_FuEMoon_Step && gSprites[i].data[1] == 0)
            gSprites[i].data[1] = 1;
    }
    DestroyAnimVisualTask(taskId);
}

// De maanbrok (64x64, affine): groeit van ver weg en draait. data[0] taak-id volgt in de taak
static const union AnimCmd sAnim_FuEChunk[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuEChunk[] = { sAnim_FuEChunk };

static void SpriteCB_FuEChunk(struct Sprite *sprite)
{
    if (sprite->data[7] != 0)
        DestroyAnimSprite(sprite);
}

static const struct SpriteTemplate sFuEChunkSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_MOON_CHUNK,
    .paletteTag = ANIM_TAG_FU_MOON_CHUNK,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = sAnims_FuEChunk,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuEChunk,
};

// Een brok breekt van de maan en stort versnellend op het doelwit, steeds groter (perspectief), met een
// stofspoor; het doelwit valt steeds dieper in de schaduw. arg0 duur
static void AnimTask_FuEMoonfall_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *chunk;
    s32 t = ++task->tTimer;
    s32 n = task->tDuration;
    s32 f, s, x, y;
    u8 targetId = GetAnimBattlerSpriteId(ANIM_TARGET);

    if (task->tShieldId == MAX_SPRITES)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    chunk = &gSprites[task->tShieldId];
    if (t >= n)
    {
        chunk->data[7] = 1;
        if (targetId != SPRITE_NONE)
            FuE_BlendMon(&gSprites[targetId], 0, RGB_BLACK);
        DestroyAnimVisualTask(taskId);
        return;
    }
    // eerst even hangen en trillen (losbreken), dan versnellend vallen
    if (t < 8)
    {
        chunk->x2 = FuE_Rand(1);
        f = 0;
    }
    else
    {
        s32 k = t - 8, m = n - 8;
        chunk->x2 = 0;
        f = (k * k * 256) / (m * m);
    }
    x = task->tStartX + ((task->tEndX - task->tStartX) * f) / 256;
    y = task->tStartY + ((task->tEndY - task->tStartY) * f) / 256;
    chunk->x = x;
    chunk->y = y;
    s = 0x50 + ((0x170 - 0x50) * f) / 256;      // zichtbare schaal 0.3x -> 1.45x
    TrySetSpriteRotScale(chunk, FALSE, 0x10000 / s, 0x10000 / s, (u16)(t * 0x180 * task->tDir));
    if (t >= 8 && (t & 1) == 0)
        FuE_SpawnParticle(&gFuEDustSpriteTemplate, x + FuE_Rand(s / 32), y - (s / 24) + FuE_Rand(4), chunk->subpriority + 1,
                          192 + FuE_Rand(8), 6, 0, 14, 0, 0);
    if (t >= 8 && (t % 3) == 0)
        FuE_SpawnParticle(&gFuESparkSpriteTemplate, x + FuE_Rand(s / 16), y + FuE_Rand(s / 16), chunk->subpriority + 1,
                          192 + FuE_Rand(20), 40, 0, 10, 0, 1);
    // schaduw van de naderende brok over het doelwit
    if (targetId != SPRITE_NONE)
        FuE_BlendMon(&gSprites[targetId], (f * 9) / 256, RGB(2, 2, 6));
}

void AnimTask_FuEMoonfall(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s16 mx, my;
    u8 targetId = GetAnimBattlerSpriteId(ANIM_TARGET);
    u8 sub = (targetId != SPRITE_NONE) ? gSprites[targetId].subpriority - 4 : 10;

    GetMoonfallSkyPos(&mx, &my);
    task->tStartX = mx + 6;
    task->tStartY = my + 4;
    task->tEndX = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    task->tEndY = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) - 4;
    task->tDuration = gBattleAnimArgs[0] > 9 ? gBattleAnimArgs[0] : 36;
    task->tDir = (task->tEndX < task->tStartX) ? -1 : 1;
    task->tTimer = 0;
    task->tShieldId = FuE_CreateAnimSprite(&sFuEChunkSpriteTemplate, mx, my, sub);
    if (task->tShieldId != MAX_SPRITES)
    {
        struct Sprite *chunk = &gSprites[task->tShieldId];
        chunk->oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
        chunk->data[7] = 0;
        TrySetSpriteRotScale(chunk, FALSE, 0x10000 / 0x50, 0x10000 / 0x50, 0);
    }
    task->func = AnimTask_FuEMoonfall_Step;
}

// ---------------------------------------------------------------------------
// Supernova
// ---------------------------------------------------------------------------
// De gebruiker zelf blijft staan (Jordi, 20 dec): alleen zijn kleur verandert. De ster is een los effect:
// een rode reus achter hem, die instort tot een wit-heet kerntje vóór hem, dat naar het doelwit schiet.

static u8 sFuENovaGiantId;
static u8 sFuENovaCoreId;

static const struct SpriteTemplate sFuENovaGiantSpriteTemplate =
{
    .tileTag = ANIM_TAG_CIRCLE_OF_LIGHT,
    .paletteTag = ANIM_TAG_CIRCLE_OF_LIGHT,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static const struct SpriteTemplate sFuENovaCoreSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_GLOW,
    .paletteTag = ANIM_TAG_FU_COSMIC_GLOW,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

// Losse effectsprite (telt niet mee voor waitforvisualfinish; de taak die hem gebruikt ruimt hem op).
static u8 FuE_NovaSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 subpriority)
{
    u8 id;

    if (!TryLoadSpriteAssets(template))
        return MAX_SPRITES;
    id = CreateSpriteUnchecked(template, x, y, subpriority);
    if (id != MAX_SPRITES)
        gSprites[id].oam.priority = GetBattlerSpriteBGPriority(gBattleAnimAttacker);
    return id;
}

static void FuE_NovaSetScale(u8 id, s32 vis)
{
    if (id >= MAX_SPRITES || !gSprites[id].inUse)
        return;
    if (vis < 8)
        vis = 8;
    TrySetSpriteRotScale(&gSprites[id], FALSE, 0x10000 / vis, 0x10000 / vis, 0);
}

static void FuE_NovaKill(u8 *id)
{
    if (*id < MAX_SPRITES && gSprites[*id].inUse)
    {
        FreeSpriteOamMatrix(&gSprites[*id]);
        DestroySprite(&gSprites[*id]);
    }
    *id = MAX_SPRITES;
}

static void FuE_NovaCenter(u8 battler, s16 *x, s16 *y)
{
    *x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    *y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET);
}

// Rode reus: achter de gebruiker zwelt een rode zon op tot ver over zijn randen, pulserend en steeds
// onrustiger; de gebruiker gloeit rood mee. De zon blijft staan voor de instorting. arg0 duur
static void AnimTask_FuEStarSwell_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDuration;
    s32 vis, wob;

    wob = 6 + (t * 18) / n;
    vis = 0x30 + ((0x170 - 0x30) * t) / n + Sin((t * 22) & 0xFF, wob);
    FuE_NovaSetScale(sFuENovaGiantId, vis);
    if (sFuENovaGiantId < MAX_SPRITES)
    {
        // zonnevlammen: de rand trilt steeds harder
        s32 sh = (t * 3) / n;
        gSprites[sFuENovaGiantId].x2 = FuE_Rand(sh);
        gSprites[sFuENovaGiantId].y2 = FuE_Rand(sh);
    }
    FuE_BlendMon(mon, 2 + (t * 5) / n + ((t & 4) ? 1 : 0), RGB(31, 12, 4));
    if (t >= n)
        DestroyAnimVisualTask(taskId);
}

void AnimTask_FuEStarSwell(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u8 sub;
    s16 x, y;

    sFuENovaGiantId = MAX_SPRITES;
    sFuENovaCoreId = MAX_SPRITES;
    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    sub = gSprites[task->tSpriteId].subpriority;
    FuE_NovaCenter(gBattleAnimAttacker, &x, &y);
    sFuENovaGiantId = FuE_NovaSprite(&sFuENovaGiantSpriteTemplate, x, y + 2, sub + 1);
    if (sFuENovaGiantId < MAX_SPRITES)
        gSprites[sFuENovaGiantId].oam.priority = gSprites[task->tSpriteId].oam.priority;
    FuE_NovaSetScale(sFuENovaGiantId, 0x30);
    task->tTimer = 0;
    task->tDuration = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 36;
    task->func = AnimTask_FuEStarSwell_Step;
}

// Instorting: de rode zon klapt in een paar frames wit-heet ineen tot een trillend wit-blauw kerntje vóór
// de gebruiker; licht en sterren worden van rondom naar binnen gezogen. De gebruiker flitst wit-blauw. arg0 duur
static void AnimTask_FuEStarCollapse_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDuration;
    s32 i;
    s16 cx = task->tStartX, cy = task->tStartY;

    if (t <= 6)
    {
        // de reus klapt in, wordt wit
        FuE_NovaSetScale(sFuENovaGiantId, 0x170 - ((0x170 - 0x20) * t) / 6);
        if (sFuENovaGiantId < MAX_SPRITES)
            BlendPalette(OBJ_PLTT_ID(gSprites[sFuENovaGiantId].oam.paletteNum), 16, 14, RGB(31, min(31, 9 + 4 * t), min(31, 4 + 5 * t)));
        if (t == 6)
        {
            FuE_NovaKill(&sFuENovaGiantId);
            sFuENovaCoreId = FuE_NovaSprite(&sFuENovaCoreSpriteTemplate, cx, cy, mon->subpriority - 2);
        }
    }
    else if (sFuENovaCoreId < MAX_SPRITES)
    {
        // het kerntje: klein, fel, trillend
        FuE_NovaSetScale(sFuENovaCoreId, 0x2C + Sin((t * 48) & 0xFF, 6) + ((t & 1) ? 4 : 0));
        gSprites[sFuENovaCoreId].x2 = FuE_Rand(1 + (t > n / 2));
        gSprites[sFuENovaCoreId].y2 = FuE_Rand(1);
    }
    FuE_BlendMon(mon, (t & 1) ? 12 : 9, (t & 2) ? RGB(31, 31, 31) : RGB(20, 26, 31));
    // naar binnen gezogen: vonken op een cirkel, precies in 12 frames naar het midden
    if (t > 2 && t < n - 10)
    {
        for (i = 0; i < 2; i++)
        {
            u8 a = Random() & 0xFF;
            s32 r = 72 + (Random() % 24);
            FuE_SpawnParticle(&gFuESparkSpriteTemplate, cx + Cos(a, r), cy + Sin(a, r), mon->subpriority - 1,
                              (u8)(a + 128), (r * 16) / 12, 0, 12, 0, Random() & 1);
        }
    }
    if (t >= n)
        DestroyAnimVisualTask(taskId);
}

void AnimTask_FuEStarCollapse(u8 taskId)
{
    struct Task *task = &gTasks[taskId];

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    if (task->tSpriteId == SPRITE_NONE)
    {
        FuE_NovaKill(&sFuENovaGiantId);
        DestroyAnimVisualTask(taskId);
        return;
    }
    FuE_NovaCenter(gBattleAnimAttacker, &task->tStartX, &task->tStartY);
    task->tTimer = 0;
    task->tDuration = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 30;
    task->func = AnimTask_FuEStarCollapse_Step;
}

// Uitval: het kerntje schiet naar het doelwit en zwelt onderweg op, met een spoor van vonken. De gebruiker
// blijft staan en valt meteen grauw terug. arg0 duur
static void AnimTask_FuEStarDash_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDuration;
    s16 x = task->tStartX + ((task->tEndX - task->tStartX) * t) / n;
    s16 y = task->tStartY + ((task->tEndY - task->tStartY) * t) / n;

    if (sFuENovaCoreId < MAX_SPRITES)
    {
        gSprites[sFuENovaCoreId].x = x;
        gSprites[sFuENovaCoreId].y = y;
        gSprites[sFuENovaCoreId].x2 = 0;
        gSprites[sFuENovaCoreId].y2 = 0;
        FuE_NovaSetScale(sFuENovaCoreId, 0x30 + ((0x140 - 0x30) * t) / n);
    }
    FuE_SpawnParticle(&gFuESparkSpriteTemplate, x + FuE_Rand(10), y + FuE_Rand(10), task->tSubprio + 1,
                      Random() & 0xFF, 12, 0, 10, 0, Random() & 1);
    // gebruiker: wit -> grauw
    FuE_BlendMon(mon, 16 - (t * 16) / n, RGB(31, 31, 31));
    if (t >= n)
    {
        FuE_NovaKill(&sFuENovaCoreId);
        FuE_BlendMon(mon, 7, RGB(5, 5, 9));
        DestroyAnimVisualTask(taskId);
    }
}

void AnimTask_FuEStarDash(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u8 targetId;

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    if (task->tSpriteId == SPRITE_NONE)
    {
        FuE_NovaKill(&sFuENovaCoreId);
        DestroyAnimVisualTask(taskId);
        return;
    }
    FuE_NovaCenter(gBattleAnimAttacker, &task->tStartX, &task->tStartY);
    FuE_NovaCenter(gBattleAnimTarget, &task->tEndX, &task->tEndY);
    task->tSubprio = gSprites[task->tSpriteId].subpriority - 2;
    targetId = GetAnimBattlerSpriteId(ANIM_TARGET);
    if (targetId != SPRITE_NONE && gSprites[targetId].subpriority - 3 < task->tSubprio)
        task->tSubprio = gSprites[targetId].subpriority - 3;
    if (sFuENovaCoreId < MAX_SPRITES)
        gSprites[sFuENovaCoreId].subpriority = task->tSubprio;
    task->tTimer = 0;
    task->tDuration = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 6;
    task->func = AnimTask_FuEStarDash_Step;
}

// Uitgeput: de gebruiker staat grauw en dof na, hijgend (de grauwheid ademt), en komt langzaam weer bij kleur.
// arg0 duur
static void AnimTask_FuEStarSpent_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDuration;
    s32 k = (t < n - 16) ? 256 : ((n - t) * 256) / 16;
    s32 coef = 9 + Sin((t * 10) & 0xFF, 2);

    if (t >= n)
    {
        FuE_BlendMon(mon, 0, RGB_BLACK);
        DestroyAnimVisualTask(taskId);
        return;
    }
    FuE_BlendMon(mon, (coef * k) / 256, RGB(5, 5, 9));
}

void AnimTask_FuEStarSpent(u8 taskId)
{
    struct Task *task = &gTasks[taskId];

    FuE_NovaKill(&sFuENovaGiantId);
    FuE_NovaKill(&sFuENovaCoreId);
    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    task->tTimer = 0;
    task->tDuration = gBattleAnimArgs[0] > 16 ? gBattleAnimArgs[0] : 40;
    task->func = AnimTask_FuEStarSpent_Step;
}

#undef tSpriteId
#undef tTimer
#undef tDuration
#undef tStartX
#undef tStartY
#undef tEndX
#undef tEndY
#undef tShieldId
#undef tSubprio
#undef tHeight
#undef tDir
