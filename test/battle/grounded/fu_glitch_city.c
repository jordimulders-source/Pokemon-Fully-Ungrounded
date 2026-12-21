#include "global.h"
#include "test/battle.h"

// FU: Missingraph.-lijn. Type Error (elke aanval van en op hem is neutraal) en Glitch City (5 beurten omgekeerde typetabel).

SINGLE_BATTLE_TEST("Type Error makes every attack on the holder neutral")
{
    enum Move move;
    // Malhydra is Electric/Bug: Fire en Rock zijn anders supereffectief, Grass en Fighting niet erg effectief
    PARAMETRIZE { move = MOVE_EMBER; }
    PARAMETRIZE { move = MOVE_ROCK_THROW; }
    PARAMETRIZE { move = MOVE_ABSORB; }
    PARAMETRIZE { move = MOVE_ROCK_SMASH; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_MALHYDRA) { Ability(ABILITY_TYPE_ERROR); }
    } WHEN {
        TURN { MOVE(player, move); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move, player);
        EFFECTIVENESS_SE(opponent, SE_EFFECTIVE);
        HP_BAR(opponent);
    }
}

SINGLE_BATTLE_TEST("Type Error lets the holder's attacks hit immune types for neutral damage")
{
    enum Species species;
    enum Move move;
    PARAMETRIZE { species = SPECIES_SANDSLASH; move = MOVE_THUNDER_SHOCK; } // Electric tegen Ground
    PARAMETRIZE { species = SPECIES_PIDGEOT; move = MOVE_EARTHQUAKE; }      // Ground tegen Flying
    PARAMETRIZE { species = SPECIES_DUSCLOPS; move = MOVE_TACKLE; }         // Normal tegen Ghost
    GIVEN {
        PLAYER(SPECIES_MALHYDRA) { Ability(ABILITY_TYPE_ERROR); }
        OPPONENT(species);
    } WHEN {
        TURN { MOVE(player, move); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move, player);
        EFFECTIVENESS_SE(opponent, SE_EFFECTIVE);
        HP_BAR(opponent);
    }
}

SINGLE_BATTLE_TEST("Type Error does not get around Levitate or Air Balloon")
{
    u32 item;
    enum Species species;
    enum Ability ability;
    PARAMETRIZE { species = SPECIES_FLYGON; ability = ABILITY_LEVITATE; item = ITEM_NONE; }
    PARAMETRIZE { species = SPECIES_WOBBUFFET; ability = ABILITY_SHADOW_TAG; item = ITEM_AIR_BALLOON; }
    GIVEN {
        PLAYER(SPECIES_MALHYDRA) { Ability(ABILITY_TYPE_ERROR); }
        OPPONENT(species) { Ability(ability); Item(item); }
    } WHEN {
        TURN { MOVE(player, MOVE_EARTHQUAKE); }
    } SCENE {
        NOT HP_BAR(opponent);
    }
}

SINGLE_BATTLE_TEST("Type Error is ignored by Mold Breaker")
{
    GIVEN {
        PLAYER(SPECIES_PINSIR) { Ability(ABILITY_MOLD_BREAKER); }
        OPPONENT(SPECIES_MALHYDRA) { Ability(ABILITY_TYPE_ERROR); }
    } WHEN {
        TURN { MOVE(player, MOVE_ROCK_THROW); }
    } SCENE {
        EFFECTIVENESS_SE(opponent, SE_SUPER_EFFECTIVE);
    }
}

SINGLE_BATTLE_TEST("Type Error takes neutral damage from Stealth Rock")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_MALHYDRA) { Ability(ABILITY_TYPE_ERROR); }
    } WHEN {
        TURN { MOVE(player, MOVE_STEALTH_ROCK); }
        TURN { SWITCH(opponent, 1); }
    } THEN {
        EXPECT_EQ(opponent->hp, opponent->maxHP - opponent->maxHP / 8);
    }
}

SINGLE_BATTLE_TEST("Glitch City turns type matchups upside down, immunities included")
{
    enum Species species;
    enum Move move;
    bool32 super;
    PARAMETRIZE { species = SPECIES_GOLDEEN; move = MOVE_EMBER; super = TRUE; }
    PARAMETRIZE { species = SPECIES_GOLDEEN; move = MOVE_THUNDER_SHOCK; super = FALSE; }
    PARAMETRIZE { species = SPECIES_SANDSLASH; move = MOVE_THUNDER_SHOCK; super = TRUE; }
    PARAMETRIZE { species = SPECIES_TORNADUS; move = MOVE_EARTHQUAKE; super = TRUE; } // Flying
    GIVEN {
        ASSUME(GetSpeciesType(SPECIES_GOLDEEN, 0) == TYPE_WATER && GetSpeciesType(SPECIES_GOLDEEN, 1) == TYPE_WATER);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(species);
    } WHEN {
        TURN { MOVE(player, MOVE_GLITCH_CITY); }
        TURN { MOVE(player, move); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_GLITCH_CITY, player);
        MESSAGE("Type matchups were turned upside down!");
        MESSAGE("The battlefield is stuck in Glitch City!");
        ANIMATION(ANIM_TYPE_MOVE, move, player);
        EFFECTIVENESS_SE(opponent, super ? SE_SUPER_EFFECTIVE : SE_NOT_EFFECTIVE);
    }
}

