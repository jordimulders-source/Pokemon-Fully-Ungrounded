#include "global.h"
#include "test/battle.h"

// FU: Carapace (Glyptot-lijn) = halve schade van Fighting en Ground.

SINGLE_BATTLE_TEST("Carapace halves damage from Fighting and Ground moves only", s16 damage)
{
    u32 move;
    enum Ability ability;
    PARAMETRIZE { move = MOVE_BRICK_BREAK; ability = ABILITY_CARAPACE; }
    PARAMETRIZE { move = MOVE_BRICK_BREAK; ability = ABILITY_BALL_FETCH; }
    PARAMETRIZE { move = MOVE_HIGH_HORSEPOWER; ability = ABILITY_CARAPACE; }
    PARAMETRIZE { move = MOVE_HIGH_HORSEPOWER; ability = ABILITY_BALL_FETCH; }
    PARAMETRIZE { move = MOVE_IRON_HEAD; ability = ABILITY_CARAPACE; }
    PARAMETRIZE { move = MOVE_IRON_HEAD; ability = ABILITY_BALL_FETCH; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        // Blobble (Water): neutraal voor Fighting en Ground; bij Glyptitan (4x) vergroot de zwakte het afronden
        OPPONENT(SPECIES_BLOBBLE) { Ability(ability); HP(900); MaxHP(900); }
    } WHEN {
        TURN { MOVE(player, move); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[1].damage, Q_4_12(0.5), results[0].damage);
        EXPECT_MUL_EQ(results[3].damage, Q_4_12(0.5), results[2].damage);
        EXPECT_EQ(results[4].damage, results[5].damage);
    }
}
