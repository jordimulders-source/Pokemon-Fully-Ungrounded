// FU: eigen animatie-onderdelen voor Time Stop (signature van de Grainglass-lijn): een klok waarvan de
// wijzers stilvallen, zand dat in de lucht blijft hangen en een wereld die grijs wordt. De klappen blijven in
// de stilstaande tijd hangen en komen pas aan als de klok breekt. Script in
// data/battle_anim_scripts_fu_time_stop.s. Beide battlers blijven op hun plek (docs/lessen/CODE.md).
// De frames staan in graphics/battle_anims/sprites/fu_time_*.png (getekend door
// docs/concept/moves/time_stop/maak_gfx.py).
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_time_stop.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Geen nieuwe tag: deze ongebruikte tag leent alleen zijn paletplek (de engine geeft die aan het eind weer vrij).
#define FUTIME_PAL_TAG ANIM_TAG_GLASS

// deeltjes die lager komen verdwijnen (anders vallen ze over het tekstvak)
#define FUTIME_MAX_Y 104

enum
{
    FUTIME_RUN,     // de tijd loopt
    FUTIME_FROZEN,  // alles hangt stil
    FUTIME_CRACK,   // klok gebarsten, nog steeds stil
    FUTIME_RELEASE, // klok breekt, de tijd loopt weer
};

static EWRAM_DATA u8 sFuTimeState = 0;

static const u16 sFuTimePal[16] =
{
    RGB(0, 31, 0),
    RGB(9, 5, 3), RGB(18, 11, 3), RGB(26, 18, 5), RGB(31, 27, 13),  // goud
    RGB(22, 21, 23), RGB(29, 29, 27), RGB(5, 5, 11),                // wijzerplaat en wijzers
    RGB(21, 14, 6), RGB(28, 21, 9), RGB(31, 28, 17),                // zand
    RGB(9, 18, 27), RGB(18, 26, 31), RGB_WHITE,                     // glas
    RGB(14, 12, 14), RGB(25, 25, 25),
};

static const u32 sFuTimeClockGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_time_clock.png", ".4bpp");
static const u32 sFuTimeShardGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_time_shard.png", ".4bpp");
static const u32 sFuTimeSandGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_time_sand.png", ".4bpp");

// alleen het huidige frame staat per sprite in VRAM (tileTag TAG_NONE + .images)
static const struct SpriteFrameImage sFuTimeClockImages[] =
{
    overworld_frame(sFuTimeClockGfx, 8, 8, 0), overworld_frame(sFuTimeClockGfx, 8, 8, 1),
    overworld_frame(sFuTimeClockGfx, 8, 8, 2), overworld_frame(sFuTimeClockGfx, 8, 8, 3),
    overworld_frame(sFuTimeClockGfx, 8, 8, 4), overworld_frame(sFuTimeClockGfx, 8, 8, 5),
    overworld_frame(sFuTimeClockGfx, 8, 8, 6), overworld_frame(sFuTimeClockGfx, 8, 8, 7),
    overworld_frame(sFuTimeClockGfx, 8, 8, 8), overworld_frame(sFuTimeClockGfx, 8, 8, 9),
    overworld_frame(sFuTimeClockGfx, 8, 8, 10), overworld_frame(sFuTimeClockGfx, 8, 8, 11),
    overworld_frame(sFuTimeClockGfx, 8, 8, 12),
};
static const struct SpriteFrameImage sFuTimeShardImages[] =
{
    overworld_frame(sFuTimeShardGfx, 2, 2, 0), overworld_frame(sFuTimeShardGfx, 2, 2, 1),
    overworld_frame(sFuTimeShardGfx, 2, 2, 2), overworld_frame(sFuTimeShardGfx, 2, 2, 3),
    overworld_frame(sFuTimeShardGfx, 2, 2, 4), overworld_frame(sFuTimeShardGfx, 2, 2, 5),
    overworld_frame(sFuTimeShardGfx, 2, 2, 6),
};
static const struct SpriteFrameImage sFuTimeSandImages[] =
{
    overworld_frame(sFuTimeSandGfx, 1, 1, 0), overworld_frame(sFuTimeSandGfx, 1, 1, 1),
    overworld_frame(sFuTimeSandGfx, 1, 1, 2),
};

