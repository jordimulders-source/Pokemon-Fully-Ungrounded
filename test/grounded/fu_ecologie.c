#include "global.h"
#include "fu_ecologie.h"
#include "grounded_forms.h"
#include "random.h"
#include "rtc.h"
#include "string_util.h"
#include "test/test.h"
#include "wild_encounter.h"
#include "constants/maps.h"
#include "constants/weather.h"
#include "text.h"
#include "data.h"

// Levend Sielo (src/fu_ecologie.c): alles volgt uit de klok

#define GOTO(map) (gSaveBlock1Ptr->location.mapGroup = MAP_GROUP(map), gSaveBlock1Ptr->location.mapNum = MAP_NUM(map))
#define PERCENT(map, area, species) FuEco_GetPercent(MAP_GROUP(map), MAP_NUM(map), area, species)
#define JANUARY 0
#define JULY 6

static void SetClock(u32 day, u32 hour)
{
    RtcCalcLocalTimeOffset(day, hour, 0, 0);
}

static const struct WildPokemonHeader *Header(u32 mapGroup, u32 mapNum)
{
    u32 i;

    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        if (gWildMonHeaders[i].mapGroup == mapGroup && gWildMonHeaders[i].mapNum == mapNum)
            break;
    }
    return &gWildMonHeaders[i];
}
#define HEADER(map) Header(MAP_GROUP(map), MAP_NUM(map))

static u32 CountGuests(enum Species species)
{
    u32 i, n = 0;

    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
        n += FuEco_IsGuest(&gWildMonHeaders[i], species);
    return n;
}

TEST("Levend Sielo: elke dag van het jaar is Gnomini vóór gym 2 te vinden, nooit op de eerste route, en Gnomad op veel plekken")
{
    u32 day, changed = 0, last = 2;

    for (day = 0; day < 24; day++)
    {
        u32 here;

        SetClock(day, 12);
        here = FuEco_IsGuest(HEADER(MAP_BERGROUTE), SPECIES_GNOMINI);
        EXPECT(here || FuEco_IsGuest(HEADER(MAP_IJSGROT), SPECIES_GNOMINI));
        EXPECT(!FuEco_IsGuest(HEADER(MAP_HOOGVLAKTE), SPECIES_GNOMINI));
        EXPECT(!FuEco_IsGuest(HEADER(MAP_SPOORTUNNEL), SPECIES_GNOMINI));
        EXPECT(FuEco_IsGuest(HEADER(MAP_FEEWERELD), SPECIES_GNOMAD));
        EXPECT_GT(CountGuests(SPECIES_GNOMAD), 15);
        EXPECT_EQ(CountGuests(SPECIES_ROWMATE), 5);
        EXPECT_EQ(CountGuests(SPECIES_TYROGUE), 3);
        changed += here != last;
        last = here;
    }
    EXPECT_GT(changed, 4);
}

TEST("Levend Sielo: gasten komen met hun eigen kans, 20% in Gnometopia en 2% op Nevado Pass")
{
    u32 i, n, day;
    u16 species;
    u8 level;

    SetClock(JANUARY, 12);
    GOTO(MAP_FEEWERELD);
    for (i = n = 0; i < 3000; i++)
    {
        if (FuEco_PickGuest(WILD_AREA_LAND, &species, &level))
        {
            EXPECT(species == SPECIES_GNOMINI || species == SPECIES_GNOMAD);
            EXPECT(level >= 57 && level <= 60);
            n++;
        }
    }
    EXPECT_GT(n, 500);
    EXPECT_LT(n, 700);

    GOTO(MAP_BERGROUTE);
    for (day = 0; day < 24; day++) // geen winter
    {
        SetClock(day, 12);
        if (GetSieloSeason() != SEASON_WINTER && FuEco_IsGuest(HEADER(MAP_BERGROUTE), SPECIES_GNOMINI))
            break;
    }
    EXPECT_LT(day, 24);
    for (i = n = 0; i < 4000; i++)
        n += FuEco_PickGuest(WILD_AREA_LAND, &species, &level);
    EXPECT_GT(n, 45);
    EXPECT_LT(n, 120);
}

