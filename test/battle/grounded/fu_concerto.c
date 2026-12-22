#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Concerto, signature move van Krickestro (Jordi, 22 dec): drie delen, elke beurt sterker.

SINGLE_BATTLE_TEST("Concerto locks the user in for three turns and gets stronger each turn")
{
    s16 damage[4];
    s32 turn;

    GIVEN {
        ASSUME(GetMovePower(MOVE_CONCERTO) == 60);
        ASSUME(IsSoundMove(MOVE_CONCERTO));
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_CONCERTO, MOVE_CELEBRATE); SpAttack(200); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(999); MaxHP(999); SpDefense(100); }
    } WHEN {
        TURN { MOVE(player, MOVE_CONCERTO); }
        TURN { SKIP_TURN(player); }
        TURN { SKIP_TURN(player); }
        TURN { MOVE(player, MOVE_CONCERTO); }
    } SCENE {
        for (turn = 0; turn < 4; turn++)
        {
            ANIMATION(ANIM_TYPE_MOVE, MOVE_CONCERTO, player);
            HP_BAR(opponent, captureDamage: &damage[turn]);
        }
    } THEN {
        EXPECT_MUL_EQ(damage[0], Q_4_12(110.0 / 60.0), damage[1]);
        EXPECT_MUL_EQ(damage[0], Q_4_12(170.0 / 60.0), damage[2]);
        EXPECT_EQ(damage[0], damage[3]);
    }
}

SINGLE_BATTLE_TEST("Concerto ends after the finale: the user can choose another move")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_CONCERTO, MOVE_CELEBRATE); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, MOVE_CONCERTO); }
        TURN { SKIP_TURN(player); }
        TURN { SKIP_TURN(player); }
        TURN { MOVE(player, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CONCERTO, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CONCERTO, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CONCERTO, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, player);
    }
}

SINGLE_BATTLE_TEST("Concerto starts over after it is blocked by Protect")
{
    s16 damage[2];

    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_CONCERTO, MOVE_CELEBRATE); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, MOVE_CONCERTO); }
        TURN { MOVE(opponent, MOVE_PROTECT); SKIP_TURN(player); }
        TURN { MOVE(player, MOVE_CONCERTO); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &damage[0]);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_PROTECT, opponent);
        HP_BAR(opponent, captureDamage: &damage[1]);
    } THEN {
        EXPECT_EQ(damage[0], damage[1]);
    }
}
