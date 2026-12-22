// FU: eigen animatie-onderdelen voor Sauna Session (signature Yetitowel): hete stenen, een opgietlepel en stoom.
// Script in data/battle_anim_scripts_fu_sauna_session.s; sprites uit docs/concept/moves/sauna_session/maak_sprites.py.
// Alle battlers blijven op hun plek (docs/lessen/CODE.md). Rekent alleen met de gebruiker: trysetrest zet
// gBattlerTarget op de gebruiker zelf.
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_sauna_session.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// ongebruikte tag: leent alleen een paletplek, de engine geeft hem aan het eind vrij
#define FUS_PAL ANIM_TAG_ORANGE
#define FUS_STONES_MAX_Y 94 // stapel blijft boven het tekstvak

// 1 contour, 2-4 steen, 5-6 gloed, 7-9 hout, 10-11 water, 12-15 stoom
static const u16 sFuSaunaColors[] =
{
    RGB(5, 4, 5), RGB(10, 9, 10), RGB(15, 14, 15), RGB(21, 20, 20), RGB(7, 5, 6), RGB(8, 7, 8),
    RGB(14, 8, 4), RGB(22, 14, 7), RGB(28, 21, 12), RGB(11, 19, 28), RGB(25, 29, 31),
    RGB(21, 22, 24), RGB(26, 27, 28), RGB(29, 30, 30), RGB_WHITE,
};
// kleuren 2-6 als de stenen gloeien
static const u16 sFuSaunaHotColors[] = { RGB(20, 6, 3), RGB(24, 12, 7), RGB(29, 21, 14), RGB(31, 26, 8), RGB(31, 14, 2) };

static const u32 sFuSaunaStonesGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_sauna_stones.png", ".4bpp");
static const u32 sFuSaunaLadleGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_sauna_ladle.png", ".4bpp");
static const u32 sFuSaunaSteamGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_sauna_steam.png", ".4bpp");
static const u32 sFuSaunaDropGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_sauna_drop.png", ".4bpp");

static const struct SpriteFrameImage sFuSaunaStonesImages[] = { overworld_frame(sFuSaunaStonesGfx, 8, 4, 0) };
static const struct SpriteFrameImage sFuSaunaLadleImages[] = { overworld_frame(sFuSaunaLadleGfx, 4, 4, 0) };
static const struct SpriteFrameImage sFuSaunaSteamImages[] =
{
    overworld_frame(sFuSaunaSteamGfx, 4, 4, 0), overworld_frame(sFuSaunaSteamGfx, 4, 4, 1),
    overworld_frame(sFuSaunaSteamGfx, 4, 4, 2), overworld_frame(sFuSaunaSteamGfx, 4, 4, 3),
};
static const struct SpriteFrameImage sFuSaunaDropImages[] =
{
    overworld_frame(sFuSaunaDropGfx, 1, 1, 0), overworld_frame(sFuSaunaDropGfx, 1, 1, 1),
};

