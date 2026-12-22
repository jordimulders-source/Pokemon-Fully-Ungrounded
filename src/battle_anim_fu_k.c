// FU: animatie-onderdelen voor Hiking Trail (signature Gnometrotter). Er vormt zich stuk voor stuk een pad
// van de gebruiker naar het doelwit, onzichtbare wandelschoenen lopen eroverheen en dan volgt de klap.
// Script in data/battle_anim_scripts_fu_k.s, padstukken: tools/grounded/maptools/fu_trail_art.py.
// Beide battlers blijven op hun plek (docs/lessen/CODE.md).
#include "global.h"
#include "battle_anim.h"
#include "random.h"
#include "sprite.h"
#include "task.h"
#include "trig.h"
#include "constants/battle_anim.h"

#define FUK_PIECES      12  // padstukken
#define FUK_PIECE_STEP  4   // frames tussen twee padstukken
#define FUK_STEPS       6   // schoenafdrukken
#define FUK_STEP_START  34  // eerste stap: het pad wordt vooruit nog gelegd
#define FUK_STEP_TIME   9   // frames tussen twee stappen
#define FUK_STEP_LIFE   22  // zo lang blijft een afdruk staan (er staan er 2-3 tegelijk)
#define FUK_END         120 // vanaf hier verdwijnt het pad, vanaf de gebruiker
#define FUK_MAX_Y       101 // lager valt over het tekstvak

enum { FUK_FRAME_BIG = 0, FUK_FRAME_MEDIUM = 2, FUK_FRAME_SMALL = 4, FUK_FRAME_BOOT = 6, FUK_FRAME_BOOT_SMALL = 7, FUK_FRAME_DEBRIS = 8 };

#define FRAME(n) static const union AnimCmd sAnim_FuKFrame##n[] = { ANIMCMD_FRAME((n) * 8, 1), ANIMCMD_END };
FRAME(0) FRAME(1) FRAME(2) FRAME(3) FRAME(4) FRAME(5) FRAME(6) FRAME(7) FRAME(8)
#undef FRAME

static const union AnimCmd *const sAnims_FuKTrail[] =
{
    sAnim_FuKFrame0, sAnim_FuKFrame1, sAnim_FuKFrame2, sAnim_FuKFrame3, sAnim_FuKFrame4,
    sAnim_FuKFrame5, sAnim_FuKFrame6, sAnim_FuKFrame7, sAnim_FuKFrame8,
};

#define TEMPLATE(tag)                                   \
{                                                       \
    .tileTag = tag,                                     \
    .paletteTag = tag,                                  \
    .oam = &gOamData_AffineOff_ObjNormal_32x16,         \
    .anims = sAnims_FuKTrail,                           \
    .images = NULL,                                     \
    .affineAnims = gDummySpriteAffineAnimTable,         \
    .callback = SpriteCallbackDummy,                    \
}

static const struct SpriteTemplate sFuKTrailTemplates[] =
{
    TEMPLATE(ANIM_TAG_FU_TRAIL_ROCK),
    TEMPLATE(ANIM_TAG_FU_TRAIL_ICE),
    TEMPLATE(ANIM_TAG_FU_TRAIL_GRASS),
};

// Punt op het pad: deel/totaal van de voeten van de gebruiker naar die van het doelwit, met een bocht erin.
static void FuK_PathPoint(u32 part, u32 total, s32 *x, s32 *y)
{
    s32 x1 = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s32 y1 = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y) + 26;
    s32 x2 = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s32 y2 = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y) + 26;

    y1 = min(y1, FUK_MAX_Y);
    y2 = min(y2, FUK_MAX_Y);
    *x = x1 + (x2 - x1) * (s32)part / (s32)total + Sin((part * 256 / total) & 0xFF, 16);
    *y = y1 + (y2 - y1) * (s32)part / (s32)total;
}

static struct Sprite *FuK_CreateSprite(u32 form, s32 x, s32 y, u32 subpriority, u32 frame)
{
    u32 spriteId;

    TryLoadSpriteAssets(&sFuKTrailTemplates[form]);
    spriteId = CreateSpriteUnchecked(&sFuKTrailTemplates[form], x, y, subpriority);
    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    gSprites[spriteId].oam.priority = 2;
    StartSpriteAnim(&gSprites[spriteId], frame);
    return &gSprites[spriteId];
}

