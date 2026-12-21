#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Time Stop, signature van de Grainglass-lijn (Jordi, 21 dec).

TEST("Time Stop: Psychic, special, 40 power, 100 acc, 10 PP, priority +3")
{
    EXPECT_EQ(GetMoveType(MOVE_TIME_STOP), TYPE_PSYCHIC);
    EXPECT_EQ(GetMovePower(MOVE_TIME_STOP), 40);
    EXPECT_EQ(GetMoveAccuracy(MOVE_TIME_STOP), 100);
    EXPECT_EQ(GetMovePP(MOVE_TIME_STOP), 10);
    EXPECT_EQ(GetMovePriority(MOVE_TIME_STOP), 3);
    EXPECT_EQ(GetMoveCategory(MOVE_TIME_STOP), DAMAGE_CATEGORY_SPECIAL);
}

SINGLE_BATTLE_TEST("Time Stop kost het doelwit zijn beurt en werkt alleen in de eerste beurt")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(1); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); }
    } WHEN {
        TURN { MOVE(player, MOVE_TIME_STOP); MOVE(opponent, MOVE_CELEBRATE); }
        TURN { MOVE(player, MOVE_TIME_STOP); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TIME_STOP, player);
        MESSAGE("The opposing Wobbuffet flinched and couldn't move!");
        NOT ANIMATION(ANIM_TYPE_MOVE, MOVE_TIME_STOP, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
    }
}
