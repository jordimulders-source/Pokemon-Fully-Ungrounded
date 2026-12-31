#include "global.h"
#include "clock.h"
#include "field_weather.h"
#include "fu_ecologie.h"
#include "grounded_forms.h"
#include "overworld.h"
#include "random.h"
#include "rtc.h"
#include "string_util.h"
#include "constants/characters.h"
#include "constants/map_types.h"
#include "constants/maps.h"
#include "constants/weather.h"

// Levend Sielo (Jordi, 31 dec; docs/concept/ecologie/). De tabellen komen uit tools/grounded/vindplaatsen/trek.txt.
// Bewoners: een plek in de wilde tabel wordt opnieuw getrokken naar verhouding van zijn kans nu (0-150%).
// Gasten: vóór de tabel aan de beurt, met een eigen kans in promille.

#define ECO_ANY_MAP     0xFF
#define ECO_MAX_PERCENT 150
#define ECO_MAX_TRIES   200

#define ECO_RAIN  (1 << 0) // ook bij onweer
#define ECO_STORM (1 << 1)
#define ECO_FOG   (1 << 2)
#define ECO_SAND  (1 << 3)
#define ECO_SNOW  (1 << 4)
#define ECO_BAD   0xFF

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
    u8 weather; // ECO_*; 0 = altijd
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

// Weer dat per dag wisselt; kaarten met dezelfde place hebben samen hetzelfde weer
struct EcoSky
{
    u8 mapGroup;
    u8 mapNum;
    u8 weather;
    u8 place;
    u8 percent[4];
    u8 storm[4]; // deel van de regendagen dat onweer is
};

struct EcoWeather
{
    u16 species;
    u8 weather;
    u8 percent;
};

struct EcoWeatherText
{
    u16 species;
    const u8 *text;
};

#include "data/fu_ecologie.h"

static u32 DayHash(u32 day, u32 key)
{
    u32 hash = (day * 0x9E3779B1) ^ (key * 0x85EBCA77);

    return (hash ^ (hash >> 15)) * 0x2C1B3C6D;
}

static const struct EcoSky *GetSky(u32 mapGroup, u32 mapNum)
{
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sSkies); i++)
    {
        if (sSkies[i].mapGroup == mapGroup && sSkies[i].mapNum == mapNum)
            return &sSkies[i];
    }
    return NULL;
}

// Het weer van vandaag op deze kaart; weather = het vaste weer uit de kaart zelf
u32 FuEco_GetWeather(u32 mapGroup, u32 mapNum, u32 weather)
{
    const struct EcoSky *sky = GetSky(mapGroup, mapNum);
    u32 season, hash;

    if (sky == NULL)
        return weather;
    season = GetSieloSeason(); // zet ook gLocalTime
    hash = DayHash(gLocalTime.days, 0x5EED + sky->place);
    if ((hash >> 16) % 100 >= sky->percent[season])
        return weather;
    if ((DayHash(gLocalTime.days, 0xB01D + sky->place) >> 16) % 100 < sky->storm[season])
        return WEATHER_RAIN_THUNDERSTORM;
    return sky->weather;
}

static u32 GetWeatherMask(u32 mapGroup, u32 mapNum)
{
    switch (FuEco_GetWeather(mapGroup, mapNum, Overworld_GetMapHeaderByGroupAndId(mapGroup, mapNum)->weather))
    {
    case WEATHER_RAIN:
    case WEATHER_DOWNPOUR:
        return ECO_RAIN;
    case WEATHER_RAIN_THUNDERSTORM:
        return ECO_RAIN | ECO_STORM;
    case WEATHER_FOG_HORIZONTAL:
    case WEATHER_FOG_DIAGONAL:
        return ECO_FOG;
    case WEATHER_SANDSTORM:
        return ECO_SAND;
    case WEATHER_SNOW:
    case WEATHER_SNOW_STORM:
        return ECO_SNOW;
    }
    return 0;
}