TEST("Levend Sielo: Taillow trekt in de winter weg en blijft in de Pokédex te vinden")
{
    u32 i, seen = 0;

    GOTO(MAP_MEERROUTE);
    SetClock(JANUARY, 12);
    EXPECT_EQ(GetSieloSeason(), SEASON_SUMMER);
    EXPECT(FuEco_IsHere(HEADER(MAP_MEERROUTE), WILD_AREA_LAND, SPECIES_TAILLOW));
    EXPECT(!FuEco_IsGuest(HEADER(MAP_STRANDROUTE), SPECIES_TAILLOW));
    for (i = 0; i < 300; i++)
        seen += ChooseWildMonIndex_Land() == 1;
    EXPECT_GT(seen, 0);

    SetClock(JULY, 12);
    EXPECT_EQ(GetSieloSeason(), SEASON_WINTER);
    EXPECT(!FuEco_IsHere(HEADER(MAP_MEERROUTE), WILD_AREA_LAND, SPECIES_TAILLOW));
    EXPECT(FuEco_IsGuest(HEADER(MAP_STRANDROUTE), SPECIES_TAILLOW));
    EXPECT_EQ(HEADER(MAP_MEERROUTE)->encounterTypes[0].landMonsInfo->wildPokemon[1].species, SPECIES_TAILLOW);
    for (i = 0; i < 1000; i++)
        EXPECT_NE(ChooseWildMonIndex_Land(), 1);
}

TEST("Levend Sielo: dag en nacht werken buiten, niet in grotten, en de Pokédex blijft de plek tonen")
{
    SetClock(JANUARY, 12);
    EXPECT_EQ(PERCENT(MAP_MEREN, WILD_AREA_LAND, SPECIES_HOOTHOOT), 33);
    EXPECT_EQ(PERCENT(MAP_MEREN, WILD_AREA_LAND, SPECIES_COMBEE), 100);
    EXPECT_EQ(PERCENT(MAP_KRATERGROT, WILD_AREA_LAND, SPECIES_CLEFAIRY), 100);
    SetClock(JANUARY, 22);
    EXPECT_EQ(PERCENT(MAP_MEREN, WILD_AREA_LAND, SPECIES_HOOTHOOT), 150);
    EXPECT_EQ(PERCENT(MAP_MEREN, WILD_AREA_LAND, SPECIES_COMBEE), 0);
    EXPECT_EQ(PERCENT(MAP_KRATERGROT, WILD_AREA_LAND, SPECIES_CLEFAIRY), 100);
    EXPECT(FuEco_IsHere(HEADER(MAP_MEREN), WILD_AREA_LAND, SPECIES_COMBEE));
}

TEST("Levend Sielo: regional Swablu en Altaria blijven altijd in de wolken")
{
    u32 day, hour;

    for (day = 0; day < 12; day++)
    {
        for (hour = 0; hour < 24; hour += 12)
        {
            SetClock(day, hour);
            EXPECT_EQ(PERCENT(MAP_WOLKEN, WILD_AREA_LAND, SPECIES_SWABLU_REGIONAL), 100);
            EXPECT_EQ(PERCENT(MAP_WOLKEN, WILD_AREA_LAND, SPECIES_ALTARIA_REGIONAL), 100);
        }
    }
}

TEST("Levend Sielo: buiten Sielo's eigen regels blijft de gewone verdeling gelijk")
{
    u32 i, seen = 0;

    SetClock(JANUARY, 12);
    GOTO(MAP_HOOGVLAKTE);
    for (i = 0; i < 4000; i++)
        seen += ChooseWildMonIndex_Land() == 0; // 20%
    EXPECT_GT(seen, 700);
    EXPECT_LT(seen, 900);
}

TEST("Levend Sielo: de Pokédex zegt wanneer je een soort tegenkomt")
{
    u8 text[64];

    FuEco_GetWhenText(text, SPECIES_HOOTHOOT);
    EXPECT_EQ(StringCompare(text, COMPOUND_STRING("Mostly at night")), 0);
    FuEco_GetWhenText(text, SPECIES_COMBEE);
    EXPECT_EQ(StringCompare(text, COMPOUND_STRING("Only by day, best in spring")), 0);
    FuEco_GetWhenText(text, SPECIES_GNOMINI);
    EXPECT_EQ(StringCompare(text, COMPOUND_STRING("Moves daily")), 0);
    FuEco_GetWhenText(text, SPECIES_CASTFORM_NORMAL);
    EXPECT_EQ(StringCompare(text, COMPOUND_STRING("Also in bad weather")), 0);
    FuEco_GetWhenText(text, SPECIES_MUDBRAY);
    EXPECT_EQ(StringCompare(text, COMPOUND_STRING("Any time")), 0);
}

