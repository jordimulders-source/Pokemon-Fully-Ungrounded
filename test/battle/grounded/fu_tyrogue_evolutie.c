#include "global.h"
#include "pokemon.h"
#include "test/test.h"

// FU: Tyrogue -> Hitmonlee/Hitmonchan (regional) of Hitmontop op lv 20 (Jordi, 22 dec)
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
