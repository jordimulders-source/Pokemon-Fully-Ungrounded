#include "global.h"
#include "test/battle.h"

// FU: Full Throttle (Capykart) = Attack +1 na elke aanval met prioriteit (geen statusmoves zoals Protect).

SINGLE_BATTLE_TEST("Full Throttle raises Attack by one stage after every priority attack")
{
    enum Move move1, move2;
    u32 boosts;

    PARAMETRIZE { move1 = MOVE_QUICK_ATTACK;  move2 = MOVE_QUICK_ATTACK;  boosts = 2; }
    PARAMETRIZE { move1 = MOVE_QUICK_ATTACK;  move2 = MOVE_SCRATCH;       boosts = 1; }
    PARAMETRIZE { move1 = MOVE_SCRATCH;       move2 = MOVE_SCRATCH;       boosts = 0; }
    PARAMETRIZE { move1 = MOVE_PROTECT;       move2 = MOVE_SCRATCH;       boosts = 0; }
    PARAMETRIZE { move1 = MOVE_STRAIGHT_LINE; move2 = MOVE_STRAIGHT_LINE; boosts = 1; } // de tweede keer op rij heeft geen prioriteit

    GIVEN {
        PLAYER(SPECIES_CAPYKART) { Ability(ABILITY_FULL_THROTTLE); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, move1); }
        TURN { MOVE(player, move2); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move1, player);
        if (move1 != MOVE_SCRATCH && move1 != MOVE_PROTECT)
            ABILITY_POPUP(player, ABILITY_FULL_THROTTLE);
        else
            NOT ABILITY_POPUP(player, ABILITY_FULL_THROTTLE);
        ANIMATION(ANIM_TYPE_MOVE, move2, player);
        if (boosts != 2)
            NOT ABILITY_POPUP(player, ABILITY_FULL_THROTTLE);
        else
            ABILITY_POPUP(player, ABILITY_FULL_THROTTLE);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE + boosts);
    }
}

SINGLE_BATTLE_TEST("Full Throttle activates on a miss, but not if the user can't move")
{
    u32 boosts;

    PARAMETRIZE { boosts = 1; }
    PARAMETRIZE { boosts = 0; }

    GIVEN {
        PLAYER(SPECIES_CAPYKART) { Ability(ABILITY_FULL_THROTTLE); if (boosts == 0) Status1(STATUS1_SLEEP_TURN(3)); }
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
