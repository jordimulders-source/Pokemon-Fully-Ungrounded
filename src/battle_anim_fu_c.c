// FU: eigen animatie-onderdelen voor de Cosmic-signature moves Orbital Strike, Docking (Sputnot-lijn)
// en Event Horizon (Singulord-lijn). Scripts staan in data/battle_anim_scripts_fu_c.s.
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_c.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"

// ---------------------------------------------------------------------------
// Orbital Strike: vizier
// ---------------------------------------------------------------------------

static void SpriteCB_FuReticle(struct Sprite *sprite);
static void SpriteCB_FuReticle_Step(struct Sprite *sprite);

static const union AffineAnimCmd sAffineAnim_FuReticle[] =
{
    // affine-anims gebruiken de zichtbare schaal (0x100 = 1x, 0x200 = dubbel)
    AFFINEANIMCMD_FRAME(0x200, 0x200, 0, 0),   // begint dubbel zo groot
    AFFINEANIMCMD_FRAME(-0x10, -0x10, 4, 16),  // krimpt draaiend (een kwartslag) tot normaal
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuReticle[] =
{
    sAffineAnim_FuReticle,
};

// args: x-offset start, y-offset start, duur van het inzoomen, totale duur
const struct SpriteTemplate gFuOrbitalStrikeReticleSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_RETICLE,
    .paletteTag = ANIM_TAG_FU_RETICLE,
    .oam = &gOamData_AffineDouble_ObjNormal_32x32,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuReticle,
    .callback = SpriteCB_FuReticle,
};

#define sTimer     data[0]
#define sDuration  data[1]
#define sStartX    data[2]
#define sStartY    data[3]
#define sMoveTime  data[4]

static void SpriteCB_FuReticle(struct Sprite *sprite)
{
    sprite->x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    sprite->y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    sprite->sStartX = gBattleAnimArgs[0];
    sprite->sStartY = gBattleAnimArgs[1];
    sprite->sMoveTime = gBattleAnimArgs[2] > 0 ? gBattleAnimArgs[2] : 1;
    sprite->sDuration = gBattleAnimArgs[3];
    sprite->x2 = sprite->sStartX;
    sprite->y2 = sprite->sStartY;
    sprite->sTimer = 0;
    sprite->callback = SpriteCB_FuReticle_Step;
}

static void SpriteCB_FuReticle_Step(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;

    if (t <= sprite->sMoveTime)
    {
        // afremmend naar het doelwit: (1 - (1-t)^2)
        s32 rest = sprite->sMoveTime - t;
        s32 f = (rest * rest * 256) / (sprite->sMoveTime * sprite->sMoveTime);
        sprite->x2 = (sprite->sStartX * f) / 256;
        sprite->y2 = (sprite->sStartY * f) / 256;
    }
    else
    {
        // vergrendeld: knippert drie keer
        s32 k = t - sprite->sMoveTime;
        sprite->x2 = 0;
        sprite->y2 = 0;
        sprite->invisible = (k > 4 && k < 22 && ((k / 3) & 1));
    }

    if (t >= sprite->sDuration)
        DestroyAnimSprite(sprite);
}

#undef sTimer
#undef sDuration
#undef sStartX
#undef sStartY
#undef sMoveTime

// ---------------------------------------------------------------------------
// Orbital Strike: straal recht van boven (stukken van de Photon Geyser-straal)
// ---------------------------------------------------------------------------

static void SpriteCB_FuSkyBeam(struct Sprite *sprite);
static void SpriteCB_FuSkyBeam_Step(struct Sprite *sprite);

static const union AnimCmd sAnim_FuSkyBeam_Purple[] =
{
    ANIMCMD_FRAME(0, 1),
    ANIMCMD_END
};

static const union AnimCmd sAnim_FuSkyBeam_Cyan[] =
{
    ANIMCMD_FRAME(4, 1),
    ANIMCMD_END
};

static const union AnimCmd *const sAnims_FuSkyBeam[] =
{
    sAnim_FuSkyBeam_Purple,
    sAnim_FuSkyBeam_Cyan,
};

static const union AffineAnimCmd sAffineAnim_FuSkyBeam_Open[] =
{
    AFFINEANIMCMD_FRAME(0x40, 0x200, 0, 0),    // eerst een dunne laser (4 px breed, 32 px hoog)
    AFFINEANIMCMD_FRAME(0, 0, 0, 6),
    AFFINEANIMCMD_FRAME(0x70, 0, 0, 4),        // dan wijd open tot 0x200 (32 px)
    AFFINEANIMCMD_FRAME(-0x30, 0, 0, 2),       // en pulseren
    AFFINEANIMCMD_FRAME(0x30, 0, 0, 2),
    AFFINEANIMCMD_JUMP(3),
};

