#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Bone Crusher, signature Alphyena (Jordi, 21 dec).

TEST("Bone Crusher: Fighting, physical, 85 power, 100 acc, 10 PP, biting")
{
    EXPECT_EQ(GetMoveType(MOVE_BONE_CRUSHER), TYPE_FIGHTING);
    EXPECT_EQ(GetMovePower(MOVE_BONE_CRUSHER), 85);
    EXPECT_EQ(GetMoveAccuracy(MOVE_BONE_CRUSHER), 100);
    EXPECT_EQ(GetMovePP(MOVE_BONE_CRUSHER), 10);
    EXPECT_EQ(GetMoveCategory(MOVE_BONE_CRUSHER), DAMAGE_CATEGORY_PHYSICAL);
    EXPECT(IsBitingMove(MOVE_BONE_CRUSHER));
}

SINGLE_BATTLE_TEST("Bone Crusher lowers Defense 20% of the time")
{
    PASSES_RANDOMLY(20, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_BONE_CRUSHER); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_BONE_CRUSHER, player);
        MESSAGE("The opposing Wobbuffet's Defense fell!");
    }
}
