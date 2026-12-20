#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Jab (Palpaca-lijn) en Showstopper (signature Cholucha) (Jordi, 20 dec).

ASSUMPTIONS
{
    ASSUME(IsPunchingMove(MOVE_FIRE_PUNCH));
    ASSUME(!IsPunchingMove(MOVE_SCRATCH));
    ASSUME(GetMoveCategory(MOVE_SCRATCH) == DAMAGE_CATEGORY_PHYSICAL);
}

TEST("Jab en Showstopper: Fighting, fysiek, contact, met de afgesproken waarden")
{
    EXPECT_EQ(GetMoveType(MOVE_JAB), TYPE_FIGHTING);
    EXPECT_EQ(GetMovePower(MOVE_JAB), 30);
    EXPECT_EQ(GetMoveAccuracy(MOVE_JAB), 100);
    EXPECT_EQ(GetMovePP(MOVE_JAB), 30);
    EXPECT_EQ(GetMoveCategory(MOVE_JAB), DAMAGE_CATEGORY_PHYSICAL);
    EXPECT(MoveMakesContact(MOVE_JAB));
    EXPECT(IsPunchingMove(MOVE_JAB));
    EXPECT_EQ(GetMoveEffect(MOVE_JAB), EFFECT_JAB);

    EXPECT_EQ(GetMoveType(MOVE_SHOWSTOPPER), TYPE_FIGHTING);
    EXPECT_EQ(GetMovePower(MOVE_SHOWSTOPPER), 80);
    EXPECT_EQ(GetMoveAccuracy(MOVE_SHOWSTOPPER), 100);
    EXPECT_EQ(GetMovePP(MOVE_SHOWSTOPPER), 10);
    EXPECT_EQ(GetMoveCategory(MOVE_SHOWSTOPPER), DAMAGE_CATEGORY_PHYSICAL);
    EXPECT(MoveMakesContact(MOVE_SHOWSTOPPER));
    EXPECT(!IsPunchingMove(MOVE_SHOWSTOPPER));
    EXPECT_EQ(GetMoveEffect(MOVE_SHOWSTOPPER), EFFECT_SHOWSTOPPER);
}

// --- Jab ---

SINGLE_BATTLE_TEST("Jab: de volgende punch-move doet dubbele schade")
{
    s16 damage[2];
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_FIRE_PUNCH); }
        TURN { MOVE(player, MOVE_JAB); }
        TURN { MOVE(player, MOVE_FIRE_PUNCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FIRE_PUNCH, player);
        HP_BAR(opponent, captureDamage: &damage[0]);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_JAB, player);
        HP_BAR(opponent);
        MESSAGE("Wobbuffet is setting up a combo!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FIRE_PUNCH, player);
        HP_BAR(opponent, captureDamage: &damage[1]);
    } THEN {
        EXPECT_MUL_EQ(damage[0], Q_4_12(2.0), damage[1]);
    }
}

SINGLE_BATTLE_TEST("Jab: een niet-punch krijgt geen bonus en de combo is daarna weg")
{
    s16 damage[4];
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); }
        TURN { MOVE(player, MOVE_FIRE_PUNCH); }
        TURN { MOVE(player, MOVE_JAB); }
        TURN { MOVE(player, MOVE_SCRATCH); }
        TURN { MOVE(player, MOVE_FIRE_PUNCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, player);
        HP_BAR(opponent, captureDamage: &damage[0]);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FIRE_PUNCH, player);
        HP_BAR(opponent, captureDamage: &damage[1]);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_JAB, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, player);
        HP_BAR(opponent, captureDamage: &damage[2]);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FIRE_PUNCH, player);
        HP_BAR(opponent, captureDamage: &damage[3]);
    } THEN {
        EXPECT_EQ(damage[0], damage[2]);
        EXPECT_EQ(damage[1], damage[3]);
    }
}

SINGLE_BATTLE_TEST("Jab: een status-move gebruikt de combo ook op")
{
    s16 damage[2];
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_FIRE_PUNCH); }
        TURN { MOVE(player, MOVE_JAB); }
        TURN { MOVE(player, MOVE_CELEBRATE); }
        TURN { MOVE(player, MOVE_FIRE_PUNCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FIRE_PUNCH, player);
        HP_BAR(opponent, captureDamage: &damage[0]);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_JAB, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FIRE_PUNCH, player);
        HP_BAR(opponent, captureDamage: &damage[1]);
    } THEN {
        EXPECT_EQ(damage[0], damage[1]);
    }
}

