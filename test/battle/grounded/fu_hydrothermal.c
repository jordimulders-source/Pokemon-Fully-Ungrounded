#include "global.h"
#include "test/battle.h"

// FU: Hydrothermal (Vileplume regional) = regen versterkt zijn Fire-moves x1,5 in plaats van ze te halveren; Water blijft x1,5.

SINGLE_BATTLE_TEST("Hydrothermal makes rain boost Fire moves instead of weakening them", s16 damage)
{
    enum Move move;
    enum Ability ability;
    bool32 rain;
    PARAMETRIZE { move = MOVE_EMBER; ability = ABILITY_HYDROTHERMAL; rain = FALSE; }
    PARAMETRIZE { move = MOVE_EMBER; ability = ABILITY_HYDROTHERMAL; rain = TRUE; }
    PARAMETRIZE { move = MOVE_EMBER; ability = ABILITY_FLAME_BODY; rain = TRUE; }
    PARAMETRIZE { move = MOVE_WATER_GUN; ability = ABILITY_HYDROTHERMAL; rain = FALSE; }
    PARAMETRIZE { move = MOVE_WATER_GUN; ability = ABILITY_HYDROTHERMAL; rain = TRUE; }
    PARAMETRIZE { move = MOVE_WATER_GUN; ability = ABILITY_FLAME_BODY; rain = TRUE; }
    GIVEN {
        ASSUME(GetMoveType(MOVE_EMBER) == TYPE_FIRE);
        ASSUME(GetMoveType(MOVE_WATER_GUN) == TYPE_WATER);
        PLAYER(SPECIES_VILEPLUME_REGIONAL) { Ability(ability); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(900); MaxHP(900); }
    } WHEN {
        TURN { MOVE(opponent, rain ? MOVE_RAIN_DANCE : MOVE_CELEBRATE); MOVE(player, move); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.5), results[1].damage);
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(0.5), results[2].damage);
        EXPECT_MUL_EQ(results[3].damage, Q_4_12(1.5), results[4].damage);
        EXPECT_EQ(results[4].damage, results[5].damage);
    }
}
