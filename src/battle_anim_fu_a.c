// FU: gevechtsanimaties van de Cosmic-moves Stardust, Shooting Star, Orbit en Pulsar.
// Graphics: bestaande partikels (sparkle_3, sparkle_4, thin_ring, circle_of_light) met
// het kosmische palet fu_cosmic.pal (wit -> lavendel -> violet -> indigo).
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_a.h"
#include "palette.h"
#include "sprite.h"
#include "task.h"
#include "trig.h"
#include "constants/battle_anim.h"

EWRAM_DATA static u32 sFuRng = 0;

static u16 FuRand(void)
{
    sFuRng = sFuRng * 1103515245 + 24691;
    return sFuRng >> 16;
}

// willekeurig getal in [-range, range]
static s16 FuRandRange(s16 range)
{
    return (s16)(FuRand() % (2 * range + 1)) - range;
}

static s16 FuSideSign(u8 battler)
{
    return IsOnPlayerSide(battler) ? 1 : -1;
}

// Maakt een partikel vanuit C; telt mee voor waitforvisualfinish.
static u8 FuCreateChild(const struct SpriteTemplate *template, s16 x, s16 y, u8 subpriority)
{
    u8 spriteId;

    if (!TryLoadSpriteAssets(template))
        return MAX_SPRITES;
    spriteId = CreateSpriteUnchecked(template, x, y, subpriority);
    if (spriteId != MAX_SPRITES)
        gAnimVisualTaskCount++;
    return spriteId;
}

// ---------------------------------------------------------------------------
// Animaties (frames)
// ---------------------------------------------------------------------------

// sparkle_3: 4 frames van 16x16 (puntje, groot kruis, middel, klein)
static const union AnimCmd sAnim_FuSparkleTwinkle[] =
{
    ANIMCMD_FRAME(0, 2),
    ANIMCMD_FRAME(4, 3),
    ANIMCMD_FRAME(8, 3),
    ANIMCMD_FRAME(12, 2),
    ANIMCMD_FRAME(8, 2),
    ANIMCMD_FRAME(4, 3),
    ANIMCMD_JUMP(0),
};

static const union AnimCmd sAnim_FuSparkleFade[] =
{
    ANIMCMD_FRAME(4, 3),
    ANIMCMD_FRAME(8, 3),
    ANIMCMD_FRAME(12, 3),
    ANIMCMD_FRAME(0, 3),
    ANIMCMD_END,
};

static const union AnimCmd *const sAnims_FuSparkle[] =
{
    sAnim_FuSparkleTwinkle,
    sAnim_FuSparkleFade,
};

// sparkle_4: 5 frames van 32x32 (klein, grote ster, middel, schuin, klein)
static const union AnimCmd sAnim_FuStarBurst[] =
{
    ANIMCMD_FRAME(64, 2),
    ANIMCMD_FRAME(16, 4),
    ANIMCMD_FRAME(32, 3),
    ANIMCMD_FRAME(48, 3),
    ANIMCMD_FRAME(64, 3),
    ANIMCMD_FRAME(0, 3),
    ANIMCMD_END,
};

static const union AnimCmd sAnim_FuStarBig[] =
{
    ANIMCMD_FRAME(16, 2),
    ANIMCMD_FRAME(32, 2),
    ANIMCMD_JUMP(0),
};

static const union AnimCmd sAnim_FuStarMid[] =
{
    ANIMCMD_FRAME(32, 2),
    ANIMCMD_FRAME(48, 2),
    ANIMCMD_JUMP(0),
};

static const union AnimCmd *const sAnims_FuStar[] =
{
    sAnim_FuStarBurst,
    sAnim_FuStarBig,
    sAnim_FuStarMid,
};

