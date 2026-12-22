#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Pole Position, signature Capykart (Jordi, 22 dec).

TEST("Pole Position: Normal, physical, 55 power, 100 acc, 10 PP, +3 priority")
{
    EXPECT_EQ(GetMoveType(MOVE_POLE_POSITION), TYPE_NORMAL);
    EXPECT_EQ(GetMovePower(MOVE_POLE_POSITION), 55);
    EXPECT_EQ(GetMoveAccuracy(MOVE_POLE_POSITION), 100);
    EXPECT_EQ(GetMovePP(MOVE_POLE_POSITION), 10);
    EXPECT_EQ(GetMovePriority(MOVE_POLE_POSITION), 3);
    EXPECT_EQ(GetMoveCategory(MOVE_POLE_POSITION), DAMAGE_CATEGORY_PHYSICAL);
}

SINGLE_BATTLE_TEST("Pole Position goes before other priority attacks and triggers Full Throttle")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_QUICK_ATTACK; }
    PARAMETRIZE { move = MOVE_EXTREME_SPEED; }
    GIVEN {
        PLAYER(SPECIES_CAPYKART) { Ability(ABILITY_FULL_THROTTLE); Speed(1); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); }
    } WHEN {
        TURN { MOVE(player, MOVE_POLE_POSITION); MOVE(opponent, move); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_POLE_POSITION, player);
        ABILITY_POPUP(player, ABILITY_FULL_THROTTLE);
        ANIMATION(ANIM_TYPE_MOVE, move, opponent);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE + 1);
    }
}
