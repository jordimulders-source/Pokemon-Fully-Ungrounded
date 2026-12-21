#include "global.h"
#include "test/battle.h"

// FU: Perpetual Motion (Cryomet) = niets houdt hem tegen: Speed kan niet omlaag (ook niet door paralyse),
// hij flincht niet, kan niet vastgezet worden en hazards doen niets.

SINGLE_BATTLE_TEST("Perpetual Motion prevents Speed drops")
{
    GIVEN {
        PLAYER(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SCARY_FACE); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE);
    }
}

SINGLE_BATTLE_TEST("Perpetual Motion prevents flinching")
{
    GIVEN {
        PLAYER(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_FAKE_OUT); MOVE(player, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FAKE_OUT, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, player);
    }
}

SINGLE_BATTLE_TEST("Perpetual Motion ignores entry hazards")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_STEALTH_ROCK); }
        TURN { SWITCH(player, 1); }
    } THEN {
        EXPECT_EQ(player->hp, player->maxHP);
    }
}

SINGLE_BATTLE_TEST("Perpetual Motion cannot be trapped")
{
    GIVEN {
        PLAYER(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_MEAN_LOOK); }
        TURN { SWITCH(player, 1); }
    } THEN {
        EXPECT_EQ(player->species, SPECIES_WOBBUFFET);
    }
}