TEST("Levend Sielo: het weer wisselt per dag, en kaarten met vast weer houden dat")
{
    u32 day, rain = 0, storm = 0, sand = 0, snow = 0, year = 12 * 40;

    for (day = 0; day < year; day++)
    {
        u32 weather;

        SetClock(day, 12);
        weather = FuEco_GetWeather(MAP_GROUP(MAP_WATERVAL), MAP_NUM(MAP_WATERVAL), WEATHER_SUNNY);
        rain += weather == WEATHER_RAIN;
        storm += weather == WEATHER_RAIN_THUNDERSTORM;
        if (weather == WEATHER_RAIN_THUNDERSTORM)
            EXPECT_EQ(GetSieloSeason(), SEASON_SUMMER);
        EXPECT_EQ(FuEco_GetWeather(MAP_GROUP(MAP_KRUINEN), MAP_NUM(MAP_KRUINEN), WEATHER_SUNNY),
                  FuEco_GetWeather(MAP_GROUP(MAP_KRUINWOUD), MAP_NUM(MAP_KRUINWOUD), WEATHER_SUNNY));
        sand += FuEco_GetWeather(MAP_GROUP(MAP_WOESTIJNROUTE), MAP_NUM(MAP_WOESTIJNROUTE), WEATHER_SUNNY) == WEATHER_SANDSTORM;
        if (FuEco_GetWeather(MAP_GROUP(MAP_BERGROUTE), MAP_NUM(MAP_BERGROUTE), WEATHER_SUNNY_CLOUDS) == WEATHER_SNOW)
        {
            snow++;
            EXPECT_EQ(GetSieloSeason(), SEASON_WINTER);
        }
        EXPECT_EQ(FuEco_GetWeather(MAP_GROUP(MAP_ONWEERSMOERAS), MAP_NUM(MAP_ONWEERSMOERAS), WEATHER_RAIN_THUNDERSTORM), WEATHER_RAIN_THUNDERSTORM);
    }
    // verwacht: 150 regen, 30 onweer waarvan een kwart jaar zomer; 120 zand; 80 sneeuw
    EXPECT_GT(rain + storm, 140);
    EXPECT_LT(rain + storm, 215);
    EXPECT_GT(storm, 15);
    EXPECT_LT(storm, 50);
    EXPECT_GT(sand, 90);
    EXPECT_LT(sand, 150);
    EXPECT_GT(snow, 60);
    EXPECT_LT(snow, 100);
}

TEST("Levend Sielo: bij zandstorm meer Hippopotas en ook Dustly, anders niet; niemand verdwijnt door het weer")
{
    u32 day, seen = 0;

    for (day = 0; day < 24; day++)
    {
        bool32 storm;

        SetClock(day, 12);
        storm = FuEco_GetWeather(MAP_GROUP(MAP_WOESTIJNROUTE), MAP_NUM(MAP_WOESTIJNROUTE), WEATHER_SUNNY) == WEATHER_SANDSTORM;
        seen += storm;
        EXPECT_EQ(PERCENT(MAP_WOESTIJNROUTE, WILD_AREA_LAND, SPECIES_HIPPOPOTAS), storm ? 150 : 100);
        EXPECT_EQ(PERCENT(MAP_WOESTIJNROUTE, WILD_AREA_LAND, SPECIES_CAPSAKID), storm ? 33 : 100);
        EXPECT_EQ(FuEco_IsGuest(HEADER(MAP_WOESTIJNROUTE), SPECIES_DUSTLY), storm);
        EXPECT_EQ(FuEco_IsGuest(HEADER(MAP_WOESTIJNROUTE), SPECIES_CASTFORM_NORMAL), storm);
        EXPECT_EQ(FuEco_IsGuest(HEADER(MAP_ONWEERSMOERAS), SPECIES_ABSOL), TRUE);
    }
    EXPECT_GT(seen, 0);
    EXPECT_LT(seen, 24);
}

TEST("Levend Sielo: de tekst in de Pokédex past naast de naam")
{
    u8 text[64];
    enum Species species;

    for (species = 1; species < NUM_SPECIES; species++)
    {
        if (!IsSpeciesEnabled(species))
            continue;
        FuEco_GetWhenText(text, species);
        if (GetStringWidth(FONT_NORMAL, GetSpeciesName(species), 0) + GetStringWidth(FONT_SMALL, text, 0) > 234 - 34)
            Test_ExitWithResult(TEST_RESULT_FAIL, __LINE__, ":L%s:%d: te breed: %S %S", gTestRunnerState.test->filename, __LINE__, GetSpeciesName(species), text);
    }
}