SINGLE_BATTLE_TEST("Jab: wisselen wist de combo")
{
    s16 damage[2];
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_FIRE_PUNCH); }
        TURN { MOVE(player, MOVE_JAB); }
        TURN { SWITCH(player, 1); }
        TURN { SWITCH(player, 0); }
        TURN { MOVE(player, MOVE_FIRE_PUNCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FIRE_PUNCH, player);
        HP_BAR(opponent, captureDamage: &damage[0]);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_JAB, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FIRE_PUNCH, player);
        HP_BAR(opponent, captureDamage: &damage[1]);
    } THEN {
        EXPECT_EQ(damage[0], damage[1]);
    }
}

SINGLE_BATTLE_TEST("Jab: zonder treffer (mis) geen combo")
{
    s16 damage[2];
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { Item(ITEM_BRIGHTPOWDER); }
    } WHEN {
        TURN { MOVE(player, MOVE_FIRE_PUNCH); }
        TURN { MOVE(player, MOVE_JAB, hit: FALSE); }
        TURN { MOVE(player, MOVE_FIRE_PUNCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FIRE_PUNCH, player);
        HP_BAR(opponent, captureDamage: &damage[0]);
        MESSAGE("The opposing Wobbuffet avoided the attack!");
        NOT MESSAGE("Wobbuffet is setting up a combo!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FIRE_PUNCH, player);
        HP_BAR(opponent, captureDamage: &damage[1]);
    } THEN {
        EXPECT_EQ(damage[0], damage[1]);
    }
}

SINGLE_BATTLE_TEST("Jab: bij Comet Punch verdubbelt elke treffer")
{
    s16 damage[4];
    GIVEN {
        ASSUME(IsPunchingMove(MOVE_COMET_PUNCH));
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_COMET_PUNCH); }
        TURN { MOVE(player, MOVE_JAB); }
        TURN { MOVE(player, MOVE_COMET_PUNCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_COMET_PUNCH, player);
        HP_BAR(opponent, captureDamage: &damage[0]);
        HP_BAR(opponent, captureDamage: &damage[1]);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_JAB, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_COMET_PUNCH, player);
        HP_BAR(opponent, captureDamage: &damage[2]);
        HP_BAR(opponent, captureDamage: &damage[3]);
    } THEN {
        EXPECT_MUL_EQ(damage[0], Q_4_12(2.0), damage[2]);
        EXPECT_MUL_EQ(damage[1], Q_4_12(2.0), damage[3]);
    }
}

// --- Showstopper ---

SINGLE_BATTLE_TEST("Showstopper: x1,5 na een andere move, niet als eerste move en niet na zichzelf")
{
    s16 damage[3];
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SHOWSTOPPER); }
        TURN { MOVE(player, MOVE_SHOWSTOPPER); }
        TURN { MOVE(player, MOVE_CELEBRATE); }
        TURN { MOVE(player, MOVE_SHOWSTOPPER); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SHOWSTOPPER, player);
        HP_BAR(opponent, captureDamage: &damage[0]);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SHOWSTOPPER, player);
        HP_BAR(opponent, captureDamage: &damage[1]);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SHOWSTOPPER, player);
        HP_BAR(opponent, captureDamage: &damage[2]);
    } THEN {
        EXPECT_EQ(damage[0], damage[1]);
        EXPECT_MUL_EQ(damage[0], Q_4_12(1.5), damage[2]);
    }
}

SINGLE_BATTLE_TEST("Showstopper: na het inwisselen telt de move van vóór de wissel niet")
{
    s16 damage[2];
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SHOWSTOPPER); }
        TURN { MOVE(player, MOVE_CELEBRATE); }
        TURN { SWITCH(player, 1); }
        TURN { SWITCH(player, 0); }
        TURN { MOVE(player, MOVE_SHOWSTOPPER); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SHOWSTOPPER, player);
        HP_BAR(opponent, captureDamage: &damage[0]);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SHOWSTOPPER, player);
        HP_BAR(opponent, captureDamage: &damage[1]);
    } THEN {
        EXPECT_EQ(damage[0], damage[1]);
    }
}
