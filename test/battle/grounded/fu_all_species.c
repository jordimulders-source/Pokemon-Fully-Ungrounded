#include "global.h"
#include "test/battle.h"

// FU: elke soort in de ROM komt met elk van zijn abilities aan beide kanten het veld op, wordt geraakt door een
// contact- en een special move en krijgt een statverlaging. Vangt soorten en abilities die vastlopen.

SINGLE_BATTLE_TEST("Every species works in battle with each of its abilities")
{
    enum Species species = SPECIES_WOBBUFFET;
    enum Ability ability = ABILITY_SHADOW_TAG;
    for (enum Species j = SPECIES_NONE + 1; j < NUM_SPECIES; j++)
    {
        if (!IsSpeciesEnabled(j) || j == SPECIES_EGG)
            continue;
        for (u32 slot = 0; slot < NUM_ABILITY_SLOTS; slot++)
        {
            enum Ability a = gSpeciesInfo[j].abilities[slot];
            if (a == ABILITY_NONE || a == ABILITY_IMPOSTER || (slot > 0 && a == gSpeciesInfo[j].abilities[0]))
                continue;
            PARAMETRIZE_LABEL("%S %S", GetSpeciesName(j), gAbilitiesInfo[a].name) { species = j; ability = a; }
        }
    }
    GIVEN {
        PLAYER(species) { Ability(ability); MaxHP(999); HP(999); Attack(1); SpAttack(1); Moves(MOVE_POUND, MOVE_SWIFT, MOVE_GROWL, MOVE_CELEBRATE); }
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(species) { Ability(ability); MaxHP(999); HP(999); Attack(1); SpAttack(1); Moves(MOVE_POUND, MOVE_SWIFT, MOVE_GROWL, MOVE_CELEBRATE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_POUND); MOVE(opponent, MOVE_POUND); }
        TURN { MOVE(player, MOVE_SWIFT); MOVE(opponent, MOVE_GROWL); }
    } THEN {
        EXPECT_NE(player->species, SPECIES_NONE);
        EXPECT_NE(opponent->species, SPECIES_NONE);
    }
}