// ring: groeit snel van klein naar groot
static const union AffineAnimCmd sAffineAnim_FuRingExpand[] =
{
    AFFINEANIMCMD_FRAME(0x20, 0x20, 0, 0),
    AFFINEANIMCMD_FRAME(0x18, 0x18, 0, 12),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd sAffineAnim_FuRingExpandSmall[] =
{
    AFFINEANIMCMD_FRAME(0x10, 0x10, 0, 0),
    AFFINEANIMCMD_FRAME(0x10, 0x10, 0, 10),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuRing[] =
{
    sAffineAnim_FuRingExpand,
    sAffineAnim_FuRingExpandSmall,
};

// gloed van de pulsar: flitst op, klopt na en dooft
static const union AffineAnimCmd sAffineAnim_FuPulsarCore[] =
{
    AFFINEANIMCMD_FRAME(0x10, 0x10, 0, 0),
    AFFINEANIMCMD_FRAME(0x14, 0x14, 0, 4),
    AFFINEANIMCMD_FRAME(-0x8, -0x8, 0, 3),
    AFFINEANIMCMD_FRAME(0x6, 0x6, 0, 3),
    AFFINEANIMCMD_FRAME(0, 0, 0, 5),
    AFFINEANIMCMD_FRAME(-0xC, -0xC, 0, 5),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuPulsarCore[] =
{
    sAffineAnim_FuPulsarCore,
};

// kop van de vallende ster: felle bol die licht nagloeit
static const union AffineAnimCmd sAffineAnim_FuCometHead[] =
{
    AFFINEANIMCMD_FRAME(0x48, 0x48, 0, 0),
    AFFINEANIMCMD_FRAME(0x8, 0x8, 0, 2),
    AFFINEANIMCMD_FRAME(-0x8, -0x8, 0, 2),
    AFFINEANIMCMD_JUMP(1),
};

static const union AffineAnimCmd *const sAffineAnims_FuCometHead[] =
{
    sAffineAnim_FuCometHead,
};

// ---------------------------------------------------------------------------
// Callbacks (declaraties)
// ---------------------------------------------------------------------------
static void AnimFuTrailSparkle(struct Sprite *sprite);
static void AnimFuStardustMote(struct Sprite *sprite);
static void AnimFuStardustMote_Linger(struct Sprite *sprite);
static void AnimFuStarOnMon(struct Sprite *sprite);
static void AnimFuComet(struct Sprite *sprite);
static void AnimFuRingOnMon(struct Sprite *sprite);
static void AnimFuPulsarCore(struct Sprite *sprite);
static void AnimFuPulsarSpoke(struct Sprite *sprite);
static void AnimFuPulseBolt(struct Sprite *sprite);

// klein twinkelend partikel dat zichzelf opruimt (spoor van komeet/baan)
static const struct SpriteTemplate sFuTrailSparkleTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .paletteTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuSparkle,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = AnimFuTrailSparkle,
};

static const struct SpriteTemplate sFuStardustMoteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .paletteTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuSparkle,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = AnimFuStardustMote,
};

// arg0: x, arg1: y, arg2: ANIM_ATTACKER/ANIM_TARGET, arg3: animatie (0 = burst, 1 = grote ster)
const struct SpriteTemplate gFuCosmicStarOnMonSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_STAR,
    .paletteTag = ANIM_TAG_FU_COSMIC_STAR,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuStar,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = AnimFuStarOnMon,
};

// arg0: start x t.o.v. doelwit (gespiegeld per kant), arg1: start y t.o.v. doelwit, arg2: duur
const struct SpriteTemplate gFuCometSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_GLOW,
    .paletteTag = ANIM_TAG_FU_COSMIC_GLOW,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuCometHead,
    .callback = AnimFuComet,
};

// arg0: x, arg1: y, arg2: ANIM_ATTACKER/ANIM_TARGET, arg3: affine anim (0 groot, 1 klein)
const struct SpriteTemplate gFuCosmicRingSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_RING,
    .paletteTag = ANIM_TAG_FU_COSMIC_RING,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuRing,
    .callback = AnimFuRingOnMon,
};

// arg0: afstand vóór de gebruiker (richting doelwit), arg1: y
const struct SpriteTemplate gFuPulsarCoreSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_GLOW,
    .paletteTag = ANIM_TAG_FU_COSMIC_GLOW,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuPulsarCore,
    .callback = AnimFuPulsarCore,
};

static const struct SpriteTemplate sFuPulsarSpokeTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .paletteTag = ANIM_TAG_FU_COSMIC_SPARKLE,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuSparkle,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = AnimFuPulsarSpoke,
};