static const union AffineAnimCmd sAffineAnim_FuSkyBeam_Close[] =
{
    AFFINEANIMCMD_FRAME(0x200, 0x200, 0, 0),   // StartSpriteAffineAnim zet de schaal op 0x100: eerst terugzetten
    AFFINEANIMCMD_FRAME(-0x50, 0, 0, 6),       // sluit weer tot een streep
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuSkyBeam[] =
{
    sAffineAnim_FuSkyBeam_Open,
    sAffineAnim_FuSkyBeam_Close,
};

// args: index (0 = onderste stuk, bij het doelwit), anim (0 paars, 1 cyaan), duur
const struct SpriteTemplate gFuOrbitalStrikeBeamSpriteTemplate =
{
    .tileTag = ANIM_TAG_STRAIGHT_BEAM,
    .paletteTag = ANIM_TAG_STRAIGHT_BEAM,
    .oam = &gOamData_AffineDouble_ObjNormal_16x16,
    .anims = sAnims_FuSkyBeam,
    .images = NULL,
    .affineAnims = sAffineAnims_FuSkyBeam,
    .callback = SpriteCB_FuSkyBeam,
};

static void SpriteCB_FuSkyBeam(struct Sprite *sprite)
{
    // Geen zichtbaarheidscheck: Orbital Strike raakt ook doelwitten in Fly/Dig/Dive.
    sprite->x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    sprite->y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + 8 - gBattleAnimArgs[0] * 24;
    if (sprite->y < -32)
    {
        DestroyAnimSprite(sprite);
        return;
    }
    StartSpriteAnim(sprite, gBattleAnimArgs[1]);
    sprite->data[0] = gBattleAnimArgs[2];
    sprite->callback = SpriteCB_FuSkyBeam_Step;
}

static void SpriteCB_FuSkyBeam_Step(struct Sprite *sprite)
{
    sprite->data[0]--;
    if (sprite->data[0] == 6)
        StartSpriteAffineAnim(sprite, 1);
    if (sprite->data[0] <= 0)
        DestroyAnimSprite(sprite);
}

// ---------------------------------------------------------------------------
// Docking: module die uit de ruimte aanvliegt en bovenop de gebruiker koppelt
// ---------------------------------------------------------------------------

static void SpriteCB_FuDockModule(struct Sprite *sprite);
static void SpriteCB_FuDockModule_Step(struct Sprite *sprite);

// args: aanvliegtijd, tijd na het koppelen (knippert en verdwijnt dan)
const struct SpriteTemplate gFuDockingModuleSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_DOCK_MODULE,
    .paletteTag = ANIM_TAG_FU_DOCK_MODULE,
    .oam = &gOamData_AffineOff_ObjNormal_32x16,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuDockModule,
};

#define sTimer    data[0]
#define sFlyTime  data[1]
#define sHoldTime data[2]
#define sDx       data[3]
#define sDy       data[4]

static void SpriteCB_FuDockModule(struct Sprite *sprite)
{
    s32 top = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET)
            - GetBattlerSpriteCoordAttr(gBattleAnimAttacker, BATTLER_COORD_ATTR_HEIGHT) / 2;

    if (top < 12)
        top = 12;
    sprite->x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    sprite->y = top - 4;                  // koppelpoort rust op de kop
    // aanvliegen van schuin boven, vanaf de kant van het scherm
    sprite->sDx = IsOnPlayerSide(gBattleAnimAttacker) ? 72 : -72;
    sprite->sDy = -(sprite->y + 24);
    sprite->sFlyTime = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 1;
    sprite->sHoldTime = gBattleAnimArgs[1];
    sprite->sTimer = 0;
    sprite->x2 = sprite->sDx;
    sprite->y2 = sprite->sDy;
    sprite->callback = SpriteCB_FuDockModule_Step;
}

static void SpriteCB_FuDockModule_Step(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;

    if (t <= sprite->sFlyTime)
    {
        // afremmen (kwadratisch) en lichtjes deinen
        s32 rest = sprite->sFlyTime - t;
        s32 f = (rest * rest * 256) / (sprite->sFlyTime * sprite->sFlyTime);
        sprite->x2 = (sprite->sDx * f) / 256;
        sprite->y2 = (sprite->sDy * f) / 256 + Sin((t * 16) & 0xFF, 2) * (rest > 4);
    }
    else
    {
        s32 k = t - sprite->sFlyTime;
        sprite->x2 = 0;
        // klik: 2 pixels erin drukken
        sprite->y2 = (k >= 1 && k <= 3) ? 2 : (k > 3 ? 1 : 0);
        // na het koppelen knippert hij en wordt hij één met de gebruiker
        if (k > sprite->sHoldTime - 16)
            sprite->invisible = ((k / 2) & 1);
        if (k >= sprite->sHoldTime)
        {
            DestroyAnimSprite(sprite);
            return;
        }
    }
}

