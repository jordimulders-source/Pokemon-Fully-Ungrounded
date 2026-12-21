#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Grand Finale, signature Pyrowyrm (Jordi, 21 dec).

TEST("Grand Finale: Fairy, special, 150 power, 90 acc, 5 PP")
{
    EXPECT_EQ(GetMoveType(MOVE_GRAND_FINALE), TYPE_FAIRY);
    EXPECT_EQ(GetMovePower(MOVE_GRAND_FINALE), 150);
    EXPECT_EQ(GetMoveAccuracy(MOVE_GRAND_FINALE), 90);
    EXPECT_EQ(GetMovePP(MOVE_GRAND_FINALE), 5);
    EXPECT_EQ(GetMoveCategory(MOVE_GRAND_FINALE), DAMAGE_CATEGORY_SPECIAL);
}

SINGLE_BATTLE_TEST("Grand Finale laat de gebruiker de volgende beurt afkoelen")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { HP(1000); MaxHP(1000); }
    } WHEN {
        TURN { MOVE(player, MOVE_GRAND_FINALE); }
        TURN { SKIP_TURN(player); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_GRAND_FINALE, player);
        MESSAGE("Wobbuffet must recharge!");
    }
}
