#include "global.h"
#include "test/battle.h"

SINGLE_BATTLE_TEST("Sleep prevents the battler from using a move")
{
    u32 turns, j;
    PARAMETRIZE { turns = 1; }
    PARAMETRIZE { turns = 2; }
    PARAMETRIZE { turns = 3; }
    GIVEN {
        PLAYER(SPECIES_MOONKEY) { Status1(STATUS1_SLEEP_TURN(turns)); }
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        for (j = 0; j < turns; j++)
            TURN { MOVE(player, MOVE_CELEBRATE); }
    } SCENE {
        for (j = 0; j < turns - 1; j++)
            MESSAGE("Moonkey is fast asleep.");
        MESSAGE("Moonkey woke up!");
        STATUS_ICON(player, none: TRUE);
        MESSAGE("Moonkey used Celebrate!");
    }
}

SINGLE_BATTLE_TEST("Sleep: Spore affects grass types (Gen1-5)")
{
    GIVEN {
        WITH_CONFIG(B_POWDER_GRASS, GEN_5);
        ASSUME(IsPowderMove(MOVE_SPORE));
        PLAYER(SPECIES_MOONKEY);
        OPPONENT(SPECIES_CHIKORITA);
    } WHEN {
        TURN { MOVE(player, MOVE_SPORE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SPORE, player);
    }
}

SINGLE_BATTLE_TEST("Sleep: Spore doesn't affect grass types (Gen6+)")
{
    GIVEN {
        WITH_CONFIG(B_POWDER_GRASS, GEN_6);
        ASSUME(IsPowderMove(MOVE_SPORE));
        PLAYER(SPECIES_MOONKEY);
        OPPONENT(SPECIES_CHIKORITA);
    } WHEN {
        TURN { MOVE(player, MOVE_SPORE); }
    } SCENE {
        NOT ANIMATION(ANIM_TYPE_MOVE, MOVE_SPORE, player);
    }
}
