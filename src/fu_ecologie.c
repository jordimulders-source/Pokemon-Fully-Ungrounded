#include "global.h"
#include "fu_ecologie.h"
#include "grounded_forms.h"
#include "overworld.h"
#include "random.h"
#include "rtc.h"
#include "string_util.h"
#include "constants/characters.h"
#include "constants/map_types.h"
#include "constants/maps.h"

// Levend Sielo (Jordi, 31 dec; docs/concept/ecologie/). De tabellen komen uit tools/grounded/vindplaatsen/trek.txt.
// Bewoners: een plek in de wilde tabel wordt opnieuw getrokken naar verhouding van zijn kans nu (0-150%).
// Gasten: vóór de tabel aan de beurt, met een eigen kans in promille.

#define ECO_ANY_MAP     0xFF
#define ECO_MAX_PERCENT 150
#define ECO_MAX_TRIES   200

struct EcoGuest
{
    u16 species;
    u8 mapGroup;
    u8 mapNum;
    u8 area;
    u8 permille;
    u8 minLevel;
    u8 maxLevel;
    u8 seasons; // bit per enum SieloSeason
    u8 pair;    // 0 = elke dag; anders elke dag op één van de twee plekken van dit duo
    u8 side;
};

struct EcoPlace
{
    u16 species;
    u8 mapGroup;
    u8 mapNum;
    u8 area;
    u8 percent[4];
};

struct EcoTime
{
    u16 species;
    u8 day;
    u8 night;
};

struct EcoWeather
{
    u16 species;
    const u8 *text;
};

#include "data/fu_ecologie.h"

static bool32 IsGuestToday(const struct EcoGuest *guest, u32 season, u32 day)
{
    u32 hash;

    if (!(guest->seasons & (1 << season)))
        return FALSE;
    if (guest->pair == 0)
        return TRUE;
    hash = (day * 0x9E3779B1) ^ (guest->pair * 0x85EBCA77);
    hash = (hash ^ (hash >> 15)) * 0x2C1B3C6D;
    return ((hash >> 16) & 1) == guest->side;
}

static u32 SeasonPercent(u32 mapGroup, u32 mapNum, enum WildPokemonArea area, enum Species species)
{
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sPlaces); i++)
    {
        if (sPlaces[i].species == species && sPlaces[i].area == area
         && (sPlaces[i].mapGroup == ECO_ANY_MAP || (sPlaces[i].mapGroup == mapGroup && sPlaces[i].mapNum == mapNum)))
            return sPlaces[i].percent[GetSieloSeason()];
    }
    return 100;
}

static u32 TimePercent(u32 mapGroup, u32 mapNum, enum Species species)
{
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sTimes); i++)
    {
        if (sTimes[i].species != species)
            continue;
        if (GetMapTypeByGroupAndId(mapGroup, mapNum) == MAP_TYPE_UNDERGROUND)
            return 100;
        return GetTimeOfDay() == TIME_NIGHT ? sTimes[i].night : sTimes[i].day;
    }
    return 100;
}

u32 FuEco_GetPercent(u32 mapGroup, u32 mapNum, enum WildPokemonArea area, enum Species species)
{
    u32 percent = SeasonPercent(mapGroup, mapNum, area, species) * TimePercent(mapGroup, mapNum, species) / 100;

    return min(percent, ECO_MAX_PERCENT);
}

// Wordt deze getrokken plek het echt? Zo niet, dan trekt de aanroeper opnieuw.
bool32 FuEco_AcceptSlot(u32 slot, enum WildPokemonArea area)
{
    const struct WildPokemonInfo *info;
    u32 header = GetCurrentMapWildMonHeaderId();
    u32 percent;

    if (header == HEADER_NONE)
        return TRUE;
    if (area == WILD_AREA_LAND)
        info = gWildMonHeaders[header].encounterTypes[TIME_OF_DAY_DEFAULT].landMonsInfo;
    else if (area == WILD_AREA_WATER)
        info = gWildMonHeaders[header].encounterTypes[TIME_OF_DAY_DEFAULT].waterMonsInfo;
    else
        info = gWildMonHeaders[header].encounterTypes[TIME_OF_DAY_DEFAULT].fishingMonsInfo;
    if (info == NULL)
        return TRUE;
    percent = FuEco_GetPercent(gWildMonHeaders[header].mapGroup, gWildMonHeaders[header].mapNum, area, info->wildPokemon[slot].species);
    return percent >= ECO_MAX_PERCENT || Random() % ECO_MAX_PERCENT < percent;
}

