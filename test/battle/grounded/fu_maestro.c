#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Maestro, ability van Krickestro (Jordi, 21 dec): geluidsmoves rekenen met Attack in plaats van Sp. Atk.

SINGLE_BATTLE_TEST("Maestro makes sound moves use Attack instead of Sp. Atk", s16 damage)
{
    enum Ability ability;
    enum Move move;
    PARAMETRIZE { ability = ABILITY_TECHNICIAN; move = MOVE_HYPER_VOICE; }
    PARAMETRIZE { ability = ABILITY_MAESTRO; move = MOVE_HYPER_VOICE; }
    PARAMETRIZE { ability = ABILITY_TECHNICIAN; move = MOVE_SWIFT; } // geen geluid, 60 power
    PARAMETRIZE { ability = ABILITY_MAESTRO; move = MOVE_SWIFT; }
    GIVEN {
        ASSUME(IsSoundMove(MOVE_HYPER_VOICE));
        ASSUME(!IsSoundMove(MOVE_SWIFT));
        PLAYER(SPECIES_KRICKESTRO) { Ability(ability); Attack(200); SpAttack(100); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, move); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(2.0), results[1].damage);
        EXPECT_LE(results[3].damage, results[2].damage); // Maestro doet niets voor Swift
    }
}

SINGLE_BATTLE_TEST("Maestro uses the Attack stages for sound moves", s16 damage)
{
    bool32 dance;
    PARAMETRIZE { dance = FALSE; }
    PARAMETRIZE { dance = TRUE; }
    GIVEN {
        PLAYER(SPECIES_KRICKESTRO) { Ability(ABILITY_MAESTRO); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, dance ? MOVE_SWORDS_DANCE : MOVE_CELEBRATE); }
        TURN { MOVE(player, MOVE_HYPER_VOICE); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(2.0), results[1].damage);
    }
}
