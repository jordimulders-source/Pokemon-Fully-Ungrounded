#include "global.h"
#include "pokemon.h"
#include "test/test.h"

// Fully Ungrounded: Banette -> Shuppetto op lv 42 met een Shuppet in het team (Jordi, 22 dec)
TEST("Banette evolves at lv 42 only with a Shuppet in the party")
{
    u32 level = 42;
    enum Species partner = SPECIES_NONE, expected = SPECIES_NONE;

    PARAMETRIZE { level = 42; partner = SPECIES_NONE; expected = SPECIES_NONE; }
    PARAMETRIZE { level = 42; partner = SPECIES_BANETTE; expected = SPECIES_NONE; }
    PARAMETRIZE { level = 41; partner = SPECIES_SHUPPET; expected = SPECIES_NONE; }
    PARAMETRIZE { level = 42; partner = SPECIES_SHUPPET; expected = SPECIES_SHUPPETTO; }

    ZeroPlayerPartyMons();
    CreateRandomMonWithIVs(&gParties[B_TRAINER_PLAYER][0], SPECIES_BANETTE, level, 0);
    if (partner != SPECIES_NONE)
        CreateRandomMonWithIVs(&gParties[B_TRAINER_PLAYER][1], partner, 5, 0);

    EXPECT_EQ(GetEvolutionTargetSpecies(&gParties[B_TRAINER_PLAYER][0], EVO_MODE_NORMAL, 0, NULL, NULL, CHECK_EVO), expected);
}