static const union AnimCmd sAnim_FuSaunaStill[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuSaunaSplash[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuSaunaStill[] = { sAnim_FuSaunaStill, sAnim_FuSaunaSplash };
static const union AnimCmd sAnim_FuSaunaSteam[] =
{
    ANIMCMD_FRAME(0, 5), ANIMCMD_FRAME(1, 8), ANIMCMD_FRAME(2, 22), ANIMCMD_FRAME(3, 9), ANIMCMD_END,
};
static const union AnimCmd sAnim_FuSaunaSteamFlip[] =
{
    ANIMCMD_FRAME(0, 5, .hFlip = TRUE), ANIMCMD_FRAME(1, 8, .hFlip = TRUE),
    ANIMCMD_FRAME(2, 22, .hFlip = TRUE), ANIMCMD_FRAME(3, 9, .hFlip = TRUE), ANIMCMD_END,
};
static const union AnimCmd *const sAnims_FuSaunaSteam[] = { sAnim_FuSaunaSteam, sAnim_FuSaunaSteamFlip };

static void SpriteCB_FuSaunaDummy(struct Sprite *sprite)
{
}

#define FUS_TEMPLATE(oamData, animTable, imageTable)    \
{                                                       \
    .tileTag = TAG_NONE,                                \
    .paletteTag = FUS_PAL,                              \
    .oam = &oamData,                                    \
    .anims = animTable,                                 \
    .images = imageTable,                               \
    .affineAnims = gDummySpriteAffineAnimTable,         \
    .callback = SpriteCB_FuSaunaDummy,                  \
}

static const struct SpriteTemplate sFuSaunaStonesTemplate = FUS_TEMPLATE(gOamData_AffineOff_ObjNormal_64x32, sAnims_FuSaunaStill, sFuSaunaStonesImages);
static const struct SpriteTemplate sFuSaunaLadleTemplate = FUS_TEMPLATE(gOamData_AffineDouble_ObjNormal_32x32, sAnims_FuSaunaStill, sFuSaunaLadleImages);
static const struct SpriteTemplate sFuSaunaSteamTemplate = FUS_TEMPLATE(gOamData_AffineOff_ObjNormal_32x32, sAnims_FuSaunaSteam, sFuSaunaSteamImages);
static const struct SpriteTemplate sFuSaunaDropTemplate = FUS_TEMPLATE(gOamData_AffineOff_ObjNormal_8x8, sAnims_FuSaunaStill, sFuSaunaDropImages);

static void FuSauna_SetColor(u32 slot, u32 index, u16 color)
{
    gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + index] = color;
    gPlttBufferFaded[OBJ_PLTT_ID(slot) + index] = color;
}

void AnimTask_FuSaunaLoadPal(u8 taskId)
{
    u32 i, slot;

    if (TryLoadPal(FUS_PAL))
    {
        slot = IndexOfSpritePaletteTag(FUS_PAL);
        if (slot != 0xFF)
        {
            for (i = 0; i < ARRAY_COUNT(sFuSaunaColors); i++)
                FuSauna_SetColor(slot, 1 + i, sFuSaunaColors[i]);
        }
    }
    DestroyAnimVisualTask(taskId);
}

// Paletten langzaam warm kleuren, vasthouden en terug (zonder de globale palette fade).
// arg0 selector (F_PAL_*; 0 = alle Pokémon op het veld), arg1 sterkte, arg2 frames per stap, arg3 vasthouden, arg4 kleur
void AnimTask_FuSaunaWarm(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    u32 mask;

    if (d[0] == 0)
    {
        mask = UnpackSelectedBattlePalettes(gBattleAnimArgs[0]);
        if (gBattleAnimArgs[0] == 0)
        {
            for (u32 battler = 0; battler < gBattlersCount; battler++)
            {
                if (IsBattlerSpriteVisible(battler))
                    mask |= 1u << (16 + battler);
            }
        }
        d[1] = mask & 0xFFFF;
        d[2] = mask >> 16;
        d[3] = gBattleAnimArgs[1];
        d[4] = gBattleAnimArgs[2];
        d[5] = gBattleAnimArgs[3];
        d[6] = gBattleAnimArgs[4];
        d[0] = 1;
    }
    if (d[0] == 2 && d[5] > 0)
    {
        d[5]--;
        return;
    }
    if (++d[7] < d[4])
        return;
    d[7] = 0;
    d[8] += (d[0] == 1) ? 1 : -1;
    mask = (u16)d[1] | ((u32)(u16)d[2] << 16);
    BlendPalettes(mask, d[8], (u16)d[6]);
    if (d[0] == 1 && d[8] >= d[3])
        d[0] = 2;
    else if (d[0] == 2 && d[8] <= 0)
        DestroyAnimVisualTask(taskId);
}

// de stenen liggen vóór de gebruiker, aan de kant van het veld
static s32 FuSauna_Side(void)
{
    return IsOnPlayerSide(gBattleAnimAttacker) ? 1 : -1;
}

static void FuSauna_StonesPos(s16 *x, s16 *y)
{
    *x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) + FuSauna_Side() * 32;
    *y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y) + 20;
    if (*y > FUS_STONES_MAX_Y)
        *y = FUS_STONES_MAX_Y;
}

