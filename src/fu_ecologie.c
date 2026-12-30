#include "global.h"
#include "battle.h"
#include "fu_ecologie.h"
#include "pokemon.h"
#include "random.h"
#include "rtc.h"
#include "wild_encounter.h"
#include "constants/maps.h"

// Levend Sielo, proef op drie routes (Jordi, 30 dec). Alleen de gras- en grottabel; surfen en vissen blijven vast.
// Per plek in de tabel telt gSaveBlock1Ptr->fuEcology.pressure hoeveel er gejaagd is (0 = niets). De kans op een
// soort is de gewone kans x (12 - stand) / 12; de andere soorten vullen de ruimte. Vanaf 12 is hij van de route weg.
// Regels van Jordi: van een route verdwijnen mag, uit de hele game nooit; de Pokédex toont altijd de echte stand.
// Een route toevoegen: hieronder, en FU_ECO_ROUTES in include/global.h ophogen (verandert de save).

static const u8 sRoutes[FU_ECO_ROUTES][2] =
{
    { MAP_GROUP(MAP_HOOGVLAKTE),  MAP_NUM(MAP_HOOGVLAKTE) },
    { MAP_GROUP(MAP_BERGROUTE),   MAP_NUM(MAP_BERGROUTE) },
    { MAP_GROUP(MAP_SPOORROUTE),  MAP_NUM(MAP_SPOORROUTE) },
};

#define NOT_A_ROUTE FU_ECO_ROUTES
#define PRESSURE(route, slot) (gSaveBlock1Ptr->fuEcology.pressure[route][slot])

static u32 RouteOfMap(u32 mapGroup, u32 mapNum)
{
    u32 i;

    for (i = 0; i < FU_ECO_ROUTES; i++)
    {
        if (sRoutes[i][0] == mapGroup && sRoutes[i][1] == mapNum)
            break;
    }
    return i;
}

static const struct WildPokemon *LandTable(u32 route)
{
    u32 i;

    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        if (gWildMonHeaders[i].mapGroup == sRoutes[route][0] && gWildMonHeaders[i].mapNum == sRoutes[route][1])
        {
            const struct WildPokemonInfo *info = gWildMonHeaders[i].encounterTypes[TIME_OF_DAY_DEFAULT].landMonsInfo;
            return info == NULL ? NULL : info->wildPokemon;
        }
    }
    return NULL;
}

// wildMon: een hele tabel. Alles wat geen gras- of grottabel van een van de drie routes is, is nooit leeg.
bool32 FuEco_IsSlotGone(const struct WildPokemon *wildMon, u32 slot)
{
    u32 route;

    if (slot >= NUM_LAND_MONS_ENCOUNTER_SLOTS)
        return FALSE;
    for (route = 0; route < FU_ECO_ROUTES; route++)
    {
        if (LandTable(route) == wildMon)
            return PRESSURE(route, slot) >= FU_ECO_FULL;
    }
    return FALSE;
}

// Voor ChooseWildMonIndex_Land: wordt de getrokken plek het echt? Zo niet, dan trekt hij opnieuw.
bool32 FuEco_AcceptSlot(u32 slot)
{
    u32 route = RouteOfMap(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum);
    u32 pressure;

    if (route == NOT_A_ROUTE)
        return TRUE;
    pressure = PRESSURE(route, slot);
    return pressure == 0 || Random() % FU_ECO_FULL >= pressure;
}

static bool32 TableHasSpecies(const struct WildPokemonInfo *info, u32 count, enum Species species)
{
    u32 i;

    if (info == NULL)
        return FALSE;
    for (i = 0; i < count; i++)
    {
        if (info->wildPokemon[i].species == species && !FuEco_IsSlotGone(info->wildPokemon, i))
            return TRUE;
    }
    return FALSE;
}

// Zit de soort nu nog ergens anders dan in de gras- of grottabel van deze route? De testkaart telt niet.
static bool32 LivesElsewhere(u32 route, enum Species species)
{
    u32 i;

    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        const struct WildEncounterTypes *types = &gWildMonHeaders[i].encounterTypes[TIME_OF_DAY_DEFAULT];

        if (gWildMonHeaders[i].mapGroup == MAP_GROUP(MAP_TEST_MAP) && gWildMonHeaders[i].mapNum == MAP_NUM(MAP_TEST_MAP))
            continue;
        if (RouteOfMap(gWildMonHeaders[i].mapGroup, gWildMonHeaders[i].mapNum) != route
         && TableHasSpecies(types->landMonsInfo, NUM_LAND_MONS_ENCOUNTER_SLOTS, species))
            return TRUE;
        if (TableHasSpecies(types->waterMonsInfo, NUM_WATER_MONS_ENCOUNTER_SLOTS, species)
         || TableHasSpecies(types->rockSmashMonsInfo, NUM_ROCK_SMASH_MONS_ENCOUNTER_SLOTS, species)
         || TableHasSpecies(types->fishingMonsInfo, NUM_FISHING_MONS_ENCOUNTER_SLOTS, species))
            return TRUE;
    }
    return FALSE;
}

