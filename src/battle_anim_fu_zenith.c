// FU: eigen animatie-onderdelen voor Zenith (signature van Sunova): de zon komt op bij de gebruiker, klimt in een
// boog naar het hoogste punt recht boven het doelwit en laat daar zijn licht loodrecht neervallen.
// Script in data/battle_anim_scripts_fu_zenith.s. Beide battlers blijven op hun plek (docs/lessen/CODE.md).
// De frames staan in graphics/battle_anims/sprites/fu_zenith_*.png (getekend door docs/concept/moves/zenith/maak_gfx.py).
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_zenith.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Geen nieuwe tag: deze ongebruikte tag leent alleen zijn paletplek (de engine geeft die aan het eind weer vrij).
#define FUZENITH_PAL_TAG ANIM_TAG_GLASS

#define FUZENITH_RISE   44  // frames van horizon tot zenit
#define FUZENITH_HORIZON 84
#define FUZENITH_TOP     6  // hoogste punt (de zon steekt net boven het scherm uit)
#define FUZENITH_FOOT_MAX 102 // lager valt over het tekstvak

enum
{
    FUZENITH_RISING,
    FUZENITH_BLAZE, // licht valt
    FUZENITH_SET,   // alles dooft
};

static EWRAM_DATA u8 sFuZenithState = 0;

static const u16 sFuZenithPal[16] =
{
    RGB(0, 31, 0),
    RGB(13, 4, 3), RGB(24, 8, 2), RGB(31, 14, 2), RGB(31, 20, 4), RGB(31, 26, 9), RGB(31, 30, 17), RGB_WHITE, // zon
    RGB(5, 4, 12), RGB(9, 7, 20), RGB(15, 11, 27), RGB(22, 18, 31), RGB(28, 26, 31),                          // kosmisch
    RGB(27, 11, 8), RGB(31, 23, 14), RGB(18, 6, 12),
};

static const u32 sFuZenithSunGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_zenith_sun.png", ".4bpp");
static const u32 sFuZenithBeamGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_zenith_beam.png", ".4bpp");
static const u32 sFuZenithPoolGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_zenith_pool.png", ".4bpp");
static const u32 sFuZenithSparkGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_zenith_spark.png", ".4bpp");

// alleen het huidige frame staat per sprite in VRAM (tileTag TAG_NONE + .images)
static const struct SpriteFrameImage sFuZenithSunImages[] =
{
    overworld_frame(sFuZenithSunGfx, 8, 8, 0), overworld_frame(sFuZenithSunGfx, 8, 8, 1), overworld_frame(sFuZenithSunGfx, 8, 8, 2),
};
static const struct SpriteFrameImage sFuZenithBeamImages[] =
{
    overworld_frame(sFuZenithBeamGfx, 4, 8, 0), overworld_frame(sFuZenithBeamGfx, 4, 8, 1), overworld_frame(sFuZenithBeamGfx, 4, 8, 2),
    overworld_frame(sFuZenithBeamGfx, 4, 8, 3), overworld_frame(sFuZenithBeamGfx, 4, 8, 4), overworld_frame(sFuZenithBeamGfx, 4, 8, 5),
};
static const struct SpriteFrameImage sFuZenithPoolImages[] =
{
    overworld_frame(sFuZenithPoolGfx, 8, 4, 0), overworld_frame(sFuZenithPoolGfx, 8, 4, 1),
};
static const struct SpriteFrameImage sFuZenithSparkImages[] =
{
    overworld_frame(sFuZenithSparkGfx, 2, 2, 0), overworld_frame(sFuZenithSparkGfx, 2, 2, 1), overworld_frame(sFuZenithSparkGfx, 2, 2, 2),
    overworld_frame(sFuZenithSparkGfx, 2, 2, 3), overworld_frame(sFuZenithSparkGfx, 2, 2, 4), overworld_frame(sFuZenithSparkGfx, 2, 2, 5),
};

static const union AnimCmd sAnim_FuZenithSunRise[] = { ANIMCMD_FRAME(0, 5), ANIMCMD_FRAME(1, 5), ANIMCMD_JUMP(0) };
static const union AnimCmd sAnim_FuZenithSunBlaze[] = { ANIMCMD_FRAME(2, 4), ANIMCMD_FRAME(1, 2), ANIMCMD_JUMP(0) };
static const union AnimCmd *const sAnims_FuZenithSun[] = { sAnim_FuZenithSunRise, sAnim_FuZenithSunBlaze };