#undef sTimer
#undef sFlyTime
#undef sHoldTime
#undef sDx
#undef sDy

// ---------------------------------------------------------------------------
// Event Horizon: zwart gat vóór het doelwit
// ---------------------------------------------------------------------------

// Positie van het gat: vóór het doelwit, midden op de Pokémon.
static void GetEventHorizonHolePos(u8 battler, s16 *x, s16 *y)
{
    *x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    *y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET);
    if (IsOnPlayerSide(battler))
        *y -= 4;   // rugsprite: houd de schijf vrij van het tekstvak
}

static void SpriteCB_FuHole(struct Sprite *sprite);
static void SpriteCB_FuHole_Step(struct Sprite *sprite);

// Let op: StartSpriteAffineAnim zet de schaal terug op 0x100, dus elke vervolg-anim begint met een absolute frame.
static const union AffineAnimCmd sAffineAnim_FuHole_Grow[] =
{
    AFFINEANIMCMD_FRAME(0x10, 0x10, 0, 0),
    AFFINEANIMCMD_FRAME(0x20, 0x20, 4, 12),    // groeit draaiend tot 0x190
    AFFINEANIMCMD_FRAME(0, 0, 4, 1),           // blijft draaien
    AFFINEANIMCMD_JUMP(2),
};

