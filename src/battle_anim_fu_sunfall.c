// FU: animatie van Sunfall (signature Kunturay): de zon hangt hoog boven het veld en stort dan brandend op het doelwit.
// Script in data/battle_anim_scripts_fu_sunfall.s. De battlers blijven op hun plek; de zon is die van Zenith.
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_sunfall.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

#define FUSUN_PAL_TAG ANIM_TAG_GLASS // geen nieuwe tag: leent alleen de paletplek
#define FUSUN_APPEAR  30 // zakt uit beeld naar zijn plek
#define FUSUN_DIVE    54 // begint te vallen
#define FUSUN_HIT     72 // inslag; zelfde moment als in het script
#define FUSUN_FOOT_MAX 100 // lager valt over het tekstvak

extern const u32 gFuZenithSunGfx[]; // battle_anim_fu_zenith.c
extern const u16 gFuZenithPal[16];

static const struct SpriteFrameImage sFuSunImages[] =
{
    overworld_frame(gFuZenithSunGfx, 8, 8, 0), overworld_frame(gFuZenithSunGfx, 8, 8, 1), overworld_frame(gFuZenithSunGfx, 8, 8, 2),
};
static const union AnimCmd sAnim_FuSunHang[] = { ANIMCMD_FRAME(0, 5), ANIMCMD_FRAME(1, 5), ANIMCMD_JUMP(0) };
static const union AnimCmd sAnim_FuSunBlaze[] = { ANIMCMD_FRAME(2, 3), ANIMCMD_FRAME(1, 2), ANIMCMD_JUMP(0) };
static const union AnimCmd *const sAnims_FuSun[] = { sAnim_FuSunHang, sAnim_FuSunBlaze };

static const struct SpriteTemplate sFuSunTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUSUN_PAL_TAG,
    .oam = &gOamData_AffineOff_ObjNormal_64x64,
    .anims = sAnims_FuSun,
    .images = sFuSunImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static const union AnimCmd sAnim_FuSunFlame[] =
{
    ANIMCMD_FRAME(32, 4), ANIMCMD_FRAME(48, 4), ANIMCMD_FRAME(16, 4), ANIMCMD_FRAME(64, 5), ANIMCMD_END,
};
static const union AnimCmd *const sAnims_FuSunFlame[] = { sAnim_FuSunFlame };

