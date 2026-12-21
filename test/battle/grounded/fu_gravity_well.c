#include "global.h"
#include "test/battle.h"

// FU: Gravity Well (Stellet-lijn) = Speed van tegenstanders -1 bij binnenkomst.

SINGLE_BATTLE_TEST("Gravity Well lowers the opponent's Speed by one stage on switch-in")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_SINGULORD) { Ability(ABILITY_GRAVITY_WELL); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { SWITCH(player, 1); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_GRAVITY_WELL);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, opponent);
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_SPEED], DEFAULT_STAT_STAGE - 1);
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE);
    }
}

DOUBLE_BATTLE_TEST("Gravity Well lowers the Speed of both opponents but not of the ally")
{
    GIVEN {
        PLAYER(SPECIES_STELLET) { Ability(ABILITY_GRAVITY_WELL); }
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } SCENE {
        ABILITY_POPUP(playerLeft, ABILITY_GRAVITY_WELL);
    } THEN {
        EXPECT_EQ(opponentLeft->statStages[STAT_SPEED], DEFAULT_STAT_STAGE - 1);
        EXPECT_EQ(opponentRight->statStages[STAT_SPEED], DEFAULT_STAT_STAGE - 1);
        EXPECT_EQ(playerRight->statStages[STAT_SPEED], DEFAULT_STAT_STAGE);
    }
}

SINGLE_BATTLE_TEST("Gravity Well is blocked by Clear Body")
{
    GIVEN {
        PLAYER(SPECIES_SUPERNYX) { Ability(ABILITY_GRAVITY_WELL); }
        OPPONENT(SPECIES_METAGROSS) { Ability(ABILITY_CLEAR_BODY); }
    } WHEN {
        TURN {}
    } SCENE {
        ABILITY_POPUP(player, ABILITY_GRAVITY_WELL);
        ABILITY_POPUP(opponent, ABILITY_CLEAR_BODY);
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_SPEED], DEFAULT_STAT_STAGE);
    }
}