static const union AffineAnimCmd sAffineAnim_FuHole_Shrink[] =
{
    AFFINEANIMCMD_FRAME(0x190, 0x190, 0, 0),
    AFFINEANIMCMD_FRAME(0x0C, 0x0C, 8, 4),     // zwelt nog even op
    AFFINEANIMCMD_FRAME(-0x2C, -0x2C, 8, 8),   // en klapt dicht
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd sAffineAnim_FuHole_GrowSmall[] =
{
    AFFINEANIMCMD_FRAME(0x10, 0x10, 0, 0),
    AFFINEANIMCMD_FRAME(0x1C, 0x1C, 4, 10),    // tot 0x128
    AFFINEANIMCMD_FRAME(0, 0, 4, 1),
    AFFINEANIMCMD_JUMP(2),
};

static const union AffineAnimCmd sAffineAnim_FuHole_ShrinkSmall[] =
{
    AFFINEANIMCMD_FRAME(0x128, 0x128, 0, 0),
    AFFINEANIMCMD_FRAME(-0x22, -0x22, 8, 8),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuHole[] =
{
    sAffineAnim_FuHole_Grow,
    sAffineAnim_FuHole_Shrink,
    sAffineAnim_FuHole_GrowSmall,
    sAffineAnim_FuHole_ShrinkSmall,
};

// args: battler, duur, groot (0) of klein (1)
const struct SpriteTemplate gFuEventHorizonHoleSpriteTemplate =
{
    .tileTag = ANIM_TAG_SHADOW_BALL,
    .paletteTag = ANIM_TAG_SHADOW_BALL,
    .oam = &gOamData_AffineDouble_ObjNormal_32x32,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuHole,
    .callback = SpriteCB_FuHole,
};

// Accretieschijf: platte, lichtende schijf om het gat (eigen graphic, twee frames met draaiende strepen).
static const union AnimCmd sAnim_FuDisk[] =
{
    ANIMCMD_FRAME(0, 4),
    ANIMCMD_FRAME(32, 4),
    ANIMCMD_JUMP(0),
};

static const union AnimCmd *const sAnims_FuDisk[] =
{
    sAnim_FuDisk,
};

static const union AffineAnimCmd sAffineAnim_FuDisk[] =
{
    AFFINEANIMCMD_FRAME(0x20, 0x20, 0, 0),     // eerst piepklein
    AFFINEANIMCMD_FRAME(0x18, 0x18, 0, 16),    // open tot 0x1A0
    AFFINEANIMCMD_FRAME(0x8, 0x4, 0, 2),       // trillen
    AFFINEANIMCMD_FRAME(-0x8, -0x4, 0, 2),
    AFFINEANIMCMD_JUMP(2),
};

static const union AffineAnimCmd sAffineAnim_FuDisk_Shrink[] =
{
    AFFINEANIMCMD_FRAME(0x1A0, 0x1A0, 0, 0),
    AFFINEANIMCMD_FRAME(0x10, 0x08, 0, 4),     // flitst nog even wijder
    AFFINEANIMCMD_FRAME(-0x2E, -0x2A, 0, 8),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd sAffineAnim_FuDiskSmall[] =
{
    AFFINEANIMCMD_FRAME(0x20, 0x20, 0, 0),
    AFFINEANIMCMD_FRAME(0x10, 0x10, 0, 12),    // tot 0xE0
    AFFINEANIMCMD_FRAME(0, 0, 0, 1),
    AFFINEANIMCMD_JUMP(2),
};

static const union AffineAnimCmd sAffineAnim_FuDiskSmall_Shrink[] =
{
    AFFINEANIMCMD_FRAME(0xE0, 0xE0, 0, 0),
    AFFINEANIMCMD_FRAME(-0x16, -0x16, 0, 10),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuDisk[] =
{
    sAffineAnim_FuDisk,
    sAffineAnim_FuDisk_Shrink,
    sAffineAnim_FuDiskSmall,
    sAffineAnim_FuDiskSmall_Shrink,
};

// args: battler, duur, groot (0) of klein (1)
const struct SpriteTemplate gFuEventHorizonDiskSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_ACCRETION_DISK,
    .paletteTag = ANIM_TAG_FU_ACCRETION_DISK,
    .oam = &gOamData_AffineDouble_ObjNormal_64x32,
    .anims = sAnims_FuDisk,
    .images = NULL,
    .affineAnims = sAffineAnims_FuDisk,
    .callback = SpriteCB_FuHole,
};

static void SpriteCB_FuHole(struct Sprite *sprite)
{
    u8 battler = GetAnimBattlerId(gBattleAnimArgs[0]);

    GetEventHorizonHolePos(battler, &sprite->x, &sprite->y);
    sprite->data[0] = gBattleAnimArgs[1];
    sprite->data[1] = gBattleAnimArgs[2] ? 2 : 0;   // affine-anim voor groeien
    StartSpriteAffineAnim(sprite, sprite->data[1]);
    sprite->callback = SpriteCB_FuHole_Step;
}

static void SpriteCB_FuHole_Step(struct Sprite *sprite)
{
    sprite->data[0]--;
    if (sprite->data[0] == 12)
        StartSpriteAffineAnim(sprite, sprite->data[1] + 1);
    if (sprite->data[0] <= 0)
        DestroyAnimSprite(sprite);
}

// Deeltjes en licht die in een spiraal naar de rand van het gat worden gezogen.
static void SpriteCB_FuSpiralIn(struct Sprite *sprite);
static void SpriteCB_FuSpiralIn_Step(struct Sprite *sprite);

static const union AnimCmd sAnim_FuSpiralOrb[] =
{
    ANIMCMD_FRAME(8, 1),
    ANIMCMD_END,
};

static const union AnimCmd *const sAnims_FuSpiralOrb[] =
{
    sAnim_FuSpiralOrb,
};

static const union AffineAnimCmd sAffineAnim_FuSpiralOrb[] =
{
    AFFINEANIMCMD_FRAME(0, 0, 0, 8),
    AFFINEANIMCMD_FRAME(-0x8, -0x8, 0, 16),    // wordt kleiner
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd sAffineAnim_FuSpiralOrbSmall[] =
{
    AFFINEANIMCMD_FRAME(0x80, 0x80, 0, 0),     // half zo groot
    AFFINEANIMCMD_FRAME(0, 0, 0, 8),
    AFFINEANIMCMD_FRAME(-0x4, -0x4, 0, 16),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuSpiralOrb[] =
{
    sAffineAnim_FuSpiralOrb,
    sAffineAnim_FuSpiralOrbSmall,
};

// args: battler, beginhoek (0-255), beginstraal, duur, anim (0 groot, 1 klein), draairichting (1/-1)
const struct SpriteTemplate gFuEventHorizonSpiralSpriteTemplate =
{
    .tileTag = ANIM_TAG_ORBS,
    .paletteTag = ANIM_TAG_ORBS,
    .oam = &gOamData_AffineNormal_ObjNormal_16x16,
    .anims = sAnims_FuSpiralOrb,
    .images = NULL,
    .affineAnims = sAffineAnims_FuSpiralOrb,
    .callback = SpriteCB_FuSpiralIn,
};

#define sTimer    data[0]
#define sDuration data[1]
#define sAngle    data[2]
#define sRadius   data[3]
#define sDir      data[4]

static void SpriteCB_FuSpiralIn(struct Sprite *sprite)
{
    u8 battler = GetAnimBattlerId(gBattleAnimArgs[0]);

    GetEventHorizonHolePos(battler, &sprite->x, &sprite->y);
    sprite->sAngle = gBattleAnimArgs[1];
    sprite->sRadius = gBattleAnimArgs[2];
    sprite->sDuration = gBattleAnimArgs[3] > 0 ? gBattleAnimArgs[3] : 1;
    StartSpriteAffineAnim(sprite, gBattleAnimArgs[4]);
    sprite->sDir = gBattleAnimArgs[5] < 0 ? -1 : 1;
    sprite->sTimer = 0;
    sprite->callback = SpriteCB_FuSpiralIn_Step;
    SpriteCB_FuSpiralIn_Step(sprite);
}

static void SpriteCB_FuSpiralIn_Step(struct Sprite *sprite)
{
    s32 t = sprite->sTimer;
    s32 rest = sprite->sDuration - t;
    // straal neemt kwadratisch af (versnelt naar binnen), hoek draait steeds sneller
    s32 r = (sprite->sRadius * rest * rest) / (sprite->sDuration * sprite->sDuration) + 6;
    u8 angle = sprite->sAngle + sprite->sDir * ((t * t) / 6 + t * 2);

    sprite->x2 = Cos(angle, r);
    sprite->y2 = Sin(angle, r) / 2;   // platte baan, zoals de schijf

    if (++sprite->sTimer > sprite->sDuration)
        DestroyAnimSprite(sprite);
}

#undef sTimer
#undef sDuration
#undef sAngle
#undef sRadius
#undef sDir

// Zuigt het doelwit het gat in (krimpt en draait om het midden) en laat het daarna terugschieten.
// args: battler, trektijd, vasthoudtijd, sterkte in procent (100 = tot de helft gekrompen, kwartslag gedraaid)
#define tSpriteId data[0]
#define tPull     data[1]
#define tHold     data[2]
#define tPower    data[3]
#define tTimer    data[4]
#define tDx       data[5]
#define tDy       data[6]

static void AnimTask_FuEventHorizonPull_Step(u8 taskId);

void AnimTask_FuEventHorizonPull(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u8 battler = GetAnimBattlerId(gBattleAnimArgs[0]);
    s16 hx, hy;

    GetEventHorizonHolePos(battler, &hx, &hy);
    task->tSpriteId = GetAnimBattlerSpriteId(gBattleAnimArgs[0]);
    task->tPull = gBattleAnimArgs[1] > 0 ? gBattleAnimArgs[1] : 1;
    task->tHold = gBattleAnimArgs[2];
    task->tPower = gBattleAnimArgs[3];
    task->tDx = hx - GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    task->tDy = hy - GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET);
    task->tTimer = 0;
    if (task->tSpriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    PrepareBattlerSpriteForRotScale(task->tSpriteId, ST_OAM_OBJ_NORMAL);
    task->func = AnimTask_FuEventHorizonPull_Step;
}

static void AnimTask_FuEventHorizonPull_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *mon = &gSprites[task->tSpriteId];
    s32 t = ++task->tTimer;
    s32 f; // 0..256: hoe ver naar het gat
    s16 rot;

    if (t <= task->tPull)
        f = (t * t * 256) / (task->tPull * task->tPull);             // versnelt naar het gat
    else if (t <= task->tPull + task->tHold)
        f = 256;
    else
        f = 256 - ((t - task->tPull - task->tHold) * 256) / 6;       // schiet in 6 frames terug

    if (f <= 0 && t > task->tPull)
    {
        mon->x2 = 0;
        mon->y2 = 0;
        ResetSpriteRotScale(task->tSpriteId);
        DestroyAnimVisualTask(taskId);
        return;
    }

    mon->x2 = (task->tDx * f) / 256;
    mon->y2 = (task->tDy * f) / 256;
    if (t > task->tPull && t <= task->tPull + task->tHold)
        mon->x2 += ((t & 2) ? 1 : -1);                               // trilt aan de rand
    // draai naar het gat toe en krimp (omgekeerde schaal: groter getal = kleiner)
    rot = (IsOnPlayerSide(GetAnimBattlerId(ANIM_TARGET)) ? 1 : -1) * (f * 0x40 * task->tPower / 100);
    SetSpriteRotScale(task->tSpriteId, 0x100 + f * task->tPower / 100, 0x100 + f * task->tPower / 100, rot);
}

#undef tSpriteId
#undef tPull
#undef tHold
#undef tPower
#undef tTimer
#undef tDx
#undef tDy
