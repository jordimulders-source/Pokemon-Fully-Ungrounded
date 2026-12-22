#include "global.h"
#include "test/battle.h"

// FU: Derail (33% recoil), Full Steam (power naar snelheid) en Petrify (30% verlamming).

SINGLE_BATTLE_TEST("Derail deals 33% recoil damage to the user")
{
    s16 damage, recoil;
    GIVEN {
        ASSUME(GetMoveType(MOVE_DERAIL) == TYPE_GHOST);
        PLAYER(SPECIES_WOBBUFFET) { Ability(ABILITY_SHADOW_TAG); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_DERAIL); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_DERAIL, player);
        HP_BAR(opponent, captureDamage: &damage);
        HP_BAR(player, captureDamage: &recoil);
    } THEN {
        EXPECT_MUL_EQ(damage, Q_4_12(0.33), recoil);
    }
}

SINGLE_BATTLE_TEST("Full Steam's power depends on how much faster the user is", s16 damage)
{
    u32 speed;
    PARAMETRIZE { speed = 90; }  // 40
    PARAMETRIZE { speed = 100; } // 60
    PARAMETRIZE { speed = 200; } // 80
    PARAMETRIZE { speed = 300; } // 120
    PARAMETRIZE { speed = 400; } // 150
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(speed); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); }
    } WHEN {
        TURN { MOVE(player, MOVE_FULL_STEAM); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FULL_STEAM, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.5), results[1].damage);
        EXPECT_MUL_EQ(results[1].damage, Q_4_12(1.333), results[2].damage);
        EXPECT_MUL_EQ(results[2].damage, Q_4_12(1.5), results[3].damage);
        EXPECT_MUL_EQ(results[3].damage, Q_4_12(1.25), results[4].damage);
    }
}

SINGLE_BATTLE_TEST("Petrify has a 30% chance to paralyze")
{
    PASSES_RANDOMLY(30, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_PETRIFY); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_PETRIFY, player);
        HP_BAR(opponent);
        STATUS_ICON(opponent, paralysis: TRUE);
    }
}
