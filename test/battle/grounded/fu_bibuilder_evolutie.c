#include "global.h"
#include "pokemon.h"
#include "test/test.h"

// FU: Bibarel -> Bibuilder na 10x Beaver Dam
TEST("Bibarel evolves into Bibuilder after using Beaver Dam ten times")
{
    u32 uses = 9;
    enum Species target = SPECIES_NONE;
    PARAMETRIZE { uses = 9; target = SPECIES_NONE; }
    PARAMETRIZE { uses = 10; target = SPECIES_BIBUILDER; }
    ZeroPlayerPartyMons();
    CreateRandomMonWithIVs(&gParties[B_TRAINER_PLAYER][0], SPECIES_BIBAREL, 20, 0);
    SetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_EVOLUTION_TRACKER, &uses);
    EXPECT_EQ(GetEvolutionTargetSpecies(&gParties[B_TRAINER_PLAYER][0], EVO_MODE_NORMAL, ITEM_NONE, NULL, NULL, CHECK_EVO), target);
}