// arg0: afstand vóór de gebruiker, arg1: y-offset start, arg2: duur, arg3: zijwaartse afwijking bij doelwit
const struct SpriteTemplate gFuPulseBoltSpriteTemplate =
{
    .tileTag = ANIM_TAG_FU_COSMIC_STAR,
    .paletteTag = ANIM_TAG_FU_COSMIC_STAR,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuStar,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = AnimFuPulseBolt,
};

// ---------------------------------------------------------------------------
// Algemene partikels
// ---------------------------------------------------------------------------

// data[0] levensduur, data[1]/data[2] snelheid in 1/16 px, data[3]/data[4] restwaarde
static void AnimFuTrailSparkle(struct Sprite *sprite)
{
    sprite->data[3] += sprite->data[1];
    sprite->data[4] += sprite->data[2];
    sprite->x2 = sprite->data[3] >> 4;
    sprite->y2 = sprite->data[4] >> 4;
    if (sprite->animEnded || --sprite->data[0] <= 0)
        DestroyAnimSprite(sprite);
}

static void FuSpawnTrailSparkle(s16 x, s16 y, u8 subpriority, s16 jitter, s16 vx, s16 vy)
{
    u8 spriteId = FuCreateChild(&sFuTrailSparkleTemplate, x + FuRandRange(jitter), y + FuRandRange(jitter), subpriority);

    if (spriteId != MAX_SPRITES)
    {
        StartSpriteAnim(&gSprites[spriteId], 1);
        gSprites[spriteId].data[0] = 14;
        gSprites[spriteId].data[1] = vx + FuRandRange(4);
        gSprites[spriteId].data[2] = vy + FuRandRange(4);
    }
}

static void AnimFuStarOnMon(struct Sprite *sprite)
{
    u8 battler = (gBattleAnimArgs[2] == ANIM_ATTACKER) ? gBattleAnimAttacker : gBattleAnimTarget;

    sprite->x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2) + gBattleAnimArgs[0];
    sprite->y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[1];
    StartSpriteAnim(sprite, gBattleAnimArgs[3]);
    if (gBattleAnimArgs[3] == 0)
    {
        StoreSpriteCallbackInData6(sprite, DestroyAnimSprite);
        sprite->callback = RunStoredCallbackWhenAnimEnds;
    }
    else
    {
        // grote ster: blijft arg4 frames staan
        sprite->data[0] = gBattleAnimArgs[4];
        StoreSpriteCallbackInData6(sprite, DestroyAnimSprite);
        sprite->callback = WaitAnimForDuration;
    }
}

static void FuPulsarCorePos(s16 *x, s16 *y, s16 dist, s16 dy);

// arg2: ANIM_ATTACKER, ANIM_TARGET of 2 (= positie van de pulsarkern, arg0 afstand, arg1 y)
static void AnimFuRingOnMon(struct Sprite *sprite)
{
    if (gBattleAnimArgs[2] == 2)
    {
        s16 x, y;
        FuPulsarCorePos(&x, &y, gBattleAnimArgs[0], gBattleAnimArgs[1]);
        sprite->x = x;
        sprite->y = y;
    }
    else
    {
        u8 battler = (gBattleAnimArgs[2] == ANIM_ATTACKER) ? gBattleAnimAttacker : gBattleAnimTarget;
        sprite->x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2) + gBattleAnimArgs[0] * FuSideSign(gBattleAnimAttacker);
        sprite->y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[1];
    }
    StartSpriteAffineAnim(sprite, gBattleAnimArgs[3]);
    StoreSpriteCallbackInData6(sprite, DestroyAnimSprite);
    sprite->callback = RunStoredCallbackWhenAffineAnimEnds;
}

