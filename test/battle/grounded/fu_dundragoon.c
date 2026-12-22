#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "test/overworld_script.h"
#include "test/test.h"

// Fully Ungrounded: Dunsparce -> Dundragoon zodra hij Dragon Rush kent (leert hij op lv 35)
TEST("Dunsparce evolueert in Dundragoon met Dragon Rush (lv 35)")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];

    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_DUNSPARCE, 34;
        givemon SPECIES_DUNSPARCE, 35;
    );
    EXPECT_EQ(GetEvolutionTargetSpecies(&party[0], EVO_MODE_NORMAL, 0, NULL, NULL, CHECK_EVO), SPECIES_NONE);
    EXPECT_EQ(GetEvolutionTargetSpecies(&party[1], EVO_MODE_NORMAL, 0, NULL, NULL, CHECK_EVO), SPECIES_DUNDRAGOON);
}