static bool32 MayDisappear(u32 route, enum Species species)
{
    u32 i, left = 0;

    for (i = 0; i < NUM_LAND_MONS_ENCOUNTER_SLOTS; i++)
    {
        if (PRESSURE(route, i) < FU_ECO_FULL)
            left++;
    }
    return left > FU_ECO_MIN_LEFT && LivesElsewhere(route, species);
}

void FuEco_Hunt(u32 mapGroup, u32 mapNum, enum Species species, u32 amount)
{
    u32 route = RouteOfMap(mapGroup, mapNum);
    const struct WildPokemon *table;
    u32 i;

    if (route == NOT_A_ROUTE || (table = LandTable(route)) == NULL)
        return;
    gSaveBlock1Ptr->fuEcology.hunted |= 1 << route;
    for (i = 0; i < NUM_LAND_MONS_ENCOUNTER_SLOTS; i++)
    {
        u32 old = PRESSURE(route, i);
        u32 new = old + amount;

        if (table[i].species != species || old >= FU_ECO_FULL)
            continue;
        if (!MayDisappear(route, species))
            new = max(old, min(new, FU_ECO_RARE));
        else if (new >= FU_ECO_FULL)
            new = FU_ECO_AWAY;
        PRESSURE(route, i) = new;
    }
}

void FuEco_AfterWildBattle(void)
{
    u32 i;

    if (gBattleTypeFlags & (BATTLE_TYPE_ROAMER | BATTLE_TYPE_TRAINER))
        return;
    for (i = 0; i < 2; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_OPPONENT_A][i];
        enum Species species = GetMonData(mon, MON_DATA_SPECIES);
        u32 amount;

        if (species == SPECIES_NONE)
            continue;
        if (GetMonData(mon, MON_DATA_HP) == 0)
            amount = FU_ECO_KO;
        else if (gBattleOutcome == B_OUTCOME_CAUGHT)
            amount = FU_ECO_CATCH;
        else
            continue;
        FuEco_Hunt(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum, species, amount);
    }
}

// Een dag waarop je er gejaagd hebt, telt niet als rust.
void FuEco_Rest(u32 days)
{
    u32 route, i;

    for (route = 0; route < FU_ECO_ROUTES; route++)
    {
        u32 rest = days;

        if (rest != 0 && (gSaveBlock1Ptr->fuEcology.hunted & (1 << route)))
            rest--;
        rest = min(rest, FU_ECO_AWAY) * FU_ECO_REST;
        for (i = 0; i < NUM_LAND_MONS_ENCOUNTER_SLOTS; i++)
            PRESSURE(route, i) = PRESSURE(route, i) > rest ? PRESSURE(route, i) - rest : 0;
    }
    gSaveBlock1Ptr->fuEcology.hunted = 0;
}

// Eigen dagteller: werkt ook als de speler de klok op zijn kamer nog niet heeft gezet.
void FuEco_UpdateDay(void)
{
    RtcCalcLocalTime();
    if (gLocalTime.days == gSaveBlock1Ptr->fuEcology.lastDay)
        return;
    if (gLocalTime.days > gSaveBlock1Ptr->fuEcology.lastDay)
        FuEco_Rest(gLocalTime.days - gSaveBlock1Ptr->fuEcology.lastDay);
    gSaveBlock1Ptr->fuEcology.lastDay = gLocalTime.days; // teruggezette klok: alleen gelijkzetten
}

// Debugmenu: jaag de eerste soort van deze route die er nog volop zit, zover als mag.
void FuEco_DebugEmptyNext(void)
{
    u32 route = RouteOfMap(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum);
    u32 i;

    if (route == NOT_A_ROUTE)
        return;
    for (i = 0; i < NUM_LAND_MONS_ENCOUNTER_SLOTS; i++)
    {
        if (PRESSURE(route, i) < FU_ECO_RARE)
        {
            FuEco_Hunt(sRoutes[route][0], sRoutes[route][1], LandTable(route)[i].species, FU_ECO_FULL);
            return;
        }
    }
}
