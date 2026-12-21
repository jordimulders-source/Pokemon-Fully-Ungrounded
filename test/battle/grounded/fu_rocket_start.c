#include "global.h"
#include "test/battle.h"

// FU: Rocket Start (Capykart) = Attack +1 na elke priority-move die hij gebruikt.

SINGLE_BATTLE_TEST("Rocket Start raises Attack by one stage after every priority move")
{
    enum Move move1, move2;
    u32 boosts;

    PARAMETRIZE { move1 = MOVE_QUICK_ATTACK;  move2 = MOVE_QUICK_ATTACK;  boosts = 2; }
    PARAMETRIZE { move1 = MOVE_QUICK_ATTACK;  move2 = MOVE_SCRATCH;       boosts = 1; }
    PARAMETRIZE { move1 = MOVE_SCRATCH;       move2 = MOVE_SCRATCH;       boosts = 0; }
    PARAMETRIZE { move1 = MOVE_PROTECT;       move2 = MOVE_QUICK_ATTACK;  boosts = 2; }
    PARAMETRIZE { move1 = MOVE_STRAIGHT_LINE; move2 = MOVE_STRAIGHT_LINE; boosts = 1; } // de tweede keer op rij heeft geen prioriteit

    GIVEN {
        PLAYER(SPECIES_CAPYKART) { Ability(ABILITY_ROCKET_START); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, move1); }
        TURN { MOVE(player, move2); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move1, player);
        if (move1 != MOVE_SCRATCH)
            ABILITY_POPUP(player, ABILITY_ROCKET_START);
        else
            NOT ABILITY_POPUP(player, ABILITY_ROCKET_START);
        ANIMATION(ANIM_TYPE_MOVE, move2, player);
        if (boosts != 2)
            NOT ABILITY_POPUP(player, ABILITY_ROCKET_START);
        else
            ABILITY_POPUP(player, ABILITY_ROCKET_START);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE + boosts);
    }
}

SINGLE_BATTLE_TEST("Rocket Start activates on a miss, but not if the user can't move")
{
    u32 boosts;

    PARAMETRIZE { boosts = 1; }
    PARAMETRIZE { boosts = 0; }

    GIVEN {
        PLAYER(SPECIES_CAPYKART) { Ability(ABILITY_ROCKET_START); if (boosts == 0) Status1(STATUS1_SLEEP_TURN(3)); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        if (boosts == 1)
            TURN { MOVE(player, MOVE_QUICK_ATTACK, hit: FALSE); }
        else
            TURN { MOVE(player, MOVE_QUICK_ATTACK); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE + boosts);
    }
}
