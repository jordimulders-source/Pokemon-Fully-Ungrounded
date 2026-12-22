#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Zenith, signature van Sunova (Jordi, 21 dec).

TEST("Zenith: Cosmic, special, 80 power, 100 acc, 10 PP")
{
    EXPECT_EQ(GetMoveType(MOVE_ZENITH), TYPE_COSMIC);
    EXPECT_EQ(GetMovePower(MOVE_ZENITH), 80);
    EXPECT_EQ(GetMoveAccuracy(MOVE_ZENITH), 100);
    EXPECT_EQ(GetMovePP(MOVE_ZENITH), 10);
    EXPECT_EQ(GetMoveCategory(MOVE_ZENITH), DAMAGE_CATEGORY_SPECIAL);
}

SINGLE_BATTLE_TEST("Zenith is 1,5x zo sterk in de zon en altijd met Mega Sol", s16 damage)
{
    enum Ability ability;
    enum Move weather;
    PARAMETRIZE { ability = ABILITY_HELIOTROPISM; weather = MOVE_CELEBRATE; }
    PARAMETRIZE { ability = ABILITY_HELIOTROPISM; weather = MOVE_SUNNY_DAY; }
    PARAMETRIZE { ability = ABILITY_MEGA_SOL; weather = MOVE_CELEBRATE; }
    PARAMETRIZE { ability = ABILITY_MEGA_SOL; weather = MOVE_RAIN_DANCE; }
    GIVEN {
        PLAYER(SPECIES_SUNOVA) { Ability(ability); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, weather); MOVE(player, MOVE_CELEBRATE); }
        TURN { MOVE(player, MOVE_ZENITH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ZENITH, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.5), results[1].damage);
        EXPECT_EQ(results[1].damage, results[2].damage);
        EXPECT_EQ(results[2].damage, results[3].damage);
    }
}