// ---------------------------------------------------------------------------
// Stardust: sterrenstof waait in golvende stromen naar het doelwit en blijft
// daar nog even fonkelen.
// ---------------------------------------------------------------------------
// data[0] frame, data[1] duur, data[2]/[3] start, data[4]/[5] eind, data[6] golf,
// data[7] fase (laag byte) + nafonkelen (hoog byte)
static void AnimFuStardustMote(struct Sprite *sprite)
{
    s32 t = sprite->data[0];
    s32 d = sprite->data[1];
    s16 x = sprite->data[2] + ((sprite->data[4] - sprite->data[2]) * t) / d;
    s16 y = sprite->data[3] + ((sprite->data[5] - sprite->data[3]) * t) / d;

    // golf loodrecht-ish op de baan; dempt uit vlak bij het doelwit
    y += Sin(((sprite->data[7] & 0xFF) + t * 12) & 0xFF, sprite->data[6]) * (d - t) / d;
    x += Cos(((sprite->data[7] & 0xFF) + t * 7) & 0xFF, sprite->data[6] / 3) * (d - t) / d;
    sprite->x = x;
    sprite->y = y;
    if (++sprite->data[0] > d)
    {
        sprite->x = sprite->data[4];
        sprite->y = sprite->data[5];
        sprite->data[0] = 0;
        sprite->callback = AnimFuStardustMote_Linger;
    }
}

static void AnimFuStardustMote_Linger(struct Sprite *sprite)
{
    // traag zakken terwijl het blijft schitteren
    sprite->data[0]++;
    if ((sprite->data[0] & 3) == 0)
        sprite->y2++;
    if (sprite->data[0] == (sprite->data[7] >> 8))
        StartSpriteAnim(sprite, 1);
    else if (sprite->data[0] > (sprite->data[7] >> 8) && sprite->animEnded)
        DestroyAnimSprite(sprite);
}

// arg0: aantal motes, arg1: interval, arg2: vliegduur, arg3: nafonkelen (frames), arg4: motes per golf
void AnimTask_FuStardust(u8 taskId)
{
    struct Task *task = &gTasks[taskId];

    if (task->data[0] == 0)
    {
        task->data[1] = gBattleAnimArgs[0];
        task->data[2] = gBattleAnimArgs[1];
        task->data[3] = gBattleAnimArgs[2];
        task->data[4] = gBattleAnimArgs[3];
        task->data[7] = gBattleAnimArgs[4];
        task->data[5] = 0; // gemaakt
        task->data[6] = 0; // timer
        sFuRng += gMain.vblankCounter1;
        task->data[0] = 1;
    }

    if (task->data[6]-- <= 0)
    {
        s16 sign = FuSideSign(gBattleAnimAttacker);
        s16 sx = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) + 16 * sign;
        s16 sy = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 4;
        s16 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
        s16 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
        u8 i;

        // een paar motes per golf: ze lopen in een brede, wapperende stroom
        for (i = 0; i < task->data[7] && task->data[5] < task->data[1]; i++)
        {
            u8 spriteId = FuCreateChild(&sFuStardustMoteTemplate, sx, sy, 2);

            if (spriteId != MAX_SPRITES)
            {
                struct Sprite *sprite = &gSprites[spriteId];
                sprite->data[0] = 0;
                sprite->data[1] = task->data[3] + FuRandRange(4);
                sprite->data[2] = sx + FuRandRange(6);
                sprite->data[3] = sy + FuRandRange(8);
                sprite->data[4] = tx + FuRandRange(22);
                sprite->data[5] = ty + FuRandRange(20);
                sprite->data[6] = 10 + (FuRand() % 10);
                if (FuRand() & 1)
                    sprite->data[6] = -sprite->data[6];
                sprite->data[7] = (FuRand() & 0xFF) | ((task->data[4] + FuRandRange(8) + (task->data[1] - task->data[5])) << 8);
                StartSpriteAnimIfDifferent(sprite, 0);
                sprite->animDelayCounter = FuRand() % 4;
            }
            task->data[5]++;
        }
        task->data[6] = task->data[2];
    }

    if (task->data[5] >= task->data[1])
        DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Shooting Star
// ---------------------------------------------------------------------------

// De gebruiker schiet omhoog uit beeld (wordt licht en verdwijnt).
// arg0: duur
void AnimTask_FuShootingStarLaunch(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u8 spriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    s16 sign = FuSideSign(gBattleAnimAttacker);

    if (task->data[0] == 0)
    {
        task->data[1] = gBattleAnimArgs[0];
        task->data[0] = 1;
        sFuRng += gMain.vblankCounter1;
    }
    task->data[2]++;
    gSprites[spriteId].x2 = (task->data[2] * 24 * sign) / task->data[1];
    gSprites[spriteId].y2 = -(task->data[2] * task->data[2] * 110) / (task->data[1] * task->data[1]);
    FuSpawnTrailSparkle(gSprites[spriteId].x + gSprites[spriteId].x2, gSprites[spriteId].y + gSprites[spriteId].y2 + 16,
                        gSprites[spriteId].subpriority + 1, 10, 0, 12);
    if (task->data[2] >= task->data[1])
    {
        gSprites[spriteId].invisible = TRUE;
        gSprites[spriteId].x2 = 0;
        gSprites[spriteId].y2 = -110;
        DestroyAnimVisualTask(taskId);
    }
}

