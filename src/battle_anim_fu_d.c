// FU: eigen animatie-onderdelen voor de signature moves Totality (Solclipse), Crimson Moon (Lunacrim)
// en Hero Dive (Ledinaut). Scripts staan in data/battle_anim_scripts_fu_d.s.
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_d.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"

// Partikel vanuit C aanmaken; telt mee voor waitforvisualfinish (opruimen met DestroyAnimSprite).
static u8 FuD_CreateAnimSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 subpriority)
{
    u8 spriteId;

    if (!TryLoadSpriteAssets(template))
        return MAX_SPRITES;
    // De callback draait meteen (leest gBattleAnimArgs nu) en mag de sprite al opruimen: eerst tellen.
    gAnimVisualTaskCount++;
    spriteId = CreateSpriteAndAnimate(template, x, y, subpriority);
    if (spriteId == MAX_SPRITES)
        gAnimVisualTaskCount--;
    return spriteId;
}

// ---------------------------------------------------------------------------
// Totality: zon, maan, corona en diamantring (fu_eclipse.png, 4 frames van 64x64)
// ---------------------------------------------------------------------------

static const union AnimCmd sAnim_FuEclipseSun[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuEclipseMoon[] = { ANIMCMD_FRAME(64, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuEclipseCorona[] = { ANIMCMD_FRAME(128, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuEclipseFlare[] = { ANIMCMD_FRAME(192, 1), ANIMCMD_END };

static const union AnimCmd *const sAnims_FuEclipse[] =
{
    sAnim_FuEclipseSun,
    sAnim_FuEclipseMoon,
    sAnim_FuEclipseCorona,
    sAnim_FuEclipseFlare,
};

// Affine-anims: zichtbare schaal (0x100 = 1x). StartSpriteAffineAnim zet de schaal eerst op 0x100,
// dus elke anim begint met een absolute frame.
static const union AffineAnimCmd sAffineAnim_FuEclipse_Still[] =
{
    AFFINEANIMCMD_FRAME(0x100, 0x100, 0, 0),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd sAffineAnim_FuEclipse_CoronaOpen[] =
{
    AFFINEANIMCMD_FRAME(0xA0, 0xA0, 0, 0),     // de corona springt open vanaf de rand van de maan
    AFFINEANIMCMD_FRAME(0x0E, 0x0E, 0, 8),     // tot 0x110
    AFFINEANIMCMD_FRAME(-0x02, -0x02, 0, 4),   // en ademt
    AFFINEANIMCMD_FRAME(0x02, 0x02, 0, 4),
    AFFINEANIMCMD_JUMP(2),
};

static const union AffineAnimCmd sAffineAnim_FuEclipse_CoronaClose[] =
{
    AFFINEANIMCMD_FRAME(0x110, 0x110, 0, 0),
    AFFINEANIMCMD_FRAME(0x08, 0x08, 0, 3),     // laatste opflakkering
    AFFINEANIMCMD_FRAME(-0x16, -0x16, 0, 10),  // en dooft naar een punt
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd sAffineAnim_FuEclipse_Flare[] =
{
    AFFINEANIMCMD_FRAME(0x20, 0x20, 0, 0),
    AFFINEANIMCMD_FRAME(0x30, 0x30, 8, 4),     // flitst op tot 0xE0, draait een beetje
    AFFINEANIMCMD_FRAME(0x08, 0x08, 4, 4),
    AFFINEANIMCMD_FRAME(-0x10, -0x10, 4, 10),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuEclipse[] =
{
    sAffineAnim_FuEclipse_Still,
    sAffineAnim_FuEclipse_CoronaOpen,
    sAffineAnim_FuEclipse_CoronaClose,
    sAffineAnim_FuEclipse_Flare,
};

static void SpriteCB_FuEclipse(struct Sprite *sprite);
static void SpriteCB_FuEclipse_Step(struct Sprite *sprite);

// args: frame (0 zon, 1 maan, 2 corona, 3 diamantring), x-offset begin, y-offset begin, schuiftijd, levensduur,
//       affine-anim aan het begin, affine-anim 13 frames voor het einde (-1 = geen)
const struct SpriteTemplate gFuTotalityEclipseSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_ECLIPSE,
    .paletteTag = ANIM_TAG_FU_ECLIPSE,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = sAnims_FuEclipse,
    .images = NULL,
    .affineAnims = sAffineAnims_FuEclipse,
    .callback = SpriteCB_FuEclipse,
};

// Plek van de verduistering: boven de gebruiker, naar het midden van het scherm toe.
static void GetTotalityPos(u8 battler, s16 *x, s16 *y)
{
    *x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    *y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET);
    if (IsOnPlayerSide(battler))
    {
        *x += 22;
        *y -= 52;
    }
    else
    {
        *x -= 50;
        *y -= 12;
    }
    if (*y < 24)
        *y = 24;
}

#define sTimer     data[0]
#define sLife      data[1]
#define sStartX    data[2]
#define sStartY    data[3]
#define sMoveTime  data[4]
#define sEndAffine data[5]

static void SpriteCB_FuEclipse(struct Sprite *sprite)
{
    GetTotalityPos(gBattleAnimAttacker, &sprite->x, &sprite->y);
    StartSpriteAnim(sprite, gBattleAnimArgs[0]);
    sprite->sStartX = gBattleAnimArgs[1];
    sprite->sStartY = gBattleAnimArgs[2];
    sprite->sMoveTime = gBattleAnimArgs[3];
    sprite->sLife = gBattleAnimArgs[4];
    StartSpriteAffineAnim(sprite, gBattleAnimArgs[5]);
    sprite->sEndAffine = gBattleAnimArgs[6];
    sprite->sTimer = 0;
    sprite->x2 = sprite->sStartX;
    sprite->y2 = sprite->sStartY;
    sprite->callback = SpriteCB_FuEclipse_Step;
}

static void SpriteCB_FuEclipse_Step(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;

    if (sprite->sMoveTime > 0)
    {
        if (t <= sprite->sMoveTime)
        {
            // afremmend naar de eindplek: (1 - t)^2
            s32 rest = sprite->sMoveTime - t;
            s32 f = (rest * rest * 256) / (sprite->sMoveTime * sprite->sMoveTime);
            sprite->x2 = (sprite->sStartX * f) / 256;
            sprite->y2 = (sprite->sStartY * f) / 256;
        }
        else
        {
            sprite->x2 = 0;
            sprite->y2 = 0;
        }
    }
    if (sprite->sEndAffine >= 0 && t == sprite->sLife - 13)
        StartSpriteAffineAnim(sprite, sprite->sEndAffine);
    if (t >= sprite->sLife)
        DestroyAnimSprite(sprite);
}

#undef sTimer
#undef sLife
#undef sStartX
#undef sStartY
#undef sMoveTime
#undef sEndAffine

// ---------------------------------------------------------------------------
// Crimson Moon: grote bloedmaan, gloedring en rode stralen
// ---------------------------------------------------------------------------

#define CRIMSON_MOON_X 94
#define CRIMSON_MOON_Y 34

static const union AffineAnimCmd sAffineAnim_FuBloodMoon_Rise[] =
{
    AFFINEANIMCMD_FRAME(0x40, 0x40, 0, 0),
    AFFINEANIMCMD_FRAME(0x18, 0x18, 0, 12),    // zwelt op tot 0x160
    AFFINEANIMCMD_FRAME(0x06, 0x06, 0, 5),     // en klopt als een hart
    AFFINEANIMCMD_FRAME(-0x06, -0x06, 0, 5),
    AFFINEANIMCMD_JUMP(2),
};

static const union AffineAnimCmd sAffineAnim_FuBloodMoon_Set[] =
{
    AFFINEANIMCMD_FRAME(0x160, 0x160, 0, 0),
    AFFINEANIMCMD_FRAME(-0x1C, -0x1C, 0, 12),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd sAffineAnim_FuBloodRing[] =
{
    AFFINEANIMCMD_FRAME(0xC0, 0xC0, 0, 0),
    AFFINEANIMCMD_FRAME(0x10, 0x10, 0, 16),    // ring dijt uit tot 0x1C0
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuBloodMoon[] =
{
    sAffineAnim_FuBloodMoon_Rise,
    sAffineAnim_FuBloodMoon_Set,
    sAffineAnim_FuBloodRing,
};

static void SpriteCB_FuAtMoon(struct Sprite *sprite);
static void SpriteCB_FuAtMoon_Step(struct Sprite *sprite);

// args: levensduur, affine-anim (0 maan, 2 ring), affine-anim 13 frames voor het einde (-1 = geen)
const struct SpriteTemplate gFuCrimsonMoonSpriteTemplate =
{
    .tileTag = ANIM_TAG_BLOOD_MOON,
    .paletteTag = ANIM_TAG_BLOOD_MOON,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuBloodMoon,
    .callback = SpriteCB_FuAtMoon,
};

const struct SpriteTemplate gFuCrimsonMoonRingSpriteTemplate =
{
    .tileTag = ANIM_TAG_THIN_RING,
    .paletteTag = ANIM_TAG_THIN_RING,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuBloodMoon,
    .callback = SpriteCB_FuAtMoon,
};

static void SpriteCB_FuAtMoon(struct Sprite *sprite)
{
    sprite->x = CRIMSON_MOON_X;
    sprite->y = CRIMSON_MOON_Y;
    sprite->data[0] = 0;
    sprite->data[1] = gBattleAnimArgs[0];
    StartSpriteAffineAnim(sprite, gBattleAnimArgs[1]);
    sprite->data[2] = gBattleAnimArgs[2];
    sprite->callback = SpriteCB_FuAtMoon_Step;
}

static void SpriteCB_FuAtMoon_Step(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];

    if (sprite->data[2] >= 0 && t == sprite->data[1] - 13)
        StartSpriteAffineAnim(sprite, sprite->data[2]);
    if (t >= sprite->data[1])
        DestroyAnimSprite(sprite);
}

// Rode straal: een snelle stroom bollen van de maan naar het doelwit.
static const union AnimCmd sAnim_FuCrimsonBeamOrb[] =
{
    ANIMCMD_FRAME(8, 1),
    ANIMCMD_END,
};

static const union AnimCmd sAnim_FuCrimsonBeamOrbSmall[] =
{
    ANIMCMD_FRAME(8, 1, .hFlip = TRUE),   // zelfde bol (ORBS heeft maar één 16x16-frame), gespiegeld
    ANIMCMD_END,
};

static const union AnimCmd *const sAnims_FuCrimsonBeamOrb[] =
{
    sAnim_FuCrimsonBeamOrb,
    sAnim_FuCrimsonBeamOrbSmall,
};

static void SpriteCB_FuCrimsonBeam(struct Sprite *sprite);
static void SpriteCB_FuCrimsonBeam_Step(struct Sprite *sprite);

// args: x-offset op de maan, y-offset op de maan, x-offset bij het doelwit, y-offset bij het doelwit, duur, anim (0 groot, 1 klein)
const struct SpriteTemplate gFuCrimsonBeamSpriteTemplate =
{
    .tileTag = ANIM_TAG_ORBS,
    .paletteTag = ANIM_TAG_ORBS,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuCrimsonBeamOrb,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuCrimsonBeam,
};

static void SpriteCB_FuCrimsonBeam(struct Sprite *sprite)
{
    sprite->x = CRIMSON_MOON_X + gBattleAnimArgs[0];
    sprite->y = CRIMSON_MOON_Y + gBattleAnimArgs[1];
    sprite->data[0] = gBattleAnimArgs[4] > 0 ? gBattleAnimArgs[4] : 1;
    sprite->data[2] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + gBattleAnimArgs[2];
    sprite->data[4] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[3];
    StartSpriteAnim(sprite, gBattleAnimArgs[5]);
    sprite->data[1] = sprite->x;
    sprite->data[3] = sprite->y;
    InitAnimLinearTranslation(sprite);
    sprite->callback = SpriteCB_FuCrimsonBeam_Step;
}

static void SpriteCB_FuCrimsonBeam_Step(struct Sprite *sprite)
{
    if (AnimTranslateLinear(sprite))
        DestroyAnimSprite(sprite);
}

// Rode stralen: elke frame nieuwe bollen op twee lijnen (links en rechts van de maan) plus een dunne middenlijn,
// zodat het een doorlopende straal lijkt. args: duur in frames, reistijd van een bol
static void FuCrimsonBeamOrb(s16 mx, s16 my, s16 tx, s16 ty, s16 travel, s16 anim, u8 subpriority)
{
    gBattleAnimArgs[0] = mx;
    gBattleAnimArgs[1] = my;
    gBattleAnimArgs[2] = tx;
    gBattleAnimArgs[3] = ty;
    gBattleAnimArgs[4] = travel;
    gBattleAnimArgs[5] = anim;
    FuD_CreateAnimSprite(&gFuCrimsonBeamSpriteTemplate, 0, 0, subpriority);
}

static void AnimTask_FuCrimsonBeams_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s32 t = task->data[0]++;
    u8 sub = GetBattlerSpriteSubpriority(gBattleAnimTarget) - 2;

    if (t >= task->data[1])
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    FuCrimsonBeamOrb(-12, 10, -6 + (t & 3), -2, task->data[2], 0, sub);
    FuCrimsonBeamOrb(12, 10, 6 - (t & 3), 4, task->data[2], 0, sub);
    if (t & 1)
        FuCrimsonBeamOrb(0, 16, 0, 0, task->data[2], 1, sub - 1);
}

void AnimTask_FuCrimsonBeams(u8 taskId)
{
    gTasks[taskId].data[0] = 0;
    gTasks[taskId].data[1] = gBattleAnimArgs[0];
    gTasks[taskId].data[2] = gBattleAnimArgs[1];
    gTasks[taskId].func = AnimTask_FuCrimsonBeams_Step;
    AnimTask_FuCrimsonBeams_Step(taskId);
}

// ---------------------------------------------------------------------------
// Hero Dive: de gebruiker vliegt omhoog uit beeld, twinkelt in de lucht en duikt als superheld
// met een lichtspoor en de vuist vooruit op het doelwit.
// ---------------------------------------------------------------------------

// Lichtspoor: blijft liggen waar het gemaakt is en dooft. Zonder affine: elk affine-partikel kost een van de
// 32 OAM-matrices; met tientallen spoorpartikels raakten ze op (uitvergrote vierkanten in ronde 2).
static const union AnimCmd sAnim_FuTrailSparkle[] =
{
    ANIMCMD_FRAME(4, 3),    // sparkle_3: groot kruis, middel, klein
    ANIMCMD_FRAME(8, 3),
    ANIMCMD_FRAME(12, 3),
    ANIMCMD_END,
};

static const union AnimCmd *const sAnims_FuTrailSparkle[] =
{
    sAnim_FuTrailSparkle,
};

static void SpriteCB_FuTrail(struct Sprite *sprite)
{
    if (sprite->affineAnimEnded)
        DestroyAnimSprite(sprite);
}

static void SpriteCB_FuTrailSparkle(struct Sprite *sprite)
{
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

static const struct SpriteTemplate sFuHeroTrailSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .paletteTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuTrailSparkle,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuTrailSparkle,
};

// lichtbol van het spoor: grote bol (ORBS, 16x16), gaat na 6 frames knipperen en is na 10 frames weg
static const union AnimCmd sAnim_FuTrailOrb[] =
{
    ANIMCMD_FRAME(8, 1),
    ANIMCMD_END,
};

static const union AnimCmd *const sAnims_FuTrailOrb[] =
{
    sAnim_FuTrailOrb,
};

static void SpriteCB_FuTrailOrb(struct Sprite *sprite)
{
    sprite->data[0]++;
    if (sprite->data[0] > 6)
        sprite->invisible = sprite->data[0] & 1;
    if (sprite->data[0] >= 10)
        DestroyAnimSprite(sprite);
}

static const struct SpriteTemplate sFuHeroGlowSpriteTemplate =
{
    .tileTag = ANIM_TAG_ORBS,
    .paletteTag = ANIM_TAG_ORBS,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuTrailOrb,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuTrailOrb,
};

// Twinkeling in de lucht (ster van sparkle_4 die opflitst en weer dooft).
static const union AnimCmd sAnim_FuTwinkle[] =
{
    ANIMCMD_FRAME(16, 1),   // sparkle_4: grote witte ster
    ANIMCMD_END,
};

static const union AnimCmd *const sAnims_FuTwinkle[] =
{
    sAnim_FuTwinkle,
};

static const union AffineAnimCmd sAffineAnim_FuTwinkle[] =
{
    AFFINEANIMCMD_FRAME(0x10, 0x10, 0, 0),
    AFFINEANIMCMD_FRAME(0x60, 0x60, 0, 3),     // ping! tot 0x130
    AFFINEANIMCMD_FRAME(0x18, 0x18, 8, 4),     // groeit door tot 0x190 en draait
    AFFINEANIMCMD_FRAME(-0x08, -0x08, 8, 4),
    AFFINEANIMCMD_FRAME(0x08, 0x08, 8, 4),
    AFFINEANIMCMD_FRAME(-0x30, -0x30, 16, 8),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuTwinkle[] =
{
    sAffineAnim_FuTwinkle,
};

// Gaat de duik naar rechts (gebruiker links van het doelwit)?
static bool32 HeroDiveGoesRight(void)
{
    return GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2)
         < GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
}

// Waar de duik begint: schuin (45 graden, zoals de komeet getekend is) boven het doelwit, aan de kant van de
// gebruiker, net buiten beeld.
static void GetHeroDiveStart(s16 *x, s16 *y)
{
    s16 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s16 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s16 d = ty + 40;

    *x = tx + (HeroDiveGoesRight() ? -d : d);
    *y = -40;
}

static void SpriteCB_FuTwinkle(struct Sprite *sprite)
{
    s16 x, y;

    GetHeroDiveStart(&x, &y);
    if (x < 16)
        x = 16;
    if (x > DISPLAY_WIDTH - 16)
        x = DISPLAY_WIDTH - 16;
    sprite->x = x;
    sprite->y = 14;
    sprite->callback = SpriteCB_FuTrail;
}

// args: geen (plek volgt uit gebruiker en doelwit)
const struct SpriteTemplate gFuHeroDiveTwinkleSpriteTemplate =
{
    .tileTag = ANIM_TAG_SPARKLE_4,
    .paletteTag = ANIM_TAG_SPARKLE_4,
    .oam = &gOamData_AffineDouble_ObjNormal_32x32,
    .anims = sAnims_FuTwinkle,
    .images = NULL,
    .affineAnims = sAffineAnims_FuTwinkle,
    .callback = SpriteCB_FuTwinkle,
};

// Lock-on: een gouden ring (THIN_RING, in het script goud gekleurd) trekt zich samen om het doelwit.
static const union AffineAnimCmd sAffineAnim_FuLockOn[] =
{
    AFFINEANIMCMD_FRAME(0x200, 0x200, 0, 0),
    AFFINEANIMCMD_FRAME(-0x1C, -0x1C, 0, 9),   // tot 0x104
    AFFINEANIMCMD_FRAME(0x08, 0x08, 0, 2),     // klik
    AFFINEANIMCMD_FRAME(-0x08, -0x08, 0, 2),
    AFFINEANIMCMD_FRAME(0, 0, 0, 6),
    AFFINEANIMCMD_FRAME(-0x20, -0x20, 0, 5),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuLockOn[] =
{
    sAffineAnim_FuLockOn,
};

static void SpriteCB_FuLockOn(struct Sprite *sprite)
{
    sprite->x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    sprite->y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    sprite->callback = SpriteCB_FuTrail;
}

// args: geen
const struct SpriteTemplate gFuHeroLockOnSpriteTemplate =
{
    .tileTag = ANIM_TAG_THIN_RING,
    .paletteTag = ANIM_TAG_THIN_RING,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuLockOn,
    .callback = SpriteCB_FuLockOn,
};

// Sterren die bij de inslag alle kanten op spatten (geen affine: spaart OAM-matrices).
// arg0: hoek (0-255), arg1: beginsnelheid (1/16 px per frame), arg2: duur
static void SpriteCB_FuHeroBurst_Step(struct Sprite *sprite)
{
    sprite->data[2] += sprite->data[1];
    sprite->data[1] -= sprite->data[1] / 10;
    sprite->x2 = Cos(sprite->data[0], sprite->data[2] >> 4);
    sprite->y2 = Sin(sprite->data[0], sprite->data[2] >> 4);
    if (--sprite->data[3] < 8)
        sprite->invisible = sprite->data[3] & 1;
    if (sprite->data[3] <= 0)
        DestroyAnimSprite(sprite);
}

static void SpriteCB_FuHeroBurst(struct Sprite *sprite)
{
    sprite->x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    sprite->y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    sprite->data[0] = gBattleAnimArgs[0] & 0xFF;
    sprite->data[1] = gBattleAnimArgs[1];
    sprite->data[2] = 6 << 4;
    sprite->data[3] = gBattleAnimArgs[2];
    sprite->callback = SpriteCB_FuHeroBurst_Step;
    sprite->callback(sprite);
}

const struct SpriteTemplate gFuHeroBurstStarSpriteTemplate =
{
    .tileTag = ANIM_TAG_YELLOW_STAR,
    .paletteTag = ANIM_TAG_YELLOW_STAR,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuHeroBurst,
};

static const union AnimCmd sAnim_FuHeroBurstSparkle[] =
{
    ANIMCMD_FRAME(4, 1),    // sparkle_3: groot kruis
    ANIMCMD_END,
};

static const union AnimCmd *const sAnims_FuHeroBurstSparkle[] =
{
    sAnim_FuHeroBurstSparkle,
};

const struct SpriteTemplate gFuHeroBurstSparkleSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .paletteTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuHeroBurstSparkle,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuHeroBurst,
};

// Komeet (meteor.png van Superpower, 64x64, geen affine) om de duikende gebruiker: de kop zit op de gebruiker,
// de staart vlamt erachter. data[0] = sprite-id gebruiker, data[1..2] = offset, data[3] = opruimen (bij de inslag).
static void SpriteCB_FuHeroComet(struct Sprite *sprite)
{
    struct Sprite *mon = &gSprites[sprite->data[0]];

    sprite->x = mon->x + mon->x2 + sprite->data[1];
    sprite->y = mon->y + mon->y2 + sprite->data[2];
    if (sprite->data[3] != 0)
        DestroyAnimSprite(sprite);
}

static const struct SpriteTemplate sFuHeroCometSpriteTemplate =
{
    .tileTag = ANIM_TAG_METEOR,
    .paletteTag = ANIM_TAG_METEOR,
    .oam = &gOamData_AffineOff_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuHeroComet,
};

// Draaiing zodat de kop (boven in de sprite) in de bewegingsrichting (dx, dy) wijst.
static u16 GetHeroDiveRotation(s16 dx, s16 dy)
{
    return ArcTan2Neg(dx, dy) - 0x4000;
}

// De ruimte schuift voorbij (BG_COSMIC): StartSlidingBg met x gespiegeld als de duik naar links gaat.
// Sliders tellen op; stoppen met setarg 7, -1. arg0/arg1: snelheid x/y (1/256 px per frame)
void AnimTask_StartSlidingBg(u8 taskId);

void AnimTask_FuHeroSpaceSlide(u8 taskId)
{
    if (!HeroDiveGoesRight())
        gBattleAnimArgs[0] = -gBattleAnimArgs[0];
    gBattleAnimArgs[2] = 0;
    gBattleAnimArgs[3] = -1;
    AnimTask_StartSlidingBg(taskId);
}

#define tSpriteId data[0]
#define tTimer    data[1]
#define tPhase    data[2]
#define tStartX   data[3]
#define tStartY   data[4]
#define tEndX     data[5]
#define tEndY     data[6]
#define tRot      data[7]
#define tScale    data[8]
#define tCometId  data[9]
#define tSubprio  data[10]
#define tDuration data[11]
#define tShow     data[12]

// Lichtspoor achter de gebruiker: een lichtbol, en om de frame een sterretje ernaast.
static void FuHeroSpawnTrail(struct Sprite *mon, u8 big, u8 spread)
{
    FuD_CreateAnimSprite(&sFuHeroGlowSpriteTemplate, mon->x + mon->x2 + (big ? 0 : 3), mon->y + mon->y2, mon->subpriority + 1);
    if (big)
        FuD_CreateAnimSprite(&sFuHeroTrailSpriteTemplate, mon->x + mon->x2 + (Random() % (2 * spread + 1)) - spread,
                             mon->y + mon->y2 + (Random() % (2 * spread + 1)) - spread, mon->subpriority);
}

// Opstijgen: even inveren, dan rekt de gebruiker uit en schiet omhoog uit beeld (blijft daarna onzichtbaar).
static void AnimTask_FuHeroDiveRise_Step(u8 taskId);

void AnimTask_FuHeroDiveRise(u8 taskId)
{
    struct Task *task = &gTasks[taskId];

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    task->tTimer = 0;
    task->tStartY = gSprites[task->tSpriteId].y + 40;   // zo ver omhoog dat de sprite helemaal uit beeld is
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    task->func = AnimTask_FuHeroDiveRise_Step;
}

static void AnimTask_FuHeroDiveRise_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;

    if (t <= 8)
    {
        // inveren: plat en breed (omgekeerde schaal: kleiner getal = groter), trillend van de kracht
        SetSpriteRotScale(task->tSpriteId, 0x100 - t * 6, 0x100 + t * 12, 0);
        mon->y2 = t + (t > 3 ? (t & 1) : 0);
        mon->x2 = (t > 3) ? ((t & 1) ? 1 : -1) : 0;
    }
    else if (t <= 18)
    {
        s32 k = t - 8;
        // smal en lang, versnellend omhoog
        mon->x2 = 0;
        SetSpriteRotScale(task->tSpriteId, 0x160, 0xD0, 0);
        mon->y2 = 8 - (task->tStartY * k * k) / 100;
        FuHeroSpawnTrail(mon, TRUE, 12);
    }
    else
    {
        mon->invisible = TRUE;
        mon->y2 = -task->tStartY;
        SetSpriteRotScale(task->tSpriteId, 0x100, 0x100, 0);
        DestroyAnimVisualTask(taskId);
    }
}

// Duik: van schuin boven buiten beeld recht op het doelwit, kop vooruit, gehuld in een komeet met lichtspoor.
// Eindigt met de gebruiker op het doelwit (x2/y2 en draaiing blijven staan voor de terugkeer).
// arg0: duur van de duik, arg1: 1 = Showstopper (geen komeet, alleen sterretjes als spoor: de gebruiker blijft zichtbaar)
static void AnimTask_FuHeroDiveDive_Step(u8 taskId);

void AnimTask_FuHeroDiveDive(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon;
    s16 sx, sy, ax, ay, tx, ty, dx, dy;
    u8 targetSpriteId;
    bool32 right = HeroDiveGoesRight();

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    mon = &gSprites[task->tSpriteId];
    GetHeroDiveStart(&sx, &sy);
    ax = mon->x;
    ay = mon->y;
    tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    task->tStartX = sx - ax;
    task->tStartY = sy - ay;
    task->tEndX = tx - ax;
    task->tEndY = ty - ay;
    task->tDuration = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 1;
    // hoofd naar de bewegingsrichting: hoek van "omhoog" naar (dx, dy)
    dx = task->tEndX - task->tStartX;
    dy = task->tEndY - task->tStartY;
    task->tRot = GetHeroDiveRotation(dx, dy);
    // perspectief: wie naar achteren (de tegenstander) duikt wordt kleiner, wie naar voren duikt groter
    task->tScale = IsOnPlayerSide(gBattleAnimAttacker) ? 0x140 : 0xC8;
    task->tSubprio = mon->subpriority;
    targetSpriteId = GetAnimBattlerSpriteId(ANIM_TARGET);
    if (targetSpriteId != SPRITE_NONE)
        mon->subpriority = gSprites[targetSpriteId].subpriority - 3;
    mon->x2 = task->tStartX;
    mon->y2 = task->tStartY;
    mon->invisible = FALSE;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    SetSpriteRotScale(task->tSpriteId, task->tScale, task->tScale, task->tRot);
    // komeet: meteor.png vliegt ongespiegeld naar rechtsboven (kop rechtsboven); verticaal gespiegeld zit de kop
    // op de gebruiker en wijst de staart terug naar waar hij vandaan komt
    task->tShow = (gBattleAnimArgs[1] == 1);
    if (task->tShow)
        task->tCometId = MAX_SPRITES;
    else
        task->tCometId = FuD_CreateAnimSprite(&sFuHeroCometSpriteTemplate, 0, 0, mon->subpriority + 1);
    if (task->tCometId != MAX_SPRITES)
    {
        struct Sprite *comet = &gSprites[task->tCometId];
        comet->oam.matrixNum |= ST_OAM_VFLIP | (right ? 0 : ST_OAM_HFLIP);
        comet->oam.priority = mon->oam.priority;
        comet->data[0] = task->tSpriteId;
        comet->data[1] = right ? -8 : 14;    // wie naar voren duikt is groter: staart verder naar achteren
        comet->data[2] = right ? -9 : -16;
        comet->data[3] = 0;
        comet->callback(comet);
    }
    task->tTimer = 0;
    task->func = AnimTask_FuHeroDiveDive_Step;
}

static void AnimTask_FuHeroDiveDive_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDuration;

    // licht versnellend: f = t(t+2n)/(3n^2)
    s32 f = (t * (t + 2 * n) * 256) / (3 * n * n);
    if (f > 256)
        f = 256;
    mon->x2 = task->tStartX + ((task->tEndX - task->tStartX) * f) / 256;
    mon->y2 = task->tStartY + ((task->tEndY - task->tStartY) * f) / 256;
    if (!task->tShow)
        FuHeroSpawnTrail(mon, t & 1, 18);
    else if (t & 1)
        FuD_CreateAnimSprite(&sFuHeroTrailSpriteTemplate, mon->x + mon->x2 + (Random() % 25) - 12,
                             mon->y + mon->y2 + (Random() % 25) - 12, mon->subpriority + 1);

    if (t >= n)
    {
        if (task->tCometId != MAX_SPRITES)
            gSprites[task->tCometId].data[3] = 1;
        DestroyAnimVisualTask(taskId);
    }
}

// Inslag: het doelwit wordt platgedrukt en veert na (squash and stretch). arg0: duur
static void AnimTask_FuHeroDiveSquash_Step(u8 taskId);

void AnimTask_FuHeroDiveSquash(u8 taskId)
{
    struct Task *task = &gTasks[taskId];

    task->tSpriteId = GetAnimBattlerSpriteId(ANIM_TARGET);
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    task->tDuration = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 1;
    task->tTimer = 0;
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    task->func = AnimTask_FuHeroDiveSquash_Step;
    AnimTask_FuHeroDiveSquash_Step(taskId);
}

static void AnimTask_FuHeroDiveSquash_Step(u8 taskId)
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
    // uitdempende golf: plat en breed, dan hoog en smal, ... (omgekeerde schaal)
    k = ((n - t) * 256) / n;
    s = (k * Cos((t * 24) & 0xFF, 256)) / 256;
    SetSpriteRotScale(task->tSpriteId, 0x100 - (0x48 * s) / 256, 0x100 + (0xA0 * s) / 256, 0);
    mon->y2 = (s > 0) ? (18 * s) / 256 : (6 * s) / 256;
}

// Terugkeer: na de inslag zweeft de gebruiker met een salto in een boog terug naar zijn plek.
// arg0: duur
static void AnimTask_FuHeroDiveReturn_Step(u8 taskId);

void AnimTask_FuHeroDiveReturn(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon;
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
    task->tStartY = ty - mon->y;
    task->tDuration = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 1;
    task->tScale = IsOnPlayerSide(gBattleAnimAttacker) ? 0x140 : 0xC8;
    task->tPhase = HeroDiveGoesRight() ? 1 : -1;     // draairichting van de salto
    {
        // zelfde draaiing als aan het eind van de duik
        s16 sx, sy;
        GetHeroDiveStart(&sx, &sy);
        task->tRot = GetHeroDiveRotation(tx - sx, ty - sy);
    }
    task->tTimer = 0;
    mon->invisible = FALSE;
    task->func = AnimTask_FuHeroDiveReturn_Step;
}

static void AnimTask_FuHeroDiveReturn_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 n = task->tDuration;
    s32 rest = n - t;
    u16 rot;

    if (t >= n)
    {
        mon->x2 = 0;
        mon->y2 = 0;
        mon->subpriority = GetBattlerSpriteSubpriority(gBattleAnimAttacker);
        ResetSpriteRotScale(task->tSpriteId);
        DestroyAnimVisualTask(taskId);
        return;
    }
    // boog terug: lineair plus een sprong omhoog
    mon->x2 = (task->tStartX * rest) / n;
    mon->y2 = (task->tStartY * rest) / n - Sin((t * 128) / n, 36);
    // draait met een hele salto terug naar rechtop, schaal terug naar 1x
    rot = (u16)((s16)task->tRot * rest / n) + (u16)(task->tPhase * ((t * 0x10000) / n));
    SetSpriteRotScale(task->tSpriteId,
                      0x100 + ((task->tScale - 0x100) * rest) / n,
                      0x100 + ((task->tScale - 0x100) * rest) / n,
                      rot);
}

#undef tSpriteId
#undef tTimer
#undef tPhase
#undef tStartX
#undef tStartY
#undef tEndX
#undef tEndY
#undef tRot
#undef tScale
#undef tCometId
#undef tSubprio
#undef tDuration
#undef tShow
