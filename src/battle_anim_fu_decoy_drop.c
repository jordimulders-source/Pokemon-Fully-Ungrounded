// FU: eigen animatie-onderdelen voor Decoy Drop (signature Guarangle): vruchten die loslaten, op de grond
// stuiteren, hun oog openen, op het doelwit afvliegen en openspatten; een vrucht blijft als lokaas liggen.
// Script in data/battle_anim_scripts_fu_decoy_drop.s. Beide battlers blijven op hun plek (docs/lessen/CODE.md).
// Frames: graphics/battle_anims/sprites/fu_eyefruit*.png (docs/concept/moves/decoy_drop/maak_sprites.py).
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_decoy_drop.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Geen nieuwe tag: een ongebruikte tag leent alleen zijn paletplek; de kleuren schrijven we zelf.
#define FUK_PAL ANIM_TAG_PINK_ORB

#define FUK_MAX_Y       102 // lager valt over het tekstvak
#define FUK_FALL        14  // frames vallen
#define FUK_BOUNCE      12  // frames stuiteren
#define FUK_FLY         16  // frames vlucht naar het doelwit
#define FUK_DECOY_LEAVE 12  // knipperend verdwijnen van het lokaas

// het palet van Guarangle, index 1-9 (zelfde volgorde als in maak_sprites.py)
static const u16 sFuKColors[] =
{
    RGB(2, 2, 2), RGB(15, 3, 4), RGB(22, 7, 6), RGB(28, 10, 7), RGB(30, 17, 13),
    RGB(31, 31, 31), RGB(24, 25, 25), RGB(7, 10, 5), RGB(15, 20, 10),
};

static const u32 sFuKFruitGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_eyefruit.png", ".4bpp");
static const u32 sFuKBitsGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_eyefruit_bits.png", ".4bpp");

static const struct SpriteFrameImage sFuKFruitImages[] =
{
    overworld_frame(sFuKFruitGfx, 2, 2, 0), overworld_frame(sFuKFruitGfx, 2, 2, 1),
    overworld_frame(sFuKFruitGfx, 2, 2, 2), overworld_frame(sFuKFruitGfx, 2, 2, 3),
    overworld_frame(sFuKFruitGfx, 2, 2, 4), overworld_frame(sFuKFruitGfx, 2, 2, 5),
};
static const struct SpriteFrameImage sFuKBitsImages[] =
{
    overworld_frame(sFuKBitsGfx, 1, 1, 0), overworld_frame(sFuKBitsGfx, 1, 1, 1),
    overworld_frame(sFuKBitsGfx, 1, 1, 2),
};

