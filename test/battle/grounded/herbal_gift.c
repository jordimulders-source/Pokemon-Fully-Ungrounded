#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Herbal Gift, signature van Curiqui (Jordi, 20 dec).

SINGLE_BATTLE_TEST("Herbal Gift: heelt de gebruiker de helft en geneest zijn status")
{
    GIVEN {
        ASSUME(GetMoveEffect(MOVE_HERBAL_GIFT) == EFFECT_HERBAL_GIFT);
        PLAYER(SPECIES_WOBBUFFET) { HP(100); MaxHP(400); Status1(STATUS1_POISON); Moves(MOVE_HERBAL_GIFT); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_HERBAL_GIFT, target: player); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_HERBAL_GIFT, player);
        HP_BAR(player, damage: -200);
        STATUS_ICON(player, none: TRUE);
    } THEN {
        EXPECT_EQ(player->status1, STATUS1_NONE);
    }
}

SINGLE_BATTLE_TEST("Herbal Gift: met volle HP geneest hij alleen de status")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Status1(STATUS1_BURN); Moves(MOVE_HERBAL_GIFT); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_HERBAL_GIFT, target: player); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_HERBAL_GIFT, player);
        STATUS_ICON(player, none: TRUE);
    } THEN {
        EXPECT_EQ(player->status1, STATUS1_NONE);
    }
}

SINGLE_BATTLE_TEST("Herbal Gift: faalt bij volle HP zonder status")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_HERBAL_GIFT); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_HERBAL_GIFT, target: player); }
    } SCENE {
        NOT ANIMATION(ANIM_TYPE_MOVE, MOVE_HERBAL_GIFT, player);
        MESSAGE("But it failed!");
    }
}

DOUBLE_BATTLE_TEST("Herbal Gift: kan de partner helen")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_HERBAL_GIFT); }
        PLAYER(SPECIES_WYNAUT) { HP(50); MaxHP(200); Status1(STATUS1_PARALYSIS); }
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WYNAUT);
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_HERBAL_GIFT, target: playerRight); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_HERBAL_GIFT, playerLeft);
        HP_BAR(playerRight, damage: -100);
    } THEN {
        EXPECT_EQ(playerRight->status1, STATUS1_NONE);
        EXPECT_EQ(playerLeft->hp, playerLeft->maxHP);
    }
}

SINGLE_BATTLE_TEST("Herbal Gift: krijgt +3 prioriteit met Triage")
{
    GIVEN {
        ASSUME(IsHealingMove(MOVE_HERBAL_GIFT));
        PLAYER(SPECIES_CURIQUI) { Ability(ABILITY_TRIAGE); Speed(1); HP(50); Moves(MOVE_HERBAL_GIFT); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); Moves(MOVE_CELEBRATE); }
    } WHEN {
        TURN { MOVE(player, MOVE_HERBAL_GIFT, target: player); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_HERBAL_GIFT, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
    }
}