static const struct SpriteTemplate sFuSunFlameTemplate =
{
    .tileTag = ANIM_TAG_SMALL_EMBER,
    .paletteTag = ANIM_TAG_SMALL_EMBER,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuSunFlame,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

// Partikel in dezelfde laag als de battlers; telt mee voor waitforvisualfinish (opruimen met DestroyAnimSprite).
static struct Sprite *FuSun_Create(const struct SpriteTemplate *template, s16 x, s16 y, bool32 front)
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

static s32 FuSun_TargetX(void)
{
    return GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
}

static s32 FuSun_TargetY(void)
{
    return GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
}

// data: 0/1 positie (1/16 px), 2/3 snelheid
static void SpriteCB_FuSunFlame(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

// data: 0 tijd, 1/2 plek waar hij hangt, 3/4 doelwit
static void SpriteCB_FuSun(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0], u;

    if (t <= FUSUN_APPEAR) // komt van boven, steeds langzamer
    {
        u = FUSUN_APPEAR - t;
        sprite->y = sprite->data[2] - (sprite->data[2] + 40) * u * u / (FUSUN_APPEAR * FUSUN_APPEAR);
    }
    else if (t < FUSUN_DIVE)
    {
        if (t > FUSUN_DIVE - 12) // trilt vlak voor de val
            sprite->x2 = (t & 2) ? 1 : -1;
    }
    else if (t < FUSUN_HIT)
    {
        s32 n = FUSUN_HIT - FUSUN_DIVE;

        if (t == FUSUN_DIVE)
        {
            sprite->x2 = 0;
            StartSpriteAnim(sprite, 1);
        }
        u = t - FUSUN_DIVE;
        sprite->x = sprite->data[1] + (sprite->data[3] - sprite->data[1]) * u * u / (n * n);
        sprite->y = sprite->data[2] + (sprite->data[4] - sprite->data[2]) * u * u / (n * n);
        if (u & 1) // vlammenspoor
        {
            struct Sprite *s = FuSun_Create(&sFuSunFlameTemplate, sprite->x - 12 + Random() % 24, sprite->y - 12 + Random() % 16, TRUE);

            if (s != NULL)
            {
                s->subpriority = sprite->subpriority + 1;
                s->data[3] = -12;
                s->callback = SpriteCB_FuSunFlame;
            }
        }
    }
    else if (t >= FUSUN_HIT + 5)
    {
        DestroyAnimSprite(sprite);
    }
}

void AnimTask_FuSunfallSun(u8 taskId)
{
    struct Sprite *s;
    u8 slot;
    s32 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);

    TryLoadSpriteAssets(&sFuSunFlameTemplate);
    if (TryLoadPal(FUSUN_PAL_TAG) && (slot = IndexOfSpritePaletteTag(FUSUN_PAL_TAG)) != 0xFF)
    {
        LoadPalette(gFuZenithPal, OBJ_PLTT_ID(slot), PLTT_SIZE_4BPP);
        s = FuSun_Create(&sFuSunTemplate, FuSun_TargetX() + (ax - FuSun_TargetX()) / 2, -40, TRUE);
        if (s != NULL)
        {
            s->data[1] = s->x;
            s->data[2] = 26;
            s->data[3] = FuSun_TargetX();
            s->data[4] = min(FuSun_TargetY(), 80);
            s->callback = SpriteCB_FuSun;
        }
    }
    DestroyAnimVisualTask(taskId);
}

// Hemel: rook maakt hem donker, tijdens de val gloeit hij op, daarna terug. data[0]/[1] masker, data[2] tijd
static void AnimTask_FuSunfallSky_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    u32 mask = (u16)d[0] | ((u32)(u16)d[1] << 16);
    s32 t = ++d[2];

    if (t <= 24)
        BlendPalettes(mask, t / 2, RGB(5, 3, 4));
    else if (t > FUSUN_DIVE && t < FUSUN_HIT)
        BlendPalettes(mask, 12, RGB(5 + (t - FUSUN_DIVE), 3 + (t - FUSUN_DIVE) / 3, 4));
    else if (t >= FUSUN_HIT) // de flits uit het script neemt het over en gaat terug naar gewoon
        DestroyAnimVisualTask(taskId);
}

void AnimTask_FuSunfallSky(u8 taskId)
{
    u32 mask = UnpackSelectedBattlePalettes(F_PAL_BG);

    gTasks[taskId].data[0] = mask;
    gTasks[taskId].data[1] = mask >> 16;
    gTasks[taskId].func = AnimTask_FuSunfallSky_Step;
}

// Vlammen die na de klap om het doelwit opslaan. arg0: aantal (1 per 2 frames)
static void AnimTask_FuSunfallFlames_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    struct Sprite *s;
    s32 side, foot;

    if (d[1]++ % 2 != 0)
        return;
    if (d[0]-- <= 0)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    side = (d[0] & 1) ? 1 : -1;
    foot = min(GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y) + 24, FUSUN_FOOT_MAX) - 16;
    s = FuSun_Create(&sFuSunFlameTemplate, FuSun_TargetX() + side * (4 + Random() % 26), foot - Random() % 20, d[0] % 3 != 0);
    if (s != NULL)
    {
        s->data[2] = side * (4 + Random() % 12);
        s->data[3] = -(14 + Random() % 16);
        s->callback = SpriteCB_FuSunFlame;
    }
}

void AnimTask_FuSunfallFlames(u8 taskId)
{
    gTasks[taskId].data[0] = gBattleAnimArgs[0];
    gTasks[taskId].func = AnimTask_FuSunfallFlames_Step;
}