static const union AnimCmd sAnim_FuKClosed[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuKOpen[] = { ANIMCMD_FRAME(1, 4), ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuKBlink[] =
{
    ANIMCMD_FRAME(1, 3), ANIMCMD_FRAME(0, 4), ANIMCMD_FRAME(1, 3), ANIMCMD_FRAME(2, 1), ANIMCMD_END
};
static const union AnimCmd sAnim_FuKCrouch[] = { ANIMCMD_FRAME(3, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuKSplat[] = { ANIMCMD_FRAME(4, 4), ANIMCMD_FRAME(5, 5), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuKFruit[] =
{
    sAnim_FuKClosed, sAnim_FuKOpen, sAnim_FuKBlink, sAnim_FuKCrouch, sAnim_FuKSplat
};
enum { FUK_CLOSED, FUK_OPEN, FUK_BLINK, FUK_CROUCH, FUK_SPLAT };

static const union AnimCmd sAnim_FuKBit0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuKBit1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuKBit2[] = { ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuKBits[] = { sAnim_FuKBit0, sAnim_FuKBit1, sAnim_FuKBit2 };

static void SpriteCB_FuKDummy(struct Sprite *sprite)
{
}

static const struct SpriteTemplate sFuKFruitTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUK_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuKFruit,
    .images = sFuKFruitImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuKDummy,
};

static const struct SpriteTemplate sFuKBitTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUK_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = sAnims_FuKBits,
    .images = sFuKBitsImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuKDummy,
};

static s32 FuK_Rand(s32 spread)
{
    return (s32)(Random() % (2 * spread + 1)) - spread;
}

// subpriority voor gebruiker en doelwit
static u8 FuK_FrontSub(void)
{
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 sub = (sa < st ? sa : st);
    return sub > 5 ? sub - 2 : 3;
}

// Telt mee voor waitforvisualfinish; opruimen met DestroyAnimSprite.
static struct Sprite *FuK_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 sub)
{
    u8 spriteId;

    if (IndexOfSpritePaletteTag(FUK_PAL) == 0xFF)
        return NULL;
    spriteId = CreateSpriteUnchecked(template, x, y, sub);
    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    gSprites[spriteId].oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    return &gSprites[spriteId];
}

void AnimTask_FuKLoadPal(u8 taskId)
{
    if (TryLoadPal(FUK_PAL))
    {
        u8 slot = IndexOfSpritePaletteTag(FUK_PAL);
        u32 i;

        for (i = 0; slot != 0xFF && i < ARRAY_COUNT(sFuKColors); i++)
        {
            gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuKColors[i];
            gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuKColors[i];
        }
    }
    DestroyAnimVisualTask(taskId);
}

// stukje schil of sap: data[0..1] positie (1/16 px), data[2..3] snelheid, data[4] resterende frames
static void SpriteCB_FuKBit(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[3] += 4;
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (--sprite->data[4] <= 0 || sprite->y + sprite->y2 > FUK_MAX_Y)
        DestroyAnimSprite(sprite);
}

static void SpriteCB_FuKSplat(struct Sprite *sprite)
{
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

static void FuK_SpawnBits(s16 x, s16 y)
{
    s32 i;

    for (i = 0; i < 6; i++)
    {
        struct Sprite *s = FuK_CreateSprite(&sFuKBitTemplate, x, y, FuK_FrontSub());

        if (s == NULL)
            return;
        s->data[2] = (i * 2 - 5) * 7 + FuK_Rand(5);
        s->data[3] = -38 + FuK_Rand(14);
        s->data[4] = 20 + FuK_Rand(4);
        StartSpriteAnim(s, i < 2 ? 0 : (i & 1) + 1);
        s->callback = SpriteCB_FuKBit;
    }
}

// ---------------------------------------------------------------------------
// De vrucht. x/y = plek op de grond; data: 0 tijd, 1/2 begin t.o.v. de grond, 3 oog open op tijd,
// 4 vertrektijd, 5/6 inslag t.o.v. de grond, 7 lokaas (blijft liggen, knippert en verdwijnt)
// ---------------------------------------------------------------------------
static void SpriteCB_FuKFruit(struct Sprite *sprite)
{
    s16 *d = sprite->data;
    s32 t = ++d[0], u;

    sprite->x2 = sprite->y2 = 0;
    if (t < FUK_FALL) // loslaten: valt steeds sneller
    {
        sprite->x2 = d[1] * (FUK_FALL - t) / FUK_FALL;
        sprite->y2 = d[2] * (FUK_FALL * FUK_FALL - t * t) / (FUK_FALL * FUK_FALL);
        return;
    }
    if (t < FUK_FALL + FUK_BOUNCE)
    {
        u = t - FUK_FALL;
        sprite->y2 = -(4 * 9 * u * (FUK_BOUNCE - u)) / (FUK_BOUNCE * FUK_BOUNCE);
        return;
    }
    if (t == d[3])
        StartSpriteAnim(sprite, FUK_OPEN);
    if (d[7])
    {
        if (t == d[4] - 34)
            StartSpriteAnim(sprite, FUK_BLINK);
        if (t > d[4] - FUK_DECOY_LEAVE)
            sprite->invisible = t & 1;
        if (t >= d[4])
            DestroyAnimSprite(sprite);
        return;
    }
    if (t == d[4] - 6) // indrukken voor de sprong
        StartSpriteAnim(sprite, FUK_CROUCH);
    if (t < d[4])
        return;
    if (t == d[4])
        StartSpriteAnim(sprite, FUK_OPEN);
    u = t - d[4];
    if (u < FUK_FLY)
    {
        sprite->x2 = d[5] * u / FUK_FLY;
        sprite->y2 = d[6] * u / FUK_FLY - (4 * 26 * u * (FUK_FLY - u)) / (FUK_FLY * FUK_FLY);
        return;
    }
    sprite->x += d[5];
    sprite->y += d[6];
    FuK_SpawnBits(sprite->x, sprite->y);
    StartSpriteAnim(sprite, FUK_SPLAT);
    sprite->callback = SpriteCB_FuKSplat;
}

// arg0 plek op de grond t.o.v. de gebruiker (x, richting doelwit = positief), arg1 oog open op frame,
// arg2 vertrek op frame, arg3/arg4 inslag t.o.v. het midden van het doelwit, arg5 lokaas
void AnimTask_FuKFruit(u8 taskId)
{
    s16 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s16 ay = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    s16 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s16 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s16 dir = tx >= ax ? 1 : -1;
    s16 x = ax + dir * gBattleAnimArgs[0], y = ay + 22 + (gBattleAnimArgs[0] & 3);
    struct Sprite *s;

    if (y > FUK_MAX_Y)
        y = FUK_MAX_Y;
    s = FuK_CreateSprite(&sFuKFruitTemplate, x, y, FuK_FrontSub());
    if (s != NULL)
    {
        s->data[1] = -dir * gBattleAnimArgs[0] / 3;
        s->data[2] = ay - 14 - y;
        s->data[3] = gBattleAnimArgs[1];
        s->data[4] = gBattleAnimArgs[2];
        s->data[5] = tx + dir * gBattleAnimArgs[3] - x;
        s->data[6] = ty + gBattleAnimArgs[4] - y;
        s->data[7] = gBattleAnimArgs[5];
        s->x2 = s->data[1];
        s->y2 = s->data[2];
        s->hFlip = (dir > 0); // de pupil kijkt in de tekening naar links
        StartSpriteAnim(s, FUK_CLOSED);
        s->callback = SpriteCB_FuKFruit;
    }
    DestroyAnimVisualTask(taskId);
}