static bool32 IsGuestToday(const struct EcoGuest *guest, u32 season, u32 day, u32 weather)
{
    if (!(guest->seasons & (1 << season)))
        return FALSE;
    if (guest->weather != 0 && !(guest->weather & weather))
        return FALSE;
    if (guest->pair == 0)
        return TRUE;
    return ((DayHash(day, guest->pair) >> 16) & 1) == guest->side;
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

// Alleen waar het weer wisselt: op kaarten met vast weer is de gewone kans al die van dat weer
static u32 WeatherPercent(u32 mapGroup, u32 mapNum, enum Species species)
{
    u32 i, weather;

    if (GetSky(mapGroup, mapNum) == NULL)
        return 100;
    weather = GetWeatherMask(mapGroup, mapNum);
    for (i = 0; i < ARRAY_COUNT(sWeathers); i++)
    {
        if (sWeathers[i].species == species && (sWeathers[i].weather & weather))
            return sWeathers[i].percent;
    }
    return 100;
}

u32 FuEco_GetPercent(u32 mapGroup, u32 mapNum, enum WildPokemonArea area, enum Species species)
{
    u32 percent = SeasonPercent(mapGroup, mapNum, area, species) * TimePercent(mapGroup, mapNum, species) / 100;

    percent = percent * WeatherPercent(mapGroup, mapNum, species) / 100;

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
    u32 weather = GetWeatherMask(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum);
    u32 roll = Random() % 1000;

    for (i = 0; i < ARRAY_COUNT(sGuests); i++)
    {
        const struct EcoGuest *guest = &sGuests[i];

        if (guest->mapNum != gSaveBlock1Ptr->location.mapNum || guest->mapGroup != gSaveBlock1Ptr->location.mapGroup
         || guest->area != area || !IsGuestToday(guest, season, day, weather))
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
            if (IsGuestToday(&sGuests[i], season, gLocalTime.days, GetWeatherMask(header->mapGroup, header->mapNum)))
                return TRUE;
        }
    }
    return FALSE;
}

static u8 *AddWhen(u8 *start, u8 *dst, const u8 *text)
{
    if (dst != start)
        dst = StringCopy(dst, COMPOUND_STRING(", "));
    return StringCopy(dst, text);
}

// Voor het gebiedsscherm: wanneer kom je hem tegen? Tijd, weer, en of hij rondtrekt (Jordi, 31 dec: "weer en tijden").
void FuEco_GetWhenText(u8 *start, enum Species species)
{
    static const u8 *const sBest[] =
    {
        [SEASON_SPRING] = COMPOUND_STRING("best in spring"),
        [SEASON_SUMMER] = COMPOUND_STRING("best in summer"),
        [SEASON_AUTUMN] = COMPOUND_STRING("best in autumn"),
        [SEASON_WINTER] = COMPOUND_STRING("best in winter"),
    };
    const u8 *moves = NULL;
    u8 *dst = start;
    u32 i, season;

    for (i = 0; i < ARRAY_COUNT(sTimes); i++)
    {
        if (sTimes[i].species != species)
            continue;
        if (sTimes[i].night == 0)
            dst = AddWhen(start, dst, COMPOUND_STRING("only by day"));
        else if (sTimes[i].night < sTimes[i].day)
            dst = AddWhen(start, dst, COMPOUND_STRING("mostly by day"));
        else
            dst = AddWhen(start, dst, COMPOUND_STRING("mostly at night"));
    }
    for (i = 0; i < ARRAY_COUNT(sWeatherTexts); i++)
    {
        if (sWeatherTexts[i].species == species)
            dst = AddWhen(start, dst, sWeatherTexts[i].text);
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
        dst = AddWhen(start, dst, moves);
    if (dst == start)
        AddWhen(start, dst, COMPOUND_STRING("any time"));
    start[0] += CHAR_A - CHAR_a; // hoofdletter vooraan
}

// Debugmenu: de klok vooruit (24 uur = een maand in Sielo)
void FuEco_DebugAdvance(u32 hours)
{
    RtcCalcLocalTime();
    hours += gLocalTime.hours;
    RtcCalcLocalTimeOffset(gLocalTime.days + hours / 24, hours % 24, gLocalTime.minutes, gLocalTime.seconds);
    DoTimeBasedEvents();
    SetSavedWeatherFromCurrMapHeader();
    DoCurrentWeather();
}
