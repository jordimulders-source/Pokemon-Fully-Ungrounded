#include "global.h"
#include "test/battle.h"
#include "battle_anim.h"

// Fully Ungrounded: Sauna Session, signature van Yetitowel (Jordi, 21 dec).

SINGLE_BATTLE_TEST("Sauna Session: laat beide kanten slapen en heelt ze allebei helemaal")
{
    GIVEN {
        ASSUME(GetMoveEffect(MOVE_SAUNA_SESSION) == EFFECT_SAUNA_SESSION);
        PLAYER(SPECIES_WOBBUFFET) { HP(1); MaxHP(400); Status1(STATUS1_POISON); Moves(MOVE_SAUNA_SESSION); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(50); MaxHP(300); }
    } WHEN {
        TURN { MOVE(player, MOVE_SAUNA_SESSION); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SAUNA_SESSION, player);
        HP_BAR(player, hp: 400);
        ANIMATION(ANIM_TYPE_STATUS, B_ANIM_STATUS_SLP, opponent);
        STATUS_ICON(opponent, sleep: TRUE);
        HP_BAR(opponent, hp: 300);
    } THEN {
        EXPECT_EQ(player->hp, 400);
        EXPECT_EQ(opponent->hp, 300);
        EXPECT(player->status1 & STATUS1_SLEEP);
        EXPECT(!(player->status1 & STATUS1_POISON));
        EXPECT(opponent->status1 & STATUS1_SLEEP);
    }
}

SINGLE_BATTLE_TEST("Sauna Session: werkt ook bij volle HP")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_SAUNA_SESSION); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SAUNA_SESSION); }
    } THEN {
        EXPECT(player->status1 & STATUS1_SLEEP);
        EXPECT(opponent->status1 & STATUS1_SLEEP);
    }
}

SINGLE_BATTLE_TEST("Sauna Session: Protect en Insomnia houden de tegenstander wakker, de gebruiker heelt wel")
{
    enum Ability ability;
    PARAMETRIZE { ability = ABILITY_INSOMNIA; }
    PARAMETRIZE { ability = ABILITY_KEEN_EYE; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { HP(1); MaxHP(400); Moves(MOVE_SAUNA_SESSION); }
        OPPONENT(SPECIES_HOOTHOOT) { Ability(ability); HP(50); MaxHP(300); }
    } WHEN {
        TURN { MOVE(opponent, ability == ABILITY_INSOMNIA ? MOVE_CELEBRATE : MOVE_PROTECT); MOVE(player, MOVE_SAUNA_SESSION); }
    } THEN {
        EXPECT_EQ(player->hp, 400);
        EXPECT(player->status1 & STATUS1_SLEEP);
        EXPECT_EQ(opponent->status1, STATUS1_NONE);
        EXPECT_EQ(opponent->hp, 50); // wie wakker blijft, heelt niet
    }
}

SINGLE_BATTLE_TEST("Sauna Session: een andere status houdt niemand wakker; wie al slaapt heelt ook")
{
    u32 status;
    PARAMETRIZE { status = STATUS1_BURN; }
    PARAMETRIZE { status = STATUS1_PARALYSIS; }
    PARAMETRIZE { status = STATUS1_TOXIC_POISON; }
    PARAMETRIZE { status = STATUS1_SLEEP_TURN(3); }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(10); Moves(MOVE_SAUNA_SESSION); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(5); HP(50); MaxHP(300); Status1(status); }
    } WHEN {
        TURN { MOVE(player, MOVE_SAUNA_SESSION); }
    } THEN {
        EXPECT(opponent->status1 & STATUS1_SLEEP);
        EXPECT(!(opponent->status1 & ~STATUS1_SLEEP));
        EXPECT_EQ(opponent->hp, 300);
    }
}