// De gebruiker valt terug op zijn plek. arg0: duur
void AnimTask_FuShootingStarReturn(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u8 spriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);

    if (task->data[0] == 0)
    {
        task->data[1] = gBattleAnimArgs[0];
        task->data[0] = 1;
        gSprites[spriteId].invisible = FALSE;
    }
    task->data[2]++;
    gSprites[spriteId].x2 = 0;
    gSprites[spriteId].y2 = -64 + (task->data[2] * 64) / task->data[1];
    if (task->data[2] >= task->data[1])
    {
        gSprites[spriteId].y2 = 0;
        DestroyAnimVisualTask(taskId);
    }
}

// Vallende ster: kop (grote ster) met een lichtstaart van fonkelingen.
// data[0] duur, data[1] frame, [2]/[3] start, [4]/[5] eind
static void AnimFuComet(struct Sprite *sprite)
{
    if (sprite->data[0] == 0)
    {
        s16 sign = FuSideSign(gBattleAnimAttacker);
        s16 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
        s16 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);

        sprite->data[0] = gBattleAnimArgs[2];
        sprite->data[2] = tx - gBattleAnimArgs[0] * sign;
        sprite->data[3] = ty + gBattleAnimArgs[1];
        sprite->data[4] = tx;
        sprite->data[5] = ty;
        sprite->x = sprite->data[2];
        sprite->y = sprite->data[3];
        return;
    }
    else
    {
        s32 t = ++sprite->data[1];
        s32 d = sprite->data[0];
        s16 x = sprite->data[2] + ((sprite->data[4] - sprite->data[2]) * t) / d;
        s16 y = sprite->data[3] + ((sprite->data[5] - sprite->data[3]) * t) / d;
        s16 i;

        // staart: fonkelingen op de tussenpunten, licht uitwaaierend
        for (i = 0; i < 3; i++)
        {
            s16 px = sprite->x + ((x - sprite->x) * i) / 3;
            s16 py = sprite->y + ((y - sprite->y) * i) / 3;
            FuSpawnTrailSparkle(px, py, sprite->subpriority + 1, 5,
                                (sprite->data[2] - sprite->data[4]) / 16, (sprite->data[3] - sprite->data[5]) / 16);
        }
        sprite->x = x;
        sprite->y = y;
        if (t >= d)
            DestroyAnimSprite(sprite);
    }
}

// ---------------------------------------------------------------------------
// Orbit: de gebruiker draait in een baan om het doelwit en slaat toe.
// ---------------------------------------------------------------------------
#define ORBIT_APPROACH 10
#define ORBIT_LOOP     40
#define ORBIT_STRIKE   4
#define ORBIT_HOLD     6
#define ORBIT_RETURN   10