// layer 0 (voorste) t/m 3, altijd vóór de battlers
static struct Sprite *FuSauna_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 layer, u8 anim)
{
    u8 spriteId = CreateSpriteUnchecked(template, x, y, 1 + layer);
    struct Sprite *s;

    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    s = &gSprites[spriteId];
    s->oam.priority = 2;
    if (anim != 0)
        StartSpriteAnim(s, anim);
    return s;
}

// data[0] tijd, [1] levensduur, [2] hoogte, [3] snelheid (1/16 px), [4] aantal keer geland
static void SpriteCB_FuSaunaStones(struct Sprite *sprite)
{
    s16 *d = sprite->data;

    d[0]++;
    if (d[4] < 2)
    {
        d[3] += 10;
        d[2] += d[3];
        if (d[2] >= 0)
        {
            d[2] = 0;
            d[3] = -d[3] / 4;
            d[4]++;
        }
        sprite->y2 = d[2] >> 4;
    }
    if (d[0] > d[1] - 10)
        sprite->invisible = d[0] & 1;
    if (d[0] >= d[1])
        DestroyAnimSprite(sprite);
}

// arg0: hoelang de stapel blijft liggen
void AnimTask_FuSaunaStones(u8 taskId)
{
    s16 x, y;
    struct Sprite *s;

    FuSauna_StonesPos(&x, &y);
    s = FuSauna_CreateSprite(&sFuSaunaStonesTemplate, x, y, 3, 0);
    if (s != NULL)
    {
        s->data[1] = gBattleAnimArgs[0];
        s->data[2] = -(y + 16) * 16; // valt van boven het scherm
        s->data[3] = 64;
        s->y2 = s->data[2] >> 4;
        s->callback = SpriteCB_FuSaunaStones;
    }
    DestroyAnimVisualTask(taskId);
}

// Stenen gaan gloeien (arg0 = 1) of koelen af (0): kleuren 2-6 in 16 stappen, om het frame
void AnimTask_FuSaunaHeat(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    u32 i, slot = IndexOfSpritePaletteTag(FUS_PAL);
    s32 t;

    if (d[0] == 0)
        d[1] = gBattleAnimArgs[0];
    d[0]++;
    t = d[0] / 2;
    if (d[1] == 0)
        t = 16 - t;
    if (slot != 0xFF)
    {
        for (i = 0; i < ARRAY_COUNT(sFuSaunaHotColors); i++)
        {
            u32 a = sFuSaunaColors[1 + i], b = sFuSaunaHotColors[i];
            s32 r = GET_R(a) + ((s32)GET_R(b) - (s32)GET_R(a)) * t / 16;
            s32 g = GET_G(a) + ((s32)GET_G(b) - (s32)GET_G(a)) * t / 16;
            s32 bl = GET_B(a) + ((s32)GET_B(b) - (s32)GET_B(a)) * t / 16;
            FuSauna_SetColor(slot, 2 + i, RGB(r, g, bl));
        }
    }
    if (d[0] >= 32)
        DestroyAnimVisualTask(taskId);
}

// data[0..1] positie (1/16 px), [2..3] snelheid, [4] resterende frames
static void SpriteCB_FuSaunaDrop(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[3] += 5;
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (--sprite->data[4] <= 0)
        DestroyAnimSprite(sprite);
}

#define FUS_LADLE_IN   14
#define FUS_LADLE_TIP  10
#define FUS_LADLE_POUR 18
#define FUS_LADLE_OUT  10

