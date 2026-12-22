// FU: animatie van Undertow (signature Yakuray): zielen cirkelen een draaikolk in en handen van de doden trekken het
// doelwit omlaag. Script in data/battle_anim_scripts_fu_undertow.s. Het doelwit zelf blijft op zijn plek.
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_undertow.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

#define FUUND_FOOT_MAX 96 // lager valt over het tekstvak

static const struct SpriteTemplate sFuUndHandTemplate =
{
    .tileTag = ANIM_TAG_PURPLE_HAND_OUTLINE,
    .paletteTag = ANIM_TAG_PURPLE_HAND_OUTLINE,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = gDummySpriteAnimTable,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static const struct SpriteTemplate sFuUndSoulTemplate =
{
    .tileTag = ANIM_TAG_GHOSTLY_SPIRIT,
    .paletteTag = ANIM_TAG_GHOSTLY_SPIRIT,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = gDummySpriteAnimTable,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

// Partikel in dezelfde laag als de battlers; telt mee voor waitforvisualfinish (opruimen met DestroyAnimSprite).
static struct Sprite *FuUnd_Create(const struct SpriteTemplate *template, s16 x, s16 y, bool32 front)
{
    u8 battlerSub = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 spriteId = CreateSpriteUnchecked(template, x, y, front ? (battlerSub > 3 ? battlerSub - 3 : 0) : battlerSub + 1);
    s32 i;

    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    gSprites[spriteId].oam.priority = gSprites[gBattlerSpriteIds[gBattleAnimTarget]].oam.priority;
    for (i = 0; i < 8; i++)
        gSprites[spriteId].data[i] = 0;
    return &gSprites[spriteId];
}

static s32 FuUnd_Foot(void)
{
    return min(GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y) + 24, FUUND_FOOT_MAX);
}

// Handen: data 0 tijd (begint negatief), 1 grondlijn. Grijpen omhoog, houden vast, trekken weg.
static void SpriteCB_FuUndHand(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];

    if (t < 0)
        return;
    if (t < 10) // omhoog, flikkerend zichtbaar
    {
        sprite->invisible = t < 4 && (t & 1);
        sprite->y = sprite->data[1] - 3 * t / 2;
    }
    else if (t < 44) // houdt vast en rukt
    {
        sprite->invisible = FALSE;
        sprite->x2 = (t & 4) ? 1 : -1;
        sprite->y2 = (t & 8) ? 2 : 0;
    }
    else // omlaag
    {
        s32 u = t - 44;

        sprite->x2 = 0;
        sprite->y2 = u * u / 8;
        sprite->invisible = u > 6 && (u & 1);
        if (u >= 12)
            DestroyAnimSprite(sprite);
    }
}

void AnimTask_FuUndertowHands(u8 taskId)
{
    static const s8 sX[] = { -26, 24, -8, 10 };
    struct Sprite *s;
    s32 i;

    if (TryLoadSpriteAssets(&sFuUndHandTemplate))
    {
        for (i = 0; i < ARRAY_COUNT(sX); i++)
        {
            s = FuUnd_Create(&sFuUndHandTemplate, GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + sX[i], FuUnd_Foot(), TRUE);
            if (s == NULL)
                break;
            s->invisible = TRUE;
            s->data[0] = -(i * 5);
            s->data[1] = FuUnd_Foot() + 8 - (i < 2 ? 6 : 0);
            s->callback = SpriteCB_FuUndHand;
        }
    }
    DestroyAnimVisualTask(taskId);
}

// Zielen: spiraal om het doelwit, steeds lager en nauwer. data 0 tijd, 1 beginhoek
static void SpriteCB_FuUndSoul(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];
    s32 hoek = (sprite->data[1] + t * 7) & 0xFF;
    s32 straal = 52 - t * 3 / 4;
    s32 sub = GetBattlerSpriteSubpriority(gBattleAnimTarget);

    sprite->x2 = Sin(hoek, straal);
    sprite->y2 = Cos(hoek, straal / 4) - 30 + t / 2;
    sprite->subpriority = Cos(hoek, 64) > 0 ? (sub > 3 ? sub - 3 : 0) : sub + 1;
    sprite->invisible = t > 46 && (t & 1);
    if (t >= 56)
        DestroyAnimSprite(sprite);
}

// arg0: aantal (1 per 6 frames)
static void AnimTask_FuUndertowSouls_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    struct Sprite *s;

    if (d[1]++ % 6 != 0)
        return;
    if (d[0]-- <= 0)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    s = FuUnd_Create(&sFuUndSoulTemplate, GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2), FuUnd_Foot() - 12, FALSE);
    if (s != NULL)
    {
        s->data[1] = d[0] * 74;
        s->callback = SpriteCB_FuUndSoul;
    }
}

void AnimTask_FuUndertowSouls(u8 taskId)
{
    if (!TryLoadSpriteAssets(&sFuUndSoulTemplate))
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    gTasks[taskId].data[0] = gBattleAnimArgs[0];
    gTasks[taskId].func = AnimTask_FuUndertowSouls_Step;
}