// kolom achter het doelwit (gaat open, blijft staan, sluit) en losse strepen ervoor
static const union AnimCmd sAnim_FuZenithBeamOpen[] = { ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 3), ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuZenithBeamClose[] = { ANIMCMD_FRAME(1, 4), ANIMCMD_FRAME(0, 4), ANIMCMD_END };
static const union AnimCmd sAnim_FuZenithStreaks[] = { ANIMCMD_FRAME(3, 3), ANIMCMD_FRAME(4, 3), ANIMCMD_FRAME(5, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuZenithStreaksClose[] = { ANIMCMD_FRAME(4, 4), ANIMCMD_FRAME(3, 4), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuZenithBeam[] =
{
    sAnim_FuZenithBeamOpen, sAnim_FuZenithBeamClose, sAnim_FuZenithStreaks, sAnim_FuZenithStreaksClose,
};

static const union AnimCmd sAnim_FuZenithPoolOpen[] = { ANIMCMD_FRAME(0, 4), ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuZenithPoolClose[] = { ANIMCMD_FRAME(0, 8), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuZenithPool[] = { sAnim_FuZenithPoolOpen, sAnim_FuZenithPoolClose };

static const union AnimCmd sAnim_FuZenithSparkGold[] = { ANIMCMD_FRAME(1, 4), ANIMCMD_FRAME(0, 7), ANIMCMD_FRAME(1, 5), ANIMCMD_FRAME(2, 5), ANIMCMD_END };
static const union AnimCmd sAnim_FuZenithSparkCosmic[] = { ANIMCMD_FRAME(4, 4), ANIMCMD_FRAME(3, 7), ANIMCMD_FRAME(4, 5), ANIMCMD_FRAME(5, 5), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuZenithSpark[] = { sAnim_FuZenithSparkGold, sAnim_FuZenithSparkCosmic };

static void SpriteCB_FuZenithDummy(struct Sprite *sprite)
{
}

#define FUZENITH_TEMPLATE(oamData, animTable, imageTable) \
{                                                         \
    .tileTag = TAG_NONE,                                  \
    .paletteTag = FUZENITH_PAL_TAG,                       \
    .oam = &oamData,                                      \
    .anims = animTable,                                   \
    .images = imageTable,                                 \
    .affineAnims = gDummySpriteAffineAnimTable,           \
    .callback = SpriteCB_FuZenithDummy,                   \
}
static const struct SpriteTemplate sFuZenithSunTemplate = FUZENITH_TEMPLATE(gOamData_AffineOff_ObjNormal_64x64, sAnims_FuZenithSun, sFuZenithSunImages);
static const struct SpriteTemplate sFuZenithBeamTemplate = FUZENITH_TEMPLATE(gOamData_AffineOff_ObjNormal_32x64, sAnims_FuZenithBeam, sFuZenithBeamImages);
static const struct SpriteTemplate sFuZenithPoolTemplate = FUZENITH_TEMPLATE(gOamData_AffineOff_ObjNormal_64x32, sAnims_FuZenithPool, sFuZenithPoolImages);
static const struct SpriteTemplate sFuZenithSparkTemplate = FUZENITH_TEMPLATE(gOamData_AffineOff_ObjNormal_16x16, sAnims_FuZenithSpark, sFuZenithSparkImages);

// subpriority vóór (front) of achter gebruiker en doelwit; layer 0 = voorste
static u8 FuZenith_Sub(bool32 front, u32 layer)
{
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);

    if (front)
    {
        u8 sub = min(sa, st);
        return (sub > 6 ? sub - 4 : 2) + layer;
    }
    return max(sa, st) + 1 + layer;
}

// Partikel aanmaken; telt mee voor waitforvisualfinish (opruimen met DestroyAnimSprite).
static struct Sprite *FuZenith_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 sub, u8 anim)
{
    u8 spriteId = CreateSprite(template, x, y, sub);
    struct Sprite *s;
    s32 i;

    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    s = &gSprites[spriteId];
    // zelfde laag als de battlersprites, anders staat "achter het doelwit" toch ervoor
    s->oam.priority = max(gSprites[gBattlerSpriteIds[gBattleAnimAttacker]].oam.priority, gSprites[gBattlerSpriteIds[gBattleAnimTarget]].oam.priority);
    for (i = 0; i < 8; i++)
        s->data[i] = 0;
    StartSpriteAnim(s, anim);
    return s;
}

static s16 FuZenith_TargetX(void)
{
    return GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
}

// voeten van het doelwit, nooit over het tekstvak
static s16 FuZenith_TargetFoot(void)
{
    return min(GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y) + 28, FUZENITH_FOOT_MAX);
}

// Palet laden en kleuren. Als eerste aanroepen.
void AnimTask_FuZenithInit(u8 taskId)
{
    u8 slot;

    sFuZenithState = FUZENITH_RISING;
    if (TryLoadPal(FUZENITH_PAL_TAG) && (slot = IndexOfSpritePaletteTag(FUZENITH_PAL_TAG)) != 0xFF)
        LoadPalette(sFuZenithPal, OBJ_PLTT_ID(slot), sizeof(sFuZenithPal));
    DestroyAnimVisualTask(taskId);
}

// arg0: nieuwe toestand (1 licht valt, 2 alles dooft)
void AnimTask_FuZenithSetState(u8 taskId)
{
    sFuZenithState = gBattleAnimArgs[0];
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Hemel: nacht -> zonsopkomst -> felle dag terwijl de zon klimt, daarna terug naar normaal.
// data[0]/[1] masker, data[2] frames, data[3] sterkte
// ---------------------------------------------------------------------------
static void AnimTask_FuZenithSky_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    u32 mask = (u16)d[0] | ((u32)(u16)d[1] << 16);
    s32 t = min(d[2], FUZENITH_RISE), half = FUZENITH_RISE / 2;
    s32 r, g, b;

    if (t < half) // violette nacht -> oranje
    {
        r = 5 + (28 - 5) * t / half;
        g = 3 + (13 - 3) * t / half;
        b = 13 + (6 - 13) * t / half;
    }
    else // oranje -> bijna wit
    {
        r = 28 + (31 - 28) * (t - half) / half;
        g = 13 + (30 - 13) * (t - half) / half;
        b = 6 + (20 - 6) * (t - half) / half;
    }
    if (sFuZenithState == FUZENITH_SET)
        d[3]--;
    else if (d[2] < 11)
        d[3] = d[2];
    else
        d[3] = 10;
    BlendPalettes(mask, d[3], RGB(r, g, b));
    d[2]++;
    if (sFuZenithState == FUZENITH_SET && d[3] <= 0)
        DestroyAnimVisualTask(taskId);
}

void AnimTask_FuZenithSky(u8 taskId)
{
    u32 mask = UnpackSelectedBattlePalettes(F_PAL_BG);

    gTasks[taskId].data[0] = mask;
    gTasks[taskId].data[1] = mask >> 16;
    gTasks[taskId].func = AnimTask_FuZenithSky_Step;
}

// ---------------------------------------------------------------------------
// Vonk: data[0..1] positie (1/16 px), data[2..3] snelheid
// ---------------------------------------------------------------------------
static void SpriteCB_FuZenithSpark(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

// ---------------------------------------------------------------------------
// Zon: kwartboog van de horizon (kant van de gebruiker) naar recht boven het doelwit.
// data[0] frames, data[1] richting, data[2] laatste toestand
// ---------------------------------------------------------------------------
static void SpriteCB_FuZenithSun(struct Sprite *sprite)
{
    if (sFuZenithState == FUZENITH_SET)
    {
        // omhoog uit beeld
        sprite->y2 -= 3;
        if (sprite->y + sprite->y2 < -32)
            DestroyAnimSprite(sprite);
        return;
    }
    if (sprite->data[0] <= FUZENITH_RISE)
    {
        s32 t = sprite->data[0]++;
        s32 angle = 64 * t * (2 * FUZENITH_RISE - t) / (FUZENITH_RISE * FUZENITH_RISE); // snel op, traag naar het zenit

        sprite->x = FuZenith_TargetX() - sprite->data[1] * Cos(angle, 104);
        sprite->y = FUZENITH_HORIZON - Sin(angle, FUZENITH_HORIZON - FUZENITH_TOP);
        if (t % 5 == 2)
        {
            struct Sprite *s = FuZenith_CreateSprite(&sFuZenithSparkTemplate, sprite->x - 12 + Random() % 24, sprite->y + Random() % 20,
                                                     FuZenith_Sub(FALSE, 2), (t / 5) & 1);
            if (s != NULL)
            {
                s->data[3] = 10;
                s->callback = SpriteCB_FuZenithSpark;
            }
        }
        if (t == FUZENITH_RISE - 12)
            sprite->subpriority = FuZenith_Sub(TRUE, 1);
    }
    if (sFuZenithState != sprite->data[2])
    {
        sprite->data[2] = sFuZenithState;
        StartSpriteAnim(sprite, 1);
    }
}

void AnimTask_FuZenithSun(u8 taskId)
{
    struct Sprite *s = FuZenith_CreateSprite(&sFuZenithSunTemplate, -64, FUZENITH_HORIZON, FuZenith_Sub(FALSE, 0), 0);

    if (s != NULL)
    {
        s->data[1] = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) <= FuZenith_TargetX() ? 1 : -1;
        s->callback = SpriteCB_FuZenithSun;
    }
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Lichtkolom (achter het doelwit), strepen (ervoor) en de lichtplek op de grond.
// data[0] anim bij het doven, data[1] dooft al, data[2] trilt, data[3] frames
// ---------------------------------------------------------------------------
static void SpriteCB_FuZenithBeam(struct Sprite *sprite)
{
    if (sprite->data[1])
    {
        if (sprite->animEnded)
            DestroyAnimSprite(sprite);
        return;
    }
    if (sprite->data[2])
        sprite->x2 = (++sprite->data[3] & 2) ? 1 : -1;
    if (sFuZenithState == FUZENITH_SET)
    {
        sprite->data[1] = TRUE;
        StartSpriteAnim(sprite, sprite->data[0]);
    }
}

void AnimTask_FuZenithBeam(u8 taskId)
{
    s16 x = FuZenith_TargetX(), foot = FuZenith_TargetFoot();
    struct Sprite *s;
    s32 i;

    for (i = 0; i < 4; i++)
    {
        bool32 front = i >= 2;

        s = FuZenith_CreateSprite(&sFuZenithBeamTemplate, x, foot - 32 - 64 * (i & 1), FuZenith_Sub(front, front ? 2 : 0), front ? 2 : 0);
        if (s == NULL)
            continue;
        s->data[0] = front ? 3 : 1;
        s->data[2] = front;
        s->callback = SpriteCB_FuZenithBeam;
    }
    s = FuZenith_CreateSprite(&sFuZenithPoolTemplate, x, foot, FuZenith_Sub(FALSE, 1), 0);
    if (s != NULL)
    {
        s->data[0] = 1;
        s->callback = SpriteCB_FuZenithBeam;
    }
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Vonken die van de grond opspatten zolang het licht valt. arg0: aantal (1 per 2 frames)
// ---------------------------------------------------------------------------
static void AnimTask_FuZenithSparks_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    struct Sprite *s;
    s32 side;

    if (d[1]++ & 1)
        return;
    if (d[0]-- <= 0)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    side = (d[0] & 1) ? 1 : -1;
    s = FuZenith_CreateSprite(&sFuZenithSparkTemplate, FuZenith_TargetX() + side * (10 + Random() % 22), FuZenith_TargetFoot() - Random() % 12,
                              FuZenith_Sub(TRUE, 0), (d[0] >> 1) & 1);
    if (s != NULL)
    {
        s->data[2] = side * (6 + Random() % 14);
        s->data[3] = -(20 + Random() % 20);
        s->callback = SpriteCB_FuZenithSpark;
    }
}

void AnimTask_FuZenithSparks(u8 taskId)
{
    gTasks[taskId].data[0] = gBattleAnimArgs[0];
    gTasks[taskId].func = AnimTask_FuZenithSparks_Step;
}
