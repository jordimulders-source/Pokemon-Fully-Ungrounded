#include "global.h"
#include "pokemon.h"
#include "test/test.h"

// Fully Ungrounded: Lunatone evolueert op lv 40 met Solrock (of Solclipse) in het team
TEST("Lunatone evolves at lv 40 with Solrock or Solclipse in the party")
{
    u32 level = 40;
    enum Species species = SPECIES_LUNATONE, partner = SPECIES_NONE, expected = SPECIES_NONE;

    PARAMETRIZE { level = 40; species = SPECIES_LUNATONE; partner = SPECIES_NONE; expected = SPECIES_NONE; }
    PARAMETRIZE { level = 40; species = SPECIES_LUNATONE; partner = SPECIES_LUNATONE; expected = SPECIES_NONE; }
    PARAMETRIZE { level = 39; species = SPECIES_LUNATONE; partner = SPECIES_SOLROCK; expected = SPECIES_NONE; }
    PARAMETRIZE { level = 40; species = SPECIES_LUNATONE; partner = SPECIES_SOLROCK; expected = SPECIES_LUNACRIM; }
    PARAMETRIZE { level = 40; species = SPECIES_LUNATONE; partner = SPECIES_SOLCLIPSE; expected = SPECIES_LUNACRIM; }

    ZeroPlayerPartyMons();
    CreateRandomMonWithIVs(&gParties[B_TRAINER_PLAYER][0], species, level, 0);
    if (partner != SPECIES_NONE)
        CreateRandomMonWithIVs(&gParties[B_TRAINER_PLAYER][1], partner, 5, 0);

    EXPECT_EQ(GetEvolutionTargetSpecies(&gParties[B_TRAINER_PLAYER][0], EVO_MODE_NORMAL, 0, NULL, NULL, CHECK_EVO), expected);
}
