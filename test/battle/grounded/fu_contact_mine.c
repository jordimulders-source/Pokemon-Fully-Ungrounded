#include "global.h"
#include "test/battle.h"

// FU: Contact Mine (Pincurchin regional) = het eerste contact kost de aanvaller 1/3 van zijn max HP, 1x per keer op het veld.

SINGLE_BATTLE_TEST("Contact Mine takes 1/3 of the attacker's max HP only on the first contact")
{
    GIVEN {
        ASSUME(MoveMakesContact(MOVE_SCRATCH));
        PLAYER(SPECIES_PINCURCHIN_REGIONAL) { Ability(ABILITY_CONTACT_MINE); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(300); MaxHP(300); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_SCRATCH); }
        TURN { MOVE(opponent, MOVE_SCRATCH); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_CONTACT_MINE);
        HP_BAR(opponent, damage: 100);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, opponent);
        NOT ABILITY_POPUP(player, ABILITY_CONTACT_MINE);
    } THEN {
        EXPECT_EQ(opponent->hp, 200);
    }
}

SINGLE_BATTLE_TEST("Contact Mine explodes once during a multi-hit move")
{
    GIVEN {
        ASSUME(MoveMakesContact(MOVE_DOUBLE_KICK));
        PLAYER(SPECIES_PINCURCHIN_REGIONAL) { Ability(ABILITY_CONTACT_MINE); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(300); MaxHP(300); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_DOUBLE_KICK); }
    } THEN {
        EXPECT_EQ(opponent->hp, 200);
    }
}

SINGLE_BATTLE_TEST("Contact Mine is armed again after switching")
{
    GIVEN {
        PLAYER(SPECIES_PINCURCHIN_REGIONAL) { Ability(ABILITY_CONTACT_MINE); }
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET) { HP(300); MaxHP(300); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_SCRATCH); }
        TURN { SWITCH(player, 1); }
        TURN { SWITCH(player, 0); }
        TURN { MOVE(opponent, MOVE_SCRATCH); }
    } THEN {
        EXPECT_EQ(opponent->hp, 100);
    }
}

SINGLE_BATTLE_TEST("Contact Mine ignores moves without contact, also keeping the mine armed")
{
    GIVEN {
        ASSUME(!MoveMakesContact(MOVE_SWIFT));
        PLAYER(SPECIES_PINCURCHIN_REGIONAL) { Ability(ABILITY_CONTACT_MINE); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(300); MaxHP(300); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_SWIFT); }
        TURN { MOVE(opponent, MOVE_SCRATCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SWIFT, opponent);
        NOT ABILITY_POPUP(player, ABILITY_CONTACT_MINE);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, opponent);
        ABILITY_POPUP(player, ABILITY_CONTACT_MINE);
        HP_BAR(opponent, damage: 100);
    }
}