SINGLE_BATTLE_TEST("Sauna Session: Substitute houdt de tegenstander wakker, zonder heling")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(5); Moves(MOVE_SAUNA_SESSION); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(10); HP(200); MaxHP(300); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_SUBSTITUTE); MOVE(player, MOVE_SAUNA_SESSION); }
    } THEN {
        EXPECT(player->status1 & STATUS1_SLEEP);
        EXPECT_EQ(opponent->status1, STATUS1_NONE);
        EXPECT_EQ(opponent->hp, 125);
    }
}

SINGLE_BATTLE_TEST("Sauna Session: faalt als de gebruiker niet kan slapen")
{
    enum Species species;
    enum Ability ability;
    PARAMETRIZE { species = SPECIES_HOOTHOOT; ability = ABILITY_INSOMNIA; }
    PARAMETRIZE { species = SPECIES_GUARANEYE; ability = ABILITY_CAFFEINE_KICK; }
    GIVEN {
        PLAYER(species) { Ability(ability); HP(1); Moves(MOVE_SAUNA_SESSION); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SAUNA_SESSION); }
    } SCENE {
        NOT ANIMATION(ANIM_TYPE_MOVE, MOVE_SAUNA_SESSION, player);
    } THEN {
        EXPECT_EQ(player->hp, 1);
        EXPECT_EQ(opponent->status1, STATUS1_NONE);
    }
}

DOUBLE_BATTLE_TEST("Sauna Session: in een dubbelgevecht slaapt en heelt iedereen")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { HP(1); MaxHP(400); Moves(MOVE_SAUNA_SESSION); }
        PLAYER(SPECIES_WYNAUT) { HP(1); MaxHP(100); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(1); MaxHP(200); }
        OPPONENT(SPECIES_WYNAUT) { HP(1); MaxHP(300); }
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_SAUNA_SESSION); }
    } THEN {
        EXPECT_EQ(playerLeft->hp, 400);
        EXPECT_EQ(playerRight->hp, 100);
        EXPECT_EQ(opponentLeft->hp, 200);
        EXPECT_EQ(opponentRight->hp, 300);
        EXPECT(playerLeft->status1 & STATUS1_SLEEP);
        EXPECT(playerRight->status1 & STATUS1_SLEEP);
        EXPECT(opponentLeft->status1 & STATUS1_SLEEP);
        EXPECT(opponentRight->status1 & STATUS1_SLEEP);
    }
}

// Echte animatie afspelen: geen gelekte sprites, geen mislukte laadacties (zoals move_animations/all_anims.c)
SINGLE_BATTLE_TEST("Sauna Session: animatie laat niets achter (enkelgevecht)")
{
    bool32 foe;
    PARAMETRIZE { foe = FALSE; }
    PARAMETRIZE { foe = TRUE; }
    FORCE_MOVE_ANIM(TRUE);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { HP(1); MaxHP(400); Moves(MOVE_SAUNA_SESSION, MOVE_CELEBRATE); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(1); MaxHP(400); Moves(MOVE_SAUNA_SESSION, MOVE_CELEBRATE); }
    } WHEN {
        TURN { MOVE(foe ? opponent : player, MOVE_SAUNA_SESSION); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SAUNA_SESSION, foe ? opponent : player);
    } THEN {
        FORCE_MOVE_ANIM(FALSE);
        EXPECT_EQ(gLoadFail, FALSE);
        EXPECT_EQ(gSpriteAllocs, 0);
    }
}

DOUBLE_BATTLE_TEST("Sauna Session: animatie laat niets achter (dubbelgevecht)")
{
    struct BattlePokemon *user = NULL;
    PARAMETRIZE { user = playerLeft; }
    PARAMETRIZE { user = playerRight; }
    PARAMETRIZE { user = opponentLeft; }
    PARAMETRIZE { user = opponentRight; }
    FORCE_MOVE_ANIM(TRUE);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WYNAUT);
    } WHEN {
        TURN { MOVE(user, MOVE_SAUNA_SESSION); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SAUNA_SESSION, user);
    } THEN {
        FORCE_MOVE_ANIM(FALSE);
        EXPECT_EQ(gLoadFail, FALSE);
        EXPECT_EQ(gSpriteAllocs, 0);
    }
}
