#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Trail Mix, signature Gnometrotter (Jordi, 21 dec).

SINGLE_BATTLE_TEST("Trail Mix: zonder weer 50 Fairy, verlaagt soms Attack")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_DRATINI) { HP(500); MaxHP(500); }
    } WHEN {
        TURN { MOVE(player, MOVE_TRAIL_MIX); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TRAIL_MIX, player);
        MESSAGE("It's super effective!");
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_ATK], DEFAULT_STAT_STAGE - 1);
    }
}

SINGLE_BATTLE_TEST("Trail Mix: elke vorm van Gnometrotter krijgt zijn eigen type en bijeffect")
{
    enum Species vorm, doel;
    PARAMETRIZE { vorm = SPECIES_GNOMETROTTER_ROCK;  doel = SPECIES_CHARMANDER; }
    PARAMETRIZE { vorm = SPECIES_GNOMETROTTER_ICE;   doel = SPECIES_TRAPINCH; }
    PARAMETRIZE { vorm = SPECIES_GNOMETROTTER_GRASS; doel = SPECIES_SQUIRTLE; }
    GIVEN {
        PLAYER(vorm);
        OPPONENT(doel) { HP(900); MaxHP(900); }
    } WHEN {
        TURN { MOVE(player, MOVE_TRAIL_MIX); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TRAIL_MIX, player);
        MESSAGE("It's super effective!");
        if (vorm == SPECIES_GNOMETROTTER_ICE)
            STATUS_ICON(opponent, freeze: TRUE);
        else if (vorm == SPECIES_GNOMETROTTER_GRASS)
            STATUS_ICON(opponent, paralysis: TRUE);
    } THEN {
        if (vorm == SPECIES_GNOMETROTTER_ROCK)
            EXPECT_EQ(opponent->statStages[STAT_ACC], DEFAULT_STAT_STAGE - 1);
    }
}

SINGLE_BATTLE_TEST("Trail Mix: het bijeffect heeft 20% kans")
{
    PASSES_RANDOMLY(20, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        PLAYER(SPECIES_GNOMETROTTER_GRASS);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_TRAIL_MIX); }
    } SCENE {
        STATUS_ICON(opponent, paralysis: TRUE);
    }
}

SINGLE_BATTLE_TEST("Trail Mix: Weather Ball zelf heeft geen bijeffect")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_WEATHER_BALL); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_WEATHER_BALL, player);
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
    }
}
