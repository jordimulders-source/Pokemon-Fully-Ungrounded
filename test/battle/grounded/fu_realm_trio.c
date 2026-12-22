#include "global.h"
#include "test/battle.h"

// FU: Realm Trio. Upper Realm (Kunturay): geen statverhogingen; Living Realm (Pumakay): nooit supereffectief;
// Lower Realm (Yakuray): geen herstel. Signatures: Sunfall, Reclaim, Undertow.

SINGLE_BATTLE_TEST("Upper Realm stops foes from raising their stats, but not from losing them")
{
    GIVEN {
        PLAYER(SPECIES_KUNTURAY) { Ability(ABILITY_UPPER_REALM); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SWORDS_DANCE); }
        TURN { MOVE(opponent, MOVE_SHELL_SMASH); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_UPPER_REALM);
        ABILITY_POPUP(player, ABILITY_UPPER_REALM);
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
        EXPECT_EQ(opponent->statStages[STAT_SPEED], DEFAULT_STAT_STAGE);
        EXPECT_EQ(opponent->statStages[STAT_DEF], DEFAULT_STAT_STAGE - 1);
    }
}

SINGLE_BATTLE_TEST("Upper Realm does not stop the user, and Belly Drum costs its foe no HP")
{
    GIVEN {
        PLAYER(SPECIES_KUNTURAY) { Ability(ABILITY_UPPER_REALM); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SWORDS_DANCE); MOVE(opponent, MOVE_BELLY_DRUM); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE + 2);
        EXPECT_EQ(opponent->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
        EXPECT_EQ(opponent->hp, opponent->maxHP);
    }
}

SINGLE_BATTLE_TEST("Upper Realm stops boosts from attacks, abilities and Psych Up")
{
    GIVEN {
        PLAYER(SPECIES_KUNTURAY) { Ability(ABILITY_UPPER_REALM); }
        OPPONENT(SPECIES_YANMA) { Ability(ABILITY_SPEED_BOOST); }
    } WHEN {
        TURN { MOVE(player, MOVE_SWORDS_DANCE); MOVE(opponent, MOVE_POWER_UP_PUNCH); }
        TURN { MOVE(opponent, MOVE_PSYCH_UP); }
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
        EXPECT_EQ(opponent->statStages[STAT_SPEED], DEFAULT_STAT_STAGE);
    }
}

SINGLE_BATTLE_TEST("Living Realm turns super effective hits into neutral ones and keeps resistances")
{
    s16 damage[2];

    GIVEN {
        PLAYER(SPECIES_PUMAKAY) { Ability(ABILITY_LIVING_REALM); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_X_SCISSOR, criticalHit: FALSE); }
        TURN { MOVE(opponent, MOVE_SURF, criticalHit: FALSE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_X_SCISSOR, opponent);
        HP_BAR(player, captureDamage: &damage[0]);
        NOT MESSAGE("It's super effective!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SURF, opponent);
        HP_BAR(player, captureDamage: &damage[1]);
        MESSAGE("It's not very effective…");
    } THEN {
        EXPECT_GT(damage[0], 0);
    }
}

DOUBLE_BATTLE_TEST("Living Realm also covers its partner, Mold Breaker ignores it")
{
    bool32 moldBreaker;

    PARAMETRIZE { moldBreaker = FALSE; }
    PARAMETRIZE { moldBreaker = TRUE; }
    GIVEN {
        PLAYER(SPECIES_PUMAKAY) { Ability(ABILITY_LIVING_REALM); }
        PLAYER(SPECIES_CHARIZARD) { HP(400); MaxHP(400); }
        OPPONENT(SPECIES_PINSIR) { Ability(moldBreaker ? ABILITY_MOLD_BREAKER : ABILITY_HYPER_CUTTER); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponentLeft, MOVE_ROCK_THROW, target: playerRight); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ROCK_THROW, opponentLeft);
        HP_BAR(playerRight);
        if (moldBreaker)
            MESSAGE("It's extremely effective!"); // Rock op Fire/Flying: x4
        else
            NONE_OF {
                MESSAGE("It's extremely effective!");
                MESSAGE("It's super effective!");
            }
    }
}

SINGLE_BATTLE_TEST("Lower Realm stops healing moves of its foes, not its own")
{
    GIVEN {
        PLAYER(SPECIES_YAKURAY) { Ability(ABILITY_LOWER_REALM); HP(50); MaxHP(400); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(50); MaxHP(400); }
    } WHEN {
        TURN { MOVE(player, MOVE_RECOVER); MOVE(opponent, MOVE_RECOVER); }
        TURN { MOVE(opponent, MOVE_REST); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_RECOVER, player);
        ABILITY_POPUP(player, ABILITY_LOWER_REALM);
        NOT ANIMATION(ANIM_TYPE_MOVE, MOVE_REST, opponent);
    } THEN {
        EXPECT_EQ(player->hp, 250);
        EXPECT_EQ(opponent->hp, 50);
        EXPECT_EQ(opponent->status1, STATUS1_NONE);
    }
}

SINGLE_BATTLE_TEST("Lower Realm: draining moves deal damage without healing, items don't heal")
{
    GIVEN {
        PLAYER(SPECIES_YAKURAY) { Ability(ABILITY_LOWER_REALM); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(150); MaxHP(400); Item(ITEM_LEFTOVERS); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_GIGA_DRAIN); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_GIGA_DRAIN, opponent);
        HP_BAR(player);
        NOT HP_BAR(opponent);
    } THEN {
        EXPECT_EQ(opponent->hp, 150);
        EXPECT_LT(player->hp, player->maxHP);
    }
}

SINGLE_BATTLE_TEST("Sunfall counts as Fire and Flying")
{
    GIVEN {
        PLAYER(SPECIES_KUNTURAY);
        OPPONENT(SPECIES_MACHAMP); // Fire neutraal, Flying x2
    } WHEN {
        TURN { MOVE(player, MOVE_SUNFALL); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SUNFALL, player);
        HP_BAR(opponent);
        MESSAGE("It's super effective!");
    }
}

SINGLE_BATTLE_TEST("Reclaim plants Leech Seed")
{
    GIVEN {
        PLAYER(SPECIES_PUMAKAY) { HP(100); MaxHP(400); }
        OPPONENT(SPECIES_MACHAMP) { HP(900); MaxHP(900); }
    } WHEN {
        TURN { MOVE(player, MOVE_RECLAIM); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_RECLAIM, player);
        HP_BAR(opponent);
        HP_BAR(opponent);
        HP_BAR(player);
    } THEN {
        EXPECT_GT(player->hp, 100);
    }
}

SINGLE_BATTLE_TEST("Undertow traps and hurts the foe every turn")
{
    GIVEN {
        PLAYER(SPECIES_YAKURAY);
        OPPONENT(SPECIES_MACHAMP) { HP(900); MaxHP(900); }
    } WHEN {
        TURN { MOVE(player, MOVE_UNDERTOW); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_UNDERTOW, player);
        HP_BAR(opponent);
        MESSAGE("The opposing Machamp was dragged down by the undertow!");
        HP_BAR(opponent);
    } THEN {
        EXPECT(opponent->volatiles.wrapped);
    }
}