// data[0]: levensduur, data[1]: valhoogte bij het verschijnen
static void SpriteCB_FuKPiece(struct Sprite *sprite)
{
    if (sprite->data[1] > 0)
        sprite->data[1] -= 2;
    sprite->y2 = -sprite->data[1];
    if (--sprite->data[0] <= 0)
        DestroyAnimSprite(sprite);
}

// data[0]: levensduur, data[1]/data[2]: snelheid (1/16 px), data[3]/data[4]: verplaatsing
static void SpriteCB_FuKDebris(struct Sprite *sprite)
{
    sprite->data[3] += sprite->data[1];
    sprite->data[4] += sprite->data[2];
    sprite->data[2] += 3;
    sprite->x2 = sprite->data[3] / 16;
    sprite->y2 = sprite->data[4] / 16;
    if (--sprite->data[0] <= 0 || sprite->y + sprite->y2 > FUK_MAX_Y)
        DestroyAnimSprite(sprite);
}

// arg0: vorm (0 Rock, 1 Ice, 2 Grass)
#define tForm  data[0]
#define tTimer data[1]
void AnimTask_FuHikingTrail(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *sprite;
    s32 x, y, x2, y2;

    if (task->tTimer == 0)
        task->tForm = gBattleAnimArgs[0];

    if (task->tTimer % FUK_PIECE_STEP == 0 && task->tTimer / FUK_PIECE_STEP < FUK_PIECES)
    {
        u32 i = task->tTimer / FUK_PIECE_STEP;
        u32 frame;

        FuK_PathPoint(i, FUK_PIECES - 1, &x, &y);
        frame = y > 88 ? FUK_FRAME_BIG : (y > 74 ? FUK_FRAME_MEDIUM : FUK_FRAME_SMALL); // verder weg = kleiner
        sprite = FuK_CreateSprite(task->tForm, x, y, 80 + (FUK_MAX_Y - y) / 2, frame + (i & 1));
        if (sprite != NULL)
        {
            sprite->data[0] = FUK_END - task->tTimer + i;
            sprite->data[1] = 8;
            sprite->y2 = -8;
            sprite->callback = SpriteCB_FuKPiece;
        }
    }

    if (task->tTimer >= FUK_STEP_START && (task->tTimer - FUK_STEP_START) % FUK_STEP_TIME == 0)
    {
        u32 i = (task->tTimer - FUK_STEP_START) / FUK_STEP_TIME;

        if (i >= FUK_STEPS)
        {
            DestroyAnimVisualTask(taskId);
            return;
        }
        FuK_PathPoint(i + 1, FUK_STEPS + 1, &x, &y);
        FuK_PathPoint(i + 2, FUK_STEPS + 1, &x2, &y2);
        x += (i & 1) ? 3 : -3; // linker- en rechtervoet
        y += (i & 1) ? 1 : -2;
        sprite = FuK_CreateSprite(task->tForm, x, y, 70, y > 82 ? FUK_FRAME_BOOT : FUK_FRAME_BOOT_SMALL);
        if (sprite != NULL)
        {
            // de afdruk wijst naar rechtsboven; de neus volgt de looprichting
            if (x2 < x)
                sprite->oam.matrixNum |= ST_OAM_HFLIP;
            if (y2 > y)
                sprite->oam.matrixNum |= ST_OAM_VFLIP;
            sprite->data[0] = FUK_STEP_LIFE;
            sprite->callback = SpriteCB_FuKPiece;
        }
    }
    task->tTimer++;
}
#undef tForm
#undef tTimer

// De klap: brokken steen of ijs, of bladeren, spatten van het doelwit. arg0: vorm
void AnimTask_FuTrailBurst(u8 taskId)
{
    static const s8 sSpeeds[][2] = { {-34, -44}, {-20, -58}, {-6, -50}, {10, -60}, {22, -48}, {36, -40}, {-40, -20}, {40, -18} };
    s32 x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s32 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + 6;

    for (u32 i = 0; i < ARRAY_COUNT(sSpeeds); i++)
    {
        struct Sprite *sprite = FuK_CreateSprite(gBattleAnimArgs[0], x, y, 3, FUK_FRAME_DEBRIS);

        if (sprite == NULL)
            break;
        sprite->data[0] = 28;
        sprite->data[1] = sSpeeds[i][0];
        sprite->data[2] = sSpeeds[i][1];
        if (i & 1)
            sprite->oam.matrixNum |= ST_OAM_HFLIP;
        if (i & 2)
            sprite->oam.matrixNum |= ST_OAM_VFLIP;
        sprite->callback = SpriteCB_FuKDebris;
    }
    DestroyAnimVisualTask(taskId);
}