bool32 FuEco_PickGuest(enum WildPokemonArea area, u16 *species, u8 *level)
{
    u32 i, season = GetSieloSeason(); // zet ook gLocalTime
    u32 day = gLocalTime.days;
    u32 roll = Random() % 1000;

    for (i = 0; i < ARRAY_COUNT(sGuests); i++)
    {
        const struct EcoGuest *guest = &sGuests[i];

        if (guest->mapNum != gSaveBlock1Ptr->location.mapNum || guest->mapGroup != gSaveBlock1Ptr->location.mapGroup
         || guest->area != area || !IsGuestToday(guest, season, day))
            continue;
        if (roll < guest->permille)
        {
            *species = guest->species;
            *level = guest->minLevel + Random() % (guest->maxLevel - guest->minLevel + 1);
            return TRUE;
        }
        roll -= guest->permille;
    }
    return FALSE;
}

// Voor de Pokédex: die volgt het seizoen, maar niet het uur. Wie 's nachts slaapt, houdt zijn plek op de kaart.
bool32 FuEco_IsHere(const struct WildPokemonHeader *header, enum WildPokemonArea area, enum Species species)
{
    return SeasonPercent(header->mapGroup, header->mapNum, area, species) != 0;
}

bool32 FuEco_IsGuest(const struct WildPokemonHeader *header, enum Species species)
{
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sGuests); i++)
    {
        if (sGuests[i].species == species && sGuests[i].mapGroup == header->mapGroup && sGuests[i].mapNum == header->mapNum)
        {
            u32 season = GetSieloSeason(); // zet ook gLocalTime
            if (IsGuestToday(&sGuests[i], season, gLocalTime.days))
                return TRUE;
        }
    }
    return FALSE;
}

// Voor het gebiedsscherm: wanneer kom je hem tegen? Weer, tijd, en of hij rondtrekt (Jordi, 31 dec: "weer en tijden").
void FuEco_GetWhenText(u8 *dst, enum Species species)
{
    static const u8 *const sBest[] =
    {
        [SEASON_SPRING] = COMPOUND_STRING("best in spring"),
        [SEASON_SUMMER] = COMPOUND_STRING("best in summer"),
        [SEASON_AUTUMN] = COMPOUND_STRING("best in autumn"),
        [SEASON_WINTER] = COMPOUND_STRING("best in winter"),
    };
    const u8 *moves = NULL;
    u8 *start = dst;
    u32 i, season;

    for (i = 0; i < ARRAY_COUNT(sWeathers); i++)
    {
        if (sWeathers[i].species == species)
            dst = StringCopy(StringCopy(dst, COMPOUND_STRING("Also in ")), sWeathers[i].text);
    }
    for (i = 0; i < ARRAY_COUNT(sTimes); i++)
    {
        if (sTimes[i].species != species)
            continue;
        if (sTimes[i].night == 0)
            dst = StringCopy(dst, COMPOUND_STRING("Only by day"));
        else if (sTimes[i].night < sTimes[i].day)
            dst = StringCopy(dst, COMPOUND_STRING("Mostly by day"));
        else
            dst = StringCopy(dst, COMPOUND_STRING("Mostly at night"));
    }
    for (i = 0; i < ARRAY_COUNT(sPlaces); i++)
    {
        if (sPlaces[i].species != species)
            continue;
        for (season = 0; season < ARRAY_COUNT(sPlaces[i].percent); season++)
        {
            if (sPlaces[i].percent[season] > 100)
                moves = sBest[season];
        }
    }
    for (i = 0; i < ARRAY_COUNT(sGuests); i++)
    {
        if (sGuests[i].species != species)
            continue;
        if (sGuests[i].pair != 0)
            moves = COMPOUND_STRING("moves daily");
        else if (sGuests[i].seasons != 0xF)
            moves = COMPOUND_STRING("moves by season");
    }
    if (moves != NULL)
    {
        if (dst != start)
            dst = StringCopy(dst, COMPOUND_STRING(", "));
        StringCopy(dst, moves);
        if (dst == start)
            start[0] += CHAR_A - CHAR_a; // hoofdletter vooraan
    }
    else if (dst == start)
    {
        StringCopy(dst, COMPOUND_STRING("Any time"));
    }
}

// Debugmenu: de klok vooruit (24 uur = een maand in Sielo)
void FuEco_DebugAdvance(u32 hours)
{
    RtcCalcLocalTime();
    hours += gLocalTime.hours;
    RtcCalcLocalTimeOffset(gLocalTime.days + hours / 24, hours % 24, gLocalTime.minutes, gLocalTime.seconds);
}
