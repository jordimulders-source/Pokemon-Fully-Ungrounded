#include "global.h"
#include "test/battle.h"

// FU: Plowshare (Harvestilt) = Defog bij binnenkomst; alleen Grassy Terrain blijft staan.

SINGLE_BATTLE_TEST("Plowshare clears hazards on both sides and the foe's screens on entry")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_HARVESTILT) { Ability(ABILITY_PLOWSHARE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SPIKES); MOVE(opponent, MOVE_STEALTH_ROCK); }
        TURN { MOVE(opponent, MOVE_REFLECT); }
        TURN { SWITCH(player, 1); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_PLOWSHARE);
        MESSAGE("Harvestilt plowed up the field!");
    } THEN {
        EXPECT(!AreAnyHazardsOnSide(B_SIDE_PLAYER));
        EXPECT(!AreAnyHazardsOnSide(B_SIDE_OPPONENT));
        EXPECT(!(gSideStatuses[B_SIDE_OPPONENT] & SIDE_STATUS_REFLECT));
    }
}

SINGLE_BATTLE_TEST("Plowshare removes Electric Terrain but leaves Grassy Terrain")
{
    u32 move;
    PARAMETRIZE { move = MOVE_ELECTRIC_TERRAIN; }
    PARAMETRIZE { move = MOVE_GRASSY_TERRAIN; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_HARVESTILT) { Ability(ABILITY_PLOWSHARE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, move); }
        TURN { SWITCH(player, 1); }
    } SCENE {
        if (move == MOVE_ELECTRIC_TERRAIN)
            ABILITY_POPUP(player, ABILITY_PLOWSHARE);
        else
            NOT ABILITY_POPUP(player, ABILITY_PLOWSHARE);
    } THEN {
        if (move == MOVE_ELECTRIC_TERRAIN)
            EXPECT_EQ(gFieldTimers.terrain, B_TERRAIN_NONE);
        else
            EXPECT_EQ(gFieldTimers.terrain, B_TERRAIN_GRASSY);
    }
}

SINGLE_BATTLE_TEST("Plowshare does not trigger on an empty field")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_HARVESTILT) { Ability(ABILITY_PLOWSHARE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { SWITCH(player, 1); }
        TURN { MOVE(opponent, MOVE_STEALTH_ROCK); }
    } SCENE {
        NOT ABILITY_POPUP(player, ABILITY_PLOWSHARE);
    } THEN {
        EXPECT(AreAnyHazardsOnSide(B_SIDE_PLAYER));
    }
}
