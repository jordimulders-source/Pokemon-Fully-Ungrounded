#include "global.h"
#include "pokemon.h"
#include "test/battle.h"

// Fully Ungrounded: Hitmonlee en Hitmonchan (regional) en Tyrogue (Jordi, 22 dec).

SINGLE_BATTLE_TEST("FU Hitmons: Bicycle Kick: the user loses half its max HP if it misses")
{
    s16 recoil;
    GIVEN {
        PLAYER(SPECIES_HITMONLEE_REGIONAL) { MaxHP(100); HP(100); Ability(ABILITY_UNBURDEN); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_BICYCLE_KICK, hit: FALSE); }
    } SCENE {
        HP_BAR(player, captureDamage: &recoil);
    } THEN {
        EXPECT_EQ(recoil, 50);
    }
}

SINGLE_BATTLE_TEST("FU Hitmons: Bicycle Kick is boosted by Reckless", s16 damage)
{
    enum Ability ability;
    PARAMETRIZE { ability = ABILITY_UNBURDEN; }
    PARAMETRIZE { ability = ABILITY_RECKLESS; }
    GIVEN {
        PLAYER(SPECIES_HITMONLEE_REGIONAL) { Ability(ability); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, MOVE_BICYCLE_KICK); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_BICYCLE_KICK, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, UQ_4_12(1.2), results[1].damage);
    }
}

SINGLE_BATTLE_TEST("FU Hitmons: Ice Breaker lowers the user's Defense and is boosted by Iron Fist", s16 damage)
{
    enum Ability ability;
    PARAMETRIZE { ability = ABILITY_INNER_FOCUS; }
    PARAMETRIZE { ability = ABILITY_IRON_FIST; }
    GIVEN {
        PLAYER(SPECIES_HITMONCHAN_REGIONAL) { Ability(ability); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, MOVE_ICE_BREAKER); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ICE_BREAKER, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_DEF], DEFAULT_STAT_STAGE - 1);
    } FINALLY {
        EXPECT_GT(results[1].damage, results[0].damage);
    }
}

TEST("FU Hitmons: Tyrogue evolves at level 20 into a regional Hitmonlee or Hitmonchan, or Hitmontop")
{
    u32 atk = 20, def = 20, level = 20;
    enum Species target = SPECIES_NONE;
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];

    PARAMETRIZE { atk = 25; def = 20; level = 20; target = SPECIES_HITMONLEE_REGIONAL; }
    PARAMETRIZE { atk = 20; def = 25; level = 20; target = SPECIES_HITMONCHAN_REGIONAL; }
    PARAMETRIZE { atk = 20; def = 20; level = 20; target = SPECIES_HITMONTOP; }
    PARAMETRIZE { atk = 25; def = 20; level = 19; target = SPECIES_NONE; }
    ZeroPlayerPartyMons();
    CreateRandomMonWithIVs(mon, SPECIES_TYROGUE, level, 0);
    SetMonData(mon, MON_DATA_ATK, &atk);
    SetMonData(mon, MON_DATA_DEF, &def);
    EXPECT_EQ(GetEvolutionTargetSpecies(mon, EVO_MODE_NORMAL, ITEM_NONE, NULL, NULL, CHECK_EVO), target);
}
