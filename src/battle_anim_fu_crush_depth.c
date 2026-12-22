// FU: animatie van Crush Depth (signature Regiaqua). Alles zinkt naar de diepte (het water glijdt omhoog, wordt
// steeds donkerder, bellen stijgen op) en de druk knijpt het doelwit in drie stappen samen, tot de klap.
// Script in data/battle_anim_scripts_fu_crush_depth.s. Het doelwit wordt alleen smaller, niet lager: zo blijft de
// afgeknipte onderkant van een rugsprite op zijn plek.
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_crush_depth.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"

static const struct SpriteTemplate sFuCrushBubbleTemplate =
{
    .tileTag = ANIM_TAG_ICE_CRYSTALS, // de bellen van Bubble Beam
    .paletteTag = ANIM_TAG_ICE_CRYSTALS,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = gAnims_SmallBubblePair,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

// data: 0 tijd, 1 snelheid (1/16 px), 2 fase
static void SpriteCB_FuCrushBubble(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];

    sprite->y2 = -(t * sprite->data[1] >> 4);
    sprite->x2 = Sin((sprite->data[2] + t * 6) & 0xFF, 3);
    if (sprite->y + sprite->y2 < -8)
        DestroyAnimSprite(sprite);
}

// Bellen over het hele veld. arg0: aantal frames
static void AnimTask_FuCrushBubbles_Step(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    if (data[0]-- <= 0)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    if (data[0] % 2 == 0)
    {
        u8 spriteId = CreateSpriteUnchecked(&sFuCrushBubbleTemplate, Random() % DISPLAY_WIDTH, 60 + Random() % 48, 2);

        if (spriteId != MAX_SPRITES)
        {
            gAnimVisualTaskCount++;
            gSprites[spriteId].oam.priority = 1;
            gSprites[spriteId].data[1] = 40 + Random() % 48;
            gSprites[spriteId].data[2] = Random() & 0xFF;
            gSprites[spriteId].callback = SpriteCB_FuCrushBubble;
        }
    }
}

void AnimTask_FuCrushBubbles(u8 taskId)
{
    if (!TryLoadSpriteAssets(&sFuCrushBubbleTemplate))
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    gTasks[taskId].data[0] = gBattleAnimArgs[0];
    gTasks[taskId].func = AnimTask_FuCrushBubbles_Step;
}

// Knijpt het doelwit. Tabel: per moment de breedte (0x100 = gewoon, hoger = smaller); ertussen loopt het gelijk op.
static const u16 sFuCrushKeys[][2] =
{
    {0, 0x100}, {6, 0x140}, {10, 0x12C}, {30, 0x12C}, // stap 1
    {36, 0x180}, {40, 0x168}, {60, 0x168},            // stap 2
    {66, 0x1E0}, {80, 0x1E0},                         // stap 3
    {84, 0xD8}, {90, 0x118}, {96, 0x100},             // veert terug na de klap
};

static void AnimTask_FuCrushSqueeze_Step(u8 taskId)
{
    s32 t = ++gTasks[taskId].data[0], i, breedte;
    u8 spriteId = gTasks[taskId].data[1];

    for (i = 1; i < ARRAY_COUNT(sFuCrushKeys) && t > sFuCrushKeys[i][0]; i++)
        ;
    if (i == ARRAY_COUNT(sFuCrushKeys))
    {
        ResetSpriteRotScale(spriteId);
        DestroyAnimVisualTask(taskId);
        return;
    }
    breedte = sFuCrushKeys[i - 1][1] + (sFuCrushKeys[i][1] - sFuCrushKeys[i - 1][1])
            * (t - sFuCrushKeys[i - 1][0]) / (sFuCrushKeys[i][0] - sFuCrushKeys[i - 1][0]);
    SetSpriteRotScale(spriteId, breedte, 0x100, 0);
}

void AnimTask_FuCrushSqueeze(u8 taskId)
{
    u8 spriteId = GetAnimBattlerSpriteId(ANIM_TARGET);

    if (spriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    PrepareBattlerSpriteForRotScale(spriteId, ST_OAM_OBJ_NORMAL);
    gTasks[taskId].data[1] = spriteId;
    gTasks[taskId].func = AnimTask_FuCrushSqueeze_Step;
}
