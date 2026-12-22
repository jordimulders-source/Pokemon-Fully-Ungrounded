#include "global.h"
#include "test/battle.h"

// FU: Rhythmic (Hitmongroove) = Speed +1 na elke sound move op het veld, van wie dan ook.

SINGLE_BATTLE_TEST("Rhythmic raises Speed by one stage after any sound move")
{
    enum Move move1, move2;
    u32 boosts;

    PARAMETRIZE { move1 = MOVE_HYPER_VOICE; move2 = MOVE_CELEBRATE;   boosts = 1; }
    PARAMETRIZE { move1 = MOVE_CELEBRATE;   move2 = MOVE_HYPER_VOICE; boosts = 1; }
    PARAMETRIZE { move1 = MOVE_GROWL;       move2 = MOVE_HYPER_VOICE; boosts = 2; }
    PARAMETRIZE { move1 = MOVE_PROTECT;     move2 = MOVE_HYPER_VOICE; boosts = 1; }
    PARAMETRIZE { move1 = MOVE_SCRATCH;     move2 = MOVE_SCRATCH;     boosts = 0; }

    GIVEN {
        ASSUME(IsSoundMove(MOVE_HYPER_VOICE));
        ASSUME(IsSoundMove(MOVE_GROWL));
        PLAYER(SPECIES_HITMONGROOVE) { Ability(ABILITY_RHYTHMIC); HP(999); MaxHP(999); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, move1); MOVE(opponent, move2); }
    } SCENE {
        if (boosts != 0)
            ABILITY_POPUP(player, ABILITY_RHYTHMIC);
        else
            NOT ABILITY_POPUP(player, ABILITY_RHYTHMIC);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + boosts);
    }
}

DOUBLE_BATTLE_TEST("Rhythmic activates once per spread sound move, for every battler with Rhythmic")
{
    GIVEN {
        PLAYER(SPECIES_HITMONGROOVE) { Ability(ABILITY_RHYTHMIC); }
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_HITMONGROOVE) { Ability(ABILITY_RHYTHMIC); HP(999); MaxHP(999); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(playerRight, MOVE_HYPER_VOICE); }
    } THEN {
        EXPECT_EQ(playerLeft->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + 1);
        EXPECT_EQ(opponentLeft->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + 1);
        EXPECT_EQ(playerRight->statStages[STAT_SPEED], DEFAULT_STAT_STAGE);
    }
}

SINGLE_BATTLE_TEST("Rhythmic doesn't activate if the sound move can't be used")
{
    GIVEN {
        PLAYER(SPECIES_HITMONGROOVE) { Ability(ABILITY_RHYTHMIC); }
        OPPONENT(SPECIES_WOBBUFFET) { Status1(STATUS1_SLEEP_TURN(3)); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_HYPER_VOICE); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE);
    }
}
