#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Bartitsu, signature Mr. Prime (Jordi, 22 dec: "Allemaal A").

SINGLE_BATTLE_TEST("Bartitsu uses the higher Attack of the user and the target", s16 damage)
{
    u32 atkFoe;
    PARAMETRIZE { atkFoe = 50; }
    PARAMETRIZE { atkFoe = 100; }
    PARAMETRIZE { atkFoe = 200; }
    GIVEN {
        PLAYER(SPECIES_MR_PRIME) { Attack(100); Ability(ABILITY_FILTER); }
        OPPONENT(SPECIES_WOBBUFFET) { Attack(atkFoe); }
    } WHEN {
        TURN { MOVE(player, MOVE_BARTITSU); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_BARTITSU, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_EQ(results[0].damage, results[1].damage);
        EXPECT_MUL_EQ(results[1].damage, Q_4_12(2.0), results[2].damage);
    }
}

SINGLE_BATTLE_TEST("Bartitsu counts the Attack boosts of whoever is stronger", s16 damage)
{
    u32 move;
    PARAMETRIZE { move = MOVE_SPLASH; }
    PARAMETRIZE { move = MOVE_SWORDS_DANCE; }
    GIVEN {
        PLAYER(SPECIES_MR_PRIME) { Attack(100); Speed(1); Ability(ABILITY_FILTER); }
        OPPONENT(SPECIES_WOBBUFFET) { Attack(80); Speed(2); }
    } WHEN {
        TURN { MOVE(opponent, move); MOVE(player, MOVE_BARTITSU); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.6), results[1].damage);
    }
}
