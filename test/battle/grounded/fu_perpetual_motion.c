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

SINGLE_BATTLE_TEST("Perpetual Motion shows its pop-up when a Speed drop is blocked")
{
    GIVEN {
        PLAYER(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SCARY_FACE); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_PERPETUAL_MOTION);
        MESSAGE("Cryomet's Speed was not lowered!");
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

DOUBLE_BATTLE_TEST("Perpetual Motion shows its pop-up in a double battle")
{
    GIVEN {
        PLAYER(SPECIES_HARVESTILT);
        PLAYER(SPECIES_PRINCADEE);
        OPPONENT(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
        OPPONENT(SPECIES_BOOTOO);
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_SCARY_FACE, target: opponentLeft); }
    } SCENE {
        ABILITY_POPUP(opponentLeft, ABILITY_PERPETUAL_MOTION);
        MESSAGE("The opposing Cryomet's Speed was not lowered!");
    }
}

DOUBLE_BATTLE_TEST("Perpetual Motion pop-up after the opposing partner fainted (showcase)")
{
    GIVEN {
        PLAYER(SPECIES_PRINCADEE) { Ability(ABILITY_INTIMIDATE); }
        PLAYER(SPECIES_CURIQUI);
        PLAYER(SPECIES_HARVESTILT) { Ability(ABILITY_PLOWSHARE); }
        OPPONENT(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
        OPPONENT(SPECIES_BOOTOO) { Ability(ABILITY_ILL_OMEN); HP(1); }
    } WHEN {
        TURN { SWITCH(playerRight, 2); MOVE(playerLeft, MOVE_CROWN_FLARE, target: opponentRight); MOVE(opponentLeft, MOVE_SNOWSCAPE); }
        TURN { MOVE(playerRight, MOVE_SCARY_FACE, target: opponentLeft); MOVE(playerLeft, MOVE_CROWN_FLARE, target: opponentLeft); MOVE(opponentLeft, MOVE_GRAVITY_ASSIST, target: playerLeft); }
    } SCENE {
        ABILITY_POPUP(opponentLeft, ABILITY_PERPETUAL_MOTION);
        MESSAGE("The opposing Cryomet's Speed was not lowered!");
    }
}

WILD_BATTLE_TEST("Perpetual Motion shows its pop-up against a wild Cryomet")
{
    GIVEN {
        PLAYER(SPECIES_HARVESTILT);
        OPPONENT(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
    } WHEN {
        TURN { MOVE(player, MOVE_SCARY_FACE); }
    } SCENE {
        ABILITY_POPUP(opponent, ABILITY_PERPETUAL_MOTION);
        MESSAGE("The wild Cryomet's Speed was not lowered!");
    }
}

DOUBLE_BATTLE_TEST("Perpetual Motion pop-up while an opposing Ill Omen Bootoo is on the field")
{
    GIVEN {
        PLAYER(SPECIES_HARVESTILT);
        PLAYER(SPECIES_PRINCADEE);
        OPPONENT(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
        OPPONENT(SPECIES_BOOTOO) { Ability(ABILITY_ILL_OMEN); }
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_SCARY_FACE, target: opponentLeft); }
    } SCENE {
        ABILITY_POPUP(opponentLeft, ABILITY_PERPETUAL_MOTION);
        MESSAGE("The opposing Cryomet's Speed was not lowered!");
    }
}

DOUBLE_BATTLE_TEST("Ill Omen does not stop a status move's own effect (Scary Face)")
{
    GIVEN {
        PLAYER(SPECIES_HARVESTILT);
        PLAYER(SPECIES_PRINCADEE);
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_BOOTOO) { Ability(ABILITY_ILL_OMEN); }
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_SCARY_FACE, target: opponentLeft); }
    } THEN {
        EXPECT_EQ(opponentLeft->statStages[STAT_SPEED], DEFAULT_STAT_STAGE - 2);
    }
}

DOUBLE_BATTLE_TEST("Perpetual Motion pop-up in the full showcase sequence")
{
    GIVEN {
        PLAYER(SPECIES_PRINCADEE) { Level(50); Ability(ABILITY_INTIMIDATE); }
        PLAYER(SPECIES_CURIQUI) { Level(50); }
        PLAYER(SPECIES_HARVESTILT) { Level(50); Ability(ABILITY_PLOWSHARE); }
        OPPONENT(SPECIES_CRYOMET) { Level(50); Ability(ABILITY_PERPETUAL_MOTION); }
        OPPONENT(SPECIES_BOOTOO) { Level(50); Ability(ABILITY_ILL_OMEN); }
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_CROWN_FLARE, target: opponentRight); MOVE(playerRight, MOVE_STARDUST, target: opponentLeft); MOVE(opponentLeft, MOVE_SNOWSCAPE); MOVE(opponentRight, MOVE_CELEBRATE); }
        TURN { MOVE(playerLeft, MOVE_CELEBRATE); MOVE(playerRight, MOVE_HERBAL_GIFT, target: playerLeft); MOVE(opponentLeft, MOVE_AURORA_VEIL); MOVE(opponentRight, MOVE_CELEBRATE); }
        TURN { SWITCH(playerRight, 2); MOVE(playerLeft, MOVE_CELEBRATE); MOVE(opponentLeft, MOVE_CELEBRATE); MOVE(opponentRight, MOVE_CELEBRATE); }
        TURN { MOVE(playerRight, MOVE_SCARY_FACE, target: opponentLeft); MOVE(playerLeft, MOVE_CELEBRATE); MOVE(opponentLeft, MOVE_CELEBRATE); MOVE(opponentRight, MOVE_CELEBRATE); }
    } SCENE {
        ABILITY_POPUP(playerRight, ABILITY_PLOWSHARE);
        ABILITY_POPUP(opponentLeft, ABILITY_PERPETUAL_MOTION);
        MESSAGE("The opposing Cryomet's Speed was not lowered!");
    }
}

// FU (Jordi, 21 dec: "Perpetual Motion mag ook een soort mold breaker melding vooraf")
SINGLE_BATTLE_TEST("Perpetual Motion announces itself on switch-in like Mold Breaker")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
    } WHEN {
        TURN { }
    } SCENE {
        ABILITY_POPUP(opponent, ABILITY_PERPETUAL_MOTION);
        MESSAGE("The opposing Cryomet can't be stopped!");
    }
}
