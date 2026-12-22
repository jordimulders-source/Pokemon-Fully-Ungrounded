#include "global.h"
#include "test/battle.h"

// FU: Ski Jump (signature Skinguin): power naar snelheid, Slush Rush telt mee; Delibird evolueert met een Water-move.

SINGLE_BATTLE_TEST("Ski Jump's power depends on how much faster the user is", s16 damage)
{
    u32 speed;
    PARAMETRIZE { speed = 90; }  // langzamer: 40
    PARAMETRIZE { speed = 100; } // 60
    PARAMETRIZE { speed = 200; } // 80
    PARAMETRIZE { speed = 300; } // 120
    PARAMETRIZE { speed = 400; } // 150
    GIVEN {
        ASSUME(GetMoveType(MOVE_SKI_JUMP) == TYPE_ICE);
        ASSUME(GetMoveCategory(MOVE_SKI_JUMP) == DAMAGE_CATEGORY_PHYSICAL);
        ASSUME(MoveMakesContact(MOVE_SKI_JUMP));
        PLAYER(SPECIES_SKINGUIN) { Speed(speed); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); }
    } WHEN {
        TURN { MOVE(player, MOVE_SKI_JUMP); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SKI_JUMP, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.5), results[1].damage);
        EXPECT_MUL_EQ(results[1].damage, Q_4_12(1.333), results[2].damage);
        EXPECT_MUL_EQ(results[2].damage, Q_4_12(1.5), results[3].damage);
        EXPECT_MUL_EQ(results[3].damage, Q_4_12(1.25), results[4].damage);
    }
}

SINGLE_BATTLE_TEST("Ski Jump counts Slush Rush's doubled Speed", s16 damage)
{
    u32 move;
    PARAMETRIZE { move = MOVE_CELEBRATE; }
    PARAMETRIZE { move = MOVE_HAIL; }
    GIVEN {
        PLAYER(SPECIES_SKINGUIN) { Speed(200); Ability(ABILITY_SLUSH_RUSH); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); }
    } WHEN {
        TURN { MOVE(player, move); }
        TURN { MOVE(player, MOVE_SKI_JUMP); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SKI_JUMP, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.875), results[1].damage);
    }
}
