// FU: animatie-onderdelen voor Calamity (signature Blasphlamous). Script in data/battle_anim_scripts_fu_l.s.
#include "global.h"
#include "battle_anim.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"

// Paarse helvlam die onder het doelwit opspuit (de geiser van Fiery Wrath, maar op het doelwit).
// arg1: x-verschuiving, arg2: y-verschuiving
static void SpriteCB_FuLGeyserTarget(struct Sprite *sprite)
{
    sprite->x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + gBattleAnimArgs[1];
    sprite->y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[2];
    sprite->data[0] = gBattleAnimArgs[1] > 0 ? 1 : -1;
    sprite->callback = AnimMudSportDirtRising;
}

const struct SpriteTemplate gFuLCalamityGeyserSpriteTemplate =
{
    .tileTag = ANIM_TAG_PURPLE_RING,
    .paletteTag = ANIM_TAG_PURPLE_RING,
    .oam = &gOamData_AffineDouble_ObjNormal_16x32,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gAffineAnims_ShadowBall,
    .callback = SpriteCB_FuLGeyserTarget,
};

// Helse dwaallichten: de dwaallichten van Will-O-Wisp, maar sneller (Jordi, 21 dec: "hij moest alleen sneller").
// Zelfde beweging (opstijgen en heen en weer zweven bij de gebruiker, dan naar het doelwit), maar de zweeffase
// duurt 14 i.p.v. 31 frames en de vlucht gaat 3x zo snel. arg2: animatienummer van het lichtje (0-3).
static void SpriteCB_FuLFastWispOrb_Fly(struct Sprite *sprite)
{
    if (!AnimTranslateLinear(sprite))
    {
        sprite->x2 += Sin(sprite->data[5], 16);
        sprite->data[5] = (sprite->data[5] + 8) & 0xFF;
    }
    else
    {
        DestroyAnimSprite(sprite);
    }
}

static void SpriteCB_FuLFastWispOrb(struct Sprite *sprite)
{
    switch (sprite->data[0])
    {
    case 0:
        InitSpritePosToAnimAttacker(sprite, FALSE);
        StartSpriteAnim(sprite, gBattleAnimArgs[2]);
        sprite->data[4] = IsOnPlayerSide(gBattleAnimAttacker) ? -4 : 4;
        sprite->oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
        sprite->data[0]++;
        break;
    case 1:
        sprite->data[1] += 384;
        sprite->y2 = IsOnPlayerSide(gBattleAnimAttacker) ? (sprite->data[1] >> 8) : -(sprite->data[1] >> 8);
        sprite->x2 = Sin(sprite->data[2], sprite->data[4]);
        sprite->data[2] = (sprite->data[2] + 8) & 0xFF;
        sprite->data[0]++;
        break;
    case 2:
        sprite->x2 = Sin(sprite->data[2], sprite->data[4]);
        sprite->data[2] = (sprite->data[2] + 8) & 0xFF;
        if (++sprite->data[3] == 14)
        {
            sprite->x += sprite->x2;
            sprite->y += sprite->y2;
            sprite->x2 = 0;
            sprite->y2 = 0;
            sprite->data[0] = 768;
            sprite->data[1] = sprite->x;
            sprite->data[2] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
            sprite->data[3] = sprite->y;
            sprite->data[4] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
            sprite->data[5] = 0;
            InitAnimLinearTranslationWithSpeed(sprite);
            sprite->callback = SpriteCB_FuLFastWispOrb_Fly;
        }
        break;
    }
}

const struct SpriteTemplate gFuLFastWispOrbSpriteTemplate =
{
    .tileTag = ANIM_TAG_WISP_ORB,
    .paletteTag = ANIM_TAG_WISP_ORB,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = gAnims_WillOWispOrb,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuLFastWispOrb,
};
