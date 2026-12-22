// FU: eigen animatie-onderdelen voor Bartitsu (signature Mr. Prime): vechten met de wandelstok.
// Script in data/battle_anim_scripts_fu_bartitsu.s; stok uit docs/concept/moves/bartitsu/maak_sprites.py.
// Beide battlers blijven op hun plek (docs/lessen/CODE.md); alleen het geraakte doelwit schudt kort.
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_bartitsu.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// ongebruikte tag: leent alleen een paletplek, de engine geeft hem aan het eind vrij
#define FUBA_PAL ANIM_TAG_ORANGE
#define FUBA_MAX_Y 84

// 1 contour, 2-4 stok, 5 wit, 6-8 zilver
static const u16 sFuBartitsuColors[] =
{
    RGB(2, 2, 3), RGB(5, 5, 7), RGB(8, 9, 12), RGB(16, 15, 18), RGB_WHITE,
    RGB(12, 13, 16), RGB(20, 20, 22), RGB(28, 28, 29),
};

static const u32 sFuBartitsuCaneGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_bartitsu_cane.png", ".4bpp");
static const u32 sFuBartitsuSparkGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_twin_spark.png", ".4bpp");

static const struct SpriteFrameImage sFuBartitsuCaneImages[] = { overworld_frame(sFuBartitsuCaneGfx, 4, 8, 0) };
static const struct SpriteFrameImage sFuBartitsuSparkImages[] =
{
    overworld_frame(sFuBartitsuSparkGfx, 1, 1, 0), overworld_frame(sFuBartitsuSparkGfx, 1, 1, 1),
    overworld_frame(sFuBartitsuSparkGfx, 1, 1, 2), overworld_frame(sFuBartitsuSparkGfx, 1, 1, 3),
};

static const union AnimCmd sAnim_FuBartitsuCane[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuBartitsuCane[] = { sAnim_FuBartitsuCane };
static const union AnimCmd sAnim_FuBartitsuSpark[] = { ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 3), ANIMCMD_FRAME(3, 3), ANIMCMD_JUMP(1) };
static const union AnimCmd *const sAnims_FuBartitsuSpark[] = { sAnim_FuBartitsuSpark };

static void SpriteCB_FuBartitsuCane(struct Sprite *sprite);
static void SpriteCB_FuBartitsuSpark(struct Sprite *sprite);

static const struct SpriteTemplate sFuBartitsuCaneTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUBA_PAL,
    .oam = &gOamData_AffineDouble_ObjNormal_32x64,
    .anims = sAnims_FuBartitsuCane,
    .images = sFuBartitsuCaneImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuBartitsuCane,
};
static const struct SpriteTemplate sFuBartitsuSparkTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUBA_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = sAnims_FuBartitsuSpark,
    .images = sFuBartitsuSparkImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuBartitsuSpark,
};

void AnimTask_FuBartitsuLoadPal(u8 taskId)
{
    u32 i, slot;

    if (TryLoadPal(FUBA_PAL))
    {
        slot = IndexOfSpritePaletteTag(FUBA_PAL);
        if (slot != 0xFF)
        {
            for (i = 0; i < ARRAY_COUNT(sFuBartitsuColors); i++)
            {
                gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuBartitsuColors[i];
                gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuBartitsuColors[i];
            }
        }
    }
    DestroyAnimVisualTask(taskId);
}

// vóór gebruiker en doelwit
static struct Sprite *FuBartitsu_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 layer)
{
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 sub = sa < st ? sa : st;
    u8 spriteId = CreateSpriteUnchecked(template, x, y, (sub > 5 ? sub - 4 : 1) + layer);

    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    gSprites[spriteId].oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    return &gSprites[spriteId];
}

// ---------------------------------------------------------------------------
// Wandelstok: volgt sleutelstanden. x en hoek zijn gezien vanaf de gebruiker (positief = naar het doelwit).
// data[0] richting, [1] stand, [2] tijd, [3..5] begin x/y/hoek
// hoek in graden, 0 = haak boven, 90 = haak naar het doelwit
// ---------------------------------------------------------------------------
struct FuBartitsuKey
{
    u8 duration;
    bool8 onTarget;
    s8 x, y;
    s16 angle;
};