SINGLE_BATTLE_TEST("Glitch City lasts 5 turns")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_GOLDEEN);
    } WHEN {
        TURN { MOVE(player, MOVE_GLITCH_CITY); }
        TURN {}
        TURN {}
        TURN { MOVE(player, MOVE_EMBER); }
        TURN {}
        TURN { MOVE(player, MOVE_EMBER); }
    } SCENE {
        MESSAGE("Type matchups were turned upside down!");
        MESSAGE("The battlefield is stuck in Glitch City!");
        EFFECTIVENESS_SE(opponent, SE_SUPER_EFFECTIVE);
        MESSAGE("Type matchups returned to normal!");
        EFFECTIVENESS_SE(opponent, SE_NOT_EFFECTIVE);
    }
}

SINGLE_BATTLE_TEST("Glitch City ends when it is used again")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_GOLDEEN);
    } WHEN {
        TURN { MOVE(player, MOVE_GLITCH_CITY); MOVE(opponent, MOVE_GLITCH_CITY); }
        TURN { MOVE(player, MOVE_EMBER); }
    } SCENE {
        MESSAGE("Type matchups were turned upside down!");
        MESSAGE("The battlefield is stuck in Glitch City!");
        MESSAGE("Type matchups returned to normal!");
        NOT MESSAGE("The battlefield is stuck in Glitch City!");
        EFFECTIVENESS_SE(opponent, SE_NOT_EFFECTIVE);
    }
}

SINGLE_BATTLE_TEST("Glitch City does not change the matchups of a Pokémon with Type Error")
{
    GIVEN {
        PLAYER(SPECIES_MALHYDRA) { Ability(ABILITY_TYPE_ERROR); }
        OPPONENT(SPECIES_SUICUNE);
    } WHEN {
        TURN { MOVE(player, MOVE_GLITCH_CITY); }
        TURN { MOVE(player, MOVE_ABSORB); MOVE(opponent, MOVE_ROCK_THROW); }
    } SCENE {
        EFFECTIVENESS_SE(opponent, SE_EFFECTIVE);
        EFFECTIVENESS_SE(player, SE_EFFECTIVE);
    }
}

AI_SINGLE_BATTLE_TEST("Glitch City is used by the AI when inverted types help it, and not again while it is active")
{
    GIVEN {
        ASSUME(GetSpeciesType(SPECIES_GOLDEEN, 0) == TYPE_WATER && GetSpeciesType(SPECIES_GOLDEEN, 1) == TYPE_WATER);
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE | AI_FLAG_CHECK_VIABILITY | AI_FLAG_TRY_TO_FAINT | AI_FLAG_OMNISCIENT);
        PLAYER(SPECIES_GOLDEEN) { Moves(MOVE_WATER_GUN); }
        OPPONENT(SPECIES_ARCANINE) { Moves(MOVE_GLITCH_CITY, MOVE_EMBER); }
    } WHEN {
        TURN { MOVE(player, MOVE_WATER_GUN); EXPECT_MOVE(opponent, MOVE_GLITCH_CITY); }
        TURN { MOVE(player, MOVE_WATER_GUN); EXPECT_MOVE(opponent, MOVE_EMBER); }
    }
}

AI_SINGLE_BATTLE_TEST("Glitch City is not used by the AI when inverted types would hurt it")
{
    GIVEN {
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE | AI_FLAG_CHECK_VIABILITY | AI_FLAG_TRY_TO_FAINT | AI_FLAG_OMNISCIENT);
        PLAYER(SPECIES_GOLDEEN) { Moves(MOVE_WATER_GUN); }
        OPPONENT(SPECIES_WOBBUFFET) { Moves(MOVE_GLITCH_CITY, MOVE_THUNDER_SHOCK); }
    } WHEN {
        TURN { MOVE(player, MOVE_WATER_GUN); EXPECT_MOVE(opponent, MOVE_THUNDER_SHOCK); }
    }
}
