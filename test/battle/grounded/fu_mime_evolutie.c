#include "global.h"
#include "pokemon.h"
#include "test/test.h"

// FU: evoluties van de Mime-lijn (Jordi, 22 dec: "In sielo alleen wordt die deze vorm")
TEST("Mime Jr. that knows Mimic evolves into Mr. Mime (regional) in Sielo, which evolves into Mr. Prime at level 42")
{
    u32 species = SPECIES_NONE, level = 1;
    enum Move move = MOVE_NONE;
    enum Species target = SPECIES_NONE;
    PARAMETRIZE { species = SPECIES_MIME_JR; level = 32; move = MOVE_POUND; target = SPECIES_NONE; }
    PARAMETRIZE { species = SPECIES_MIME_JR; level = 32; move = MOVE_MIMIC; target = SPECIES_MR_MIME_REGIONAL; }
    PARAMETRIZE { species = SPECIES_MR_MIME_REGIONAL; level = 41; move = MOVE_POUND; target = SPECIES_NONE; }
    PARAMETRIZE { species = SPECIES_MR_MIME_REGIONAL; level = 42; move = MOVE_POUND; target = SPECIES_MR_PRIME; }
    ZeroPlayerPartyMons();
    CreateRandomMonWithIVs(&gParties[B_TRAINER_PLAYER][0], species, level, 0);
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
        SetMonMoveSlot(&gParties[B_TRAINER_PLAYER][0], i == 0 ? move : MOVE_NONE, i);
    EXPECT_EQ(GetEvolutionTargetSpecies(&gParties[B_TRAINER_PLAYER][0], EVO_MODE_NORMAL, ITEM_NONE, NULL, NULL, CHECK_EVO), target);
}
