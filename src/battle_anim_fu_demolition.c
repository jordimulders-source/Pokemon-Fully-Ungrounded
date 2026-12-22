// FU: eigen animatie-onderdelen voor Demolition (signature Bibuilder): de stammen van zijn dam vliegen
// tollend in een boog op het doelwit. Script in data/battle_anim_scripts_fu_demolition.s.
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_demolition.h"
#include "sprite.h"
#include "constants/battle_anim.h"

static void AnimFuDemolitionPiece(struct Sprite *sprite);

static const union AnimCmd sAnim_Piece[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_Piece[] = { sAnim_Piece };

static const union AffineAnimCmd sAffine_SpinRight[] = { AFFINEANIMCMD_FRAME(0, 0, -12, 1), AFFINEANIMCMD_JUMP(0) };
static const union AffineAnimCmd sAffine_SpinLeft[] = { AFFINEANIMCMD_FRAME(0, 0, 12, 1), AFFINEANIMCMD_JUMP(0) };
static const union AffineAnimCmd *const sAffineAnims_Piece[] = { sAffine_SpinRight, sAffine_SpinLeft };

const struct SpriteTemplate gFuDemolitionLogSpriteTemplate =
{
    .tileTag = ANIM_TAG_WOOD_HAMMER,
    .paletteTag = ANIM_TAG_WOOD_HAMMER,
    .oam = &gOamData_AffineNormal_ObjNormal_32x32,
    .anims = sAnims_Piece,
    .images = NULL,
    .affineAnims = sAffineAnims_Piece,
    .callback = AnimFuDemolitionPiece,
};

const struct SpriteTemplate gFuDemolitionBranchSpriteTemplate =
{
    .tileTag = ANIM_TAG_BRANCH,
    .paletteTag = ANIM_TAG_BRANCH,
    .oam = &gOamData_AffineNormal_ObjNormal_32x32,
    .anims = sAnims_Piece,
    .images = NULL,
    .affineAnims = sAffineAnims_Piece,
    .callback = AnimFuDemolitionPiece,
};

static void AnimFuDemolitionPiece_Step(struct Sprite *sprite)
{
    if (TranslateAnimHorizontalArc(sprite))
        DestroyAnimSprite(sprite);
}

// arg0/arg1: plek in de dam (zoals gBeaverDamLogSpriteTemplate), arg2/arg3: afwijking bij het doelwit,
// arg4: duur, arg5: booghoogte (negatief = omhoog)
static void AnimFuDemolitionPiece(struct Sprite *sprite)
{
    bool32 playerSide = GetBattlerSide(gBattleAnimAttacker) == B_SIDE_PLAYER;

    sprite->x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) + gBattleAnimArgs[0];
    sprite->y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[1];
    if (playerSide)
        sprite->y -= 26; // zelfde hoogte als de dam van Beaver Dam
    sprite->data[0] = gBattleAnimArgs[4];
    sprite->data[2] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + gBattleAnimArgs[2];
    sprite->data[4] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[3];
    sprite->data[5] = gBattleAnimArgs[5];
    InitAnimArcTranslation(sprite);
    StartSpriteAffineAnim(sprite, playerSide ? 0 : 1);
    sprite->callback = AnimFuDemolitionPiece_Step;
}

// aantal lagen van de dam (0 = geen dam); een Stockpile zonder dam telt niet
void AnimTask_FuDemolitionLayers(u8 taskId)
{
    u32 layers = 0;

    if (gBattleMons[gBattleAnimAttacker].volatiles.beaverDam && gAnimDisableStructPtr != NULL)
        layers = gAnimDisableStructPtr->stockpileCounter;
    gBattleAnimArgs[ARG_RET_ID] = min(layers, 3);
    DestroyAnimVisualTask(taskId);
}
