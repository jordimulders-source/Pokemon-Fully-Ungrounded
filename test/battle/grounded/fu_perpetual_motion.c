#include "global.h"
#include "test/battle.h"

// FU: Perpetual Motion (Cryomet) = niets houdt hem tegen: Speed kan niet omlaag (ook niet door paralyse),
// hij flincht niet, kan niet vastgezet worden en hazards doen niets.

SINGLE_BATTLE_TEST("Perpetual Motion prevents Speed drops")
{
    GIVEN {
        PLAYER(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
        OPPONENT(SPECIES_MOONKEY);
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
        OPPONENT(SPECIES_MOONKEY);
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
        OPPONENT(SPECIES_MOONKEY);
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
        PLAYER(SPECIES_MOONKEY);
        PLAYER(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
        OPPONENT(SPECIES_MOONKEY);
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
        PLAYER(SPECIES_MOONKEY);
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        TURN { MOVE(opponent, MOVE_MEAN_LOOK); }
        TURN { SWITCH(player, 1); }
    } THEN {
        EXPECT_EQ(player->species, SPECIES_MOONKEY);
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
        OPPONENT(SPECIES_MOONKEY);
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
        PLAYER(SPECIES_MOONKEY);
        OPPONENT(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
    } WHEN {
        TURN { }
    } SCENE {
        ABILITY_POPUP(opponent, ABILITY_PERPETUAL_MOTION);
        MESSAGE("The opposing Cryomet can't be stopped!");
    }
}

// Jordi, 30 dec: "perpetual motion kan nooit speed drops krijgen"
SINGLE_BATTLE_TEST("Perpetual Motion keeps its Speed boosts when a move resets, steals, inverts or swaps them")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_SKUNK_SPRAY; }
    PARAMETRIZE { move = MOVE_CLEAR_SMOG; }
    PARAMETRIZE { move = MOVE_TWIN_TAILS; }
    PARAMETRIZE { move = MOVE_SPECTRAL_THIEF; }
    PARAMETRIZE { move = MOVE_HAZE; }
    PARAMETRIZE { move = MOVE_TOPSY_TURVY; }
    PARAMETRIZE { move = MOVE_HEART_SWAP; }
    GIVEN {
        PLAYER(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); Speed(10); }
        OPPONENT(SPECIES_MACHAMP) { Speed(1); }
    } WHEN {
        TURN { MOVE(player, MOVE_AGILITY); MOVE(opponent, move); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move, opponent);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + 2);
    }
}

SINGLE_BATTLE_TEST("Twin Tails steals another boost from a Perpetual Motion holder")
{
    GIVEN {
        PLAYER(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); Speed(10); }
        OPPONENT(SPECIES_MACHAMP) { Speed(1); }
    } WHEN {
        TURN { MOVE(player, MOVE_AGILITY); }
        TURN { MOVE(player, MOVE_HOWL); MOVE(opponent, MOVE_TWIN_TAILS); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + 2);
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
        EXPECT_EQ(opponent->statStages[STAT_ATK], DEFAULT_STAT_STAGE + 1);
    }
}

SINGLE_BATTLE_TEST("Perpetual Motion also blocks Speed drops from the holder's own move")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_HAMMER_ARM; }
    PARAMETRIZE { move = MOVE_CURSE; }
    GIVEN {
        PLAYER(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        TURN { MOVE(player, move); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move, player);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE);
        if (move == MOVE_CURSE)
            EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE + 1);
    }
}

// Jordi, 30 dec: "als de ability van cryomet verdwijnt of wordt uitgeschakeld dan dus wel he"
SINGLE_BATTLE_TEST("Perpetual Motion no longer protects Speed once the ability is suppressed or replaced")
{
    enum Move remove, move;
    s32 stage;
    PARAMETRIZE { remove = MOVE_GASTRO_ACID; move = MOVE_SKUNK_SPRAY; stage = 0; }
    PARAMETRIZE { remove = MOVE_GASTRO_ACID; move = MOVE_TWIN_TAILS;  stage = 1; }
    PARAMETRIZE { remove = MOVE_GASTRO_ACID; move = MOVE_SCARY_FACE;  stage = 0; }
    PARAMETRIZE { remove = MOVE_WORRY_SEED;  move = MOVE_SKUNK_SPRAY; stage = 0; }
    PARAMETRIZE { remove = MOVE_WORRY_SEED;  move = MOVE_TWIN_TAILS;  stage = 1; }
    PARAMETRIZE { remove = MOVE_WORRY_SEED;  move = MOVE_SCARY_FACE;  stage = 0; }
    GIVEN {
        PLAYER(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); Speed(10); }
        OPPONENT(SPECIES_MACHAMP) { Speed(1); }
    } WHEN {
        TURN { MOVE(player, MOVE_AGILITY); MOVE(opponent, remove); }
        TURN { MOVE(opponent, move); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + stage);
    }
}

SINGLE_BATTLE_TEST("Perpetual Motion does not protect Speed under Neutralizing Gas")
{
    GIVEN {
        PLAYER(SPECIES_CRYOMET) { Ability(ABILITY_PERPETUAL_MOTION); }
        OPPONENT(SPECIES_WEEZING) { Ability(ABILITY_NEUTRALIZING_GAS); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_SCARY_FACE); }
        TURN { MOVE(player, MOVE_HAMMER_ARM); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE - 3);
    }
}