// data[0] tijd, [1] zijde, [2] doel-x, [3] doel-y
static void SpriteCB_FuSaunaLadle(struct Sprite *sprite)
{
    s16 *d = sprite->data;
    s32 t = d[0]++, angle = 0, shift = 0;

    if (t < FUS_LADLE_IN)
        shift = FUS_LADLE_IN - t;
    else if (t < FUS_LADLE_IN + FUS_LADLE_TIP)
        angle = (t - FUS_LADLE_IN) * 55 / FUS_LADLE_TIP;
    else
        angle = 55;
    if (t >= FUS_LADLE_IN + FUS_LADLE_TIP + FUS_LADLE_POUR)
        sprite->invisible = t & 1;

    // komt van de kant van de gebruiker
    sprite->x = d[2] - d[1] * shift * 3;
    sprite->y = d[3] - shift;
    TrySetSpriteRotScale(sprite, FALSE, d[1] * 0x100, 0x100, (u16)(-d[1] * angle * 65536 / 360));

    if (t >= FUS_LADLE_IN + 5 && t < FUS_LADLE_IN + FUS_LADLE_TIP + FUS_LADLE_POUR - 4 && (t & 1))
    {
        struct Sprite *drop = FuSauna_CreateSprite(&sFuSaunaDropTemplate, d[2] + d[1] * (9 + Random() % 5), d[3] + 10, 1, 0);
        if (drop != NULL)
        {
            drop->data[2] = d[1] * (Random() % 8);
            drop->data[3] = 10;
            drop->data[4] = 11;
            drop->callback = SpriteCB_FuSaunaDrop;
        }
    }
    if (t >= FUS_LADLE_IN + FUS_LADLE_TIP + FUS_LADLE_POUR + FUS_LADLE_OUT)
        DestroyAnimSprite(sprite);
}

void AnimTask_FuSaunaLadle(u8 taskId)
{
    s16 x, y;
    s32 side = FuSauna_Side();
    struct Sprite *s;

    FuSauna_StonesPos(&x, &y);
    s = FuSauna_CreateSprite(&sFuSaunaLadleTemplate, x, y, 0, 0);
    if (s != NULL)
    {
        s->data[1] = side;
        s->data[2] = x - side * 11; // de kom hangt boven het midden van de stapel
        s->data[3] = y - 38;
        s->callback = SpriteCB_FuSaunaLadle;
        SpriteCB_FuSaunaLadle(s);
    }
    DestroyAnimVisualTask(taskId);
}

// Wolk: data[0..1] positie (1/16 px), [2..3] snelheid
static void SpriteCB_FuSaunaPuff(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[2] -= sprite->data[2] / 24;
    sprite->data[3] -= sprite->data[3] / 24;
    sprite->x2 = (sprite->data[0] >> 4) + Sin((sprite->data[4] += 4) & 0xFF, 2);
    sprite->y2 = sprite->data[1] >> 4;
    if (sprite->animEnded || sprite->x + sprite->x2 < -16 || sprite->x + sprite->x2 > DISPLAY_WIDTH + 16)
        DestroyAnimSprite(sprite);
}

// Stoom uit de stenen: arg0 aantal wolken, arg1 frames ertussen, arg2 snelheid (1/16 px), arg3 1 = sissende stoot recht omhoog,
// 0 = verspreidt zich over het hele veld
void AnimTask_FuSaunaSteam(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    s16 x, y;
    s32 speed;
    u32 angle;
    struct Sprite *s;

    if (d[0] == 0)
    {
        d[0] = 1;
        d[1] = gBattleAnimArgs[0];
        d[2] = gBattleAnimArgs[1];
        d[3] = gBattleAnimArgs[2];
        d[4] = gBattleAnimArgs[3];
        d[5] = d[2];
    }
    if (++d[5] < d[2])
        return;
    d[5] = 0;
    FuSauna_StonesPos(&x, &y);
    if (d[4])
        angle = 64 + (s32)(Random() % 41) - 20;
    else // waaier over het veld, om en om vlak en steil
        angle = 64 + (((d[6] * 5) % 9) - 4) * 13 - FuSauna_Side() * 12;
    speed = d[3] - Random() % (d[3] / 4 + 1);
    s = FuSauna_CreateSprite(&sFuSaunaSteamTemplate, x + (s32)(Random() % 17) - 8, y - 8, d[6] % 3, d[6] & 1);
    if (s != NULL)
    {
        s->data[2] = Cos(angle & 0xFF, speed);
        s->data[3] = -Sin(angle & 0xFF, speed) * (IsOnPlayerSide(gBattleAnimAttacker) || d[4] ? 2 : 1) / 2;
        if (!d[4] && !IsOnPlayerSide(gBattleAnimAttacker) && (d[6] & 1))
            s->data[3] = -s->data[3]; // van de overkant ook naar beneden, over de speler heen
        s->data[4] = Random() & 0xFF;
        s->callback = SpriteCB_FuSaunaPuff;
    }
    if (++d[6] >= d[1])
        DestroyAnimVisualTask(taskId);
}
