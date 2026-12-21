#include "global.h"
#include "pokemon.h"
#include "test/test.h"

// Fully Ungrounded: Errorlog -> Malhydra op lv 40 met nog een Errorlog in het team (hijzelf telt niet mee)
TEST("Errorlog evolves at lv 40 only with another Errorlog in the party")
{
    u32 level = 40;
    enum Species partner = SPECIES_NONE, expected = SPECIES_NONE;

    PARAMETRIZE { level = 40; partner = SPECIES_NONE; expected = SPECIES_NONE; }
    PARAMETRIZE { level = 40; partner = SPECIES_WOBBUFFET; expected = SPECIES_NONE; }
    PARAMETRIZE { level = 39; partner = SPECIES_ERRORLOG; expected = SPECIES_NONE; }
    PARAMETRIZE { level = 40; partner = SPECIES_ERRORLOG; expected = SPECIES_MALHYDRA; }

    ZeroPlayerPartyMons();
    CreateRandomMonWithIVs(&gParties[B_TRAINER_PLAYER][0], SPECIES_ERRORLOG, level, 0);
    if (partner != SPECIES_NONE)
        CreateRandomMonWithIVs(&gParties[B_TRAINER_PLAYER][1], partner, 5, 0);

    EXPECT_EQ(GetEvolutionTargetSpecies(&gParties[B_TRAINER_PLAYER][0], EVO_MODE_NORMAL, 0, NULL, NULL, CHECK_EVO), expected);
}

// Twee Errorlog die tegelijk lv 40 halen: na de evolutie van de eerste is er geen andere Errorlog meer voor de tweede
TEST("Errorlog evolves one at a time when two reach lv 40 together")
{
    enum Species malhydra = SPECIES_MALHYDRA;

    ZeroPlayerPartyMons();
    CreateRandomMonWithIVs(&gParties[B_TRAINER_PLAYER][0], SPECIES_ERRORLOG, 40, 0);
    CreateRandomMonWithIVs(&gParties[B_TRAINER_PLAYER][1], SPECIES_ERRORLOG, 40, 0);

    EXPECT_EQ(GetEvolutionTargetSpecies(&gParties[B_TRAINER_PLAYER][0], EVO_MODE_BATTLE_ONLY, 0, NULL, NULL, CHECK_EVO), SPECIES_MALHYDRA);
    SetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_SPECIES, &malhydra);
    EXPECT_EQ(GetEvolutionTargetSpecies(&gParties[B_TRAINER_PLAYER][1], EVO_MODE_BATTLE_ONLY, 0, NULL, NULL, CHECK_EVO), SPECIES_NONE);
}
