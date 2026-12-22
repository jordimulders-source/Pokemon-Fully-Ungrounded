#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Iron Talons, signature Harpiary (Jordi, 22 dec: "Verder prima").

TEST("Iron Talons: Steel, physical, 65 power, 100 acc, 10 PP, contact")
{
    EXPECT_EQ(GetMoveType(MOVE_IRON_TALONS), TYPE_STEEL);
    EXPECT_EQ(GetMovePower(MOVE_IRON_TALONS), 65);
    EXPECT_EQ(GetMoveAccuracy(MOVE_IRON_TALONS), 100);
    EXPECT_EQ(GetMovePP(MOVE_IRON_TALONS), 10);
    EXPECT_EQ(GetMoveCategory(MOVE_IRON_TALONS), DAMAGE_CATEGORY_PHYSICAL);
    EXPECT(MoveMakesContact(MOVE_IRON_TALONS));
}

SINGLE_BATTLE_TEST("Iron Talons doubles in power if the target is at half HP or lower", s16 damage)
{
    bool32 halfHP;
    PARAMETRIZE { halfHP = FALSE; }
    PARAMETRIZE { halfHP = TRUE; }
    GIVEN {
        PLAYER(SPECIES_HARPIARY) { Level(20); }
        OPPONENT(SPECIES_BLISSEY) { MaxHP(600); HP(halfHP ? 300 : 600); }
    } WHEN {
        TURN { MOVE(player, MOVE_IRON_TALONS); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_IRON_TALONS, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(2.0), results[1].damage);
    }
}
