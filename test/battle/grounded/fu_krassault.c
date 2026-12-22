#include "global.h"
#include "test/battle.h"
#include "pokemon.h"

// FU: Krassault: Artillery (bal- en bommoves x1,3), Double Barrel (raakt twee keer), evolutie uit Octillery.

SINGLE_BATTLE_TEST("Artillery boosts ballistic moves by 30% only", s16 damage)
{
    u32 move;
    enum Ability ability;
    PARAMETRIZE { move = MOVE_ENERGY_BALL; ability = ABILITY_ARTILLERY; }
    PARAMETRIZE { move = MOVE_ENERGY_BALL; ability = ABILITY_BALL_FETCH; }
    PARAMETRIZE { move = MOVE_FLASH_CANNON; ability = ABILITY_ARTILLERY; }
    PARAMETRIZE { move = MOVE_FLASH_CANNON; ability = ABILITY_BALL_FETCH; }
    PARAMETRIZE { move = MOVE_DOUBLE_BARREL; ability = ABILITY_ARTILLERY; }
    PARAMETRIZE { move = MOVE_DOUBLE_BARREL; ability = ABILITY_BALL_FETCH; }
    GIVEN {
        PLAYER(SPECIES_KRASSAULT) { Ability(ability); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(900); MaxHP(900); }
    } WHEN {
        TURN { MOVE(player, move); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[1].damage, Q_4_12(1.3), results[0].damage);
        EXPECT_EQ(results[2].damage, results[3].damage);
        EXPECT_MUL_EQ(results[5].damage, Q_4_12(1.3), results[4].damage);
    }
}

SINGLE_BATTLE_TEST("Double Barrel strikes twice")
{
    GIVEN {
        PLAYER(SPECIES_KRASSAULT);
        OPPONENT(SPECIES_WOBBUFFET) { HP(900); MaxHP(900); }
    } WHEN {
        TURN { MOVE(player, MOVE_DOUBLE_BARREL); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_DOUBLE_BARREL, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_DOUBLE_BARREL, player);
        HP_BAR(opponent);
        MESSAGE("The Pokémon was hit 2 times!");
    }
}

TEST("Octillery evolves into Krassault when it knows Flash Cannon")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    u32 slot, move = MOVE_OCTAZOOKA;

    CreateMon(mon, SPECIES_OCTILLERY, 46, 0, OTID_STRUCT_PLAYER_ID);
    for (slot = 0; slot < MAX_MON_MOVES; slot++)
        SetMonData(mon, MON_DATA_MOVE1 + slot, &move);
    EXPECT_EQ(GetEvolutionTargetSpecies(mon, EVO_MODE_NORMAL, ITEM_NONE, NULL, NULL, CHECK_EVO), SPECIES_NONE);
    move = MOVE_FLASH_CANNON;
    SetMonData(mon, MON_DATA_MOVE1, &move);
    EXPECT_EQ(GetEvolutionTargetSpecies(mon, EVO_MODE_NORMAL, ITEM_NONE, NULL, NULL, CHECK_EVO), SPECIES_KRASSAULT);
}