// arg0: straal x, arg1: straal y
void AnimTask_FuOrbit(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u8 spriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    struct Sprite *mon = &gSprites[spriteId];
    s16 sign = FuSideSign(gBattleAnimAttacker);
    s16 t, ex, ey, scale, angle;
    s16 baseScale;

    if (task->data[0] == 0)
    {
        sFuRng += gMain.vblankCounter1;
        task->data[1] = gBattleAnimArgs[0];
        task->data[2] = gBattleAnimArgs[1];
        // doelwit t.o.v. de thuispositie van de gebruiker
        task->data[3] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) - GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
        task->data[4] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) - GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
        task->data[5] = 0; // frame
        task->data[6] = mon->subpriority;
        task->data[7] = GetBattlerSpriteSubpriority(gBattleAnimTarget);
        PrepareBattlerSpriteForRotScale(spriteId, ST_OAM_OBJ_NORMAL);
        task->data[0] = 1;
    }

    // de rugsprite (speler) is groot: kleiner maken als hij bij de tegenstander rondcirkelt
    baseScale = (sign == 1) ? 0x1A0 : 0x110;
    t = task->data[5]++;

    if (t < ORBIT_APPROACH + ORBIT_LOOP)
    {
        s32 a;
        if (t < ORBIT_APPROACH)
            a = 0;
        else
            a = ((t - ORBIT_APPROACH) * 448) / ORBIT_LOOP;
        // speler start links (hoek 128) en draait met de klok mee; tegenstander gespiegeld
        angle = (sign == 1) ? (128 + a) : (0 - a);
        ex = task->data[3] + Cos(angle & 0xFF, task->data[1]);
        ey = task->data[4] + Sin(angle & 0xFF, task->data[2]);
        // achterlangs (sin < 0): kleiner en achter het doelwit
        if (Sin(angle & 0xFF, 16) < 0)
        {
            scale = baseScale + 0x50;
            mon->subpriority = task->data[7] + 1;
        }
        else
        {
            scale = baseScale;
            mon->subpriority = task->data[7] - 1;
        }
        if (t < ORBIT_APPROACH)
        {
            // aanloop: van thuis naar het startpunt van de baan
            mon->x2 = (ex * (t + 1)) / ORBIT_APPROACH;
            mon->y2 = (ey * (t + 1)) / ORBIT_APPROACH;
            scale = 0x100 + ((scale - 0x100) * (t + 1)) / ORBIT_APPROACH;
            mon->subpriority = task->data[6];
        }
        else
        {
            mon->x2 = ex;
            mon->y2 = ey;
            FuSpawnTrailSparkle(mon->x + mon->x2, mon->y + mon->y2 + 8, mon->subpriority + 1, 14, 0, 0);
        }
        SetSpriteRotScale(spriteId, scale, scale, 0);
        task->data[8] = mon->x2;
        task->data[9] = mon->y2;
        task->data[10] = scale;
    }
    else if (t < ORBIT_APPROACH + ORBIT_LOOP + ORBIT_STRIKE)
    {
        // inslag: vanaf de voorkant het doelwit in
        s16 k = t - (ORBIT_APPROACH + ORBIT_LOOP) + 1;
        mon->x2 = task->data[8] + ((task->data[3] - task->data[8]) * k) / (ORBIT_STRIKE * 2);
        mon->y2 = task->data[9] + ((task->data[4] + 6 - task->data[9]) * k) / (ORBIT_STRIKE * 2);
        mon->subpriority = task->data[7] - 1;
        if (k == ORBIT_STRIKE)
        {
            task->data[8] = mon->x2;
            task->data[9] = mon->y2;
        }
    }
    else if (t < ORBIT_APPROACH + ORBIT_LOOP + ORBIT_STRIKE + ORBIT_HOLD)
    {
        // terugstuit na de klap
        mon->x2 = task->data[8] - ((t & 1) ? 2 : 0) * sign;
    }
    else if (t < ORBIT_APPROACH + ORBIT_LOOP + ORBIT_STRIKE + ORBIT_HOLD + ORBIT_RETURN)
    {
        s16 k = t - (ORBIT_APPROACH + ORBIT_LOOP + ORBIT_STRIKE + ORBIT_HOLD) + 1;
        mon->x2 = task->data[8] - (task->data[8] * k) / ORBIT_RETURN;
        mon->y2 = task->data[9] - (task->data[9] * k) / ORBIT_RETURN;
        scale = task->data[10] - ((task->data[10] - 0x100) * k) / ORBIT_RETURN;
        SetSpriteRotScale(spriteId, scale, scale, 0);
        mon->subpriority = task->data[6];
    }
    else
    {
        mon->x2 = 0;
        mon->y2 = 0;
        mon->subpriority = task->data[6];
        ResetSpriteRotScale(spriteId);
        DestroyAnimVisualTask(taskId);
    }
}

// ---------------------------------------------------------------------------
// Pulsar: een draaiende neutronenster vóór de gebruiker; twee lichtbundels
// zwiepen rond als een vuurtoren en elke puls schiet een lichtflits naar het doelwit.
// ---------------------------------------------------------------------------
static void FuPulsarCorePos(s16 *x, s16 *y, s16 dist, s16 dy)
{
    s16 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s16 ay = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    s16 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s16 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s16 len = (tx > ax) ? (tx - ax) : (ax - tx);

    if (len == 0)
        len = 1;
    *x = ax + ((tx - ax) * dist) / len;
    *y = ay + ((ty - ay) * dist) / len + dy;
}