static const struct FuBartitsuKey sFuBartitsuKeys[] =
{
    { 10, FALSE,  22, -20,    0 }, // groet: de stok kaarsrecht omhoog
    { 16, FALSE,  22, -20,  360 }, // één sierlijke draai
    {  8, FALSE,  22, -20,  360 }, // stilstaan
    { 12, TRUE,  -26, -12,  440 }, // haak naar het doelwit
    {  5, TRUE,  -12,  -6,  450 }, // de haak grijpt hem (frame 51)
    {  7, TRUE,  -34,   0,  470 }, // en trekt hem uit balans (zijn eigen kracht)
    {  8, TRUE,  -46,  -4,  630 }, // omdraaien: de punt vooruit
    {  4, TRUE,  -20,  -2,  630 }, // stoot (frame 74)
    {  5, TRUE,  -40, -26,  590 }, // terug en omhoog
    {  4, TRUE,  -10,  -8,  690 }, // de zwaai (frame 83)
    {  9, TRUE,  -10,  -8,  700 }, // even blijven staan op de treffer
    { 14, FALSE,  22, -20,  720 }, // terug naar de gebruiker, alsof er niets gebeurd is
    { 12, FALSE,  22, -20,  720 },
};

static void SpriteCB_FuBartitsuCane(struct Sprite *sprite)
{
    s16 *d = sprite->data;
    const struct FuBartitsuKey *key;
    u8 battler;
    s32 ex, ey, angle, t, n;

    if (d[1] >= (s32)ARRAY_COUNT(sFuBartitsuKeys))
    {
        sprite->invisible = ++d[2] & 1;
        if (d[2] > 8)
            DestroyAnimSprite(sprite);
        return;
    }
    key = &sFuBartitsuKeys[d[1]];
    battler = key->onTarget ? gBattleAnimTarget : gBattleAnimAttacker;
    ex = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2) + d[0] * key->x;
    ey = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET) + key->y;
    ey = max(34, min(ey, FUBA_MAX_Y));
    n = key->duration;
    t = ++d[2];
    sprite->x = d[3] + (ex - d[3]) * t / n;
    sprite->y = d[4] + (ey - d[4]) * t / n;
    angle = d[5] + (key->angle - d[5]) * t / n;
    TrySetSpriteRotScale(sprite, FALSE, 0x100, 0x100, (u16)(-d[0] * (angle % 360) * 65536 / 360));
    sprite->invisible = (d[1] == 0 && t < 8 && (t & 1));
    if (t >= n)
    {
        d[1]++;
        d[2] = 0;
        d[3] = ex;
        d[4] = ey;
        d[5] = key->angle;
    }
}

void AnimTask_FuBartitsuCane(u8 taskId)
{
    s32 dir = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) >= GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) ? 1 : -1;
    s16 x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) + dir * 22;
    s16 y = min(GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 4, FUBA_MAX_Y);
    struct Sprite *s = FuBartitsu_CreateSprite(&sFuBartitsuCaneTemplate, x, y, 1);

    if (s != NULL)
    {
        s->data[0] = dir;
        s->data[3] = x;
        s->data[4] = y;
        SpriteCB_FuBartitsuCane(s);
    }
    DestroyAnimVisualTask(taskId);
}

// data[0..1] positie (1/16 px), [2..3] snelheid, [4] resterende frames
static void SpriteCB_FuBartitsuSpark(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[3] += 3;
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (--sprite->data[4] < 6)
        sprite->invisible = sprite->data[4] & 1;
    if (sprite->data[4] <= 0 || sprite->y + sprite->y2 > 104)
        DestroyAnimSprite(sprite);
}

// Vonken op het doelwit: arg0 aantal, arg1 snelheid
void AnimTask_FuBartitsuSparks(u8 taskId)
{
    s16 x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s16 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s32 i, count = gBattleAnimArgs[0], speed = gBattleAnimArgs[1];

    for (i = 0; i < count; i++)
    {
        u32 angle = (i * 256 / count + Random() % 16) & 0xFF;
        s32 v = speed - Random() % (speed / 3);
        struct Sprite *s = FuBartitsu_CreateSprite(&sFuBartitsuSparkTemplate, x, y, 0);

        if (s == NULL)
            break;
        s->data[2] = Sin(angle, v);
        s->data[3] = Cos(angle, v) - 10;
        s->data[4] = 14 + Random() % 6;
    }
    DestroyAnimVisualTask(taskId);
}
