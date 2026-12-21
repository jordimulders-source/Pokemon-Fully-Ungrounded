// FU: animatie-onderdelen voor Calamity (signature Blasphlamous). Script in data/battle_anim_scripts_fu_k.s.
#include "global.h"
#include "battle_anim.h"
#include "sprite.h"
#include "constants/battle_anim.h"

// Paarse helvlam die onder het doelwit opspuit (de geiser van Fiery Wrath, maar op het doelwit).
// arg1: x-verschuiving, arg2: y-verschuiving
static void SpriteCB_FuKGeyserTarget(struct Sprite *sprite)
{
    sprite->x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + gBattleAnimArgs[1];
    sprite->y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[2];
    sprite->data[0] = gBattleAnimArgs[1] > 0 ? 1 : -1;
    sprite->callback = AnimMudSportDirtRising;
}

const struct SpriteTemplate gFuKCalamityGeyserSpriteTemplate =
{
    .tileTag = ANIM_TAG_PURPLE_RING,
    .paletteTag = ANIM_TAG_PURPLE_RING,
    .oam = &gOamData_AffineDouble_ObjNormal_16x32,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gAffineAnims_ShadowBall,
    .callback = SpriteCB_FuKGeyserTarget,
};
