// FU: eigen animatie-onderdelen voor Petrify (signature Claydol (regional)): brokken steen zetten zich van de voeten
// tot de kop op het doelwit vast en springen er daarna allemaal tegelijk af. Het grijs worden doet AnimTask_FuTimeGray.
// Script in data/battle_anim_scripts_fu_petrify.s. De grote sprites bewegen niet (docs/lessen/CODE.md).
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_petrify.h"
#include "palette.h"
#include "sprite.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

#define FUPET_MAX_Y     100 // lager valt over het tekstvak
#define FUPET_WAIT_MAX  150 // vangnet: brokken blijven nooit eeuwig hangen
#define FUPET_FLY       18

static EWRAM_DATA bool8 sFuPetrifyBurst = FALSE;

// kleine Gen 3-brokken (rocks_new.png is te groot: dan lijkt het een steenlawine en zie je het doelwit niet)
static const u32 sFuPetrifyGfx[] = INCGFX_U32("graphics/battle_anims/sprites/rocks.png", ".4bpp");
static const struct SpriteFrameImage sFuPetrifyImages[] =
{
    overworld_frame(sFuPetrifyGfx, 4, 4, 1), overworld_frame(sFuPetrifyGfx, 4, 4, 2), overworld_frame(sFuPetrifyGfx, 4, 4, 3),
};

// steengrijs, van licht naar donker, op de plek van de bruintinten van rocks.png
static const u16 sFuPetrifyColors[] =
{
    RGB(29, 29, 28), RGB(26, 26, 25), RGB(23, 23, 22), RGB(20, 20, 19), RGB(17, 17, 16),
    RGB(14, 14, 13), RGB(11, 11, 10), RGB(8, 8, 8), RGB(6, 6, 6), RGB(3, 3, 3),
};

static const union AnimCmd sAnim_FuPet0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuPet1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuPet2[] = { ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuPet[] = { sAnim_FuPet0, sAnim_FuPet1, sAnim_FuPet2 };

static const struct SpriteTemplate sFuPetrifyRockTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = ANIM_TAG_ROCKS, // alleen de paletplek; de kleuren schrijven we zelf
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuPet,
    .images = sFuPetrifyImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

// plek op het doelwit en welk brok, van de voeten naar de kop
static const s8 sFuPetrifyRocks[][3] =
{
    {-18, 24, 0}, {14, 25, 0}, {-2, 22, 1}, {22, 15, 1}, {-22, 11, 2}, {6, 12, 2},
    {-11, 5, 1}, {18, 1, 2}, {-19, -7, 2}, {3, -6, 1}, {13, -15, 2}, {-8, -18, 2},
};

void AnimTask_FuPetrifyInit(u8 taskId)
{
    sFuPetrifyBurst = FALSE;
    if (TryLoadPal(ANIM_TAG_ROCKS))
    {
        u8 slot = IndexOfSpritePaletteTag(ANIM_TAG_ROCKS);
        u32 i;

        for (i = 0; slot != 0xFF && i < ARRAY_COUNT(sFuPetrifyColors); i++)
        {
            gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuPetrifyColors[i];
            gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuPetrifyColors[i];
        }
    }
    DestroyAnimVisualTask(taskId);
}

// sprite: 0 tijd, 1 snelheid x, 2 snelheid y, 3 los
static void SpriteCB_FuPetrifyRock(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];

    if (!sprite->data[3])
    {
        sprite->y2 = t < 4 ? 4 - t : 0; // schuift op zijn plek
        if (sFuPetrifyBurst || t > FUPET_WAIT_MAX)
        {
            sprite->data[3] = TRUE;
            sprite->data[0] = 0;
        }
        return;
    }
    sprite->x2 = sprite->data[1] * t / 8;
    sprite->y2 = sprite->data[2] * t / 8 + t * t / 6;
    sprite->invisible = t > FUPET_FLY - 6 && (t & 1);
    if (t >= FUPET_FLY || sprite->y + sprite->y2 > FUPET_MAX_Y)
        DestroyAnimSprite(sprite);
}

// arg0 frames tussen twee brokken. task: 0 tijd, 1 gemaakt, 2 tussentijd
static void AnimTask_FuPetrifyCrust_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    const s8 *rock;
    s32 x, y;
    u8 sub, spriteId;

    if (d[0]++ % d[2] != 0)
        return;
    if (d[1] >= (s32)ARRAY_COUNT(sFuPetrifyRocks))
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    rock = sFuPetrifyRocks[d[1]++];
    x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + rock[0];
    y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + rock[1];
    sub = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    if (IndexOfSpritePaletteTag(ANIM_TAG_ROCKS) == 0xFF)
        return;
    spriteId = CreateSpriteUnchecked(&sFuPetrifyRockTemplate, x, min(y, FUPET_MAX_Y - 8), sub > 3 ? sub - 3 : 1);
    if (spriteId == MAX_SPRITES)
        return;
    gAnimVisualTaskCount++;
    gSprites[spriteId].oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    gSprites[spriteId].data[1] = rock[0] + (rock[0] < 0 ? -6 : 6);
    gSprites[spriteId].data[2] = rock[1] / 2 - 18;
    gSprites[spriteId].y2 = 4;
    gSprites[spriteId].callback = SpriteCB_FuPetrifyRock;
    StartSpriteAnim(&gSprites[spriteId], rock[2]);
}

void AnimTask_FuPetrifyCrust(u8 taskId)
{
    s16 *d = gTasks[taskId].data;

    d[0] = 0;
    d[1] = 0;
    d[2] = gBattleAnimArgs[0] > 0 ? gBattleAnimArgs[0] : 1;
    gTasks[taskId].func = AnimTask_FuPetrifyCrust_Step;
}

void AnimTask_FuPetrifyBurst(u8 taskId)
{
    sFuPetrifyBurst = TRUE;
    DestroyAnimVisualTask(taskId);
}