// Eén ronde op volle snelheid, een tweede die steeds trager wordt; valt na 52 frames stil op twaalf uur.
static const union AnimCmd sAnim_FuTimeClockTick[] =
{
    ANIMCMD_FRAME(0, 1), ANIMCMD_FRAME(1, 1), ANIMCMD_FRAME(2, 1), ANIMCMD_FRAME(3, 1),
    ANIMCMD_FRAME(4, 1), ANIMCMD_FRAME(5, 1), ANIMCMD_FRAME(6, 1), ANIMCMD_FRAME(7, 1),
    ANIMCMD_FRAME(8, 1), ANIMCMD_FRAME(9, 1), ANIMCMD_FRAME(10, 1), ANIMCMD_FRAME(11, 1),
    ANIMCMD_FRAME(0, 2), ANIMCMD_FRAME(1, 2), ANIMCMD_FRAME(2, 2), ANIMCMD_FRAME(3, 2),
    ANIMCMD_FRAME(4, 2), ANIMCMD_FRAME(5, 2), ANIMCMD_FRAME(6, 3), ANIMCMD_FRAME(7, 3),
    ANIMCMD_FRAME(8, 4), ANIMCMD_FRAME(9, 5), ANIMCMD_FRAME(10, 6), ANIMCMD_FRAME(11, 7),
    ANIMCMD_FRAME(0, 1),
    ANIMCMD_END,
};
static const union AnimCmd sAnim_FuTimeClockCrack[] = { ANIMCMD_FRAME(12, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuTimeClock[] = { sAnim_FuTimeClockTick, sAnim_FuTimeClockCrack };

static const union AnimCmd sAnim_FuTimeHitHang[] = { ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 3), ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuTimeHitLand[] = { ANIMCMD_FRAME(1, 5), ANIMCMD_FRAME(2, 5), ANIMCMD_END };
static const union AnimCmd sAnim_FuTimeShard0[] = { ANIMCMD_FRAME(3, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuTimeShard1[] = { ANIMCMD_FRAME(4, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuTimeShard2[] = { ANIMCMD_FRAME(5, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuTimeShard3[] = { ANIMCMD_FRAME(6, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuTimeShard[] =
{
    sAnim_FuTimeHitHang, sAnim_FuTimeHitLand,
    sAnim_FuTimeShard0, sAnim_FuTimeShard1, sAnim_FuTimeShard2, sAnim_FuTimeShard3,
};
enum { FUTIME_ANIM_HANG, FUTIME_ANIM_LAND, FUTIME_ANIM_SHARD };

static const union AnimCmd sAnim_FuTimeSand0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuTimeSand1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuTimeSand2[] = { ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuTimeSand[] = { sAnim_FuTimeSand0, sAnim_FuTimeSand1, sAnim_FuTimeSand2 };

static void SpriteCB_FuTimeDummy(struct Sprite *sprite)
{
}

static const struct SpriteTemplate sFuTimeClockTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUTIME_PAL_TAG,
    .oam = &gOamData_AffineOff_ObjNormal_64x64,
    .anims = sAnims_FuTimeClock,
    .images = sFuTimeClockImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuTimeDummy,
};
static const struct SpriteTemplate sFuTimeShardTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUTIME_PAL_TAG,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuTimeShard,
    .images = sFuTimeShardImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuTimeDummy,
};
static const struct SpriteTemplate sFuTimeSandTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUTIME_PAL_TAG,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = sAnims_FuTimeSand,
    .images = sFuTimeSandImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuTimeDummy,
};

// subpriority vóór gebruiker en doelwit; layer 0 = voorste
static u8 FuTime_Sub(u32 layer)
{
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 sub = (sa < st ? sa : st);

    sub = sub > 6 ? sub - 4 : 2;
    return sub + layer;
}

// Partikel aanmaken; telt mee voor waitforvisualfinish (opruimen met DestroyAnimSprite).
static struct Sprite *FuTime_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u32 layer, u8 anim)
{
    u8 spriteId = CreateSpriteUnchecked(template, x, y, FuTime_Sub(layer));
    struct Sprite *s;
    s32 i;

    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    s = &gSprites[spriteId];
    s->oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    for (i = 0; i < 8; i++)
        s->data[i] = 0;
    StartSpriteAnim(s, anim);
    return s;
}

// ---------------------------------------------------------------------------
// Palet laden en kleuren, de tijd laten lopen. Als eerste aanroepen.
// ---------------------------------------------------------------------------
void AnimTask_FuTimeInit(u8 taskId)
{
    u8 slot;

    sFuTimeState = FUTIME_RUN;
    if (TryLoadPal(FUTIME_PAL_TAG) && (slot = IndexOfSpritePaletteTag(FUTIME_PAL_TAG)) != 0xFF)
        LoadPalette(sFuTimePal, OBJ_PLTT_ID(slot), sizeof(sFuTimePal));
    DestroyAnimVisualTask(taskId);
}

// arg0: nieuwe toestand (1 stil, 2 gebarsten, 3 de tijd loopt weer)
void AnimTask_FuTimeSetState(u8 taskId)
{
    sFuTimeState = gBattleAnimArgs[0];
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Scherven: data[0..1] positie (1/16 px), data[2..3] snelheid, data[5] resterende frames
// ---------------------------------------------------------------------------
static void SpriteCB_FuTimeShard(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[3] += 3;
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (--sprite->data[5] < 8)
        sprite->invisible = sprite->data[5] & 1;
    if (sprite->data[5] <= 0 || sprite->y + sprite->y2 > FUTIME_MAX_Y)
        DestroyAnimSprite(sprite);
}

// ---------------------------------------------------------------------------
// Klok boven het midden van het veld (net naast het doelwit): valt in beeld, tikt, valt stil, barst en breekt in scherven.
// data[0] frames, data[1] laatste toestand
// ---------------------------------------------------------------------------
#define FUTIME_SHARDS 12
static void SpriteCB_FuTimeClock(struct Sprite *sprite)
{
    s32 i;

    if (sprite->data[0] < 8)
    {
        s32 rest = 8 - ++sprite->data[0];
        sprite->y2 = -(rest * rest * 3) / 2;
    }
    if (sFuTimeState == FUTIME_CRACK && sprite->data[1] != FUTIME_CRACK)
    {
        sprite->data[1] = FUTIME_CRACK;
        StartSpriteAnim(sprite, 1);
    }
    if (sFuTimeState != FUTIME_RELEASE)
        return;
    for (i = 0; i < FUTIME_SHARDS; i++)
    {
        s32 angle = i * 256 / FUTIME_SHARDS + Random() % 12;
        struct Sprite *s = FuTime_CreateSprite(&sFuTimeShardTemplate, sprite->x + Cos(angle, 16), sprite->y + Sin(angle, 16),
                                               1, FUTIME_ANIM_SHARD + i % 4);
        if (s == NULL)
            break;
        s->data[2] = Cos(angle, 34 + Random() % 16);
        s->data[3] = Sin(angle, 30) - 16;
        s->data[5] = 26;
        s->hFlip = (i / 4) & 1;
        s->callback = SpriteCB_FuTimeShard;
    }
    DestroyAnimSprite(sprite);
}

void AnimTask_FuTimeClock(u8 taskId)
{
    s16 x = (GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) + GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2)) / 2 - 10;
    s16 y = (GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) + GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET)) / 2 - 30;
    struct Sprite *s = FuTime_CreateSprite(&sFuTimeClockTemplate, x, y < 34 ? 34 : y, 2, 0);

    if (s != NULL)
    {
        s->y2 = -96;
        s->callback = SpriteCB_FuTimeClock;
    }
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Zand over het hele veld; blijft hangen zolang de tijd stilstaat en valt daarna in één keer neer.
// korrel: data[0] y (1/16 px), data[1] snelheid. taak: arg0 aantal korrels (1 per frame)
// ---------------------------------------------------------------------------
static void SpriteCB_FuTimeSand(struct Sprite *sprite)
{
    if (sFuTimeState == FUTIME_FROZEN || sFuTimeState == FUTIME_CRACK)
        return;
    if (sFuTimeState == FUTIME_RELEASE)
        sprite->data[1] += 8;
    sprite->data[0] += sprite->data[1];
    sprite->y2 = sprite->data[0] >> 4;
    if (sprite->y + sprite->y2 > FUTIME_MAX_Y)
    {
        if (sFuTimeState == FUTIME_RELEASE)
        {
            DestroyAnimSprite(sprite);
            return;
        }
        sprite->data[0] = -(sprite->y + 4) << 4;
        sprite->y2 = -(sprite->y + 4);
        sprite->x = 4 + Random() % 232;
    }
}

static void AnimTask_FuTimeSand_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    struct Sprite *s;

    if (d[0]-- <= 0 || sFuTimeState != FUTIME_RUN)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    s = FuTime_CreateSprite(&sFuTimeSandTemplate, 4 + Random() % 232, Random() % 56, 3, Random() % 3);
    if (s != NULL)
    {
        s->data[1] = 20 + Random() % 20;
        s->callback = SpriteCB_FuTimeSand;
    }
}

void AnimTask_FuTimeSand(u8 taskId)
{
    gTasks[taskId].data[0] = gBattleAnimArgs[0];
    gTasks[taskId].func = AnimTask_FuTimeSand_Step;
}

// ---------------------------------------------------------------------------
// Klap die in de stilstaande tijd blijft hangen en pas aankomt als de tijd weer loopt.
// arg0/arg1: plek t.o.v. het doelwit
// ---------------------------------------------------------------------------
static void SpriteCB_FuTimeHit(struct Sprite *sprite)
{
    if (sprite->data[0] == 0)
    {
        if (sFuTimeState == FUTIME_RELEASE)
        {
            sprite->data[0] = 1;
            StartSpriteAnim(sprite, FUTIME_ANIM_LAND);
        }
    }
    else if (sprite->animEnded)
    {
        DestroyAnimSprite(sprite);
    }
}

void AnimTask_FuTimeHit(u8 taskId)
{
    s16 x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + gBattleAnimArgs[0];
    s16 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[1];
    // niet over het tekstvak
    struct Sprite *s = FuTime_CreateSprite(&sFuTimeShardTemplate, x, min(y, FUTIME_MAX_Y), 0, FUTIME_ANIM_HANG);

    if (s != NULL)
        s->callback = SpriteCB_FuTimeHit;
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Wereld grijs maken of weer kleur geven, met een witte puls die uitdooft.
// arg0 paletten (F_PAL_*), arg1 begin (0 kleur - 16 grijs), arg2 eind, arg3 stap, arg4 witte puls (0-16)
// task data: 0/1 masker, 2 nu, 3 eind, 4 stap, 5 wit
// ---------------------------------------------------------------------------
static void AnimTask_FuTimeGray_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    u32 mask = (u16)d[0] | ((u32)(u16)d[1] << 16);
    s32 p, i;

    for (p = 0; p < 32; p++)
    {
        if (!(mask & (1u << p)))
            continue;
        for (i = p * 16; i < p * 16 + 16; i++)
        {
            u16 c = gPlttBufferUnfaded[i];
            s32 r = GET_R(c), g = GET_G(c), b = GET_B(c);
            s32 gray = (r * 77 + g * 151 + b * 28) * 13 >> 12; // iets donkerder dan de kleur zelf

            r += ((gray - r) * d[2]) / 16;
            g += ((gray - g) * d[2]) / 16;
            b += ((gray - b) * d[2]) / 16;
            r += ((31 - r) * d[5]) / 16;
            g += ((31 - g) * d[5]) / 16;
            b += ((31 - b) * d[5]) / 16;
            gPlttBufferFaded[i] = RGB(r, g, b);
        }
    }
    if (d[2] == d[3] && d[5] == 0)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    if (d[2] < d[3])
        d[2] = min(d[2] + d[4], d[3]);
    else
        d[2] = max(d[2] - d[4], d[3]);
    d[5] = max(d[5] - 2, 0);
}

void AnimTask_FuTimeGray(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    u32 mask = UnpackSelectedBattlePalettes(gBattleAnimArgs[0]);

    d[0] = mask;
    d[1] = mask >> 16;
    d[2] = gBattleAnimArgs[1];
    d[3] = gBattleAnimArgs[2];
    d[4] = gBattleAnimArgs[3] > 0 ? gBattleAnimArgs[3] : 1;
    d[5] = gBattleAnimArgs[4];
    gTasks[taskId].func = AnimTask_FuTimeGray_Step;
    AnimTask_FuTimeGray_Step(taskId);
}