// data[0] leeftijd, data[1] duur, data[2]/[3] kern, data[4] hoek, data[5] straal, data[6] draaisnelheid
static void AnimFuPulsarSpoke(struct Sprite *sprite)
{
    s16 angle = sprite->data[4] + sprite->data[0] * sprite->data[6];

    sprite->x = sprite->data[2] + Cos(angle & 0xFF, sprite->data[5]);
    sprite->y = sprite->data[3] + Sin(angle & 0xFF, sprite->data[5]) / 2;
    if (++sprite->data[0] >= sprite->data[1])
        DestroyAnimSprite(sprite);
}

// arg0: afstand vóór de gebruiker, arg1: y-offset, arg2: duur bundels, arg3: draaisnelheid
static void AnimFuPulsarCore(struct Sprite *sprite)
{
    s16 x, y;
    u8 i, j;

    FuPulsarCorePos(&x, &y, gBattleAnimArgs[0], gBattleAnimArgs[1]);
    sprite->x = x;
    sprite->y = y;

    // twee bundels van elk 4 fonkelingen, tegenover elkaar
    for (j = 0; j < 2; j++)
    {
        for (i = 0; i < 4; i++)
        {
            u8 spriteId = FuCreateChild(&sFuPulsarSpokeTemplate, x, y, sprite->subpriority - 1);

            if (spriteId != MAX_SPRITES)
            {
                struct Sprite *s = &gSprites[spriteId];
                s->data[0] = 0;
                s->data[1] = gBattleAnimArgs[2];
                s->data[2] = x;
                s->data[3] = y;
                s->data[4] = 40 + j * 128;
                s->data[5] = 10 + i * 9;
                s->data[6] = gBattleAnimArgs[3];
                s->animDelayCounter = i;
                AnimFuPulsarSpoke(s);
            }
        }
    }
    StoreSpriteCallbackInData6(sprite, DestroyAnimSprite);
    sprite->callback = RunStoredCallbackWhenAffineAnimEnds;
}

// lichtflits van de kern naar het doelwit
static void AnimFuPulseBolt(struct Sprite *sprite)
{
    s16 x, y;

    FuPulsarCorePos(&x, &y, gBattleAnimArgs[0], gBattleAnimArgs[1]);
    sprite->x = x;
    sprite->y = y;
    sprite->data[0] = gBattleAnimArgs[2];
    sprite->data[2] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    sprite->data[4] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[3];
    StartSpriteAnim(sprite, 2);
    StoreSpriteCallbackInData6(sprite, DestroyAnimSprite);
    StartAnimLinearTranslation(sprite);
}

// ---------------------------------------------------------------------------
// Snelle lichtflits op paletten (zonder de globale palette fade, die maar één
// tegelijk kan): meteen op arg1, arg2 frames vasthouden, dan arg3 per frame terug.
// arg0: selector (F_PAL_*), arg1: begin-sterkte (0-16), arg2: vasthouden, arg3: stap, arg4: kleur
// ---------------------------------------------------------------------------
void AnimTask_FuFlash(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u32 mask;

    if (task->data[0] == 0)
    {
        mask = UnpackSelectedBattlePalettes(gBattleAnimArgs[0]);
        task->data[1] = mask & 0xFFFF;
        task->data[2] = mask >> 16;
        task->data[3] = gBattleAnimArgs[1];
        task->data[4] = gBattleAnimArgs[2];
        task->data[5] = gBattleAnimArgs[3];
        task->data[6] = gBattleAnimArgs[4];
        task->data[0] = 1;
    }
    mask = (u16)task->data[1] | ((u32)(u16)task->data[2] << 16);
    BlendPalettes(mask, task->data[3], (u16)task->data[6]);
    if (task->data[4] > 0)
    {
        task->data[4]--;
        return;
    }
    if (task->data[3] == 0)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    task->data[3] -= task->data[5];
    if (task->data[3] < 0)
        task->data[3] = 0;
}
