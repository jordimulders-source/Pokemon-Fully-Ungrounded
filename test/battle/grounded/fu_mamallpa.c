#include "global.h"
#include "test/battle.h"

// FU: Mamallpa. Reap and Sow: wie haar raakt verliest 1/4 van de schade die hij deed.
// Return to Earth: raakt alles; na een KO komt een uitgeschakelde teamgenoot terug met 1/2 HP.

SINGLE_BATTLE_TEST("Reap and Sow (FU) costs the attacker 1/4 of the damage dealt, with or without contact")
{
    enum Move move;
    s16 damage, recoil;
    PARAMETRIZE { move = MOVE_SCRATCH; }
    PARAMETRIZE { move = MOVE_SWIFT; }
    GIVEN {
        ASSUME(MoveMakesContact(MOVE_SCRATCH));
        ASSUME(!MoveMakesContact(MOVE_SWIFT));
        PLAYER(SPECIES_MAMALLPA) { Ability(ABILITY_REAP_AND_SOW); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, move); }
    } SCENE {
        HP_BAR(player, captureDamage: &damage);
        ABILITY_POPUP(player, ABILITY_REAP_AND_SOW);
        HP_BAR(opponent, captureDamage: &recoil);
    } THEN {
        EXPECT_EQ(recoil, max(1, damage / 4));
    }
}

SINGLE_BATTLE_TEST("Reap and Sow (FU) does nothing against status moves")
{
    GIVEN {
        PLAYER(SPECIES_MAMALLPA) { Ability(ABILITY_REAP_AND_SOW); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_GROWL); }
    } SCENE {
        NOT ABILITY_POPUP(player, ABILITY_REAP_AND_SOW);
    }
}

SINGLE_BATTLE_TEST("Return to Earth (FU) hits Flying types and Levitate")
{
    enum Species species;
    enum Ability ability;
    PARAMETRIZE { species = SPECIES_PIDGEY; ability = ABILITY_KEEN_EYE; }
    PARAMETRIZE { species = SPECIES_LUNATONE; ability = ABILITY_LEVITATE; }
    GIVEN {
        PLAYER(SPECIES_MAMALLPA) { Moves(MOVE_RETURN_TO_EARTH, MOVE_CELEBRATE); }
        OPPONENT(species) { Ability(ability); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_RETURN_TO_EARTH); MOVE(opponent, MOVE_CELEBRATE); SEND_OUT(opponent, 1); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_RETURN_TO_EARTH, player);
        HP_BAR(opponent);
    }
}

SINGLE_BATTLE_TEST("Return to Earth (FU) revives a fainted teammate at half HP after a KO")
{
    GIVEN {
        PLAYER(SPECIES_MAMALLPA) { HP(100); MaxHP(400); }
        PLAYER(SPECIES_WYNAUT) { HP(0); MaxHP(200); }
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { HP(1); }
        OPPONENT(SPECIES_WYNAUT);
    } WHEN {
        TURN { MOVE(player, MOVE_RETURN_TO_EARTH); SEND_OUT(opponent, 1); }
        TURN { SWITCH(player, 1); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_RETURN_TO_EARTH, player);
        MESSAGE("The opposing Wobbuffet fainted!");
        NOT HP_BAR(player);
        MESSAGE("The earth gave Wynaut back its life!");
    } THEN {
        EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_HP), 100); // geen heal
        EXPECT_EQ(player->species, SPECIES_WYNAUT);
        EXPECT_EQ(player->hp, 100);
    }
}

SINGLE_BATTLE_TEST("Return to Earth (FU) does not revive without a KO")
{
    GIVEN {
        PLAYER(SPECIES_MAMALLPA) { HP(100); MaxHP(400); }
        PLAYER(SPECIES_WYNAUT) { HP(0); MaxHP(200); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(900); MaxHP(900); }
    } WHEN {
        TURN { MOVE(player, MOVE_RETURN_TO_EARTH); }
    } THEN {
        EXPECT_EQ(player->hp, 100);
        EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][1], MON_DATA_HP), 0);
    }
}

DOUBLE_BATTLE_TEST("Return to Earth (FU) brings a fainted partner back onto the field")
{
    GIVEN {
        PLAYER(SPECIES_MAMALLPA) { Speed(10); }
        PLAYER(SPECIES_WYNAUT) { HP(1); MaxHP(200); Speed(5); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(1); Speed(20); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(1); }
        OPPONENT(SPECIES_WYNAUT) { Speed(1); }
    } WHEN {
        TURN { MOVE(opponentLeft, MOVE_SCRATCH, target: playerRight); }
        TURN { MOVE(playerLeft, MOVE_RETURN_TO_EARTH, target: opponentLeft); SEND_OUT(opponentLeft, 2); }
        TURN { MOVE(playerRight, MOVE_CELEBRATE); }
    } SCENE {
        MESSAGE("Wynaut fainted!");
        MESSAGE("The earth gave Wynaut back its life!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, playerRight);
    } THEN {
        EXPECT_EQ(playerRight->hp, 100);
    }
}
