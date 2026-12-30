#include "global.h"
#include "fu_ecologie.h"
#include "random.h"
#include "test/test.h"
#include "wild_encounter.h"
#include "constants/maps.h"

// Levend Sielo (src/fu_ecologie.c)

#define HOOGVLAKTE MAP_GROUP(MAP_HOOGVLAKTE), MAP_NUM(MAP_HOOGVLAKTE)
#define P(slot) (gSaveBlock1Ptr->fuEcology.pressure[0][slot])

static const struct WildPokemon *Table(u32 mapGroup, u32 mapNum)
{
    u32 i;

    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        if (gWildMonHeaders[i].mapGroup == mapGroup && gWildMonHeaders[i].mapNum == mapNum)
            return gWildMonHeaders[i].encounterTypes[0].landMonsInfo->wildPokemon;
    }
    return NULL;
}

static bool32 InAnyOtherTable(enum Species species)
{
    u32 i, j;

    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        const struct WildPokemonInfo *info = gWildMonHeaders[i].encounterTypes[0].landMonsInfo;
        const struct WildPokemonInfo *fish = gWildMonHeaders[i].encounterTypes[0].fishingMonsInfo;
        const struct WildPokemonInfo *water = gWildMonHeaders[i].encounterTypes[0].waterMonsInfo;

        if (gWildMonHeaders[i].mapGroup == MAP_GROUP(MAP_TEST_MAP) && gWildMonHeaders[i].mapNum == MAP_NUM(MAP_TEST_MAP))
            continue;
        for (j = 0; info != NULL && j < NUM_LAND_MONS_ENCOUNTER_SLOTS; j++)
            if (info->wildPokemon[j].species == species && !FuEco_IsSlotGone(info->wildPokemon, j))
                return TRUE;
        for (j = 0; fish != NULL && j < NUM_FISHING_MONS_ENCOUNTER_SLOTS; j++)
            if (fish->wildPokemon[j].species == species)
                return TRUE;
        for (j = 0; water != NULL && j < NUM_WATER_MONS_ENCOUNTER_SLOTS; j++)
            if (water->wildPokemon[j].species == species)
                return TRUE;
    }
    return FALSE;
}

static void Reset(void)
{
    memset(&gSaveBlock1Ptr->fuEcology, 0, sizeof(gSaveBlock1Ptr->fuEcology));
}

TEST("Levend Sielo: alles leegjagen laat elke soort ergens in de game en minstens zes per route")
{
    static const u8 sMaps[][2] = {{HOOGVLAKTE}, {MAP_GROUP(MAP_BERGROUTE), MAP_NUM(MAP_BERGROUTE)}, {MAP_GROUP(MAP_SPOORROUTE), MAP_NUM(MAP_SPOORROUTE)}};
    u32 route, slot, n, gone = 0;

    Reset();
    for (n = 0; n < 40; n++)
        for (route = 0; route < 3; route++)
            for (slot = 0; slot < NUM_LAND_MONS_ENCOUNTER_SLOTS; slot++)
                FuEco_Hunt(sMaps[route][0], sMaps[route][1], Table(sMaps[route][0], sMaps[route][1])[slot].species, 1);
    for (route = 0; route < 3; route++)
    {
        const struct WildPokemon *table = Table(sMaps[route][0], sMaps[route][1]);
        u32 left = 0;

        for (slot = 0; slot < NUM_LAND_MONS_ENCOUNTER_SLOTS; slot++)
        {
            EXPECT(InAnyOtherTable(table[slot].species));
            if (FuEco_IsSlotGone(table, slot))
                gone++;
            else
                left++;
        }
        EXPECT_GE(left, FU_ECO_MIN_LEFT);
    }
    EXPECT_GT(gone, 0);
    Reset();
}

TEST("Levend Sielo: een verdwenen soort wordt niet meer getrokken en komt na drie dagen rust terug")
{
    u32 slot, i, seen = 0;
    const struct WildPokemon *table = Table(HOOGVLAKTE);

    Reset();
    gSaveBlock1Ptr->location.mapGroup = MAP_GROUP(MAP_HOOGVLAKTE);
    gSaveBlock1Ptr->location.mapNum = MAP_NUM(MAP_HOOGVLAKTE);
    for (slot = 0; slot < NUM_LAND_MONS_ENCOUNTER_SLOTS; slot++)
    {
        FuEco_Hunt(HOOGVLAKTE, table[slot].species, FU_ECO_FULL);
        if (FuEco_IsSlotGone(table, slot))
            break;
    }
    EXPECT(slot < NUM_LAND_MONS_ENCOUNTER_SLOTS);
    for (i = 0; i < 2000; i++)
        EXPECT_NE(ChooseWildMonIndex_Land(), slot);

    FuEco_Rest(1); // vandaag gejaagd: telt niet
    EXPECT_EQ(P(slot), FU_ECO_AWAY);
    FuEco_Rest(2);
    EXPECT(FuEco_IsSlotGone(table, slot));
    FuEco_Rest(1);
    EXPECT(!FuEco_IsSlotGone(table, slot));
    for (i = 0; i < 4000; i++)
        seen += ChooseWildMonIndex_Land() == slot;
    EXPECT_GT(seen, 0);
    FuEco_Rest(3);
    EXPECT_EQ(P(slot), 0);
    Reset();
}

TEST("Levend Sielo: halve stand is ongeveer de halve kans, en andere kaarten blijven gelijk")
{
    u32 i, seen = 0;

    Reset();
    gSaveBlock1Ptr->location.mapGroup = MAP_GROUP(MAP_HOOGVLAKTE);
    gSaveBlock1Ptr->location.mapNum = MAP_NUM(MAP_HOOGVLAKTE);
    P(0) = 6; // 20% -> 10 van 90 = 11,1%
    for (i = 0; i < 9000; i++)
        seen += ChooseWildMonIndex_Land() == 0;
    EXPECT_GT(seen, 850);
    EXPECT_LT(seen, 1150);
    FuEco_Hunt(MAP_GROUP(MAP_TEST_MAP), MAP_NUM(MAP_TEST_MAP), SPECIES_EEVEE, 12);
    EXPECT_EQ(P(10), 0);
    Reset();
}
