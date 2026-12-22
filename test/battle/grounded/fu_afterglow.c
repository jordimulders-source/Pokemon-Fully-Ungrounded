#include "global.h"
#include "test/battle.h"

// FU: Gengas: Afterglow (moves x1,3 in de eerste beurt op het veld).

SINGLE_BATTLE_TEST("Afterglow boosts moves by 30% on the first turn only", s16 first, s16 second)
{
    enum Ability ability;
    PARAMETRIZE { ability = ABILITY_AFTERGLOW; }
    PARAMETRIZE { ability = ABILITY_LEVITATE; }
    GIVEN {
        PLAYER(SPECIES_GENGAS) { Ability(ability); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(900); MaxHP(900); }
    } WHEN {
        TURN { MOVE(player, MOVE_SWIFT); }
        TURN { MOVE(player, MOVE_SWIFT); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].first);
        HP_BAR(opponent, captureDamage: &results[i].second);
    } FINALLY {
        EXPECT_MUL_EQ(results[1].first, Q_4_12(1.3), results[0].first);
        EXPECT_EQ(results[0].second, results[1].second);
    }
}

SINGLE_BATTLE_TEST("Afterglow works again after switching out and back in", s16 first, s16 second)
{
    enum Ability ability;
    PARAMETRIZE { ability = ABILITY_AFTERGLOW; }
    PARAMETRIZE { ability = ABILITY_LEVITATE; }
    GIVEN {
        PLAYER(SPECIES_GENGAS) { Ability(ability); }
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { HP(900); MaxHP(900); }
    } WHEN {
        TURN { SWITCH(player, 1); }
        TURN { SWITCH(player, 0); }
        TURN { MOVE(player, MOVE_SWIFT); }
        TURN { MOVE(player, MOVE_SWIFT); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].first);
        HP_BAR(opponent, captureDamage: &results[i].second);
    } FINALLY {
        EXPECT_MUL_EQ(results[1].first, Q_4_12(1.3), results[0].first);
        EXPECT_EQ(results[0].second, results[1].second);
    }
}
