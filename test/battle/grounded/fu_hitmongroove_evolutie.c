#include "global.h"
#include "pokemon.h"
#include "test/test.h"

// FU: Hitmontop -> Hitmongroove op lv 42
TEST("Hitmontop evolves into Hitmongroove at level 42")
{
    u32 level = 41;
    enum Species target = SPECIES_NONE;
    PARAMETRIZE { level = 41; target = SPECIES_NONE; }
    PARAMETRIZE { level = 42; target = SPECIES_HITMONGROOVE; }
    ZeroPlayerPartyMons();
    CreateRandomMonWithIVs(&gParties[B_TRAINER_PLAYER][0], SPECIES_HITMONTOP, level, 0);
    EXPECT_EQ(GetEvolutionTargetSpecies(&gParties[B_TRAINER_PLAYER][0], EVO_MODE_NORMAL, ITEM_NONE, NULL, NULL, CHECK_EVO), target);
}
