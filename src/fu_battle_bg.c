#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_interface.h"
#include "battle_main.h"
#include "battle_script_commands.h"
#include "battle_setup.h"
#include "bg.h"
#include "contest.h"
#include "decompress.h"
#include "fu_battle_bg.h"
#include "gpu_regs.h"
#include "grounded_forms.h"
#include "main.h"
#include "malloc.h"
#include "overworld.h"
#include "palette.h"
#include "pokemon.h"
#include "random.h"
#include "rtc.h"
#include "scanline_effect.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle.h"
#include "constants/layouts.h"
#include "constants/map_types.h"
#include "constants/region_map_sections.h"
#include "constants/rgb.h"
#include "constants/trainers.h"

// Fully Ungrounded: levende gevechtsachtergronden. Een scene vervangt alleen het beeld; gBattleEnvironment (Nature Power, Camouflage)
// blijft gewoon wat het was. Wat er leeft: per beeldlijn een eigen kleur (echte verlopen), een eigen scroll (wolken, rimpels) en een eigen
// doorzichtigheid (HBlank-interrupt in IWRAM; de scanline-DMA blijft van de moves), kleurkringen, dag/avond/nacht, weer, deeltjes,
// lichtbundels en de spiegeling van de tegenstander in de vloer.
// Beeld en tabellen: tools/grounded/gevechtsachtergronden.py. Uitleg: docs/concept/GEVECHTSACHTERGRONDEN.md.

#define LINES      112             // hoogte van het gevechtsvlak; daaronder begint het menu
#define MAX_BANDS  6
#define MAX_CYCLE  8
#define MAX_STOPS  15
#define MAX_FILMS  8
#define MAX_FILM_STEPS 16
#define TILE_PALS  4               // paletten 2, 3, 4 en 7 (7 is in een gewoon gevecht vrij)
#define PAL_COUNT  (TILE_PALS * 16 + 16) // de laatste 16 zijn de ankers van het kleurverloop: palet 15, geen enkele tegel gebruikt ze
#define RAMP_SLOT  1               // kleur 1 van elk tegelpalet wordt per beeldlijn overschreven
#define WEATHER_MIX_MAX 7
#define FLAG_LAST_MON   (1 << 0)   // geen dag en nacht; de tweede stand komt bij de laatste Pokemon van een gymleider
#define FLAG_BEAMS      (1 << 1)
#define FLAG_SMOOTH     (1 << 2)   // trage kleurkringen vloeien over in plaats van te springen
#define SMOOTH_MIN_SPEED 8
#define SWAP_PARTS  4              // een finalescene is in stukken van 128 tegels ingepakt, zodat uitpakken niet hapert
#define SWAP_PART_BYTES (128 * TILE_SIZE_4BPP)
#define FLAKE_COUNT 12
#define BEAM_COUNT  4
#define TAG_FLAKE   0xF0B6
#define TAG_BEAM    0xF0B7
#define OWN_BLDCNT  BLDCNT_TGT2_BG3 // alleen doorzichtige sprites mengen, met de achtergrond

struct FuBgBand { u8 line; s8 speed; u8 wave; }; // speed: zestiende pixels per beeldje; wave: uitslag van de rimpeling in halve pixels; boven de 2 een lange, trage golf
struct FuBgCycle
{
    u8 count;
    u8 speed;                      // beeldjes per stap
    u8 slot[MAX_CYCLE];            // plek in de paletten; 0 = komt in dit palet niet voor
    u16 color[3][MAX_CYCLE];
};
// Een cel van een filmkaart: 12 bits tegelnummer (vast + voorraad samen tot 4096), 2 bits spiegeling, 2 bits palet. De kaart van de GBA houdt
// voor het nummer maar 10 bits over en die zijn op bij 1024; gevechtsachtergronden.py controleert de grens.
#define FILM_CELL_TILE(cell) ((cell) & 0xFFF)
#define FILM_CELL_HIGH(cell) (sFilmCellHigh[(cell) >> 12]) // spiegeling en palet zoals de GBA ze wil
struct FuBgFilm                    // een vak van de tilemap dat echt van beeld wisselt
{
    const u16 *map[3];             // per tijd: alle beelden achter elkaar, in filmcellen
    u8 x, y, width, height;        // in tegels
    u8 speed;                      // beeldjes per stap
    u8 stepCount;
    u8 steps[MAX_FILM_STEPS];      // beeldnummer per stap
    u16 wait;                      // daarna zo lang op beeld 0
    u16 phase;
    u16 slot;                      // eerste tegelplek voor tegels uit de voorraad
};
struct FuBgScene
{
    const u32 *tiles;
    const u32 *map[3];             // dag, avond, nacht
    const u16 (*pal)[PAL_COUNT];
    const struct FuBgCycle *cycles;
    u8 bandCount;
    struct FuBgBand bands[MAX_BANDS];
    u8 stopCount;
    u8 stops[MAX_STOPS];           // beeldlijn van elk anker
    u8 flags;
    u8 mirrorAxis, mirrorFrom, mirrorTo, mirrorAlpha; // spiegeling van de tegenstander; alpha 0 = geen
    s8 flakeX, flakeY;             // snelheid van de deeltjes, zestiende pixels
    u8 flakeKind, flakeCount;
    u16 flakeColor[3];
    u16 beamColor[3];
    u16 shadow[3];                 // schaduw onder zwevende tegenstanders
    const struct FuBgFilm *films;
    u8 filmCount;
    const u32 *stock;              // tegels die alleen in filmbeelden voorkomen en per beeld worden geladen; NULL = alles staat vast
    u16 fixedTiles;                // vanaf dit tegelnummer komt een filmtegel uit de voorraad
    const u32 *moreTiles[SWAP_PARTS - 1]; // alleen bij een finale: de tegels vanaf 128, per 128; NULL = geen
};
// De zaal gaat los bij de laatste Pokemon van een gymleider: korte beelden achter elkaar, daarna elke beurt een stand verder.
// Elk beeld en elke stand is een gewone scene; de laatste stap laat de eerste stand zien.
#define MAX_STAGES 6
#define FINALE_MAX_WAIT 60         // beeldjes; zo lang mag een beeld te laat zijn voordat het gevecht verdergaat
struct FuBgFinaleStep { u8 scene; u8 frames; u8 shake; u8 flash; }; // shake: uitslag in pixels, flash: 0..16 naar licht; beide doven zelf uit
struct FuBgFinale
{
    u8 hall;                       // de zaal waar het in gebeurt
    u8 stepCount;
    u8 throwStep;                  // 0 = begint samen met de worp; anders begint hij na de woorden van de leider en komt de worp bij dit beeld
    u8 stageCount;
    u8 stages[MAX_STAGES];
    const struct FuBgFinaleStep *steps;
};
struct FuBgLine { u32 scroll; u16 color; u16 alpha; };

#include "data/fu_battle_bg.h"

// Buiten en onder de grond: per plek op de regiokaart. water: past ook bij gevechten op het water
static const struct { u16 mapsec; u8 scene; bool8 water; } sSceneByMapsec[] =
{
    { MAPSEC_ZOUTVLAKTE,       FU_BG_SALTERRA },
    { MAPSEC_JUNGLE_AFDALING,  FU_BG_JUNGLE },
    { MAPSEC_DIEPE_JUNGLE,     FU_BG_ASTRAZONAS },
    { MAPSEC_KRUINWOUD,        FU_BG_KRUINWOUD },
    { MAPSEC_NEVELWOUD,        FU_BG_NEVELWOUD },
    { MAPSEC_RODE_LAGUNE,      FU_BG_RODELAGUNE },
    { MAPSEC_MEERROUTE,        FU_BG_MEERROUTE },
    { MAPSEC_ZEEROUTE,         FU_BG_ZEEROUTE, TRUE },
    { MAPSEC_CACTUSWOESTIJN,   FU_BG_CACTUSWOESTIJN },
    { MAPSEC_KLOVEN,           FU_BG_KLOVEN },
    { MAPSEC_WOESTIJNROUTE,    FU_BG_WOESTIJNROUTE },
    { MAPSEC_STRANDROUTE,      FU_BG_STRANDROUTE },
    { MAPSEC_WATERVAL,         FU_BG_WATERVAL },
    { MAPSEC_SNEEUWBERGEN,     FU_BG_HELADO },
    { MAPSEC_SNEEUWTOPPEN,     FU_BG_SNEEUWTOPPEN },
    { MAPSEC_HOOGVLAKTE,       FU_BG_HOOGVLAKTE },
    { MAPSEC_KLEURENBERG,      FU_BG_KLEURENBERG },
    { MAPSEC_BERGROUTE,        FU_BG_BERGROUTE },
    { MAPSEC_VERDRONKEN_WOUD,  FU_BG_VERDRONKENWOUD },
    { MAPSEC_FAIRY_WERELD,     FU_BG_FEEWERELD },
    { MAPSEC_KRIMPWERELD,      FU_BG_KRIMPWERELD },
    { MAPSEC_ZWAMMENRIJK,      FU_BG_ZWAMMENRIJK, TRUE },
    { MAPSEC_WOLKEN,           FU_BG_WOLKEN },
    { MAPSEC_IJSGROT,          FU_BG_IJSGROT },
    { MAPSEC_LAGUNEGROT,       FU_BG_LAGUNEGROT, TRUE },
    { MAPSEC_KRATERGROT,       FU_BG_KRATERGROT },
    { MAPSEC_SPOOKTUNNEL,      FU_BG_SPOOKTUNNEL, TRUE },
    { MAPSEC_ONWEERSMOERAS,    FU_BG_ONWEERSMOERAS },
    { MAPSEC_SCHROOTHOOP,      FU_BG_SCHROOTHOOP },
    { MAPSEC_GLETSJER,         FU_BG_GLETSJER, TRUE },
    { MAPSEC_GLETSJERGROT,     FU_BG_GLETSJERGROT, TRUE },
};

// Binnen: alleen de gymzalen zelf, want de stad eromheen deelt de mapsec
static const struct { u16 layout; u8 scene; } sSceneByGym[] =
{
    { LAYOUT_ZOUTVLAKTE_GYM,   FU_BG_GYM_GROUND },
    { LAYOUT_WOESTIJNDORP_GYM, FU_BG_GYM_FIRE },
    { LAYOUT_STRANDSTAD_GYM,   FU_BG_GYM_BUG },
    { LAYOUT_SMELTKROES_GYM,   FU_BG_GYM_GRASS },
    { LAYOUT_DIEPEJUNGLE_GYM,  FU_BG_KOSMOS },
    { LAYOUT_SNEEUWBERGEN_GYM, FU_BG_GYM_ICE },
    // Nog geen gymkaart in de game; komt die er, dan hier een regel met zijn layout:
    // FU_BG_GYM_DRAGON (Amara, Las Ruincas) en FU_BG_GYM_POISON (Siouxsie, Malos Aires)
};

EWRAM_DATA u8 gFuBattleBgForce = 0;
static EWRAM_DATA u8 sScene = 0;       // scene die nu in beeld staat; 0 = gewone achtergrond
static EWRAM_DATA u8 sChosen = 0;      // keuze voor dit gevecht + 1; 0 = nog niet gekozen
static EWRAM_DATA u8 sTone = 0;        // 0 dag, 1 avond (of laatste Pokemon), 2 nacht
static EWRAM_DATA u8 sToneMix = 0;     // 0..16, alleen voor FLAG_LAST_MON
static EWRAM_DATA u8 sWeatherMix = 0;
static EWRAM_DATA u16 sWeatherColor = 0;
static EWRAM_DATA u32 sFrame = 0;
static EWRAM_DATA u32 sFilmStart = 0;  // filmpjes lopen vanaf hier: de eerste stand van een finale begint bij zijn eigen eerste beeld
static EWRAM_DATA ALIGNED(4) u16 sPal[PAL_COUNT] = {0};
static EWRAM_DATA u8 sFlakes[FLAKE_COUNT] = {0};
static EWRAM_DATA u8 sBeams[BEAM_COUNT] = {0};
static EWRAM_DATA u8 sMirrors[2] = {0};
static EWRAM_DATA u8 sGlow = 0;        // 0..16: hoe ver bundels en spiegeling zijn ingekomen
static EWRAM_DATA struct FuBgLine sLines[2][LINES] = {0};
static EWRAM_DATA u16 sRamp[LINES] = {0};
static EWRAM_DATA u16 sRampFrom[16] = {0}; // ankers waaruit sRamp is berekend
static EWRAM_DATA u8 sBack = 0;        // tabel waarin wordt geschreven; de andere staat in beeld
static EWRAM_DATA bool8 sReady = FALSE;
static EWRAM_DATA bool8 sBlendOn = FALSE;
static EWRAM_DATA u8 sFilmShown[MAX_FILMS] = {0}; // beeld dat nu in de tilemap staat
// finale
static EWRAM_DATA const struct FuBgFinale *sFinale = NULL; // NULL = nog niet begonnen
static EWRAM_DATA bool8 sFinaleReady = FALSE; // eerste beeld alvast uitpakken, de laatste Pokemon komt eraan
static EWRAM_DATA u8 sFinaleNext = 0;  // stap die nu komt; stepCount = de laatste staat in beeld, daarboven = klaar
static EWRAM_DATA u8 sFinaleHold = 0;  // zo lang blijft de huidige stap staan
static EWRAM_DATA u8 sFinaleTurn = 0;  // beurt waarin de eerste stand hoort
static EWRAM_DATA u32 sFinaleSince = 0;
static EWRAM_DATA u8 sShake = 0;
static EWRAM_DATA u8 sFlash = 0;
// Wisselen van scene terwijl het gevecht doorgaat: verspreid uitpakken in het werkgeheugen, dan alles tegelijk in een VBlank naar het scherm.
// Zolang er geen move loopt zijn de twee buffers van de move-achtergronden vrij; alleen de tweede helft van de tegels vraagt geheugen.
enum { SWAP_NONE, SWAP_TILES, SWAP_MAP = SWAP_TILES + SWAP_PARTS, SWAP_READY, SWAP_BUSY, SWAP_VBLANK, SWAP_DONE };
#define SWAP_HALF_BYTES 0x2000         // twee keer 256 tegels; na 512 begint de tilemap van het menu
#define SWAP_MAP_BYTES  0x1000
static EWRAM_DATA u8 *sSwapBuffer = NULL;
static EWRAM_DATA u8 sSwapScene = 0;
static EWRAM_DATA volatile u8 sSwapState = SWAP_NONE;
// gelezen in de interrupt
static IWRAM_DATA const struct FuBgLine *sShown;
static IWRAM_DATA bool32 sShowScroll, sShowAlpha;
static IWRAM_DATA IntrFunc sOldHBlank;

static inline u32 PalIndex(u32 i)      // plek in de tabel -> plek in het kleurgeheugen
{
    static const u8 sBank[] = { 2, 3, 4, 7, 15 };
    return BG_PLTT_ID(sBank[i / 16]) + i % 16;
}

// zoals op de echte zoutvlakte van Uyuni: van december tot en met april staat er een laagje water
static bool32 IsSalterraWet(void)
{
    enum Month month = GetSieloMonth();

    return month == MONTH_DEC || month <= MONTH_APR;
}

static u32 ChooseScene(void)
{
    u32 i;

    if (gFuBattleBgForce != FU_BG_NONE && gFuBattleBgForce < FU_BG_COUNT)
        return gFuBattleBgForce;
    if (IsContest() || TESTING)
        return FU_BG_NONE;
#if BATTLE_SIM
    return gMain.vblankCounter1 % FU_BG_COUNT; // geen plek in de wereld: elk gevecht een andere (0 = de gewone)
#endif
    if (gBattleTypeFlags & BATTLE_TYPE_LEGENDARY)
        return FU_BG_NONE;
    if (gMapHeader.mapType == MAP_TYPE_INDOOR)
    {
        for (i = 0; i < ARRAY_COUNT(sSceneByGym); i++)
        {
            if (gMapHeader.mapLayoutId == sSceneByGym[i].layout && (gBattleTypeFlags & BATTLE_TYPE_TRAINER))
                return sSceneByGym[i].scene;
        }
        return FU_BG_NONE;
    }
    if (gMapHeader.mapType == MAP_TYPE_UNDERWATER)
        return FU_BG_ONDERWATER;
    for (i = 0; i < ARRAY_COUNT(sSceneByMapsec); i++)
    {
        if (gMapHeader.regionMapSectionId == sSceneByMapsec[i].mapsec)
        {
            if ((gBattleEnvironment == BATTLE_ENVIRONMENT_WATER || gBattleEnvironment == BATTLE_ENVIRONMENT_POND) && !sSceneByMapsec[i].water)
                return FU_BG_NONE;
            if (sSceneByMapsec[i].scene == FU_BG_SALTERRA && IsSalterraWet())
                return FU_BG_SALTERRA_NAT;
            return sSceneByMapsec[i].scene;
        }
    }
    return FU_BG_NONE;
}

static u32 ToneByClock(void)
{
    switch (GetTimeOfDay())
    {
    case TIME_NIGHT:
        return 2;
    case TIME_EVENING:
        return 1;
    default:
        return 0;
    }
}

static bool32 LoadTonePalette(u16 tag, const u16 *colors);

static u16 MixColor(u16 a, u16 b, u32 mix)
{
    s32 r = GET_R(a), g = GET_G(a), bl = GET_B(a);

    r += ((GET_R(b) - r) * (s32)mix) / 16;
    g += ((GET_G(b) - g) * (s32)mix) / 16;
    bl += ((GET_B(b) - bl) * (s32)mix) / 16;
    return RGB2(r, g, bl);
}

static u16 ToneColor(const u16 *day, const u16 *evening, const u16 *night)
{
    if (sFuBgScenes[sScene].flags & FLAG_LAST_MON)
        return (sToneMix == 0) ? *day : MixColor(*day, *evening, sToneMix);
    return (sTone == 0) ? *day : (sTone == 1) ? *evening : *night;
}

static void BuildPalette(void)
{
    const struct FuBgScene *scene = &sFuBgScenes[sScene];
    const struct FuBgCycle *cycle;
    u32 i;

    for (i = 0; i < PAL_COUNT; i++)
        sPal[i] = ToneColor(&scene->pal[0][i], &scene->pal[1][i], &scene->pal[2][i]);
    for (cycle = scene->cycles; cycle->count != 0; cycle++)
    {
        u32 step = (sFrame / cycle->speed) % cycle->count, mix = 0;

        if ((scene->flags & FLAG_SMOOTH) && cycle->speed >= SMOOTH_MIN_SPEED)
            mix = (sFrame % cycle->speed) * 16 / cycle->speed;
        for (i = 0; i < cycle->count; i++)
        {
            u32 from = (i + step) % cycle->count, to = (from + 1) % cycle->count;
            if (cycle->slot[i] != 0)
            {
                u16 color = ToneColor(&cycle->color[0][from], &cycle->color[1][from], &cycle->color[2][from]);

                if (mix != 0)
                    color = MixColor(color, ToneColor(&cycle->color[0][to], &cycle->color[1][to], &cycle->color[2][to]), mix);
                sPal[cycle->slot[i]] = color;
            }
        }
    }
    if (sWeatherMix != 0)
    {
        for (i = 0; i < PAL_COUNT; i++)
            sPal[i] = MixColor(sPal[i], sWeatherColor, sWeatherMix);
    }
    if (sFlash != 0)
    {
        for (i = 0; i < PAL_COUNT; i++)
            sPal[i] = MixColor(sPal[i], RGB(31, 31, 29), sFlash);
    }
}

static u32 CountOpponentsLeft(void)
{
    u32 i, trainer, count = 0;

    for (trainer = B_TRAINER_OPPONENT_A; trainer <= B_TRAINER_OPPONENT_B; trainer += B_TRAINER_OPPONENT_B - B_TRAINER_OPPONENT_A)
    {
        for (i = 0; i < PARTY_SIZE; i++)
        {
            struct Pokemon *mon = &gParties[trainer][i];
            if (GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE && !GetMonData(mon, MON_DATA_IS_EGG) && GetMonData(mon, MON_DATA_HP) != 0)
                count++;
        }
        if (!(gBattleTypeFlags & BATTLE_TYPE_TWO_OPPONENTS))
            break;
    }
    return count;
}

static void LoadMap(void)
{
    DecompressDataWithHeaderVram(sFuBgScenes[sScene].map[sTone], (void *)BG_SCREEN_ADDR(26));
    memset(sFilmShown, 0, sizeof(sFilmShown));
}

// Alleen bij een gymleider slaat de zaal om bij de laatste Pokemon, niet bij de andere trainers in de gym
static bool32 IsGymLeaderBattle(void)
{
    if (!(gBattleTypeFlags & BATTLE_TYPE_TRAINER) || (gBattleTypeFlags & (BATTLE_TYPE_LINK | BATTLE_TYPE_FRONTIER | BATTLE_TYPE_EREADER_TRAINER)))
        return FALSE;
    return GetTrainerClassFromId(TRAINER_BATTLE_PARAM.opponentA) == TRAINER_CLASS_LEADER;
}

static const struct FuBgFinale *FindFinale(u32 scene)
{
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sFuBgFinales); i++)
    {
        if (sFuBgFinales[i].hall == scene)
            return &sFuBgFinales[i];
    }
    return NULL;
}

// Kleuren die stap voor stap meegaan met het weer en de laatste Pokemon
static void UpdateMood(void)
{
    u16 color = 0;

    if (sFrame % 4 != 0)
        return;
    if (gBattleWeather & B_WEATHER_RAIN)
        color = RGB(7, 9, 15);
    else if (gBattleWeather & B_WEATHER_SUN)
        color = RGB(31, 25, 12);
    else if (gBattleWeather & B_WEATHER_SANDSTORM)
        color = RGB(23, 18, 11);
    else if (gBattleWeather & (B_WEATHER_ICY_ANY | B_WEATHER_FOG))
        color = RGB(23, 26, 30);

    if (color != 0 && (color == sWeatherColor || sWeatherMix == 0))
    {
        sWeatherColor = color;
        if (sWeatherMix < WEATHER_MIX_MAX)
            sWeatherMix++;
    }
    else if (sWeatherMix != 0)
    {
        sWeatherMix--;
    }

    if ((sFuBgScenes[sScene].flags & FLAG_LAST_MON) && sFrame % 32 == 0 && sTone == 0
     && sFinale == NULL && FindFinale(sScene) == NULL && IsGymLeaderBattle() && CountOpponentsLeft() == 1)
    {
        sTone = 1;
        if (sFuBgScenes[sScene].map[1] != sFuBgScenes[sScene].map[0]) // eigen beeld (hogere vlammen, een tweede luik open)
            LoadMap();
    }
    if ((sFuBgScenes[sScene].flags & FLAG_LAST_MON) && sTone && sToneMix < 16)
        sToneMix++;
}

// De schaduw onder zwevers deelt het palet van de HP-balken en heeft daarin kleur 15 voor zich alleen
#define SHADOW_COLOR 15
#define SHADOW_COLOR_DEFAULT 6 // groengrijs, hoort bij de gewone achtergronden

static void UpdateShadowColor(void)
{
    u32 slot = IndexOfSpritePaletteTag(TAG_SHADOW_PAL), at;
    u16 color;

    if (slot == 0xFF || gPaletteFade.active)
        return;
    at = OBJ_PLTT_ID(slot);
    if (gPlttBufferFaded[at + SHADOW_COLOR] != gPlttBufferUnfaded[at + SHADOW_COLOR])
        return;
    if (sScene == FU_BG_NONE)
        color = gPlttBufferUnfaded[at + SHADOW_COLOR_DEFAULT];
    else
        color = MixColor(ToneColor(&sFuBgScenes[sScene].shadow[0], &sFuBgScenes[sScene].shadow[1], &sFuBgScenes[sScene].shadow[2]), sWeatherColor, sWeatherMix);
    gPlttBufferUnfaded[at + SHADOW_COLOR] = gPlttBufferFaded[at + SHADOW_COLOR] = color;
}

// ---------------------------------------------------------------- vlokken

static const u8 ALIGNED(4) sFlakeGfx[TILE_SIZE_4BPP * 2] =
{
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x10, 0x01, 0x00, 0x00, 0x11, 0x11, 0x00,
    0x00, 0x11, 0x11, 0x00, 0x00, 0x10, 0x01, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x10, 0x01, 0x00,
    0x00, 0x10, 0x01, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
};
static const u8 ALIGNED(4) sLeafGfx[TILE_SIZE_4BPP * 2] = // blaadjes: plat en op zijn kant
{
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x10, 0x01, 0x00, 0x10, 0x11, 0x01, 0x00, 0x11, 0x22, 0x00,
    0x10, 0x21, 0x02, 0x00, 0x00, 0x02, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x10, 0x11, 0x11, 0x00,
    0x00, 0x22, 0x22, 0x02, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
};
static const u8 ALIGNED(4) sDustGfx[TILE_SIZE_4BPP * 2] = // sterrenstof en zoutkorrels
{
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x20, 0x00, 0x00, 0x00, 0x12, 0x02, 0x00,
    0x00, 0x20, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x10, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
};
static const u8 *const sFlakeKinds[] = { sFlakeGfx, sLeafGfx, sDustGfx };
static const struct OamData sFlakeOam = { .shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 2 };
static const union AnimCmd sFlakeAnimBig[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sFlakeAnimSmall[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd *const sFlakeAnims[] = { sFlakeAnimBig, sFlakeAnimSmall };

static void SpriteCB_Flake(struct Sprite *sprite)
{
    const struct FuBgScene *scene = &sFuBgScenes[sScene];

    sprite->data[0] += scene->flakeY + (scene->flakeY > 0 ? sprite->data[1] : -sprite->data[1]);
    sprite->data[2]++;
    sprite->data[3] += scene->flakeX;
    if (sprite->data[0] < 0)
        sprite->data[0] += 120 << 4;
    else if (sprite->data[0] >= 120 << 4)
        sprite->data[0] -= 120 << 4;
    sprite->x = ((sprite->data[3] >> 4) & 0xFF) - 8;
    sprite->y = (sprite->data[0] >> 4) - 4;
    sprite->x2 = Sin(sprite->data[2] & 0xFF, 6);
    if (scene->flakeKind != 0 && (sprite->data[2] & 31) == 0)
        StartSpriteAnim(sprite, sprite->data[2] >> 5 & 1);
    sprite->invisible = (sprite->y > LINES - 4); // onder het gevecht begint het menu
}

static const struct SpriteTemplate sFlakeTemplate =
{
    .tileTag = TAG_FLAKE,
    .paletteTag = TAG_FLAKE,
    .oam = &sFlakeOam,
    .anims = sFlakeAnims,
    .callback = SpriteCB_Flake,
};

static void RemoveFlakes(void)
{
    u32 i;

    for (i = 0; i < FLAKE_COUNT; i++)
    {
        if (sFlakes[i] < MAX_SPRITES && gSprites[sFlakes[i]].inUse && gSprites[sFlakes[i]].callback == SpriteCB_Flake)
            DestroySprite(&gSprites[sFlakes[i]]);
        sFlakes[i] = MAX_SPRITES;
    }
    if (GetSpriteTileStartByTag(TAG_FLAKE) != 0xFFFF)
        FreeSpriteTilesByTag(TAG_FLAKE);
    FreeSpritePaletteByTag(TAG_FLAKE);
}

static bool32 FlakesPresent(void)
{
    return sFlakes[0] < MAX_SPRITES && gSprites[sFlakes[0]].inUse && gSprites[sFlakes[0]].callback == SpriteCB_Flake;
}

static bool32 LoadTonePalette(u16 tag, const u16 *colors)
{
    u16 pal[16] = { 0 };
    u32 slot, color = ToneColor(&colors[0], &colors[1], &colors[2]);

    pal[1] = color;
    pal[2] = MixColor(color, RGB_BLACK, 5);
    slot = LoadSpritePalette(&(const struct SpritePalette){ pal, tag });
    return slot != 0xFF;
}

// Alleen aan het actiemenu en tussen aanvallen: tijdens een move-animatie zijn sprites en paletten voor de aanval.
static void UpdateFlakes(void)
{
    u32 i;
    const struct FuBgScene *scene = &sFuBgScenes[sScene];
    bool32 want = scene->flakeCount != 0 && !gAnimScriptActive && !gPaletteFade.active
               && gIntroSlideFlags == 0 && (gBattleMainFunc == BattleTurnPassed || gHealthboxSpriteIds[0] < MAX_SPRITES);

    if (!want)
    {
        if (FlakesPresent())
            RemoveFlakes();
        return;
    }
    if (FlakesPresent() || gBattlersCount == 0)
        return;
    if (LoadSpriteSheet(&(const struct SpriteSheet){ sFlakeKinds[scene->flakeKind], TILE_SIZE_4BPP * 2, TAG_FLAKE }) == 0)
        return;
    if (!LoadTonePalette(TAG_FLAKE, scene->flakeColor))
    {
        FreeSpriteTilesByTag(TAG_FLAKE);
        return;
    }
    for (i = 0; i < scene->flakeCount; i++)
    {
        u32 id = CreateSprite(&sFlakeTemplate, 0, 0, 200);
        sFlakes[i] = id;
        if (id >= MAX_SPRITES)
            continue;
        gSprites[id].data[0] = ((i * 53) % 112) << 4;
        gSprites[id].data[1] = i % 4 * 2;
        gSprites[id].data[2] = i * 37;
        gSprites[id].data[3] = (i * 61) << 4;
        StartSpriteAnim(&gSprites[id], i & 1);
    }
}

// ---------------------------------------------------------------- lichtbundels en spiegeling (doorzichtige sprites)

static const u32 sBeamGfx[] = INCGFX_U32("graphics/battle_environment/fu/bundel.png", ".4bpp.smol");
static const struct OamData sBeamOam = { .shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 3, .objMode = ST_OAM_OBJ_BLEND };
static const struct SpriteTemplate sBeamTemplate = { .tileTag = TAG_BEAM, .paletteTag = TAG_BEAM, .oam = &sBeamOam };

static void SpriteCB_Beam(struct Sprite *sprite)
{
    sprite->x2 = Sin((sFrame / 4 + sprite->data[0] * 90) & 0xFF, 5);
}

static void SpriteCB_Mirror(struct Sprite *sprite)
{
    u32 battler = sprite->data[0];
    const struct Sprite *mon = &gSprites[gBattlerSpriteIds[battler]];

    sprite->invisible = TRUE;
    if (battler >= gBattlersCount || !IsBattlerSpritePresent(battler) || !mon->inUse || mon->invisible || mon->callback != SpriteCallbackDummy
     || gBattleSpritesDataPtr->battlerData[battler].behindSubstitute)
        return;
    sprite->oam.tileNum = mon->oam.tileNum;
    sprite->oam.paletteNum = mon->oam.paletteNum;
    sprite->x = mon->x + mon->x2;
    sprite->y = 2 * (GetBattlerSpriteCoord(battler, BATTLER_COORD_Y) + 32 + sFuBgScenes[sScene].mirrorAxis) - mon->y - mon->y2;
    sprite->invisible = FALSE;
}

static bool32 Ours(u32 id, SpriteCallback callback)
{
    return id < MAX_SPRITES && gSprites[id].inUse && gSprites[id].callback == callback;
}

static void RemoveGlow(void)
{
    u32 i;

    for (i = 0; i < BEAM_COUNT; i++)
    {
        if (Ours(sBeams[i], SpriteCB_Beam))
            DestroySprite(&gSprites[sBeams[i]]);
        sBeams[i] = MAX_SPRITES;
    }
    for (i = 0; i < ARRAY_COUNT(sMirrors); i++)
    {
        if (Ours(sMirrors[i], SpriteCB_Mirror))
            DestroySprite(&gSprites[sMirrors[i]]);
        sMirrors[i] = MAX_SPRITES;
    }
    if (GetSpriteTileStartByTag(TAG_BEAM) != 0xFFFF)
        FreeSpriteTilesByTag(TAG_BEAM);
    FreeSpritePaletteByTag(TAG_BEAM);
    if (sBlendOn && GetGpuReg(REG_OFFSET_BLDCNT) == OWN_BLDCNT)
    {
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDALPHA, 0);
    }
    sBlendOn = FALSE;
    sGlow = 0;
}

// Mengen mag alleen als niemand anders het doet: moves, de balletjesbalk en Pokeballen gebruiken dezelfde registers
static void UpdateGlow(void)
{
    const struct FuBgScene *scene = &sFuBgScenes[sScene];
    u32 i, bldcnt = GetGpuReg(REG_OFFSET_BLDCNT);
    bool32 want = sScene != FU_BG_NONE && ((scene->flags & FLAG_BEAMS) || scene->mirrorAlpha != 0) && !gAnimScriptActive && !gPaletteFade.active
               && gIntroSlideFlags == 0 && gBattlersCount != 0 && bldcnt == (sBlendOn ? OWN_BLDCNT : 0);

    if (!want)
    {
        if (sBlendOn)
            RemoveGlow();
        return;
    }
    if (sBlendOn)
    {
        if (sFrame % 2 == 0 && sGlow < 16)
            sGlow++;
        return;
    }
    if ((scene->flags & FLAG_BEAMS) && LoadCompressedSpriteSheet(&(const struct CompressedSpriteSheet){ sBeamGfx, 0x800, TAG_BEAM }) != 0xFFFF
     && GetSpriteTileStartByTag(TAG_BEAM) != 0xFFFF && LoadTonePalette(TAG_BEAM, scene->beamColor))
    {
        for (i = 0; i < BEAM_COUNT; i++) // twee bundels van twee stukken; het tweede stuk sluit 32 pixels naar rechts aan
        {
            u32 id = CreateSprite(&sBeamTemplate, (i < 2 ? 44 : 118) + (i & 1) * 32, 32 + (i & 1) * 64, 220);
            sBeams[i] = id;
            if (id >= MAX_SPRITES)
                continue;
            gSprites[id].data[0] = i / 2;
            gSprites[id].callback = SpriteCB_Beam;
        }
    }
    for (i = 0; i < ARRAY_COUNT(sMirrors) && scene->mirrorAlpha != 0; i++)
    {
        u32 battler = i * 2 + 1, id;

        if (battler >= gBattlersCount)
            break;
        id = CreateInvisibleSprite(SpriteCB_Mirror);
        sMirrors[i] = id;
        if (id >= MAX_SPRITES)
            continue;
        gSprites[id].data[0] = battler;
        gSprites[id].oam.shape = SPRITE_SHAPE(64x64);
        gSprites[id].oam.size = SPRITE_SIZE(64x64);
        gSprites[id].oam.priority = 3;
        gSprites[id].oam.objMode = ST_OAM_OBJ_BLEND;
        gSprites[id].oam.matrixNum = ST_OAM_VFLIP;
        gSprites[id].centerToCornerVecX = gSprites[id].centerToCornerVecY = -32;
        gSprites[id].subpriority = 210;
    }
    SetGpuReg(REG_OFFSET_BLDCNT, OWN_BLDCNT);
    sBlendOn = TRUE;
}

// ---------------------------------------------------------------- per beeldlijn

// Ankers -> een kleur per lijn. Rekent met de vervaagde kleuren: elke fade van een move of overgang werkt zo vanzelf ook op het verloop.
static void BuildRamp(void)
{
    const struct FuBgScene *scene = &sFuBgScenes[sScene];
    const u16 *anchor = (sSwapState == SWAP_BUSY) ? &sPal[TILE_PALS * 16] : &gPlttBufferFaded[BG_PLTT_ID(15)]; // bij een wissel staan de kleuren nog niet in de buffer
    u32 i, y;

    for (i = 1; i <= scene->stopCount; i++)
    {
        if (anchor[i] != sRampFrom[i])
            break;
    }
    if (i > scene->stopCount)
        return;
    for (i = 1; i <= scene->stopCount; i++)
        sRampFrom[i] = anchor[i];
    for (i = 0; i < scene->stopCount; i++)
    {
        u32 from = scene->stops[i], to = (i + 1 < scene->stopCount) ? scene->stops[i + 1] : LINES;
        u16 a = anchor[i + 1], b = (i + 1 < scene->stopCount) ? anchor[i + 2] : a;
        s32 n = to - from;

        for (y = from; y < to; y++)
        {
            s32 t = y - from, half = n / 2;
            s32 red = GET_R(a) * n + (GET_R(b) - GET_R(a)) * t + half;
            s32 green = GET_G(a) * n + (GET_G(b) - GET_G(a)) * t + half;
            s32 blue = GET_B(a) * n + (GET_B(b) - GET_B(a)) * t + half;
            sRamp[y] = RGB2(red / n, green / n, blue / n);
        }
    }
}

static void BuildLines(void)
{
    const struct FuBgScene *scene = &sFuBgScenes[sScene];
    struct FuBgLine *line = sLines[sBack];
    u32 b, y;
    s32 shakeX = (sFrame & 2) ? sShake : -sShake, shakeY = (sFrame & 4) ? sShake / 2 : -(sShake / 2);

    for (b = 0; b < scene->bandCount; b++)
    {
        const struct FuBgBand *band = &scene->bands[b];
        u32 end = (b + 1 < scene->bandCount) ? scene->bands[b + 1].line : LINES;
        s32 x = gBattle_BG3_X + shakeX + (((s32)sFrame * band->speed) >> 4);

        for (y = band->line; y < end; y++)
        {
            s32 wave = band->wave ? (gSineTable[(y * (band->wave > 2 ? 7 : 19) + sFrame * 2) & 0xFF] * band->wave) >> 9 : 0;
            line[y].scroll = ((x + wave) & 0x1FF) | (((gBattle_BG3_Y + shakeY) & 0x1FF) << 16);
        }
    }
    for (y = 0; y < LINES; y++)
    {
        line[y].color = sRamp[y];
        line[y].alpha = BLDALPHA_BLEND(0, 16);
    }
    if (!sBlendOn)
        return;
    if (scene->flags & FLAG_BEAMS)
    {
        for (y = 0; y < 96; y++)       // bundels lossen naar beneden op
            line[y].alpha = BLDALPHA_BLEND((sGlow * (y < 32 ? 6 : 6 - (y - 32) / 11)) / 16, 16);
    }
    if (scene->mirrorAlpha != 0)
    {
        for (y = scene->mirrorFrom; y < scene->mirrorTo; y++)
        {
            u32 eva = sGlow * scene->mirrorAlpha * (scene->mirrorTo - y) / (16 * (scene->mirrorTo - scene->mirrorFrom));
            line[y].alpha = BLDALPHA_BLEND(eva, 16 - eva);
        }
    }
}

static ARM_FUNC NOINLINE __attribute__((section(".iwram.code"))) void HBlank_FuBattleBg(void)
{
    u32 y = REG_VCOUNT + 1;
    const struct FuBgLine *line;

    if (y >= DISPLAY_HEIGHT)           // tijdens de VBlank al klaargezet voor het volgende beeldje
        return;
    if (y >= LINES)
    {
        REG_DISPSTAT &= ~DISPSTAT_HBLANK_INTR;
        gIntrTable[3] = sOldHBlank;
        return;
    }
    line = &sShown[y];
    ((vu16 *)BG_PLTT)[2 * 16 + RAMP_SLOT] = line->color;
    ((vu16 *)BG_PLTT)[3 * 16 + RAMP_SLOT] = line->color;
    ((vu16 *)BG_PLTT)[4 * 16 + RAMP_SLOT] = line->color;
    ((vu16 *)BG_PLTT)[7 * 16 + RAMP_SLOT] = line->color;
    if (sShowScroll)
        *(vu32 *)REG_ADDR_BG3HOFS = line->scroll;
    if (sShowAlpha)
        REG_BLDALPHA = line->alpha;
}

// ---------------------------------------------------------------- finale

static void CancelSwap(void)
{
    if (sSwapBuffer != NULL)
        FREE_AND_SET_NULL(sSwapBuffer);
    sSwapState = SWAP_NONE;
}

static const u32 *TilePart(u32 scene, u32 part)
{
    return part == 0 ? sFuBgScenes[scene].tiles : sFuBgScenes[scene].moreTiles[part - 1];
}

// Een stap per beeldje: tegels (vier stukken), kaart, klaar om te wisselen
static void PrepareSwap(u32 scene)
{
    u32 part;

    switch (sSwapState)
    {
    case SWAP_NONE:
        sSwapBuffer = AllocUnchecked(SWAP_HALF_BYTES);
        if (sSwapBuffer == NULL)       // vol: volgend beeldje opnieuw
            return;
        sSwapScene = scene;
        sSwapState = SWAP_TILES;
        break;
    case SWAP_MAP:
        DecompressDataWithHeaderWram(sFuBgScenes[sSwapScene].map[0], gBattleAnimBgTilemapBuffer);
        sSwapState = SWAP_READY;
        break;
    default:
        part = sSwapState - SWAP_TILES;
        if (TilePart(sSwapScene, part) != NULL)
            DecompressDataWithHeaderWram(TilePart(sSwapScene, part), (part < 2 ? gBattleAnimBgTileBuffer : sSwapBuffer) + (part & 1) * SWAP_PART_BYTES);
        sSwapState++;
        break;
    }
}

static bool32 SameFlakes(const struct FuBgScene *a, const struct FuBgScene *b)
{
    return a->flakeKind == b->flakeKind && a->flakeCount == b->flakeCount && a->flakeColor[0] == b->flakeColor[0];
}

static bool32 LandscapeColorsFree(void)
{
    u32 i;

    if (gPaletteFade.active && !FuBattleBg_FinaleRuns()) // tijdens de finale laat de bal het landschap met rust (LaunchBallFadeMonTask)
        return FALSE;
    for (i = 0; i < PAL_COUNT; i++)
    {
        if (gPlttBufferFaded[PalIndex(i)] != gPlttBufferUnfaded[PalIndex(i)])
            return FALSE;
    }
    return TRUE;
}

// Alles behalve het videogeheugen; dat doet de eerstvolgende VBlank (SwapInVBlank), samen met de beeldlijnen
static bool32 CommitSwap(u32 sceneAfterMenu)
{
    if (sSwapState != SWAP_READY || gAnimScriptActive || !LandscapeColorsFree())
        return FALSE;
    sSwapState = SWAP_BUSY;
    if (!SameFlakes(&sFuBgScenes[sScene], &sFuBgScenes[sSwapScene]) && FlakesPresent())
        RemoveFlakes();
    if (sBlendOn)
        RemoveGlow();
    sScene = sSwapScene;
    sChosen = sceneAfterMenu + 1;
    sTone = sToneMix = 0;
    sRampFrom[1] = 0xFFFF;
    return TRUE;
}

static void SwapInVBlank(void)
{
    u32 i;

    DmaCopy32(3, gBattleAnimBgTileBuffer, (void *)BG_CHAR_ADDR(2), SWAP_HALF_BYTES);
    DmaCopy32(3, sSwapBuffer, (void *)(BG_CHAR_ADDR(2) + SWAP_HALF_BYTES), SWAP_HALF_BYTES);
    DmaCopy32(3, gBattleAnimBgTilemapBuffer, (void *)BG_SCREEN_ADDR(26), SWAP_MAP_BYTES);
    for (i = 0; i < PAL_COUNT; i += 16)
    {
        CpuFastCopy(&sPal[i], &gPlttBufferUnfaded[PalIndex(i)], PLTT_SIZE_4BPP);
        CpuFastCopy(&sPal[i], &gPlttBufferFaded[PalIndex(i)], PLTT_SIZE_4BPP);
        CpuFastCopy(&sPal[i], (u16 *)BG_PLTT + PalIndex(i), PLTT_SIZE_4BPP);
    }
    memset(sFilmShown, 0, sizeof(sFilmShown));
    sSwapState = SWAP_DONE;            // vrijgeven doet de hoofdlus
}

static void UpdateFinale(void)
{
    u32 stage, turn = gBattleResults.battleTurnCounter;

    if (sSwapState == SWAP_DONE || (sSwapState != SWAP_NONE && gAnimScriptActive)) // een move gebruikt dezelfde buffers: straks opnieuw
        CancelSwap();
    if (sFrame % 4 == 0 && sShake != 0)
        sShake--;
    if (sFrame % 2 == 0 && sFlash != 0)
        sFlash--;
    if (sFinale == NULL)
    {
        if (sFinaleReady && sScene != FU_BG_NONE && !gAnimScriptActive && sSwapState < SWAP_READY)
            PrepareSwap(FindFinale(sScene)->steps[0].scene);
        return;
    }

    if (sFinaleNext < sFinale->stepCount)
    {
        const struct FuBgFinaleStep *step = &sFinale->steps[sFinaleNext];

        if (gAnimScriptActive)
            return;
        if (sSwapState < SWAP_READY)
            PrepareSwap(step->scene);
        else if (gMain.vblankCounter1 - sFinaleSince >= sFinaleHold && CommitSwap(sFinale->stages[0]))
        {
            sShake = step->shake;
            sFlash = step->flash;
            sFinaleHold = step->frames;
            sFilmStart = sFrame;
            sFinaleSince = gMain.vblankCounter1;
            sFinaleNext++;
        }
        return;
    }
    if (sFinaleNext == sFinale->stepCount)
    {
        if (gMain.vblankCounter1 - sFinaleSince >= sFinaleHold)
            sFinaleNext++;
        return;
    }

    stage = (turn > sFinaleTurn) ? min(turn - sFinaleTurn, sFinale->stageCount - 1) : 0;
    stage = sFinale->stages[stage];
    if (sChosen == stage + 1 || gAnimScriptActive || sScene == FU_BG_NONE)
    {
        if (sScene == FU_BG_NONE)      // andere achtergrond in beeld: de goede stand komt als de zaal terugkomt
            sChosen = stage + 1;
        return;
    }
    if (sSwapState != SWAP_NONE && sSwapScene != stage)
        CancelSwap();
    if (sSwapState < SWAP_READY)
        PrepareSwap(stage);
    else
        CommitSwap(stage);
}

// De leider heeft nog een Pokemon en de zaal is nog niet losgegaan
bool32 FuBattleBg_FinaleDue(void)
{
    return sFinale == NULL && sChosen != 0 && gBattleOutcome == 0 && FindFinale(sChosen - 1) != NULL && IsGymLeaderBattle()
        && CountOpponentsLeft() == 1 && !NoAliveMonsForEitherParty();
}

bool32 FuBattleBg_FinaleRuns(void)
{
    return sFinale != NULL && sScene != FU_BG_NONE && sFinaleNext <= sFinale->stepCount;
}

void FuBattleBg_PrepareFinale(void)
{
    sFinaleReady = TRUE;
}

static bool32 IsOpponentOnField(void)
{
    return IsBattlerAlive(B_BATTLER_1) || (IsDoubleBattle() && IsBattlerAlive(B_BATTLER_3));
}

// Aangeroepen uit het battlescript (FU_FINALE_...). TRUE = het gevecht wacht nog op de finale.
bool32 FuBattleBg_RunFinale(u32 moment)
{
    if (sFinale != NULL)
    {
        if (sScene == FU_BG_NONE || sFinaleNext > sFinale->stepCount || moment == FU_FINALE_START)
            return FALSE;
        if (moment == FU_FINALE_THROW && sFinaleNext > sFinale->throwStep)
            return FALSE;
        if (gMain.vblankCounter1 - sFinaleSince < sFinaleHold + FINALE_MAX_WAIT)
            return TRUE;
        sFinaleNext = sFinale->stepCount + 1; // iets anders houdt de kleuren of het geheugen vast: gevecht door, de stand volgt zodra het kan
        return FALSE;
    }
    if (moment == FU_FINALE_WAIT || !FuBattleBg_FinaleDue())
        return FALSE;
    if (moment == FU_FINALE_ON_FIELD && !IsOpponentOnField()) // hij moet nog komen: de zaal gaat los bij de worp
        return FALSE;
    if (moment == FU_FINALE_START && FindFinale(sChosen - 1)->throwStep == 0)
        return FALSE;
    sFinale = FindFinale(sChosen - 1);
    sFinaleReady = FALSE;
    sFinaleTurn = gBattleResults.battleTurnCounter + (moment == FU_FINALE_END_OF_TURN ? 0 : 1); // de teller loopt pas aan het eind van de beurt op
    sFinaleNext = sFinaleHold = 0;
    sFinaleSince = gMain.vblankCounter1;
    if (sScene == FU_BG_NONE)          // terrein of Glitch City in beeld: geen barst, wel de goede stand als de zaal terugkomt
    {
        sChosen = sFinale->stages[0] + 1;
        sFinaleNext = sFinale->stepCount + 1;
        return FALSE;
    }
    return moment != FU_FINALE_THROW && moment != FU_FINALE_START; // de worp gaat meteen door, de barst loopt mee
}

// ---------------------------------------------------------------- aansluiting op het gevecht

void FuBattleBg_Reset(void)
{
    u32 i;

    sScene = sChosen = sTone = sToneMix = sWeatherMix = 0;
    sWeatherColor = 0;
    for (i = 0; i < FLAKE_COUNT; i++)
        sFlakes[i] = MAX_SPRITES;
    for (i = 0; i < BEAM_COUNT; i++)
        sBeams[i] = MAX_SPRITES;
    sMirrors[0] = sMirrors[1] = MAX_SPRITES;
    sGlow = 0;
    sBlendOn = sReady = FALSE;
    sFinale = NULL;
    sFinaleReady = FALSE;
    sFinaleNext = sFinaleHold = sFinaleTurn = sShake = sFlash = 0;
    sSwapBuffer = NULL;
    sSwapState = SWAP_NONE;
}

// Na het gevecht: de HBlank-interrupt weer uit
void FuBattleBg_End(void)
{
    sScene = FU_BG_NONE;
    CancelSwap();
    DisableInterrupts(INTR_FLAG_HBLANK);
    sReady = FALSE;
    sShown = NULL;
    if (gIntrTable[3] == HBlank_FuBattleBg) // midden in een beeldje: de interrupt kon zichzelf niet meer afmelden
        gIntrTable[3] = sOldHBlank;
}

bool32 FuBattleBg_IsActive(void)
{
    return sScene != FU_BG_NONE;
}

// Een andere achtergrond (move, terrein) neemt het videogeheugen over
void FuBattleBg_Stop(void)
{
    sScene = FU_BG_NONE;
    sReady = FALSE;
    CancelSwap();
    if (sBlendOn)
        RemoveGlow();
}

// Tekent de scene van deze plek; FALSE = geen scene, dan tekent battle_bg.c de gewone achtergrond
bool32 FuBattleBg_Load(void)
{
    u32 i;

    CancelSwap();
    sShake = sFlash = 0;
    if (sChosen == 0)
        sChosen = ChooseScene() + 1;
    sScene = (gFieldStatuses & STATUS_FIELD_GLITCH_CITY) ? FU_BG_NONE : sChosen - 1; // Glitch City gebruikt de tegels vanaf 256 zelf
    if (sScene == FU_BG_NONE)
        return FALSE;
    if (sScene >= FU_BG_COUNT)         // standen van een finale kennen geen dag en nacht
        sTone = sToneMix = 0;
    else if (!(sFuBgScenes[sScene].flags & FLAG_LAST_MON))
        sTone = ToneByClock();
    DecompressDataWithHeaderVram(sFuBgScenes[sScene].tiles, (void *)BG_CHAR_ADDR(2));
    for (i = 1; i < SWAP_PARTS; i++)
    {
        if (TilePart(sScene, i) != NULL)
            DecompressDataWithHeaderVram(TilePart(sScene, i), (void *)(BG_CHAR_ADDR(2) + i * SWAP_PART_BYTES));
    }
    LoadMap();
    BuildPalette();
    LoadPalette(sPal, BG_PLTT_ID(2), 3 * PLTT_SIZE_4BPP);
    LoadPalette(&sPal[48], BG_PLTT_ID(7), PLTT_SIZE_4BPP);
    LoadPalette(&sPal[64], BG_PLTT_ID(15), PLTT_SIZE_4BPP);
    sReady = FALSE;
    sRampFrom[1] = 0xFFFF;             // opnieuw berekenen
    EnableInterrupts(INTR_FLAG_HBLANK);
    return TRUE;
}

// Zolang een move of overgang de kleuren van de achtergrond vasthoudt, blijven we eraf
static void UpdatePalette(void)
{
    u32 i;

    if (sSwapState == SWAP_BUSY)       // naar de buffers gaat het straks, samen met de tegels
    {
        BuildPalette();
        return;
    }
    if (!LandscapeColorsFree())
        return;
    BuildPalette();
    for (i = 0; i < PAL_COUNT; i += 16)
    {
        CpuCopy32(&sPal[i], &gPlttBufferUnfaded[PalIndex(i)], PLTT_SIZE_4BPP);
        CpuCopy32(&sPal[i], &gPlttBufferFaded[PalIndex(i)], PLTT_SIZE_4BPP);
    }
}

void FuBattleBg_Update(void)
{
    static const u8 sRampPalettes[] = {2, 3, 4, 7};
    u32 i;

    sFrame++;
    UpdateFinale();
    UpdateShadowColor();
    if (sScene == FU_BG_NONE)
    {
        if (FlakesPresent())
            RemoveFlakes();
        return;
    }
    UpdateMood();
    UpdateFlakes();
    UpdateGlow();
    UpdatePalette();
    BuildRamp();
    // BeginNormalPaletteFade kopieert alle kleuren midden in het beeld: zonder dit is dan een beeldlijn zwart (bij het opengaan van een bal)
    for (i = 0; i < ARRAY_COUNT(sRampPalettes); i++)
        gPlttBufferUnfaded[sRampPalettes[i] * 16 + RAMP_SLOT] = gPlttBufferFaded[sRampPalettes[i] * 16 + RAMP_SLOT] = sRamp[24];
    sReady = FALSE;
    BuildLines();
    if (sSwapState == SWAP_BUSY)
        sSwapState = SWAP_VBLANK;
    sReady = TRUE;
}

// Water, sneeuw en sterren blijven bewegen terwijl het landschap donker is of vervaagt: beide kleurbuffers worden zelf bijgehouden.
// dim: hoe donker het landschap nu hoort te zijn; baked: de donkere kleuren zijn zelf het beginpunt van een fade (de witte flits)
// (gPaletteFade.mode 0 = de gewone fade)
static void UpdateDimmedPalette(u32 dim, u16 dimColor, bool32 baked)
{
    u32 i, y = 0;
    bool32 fading = gPaletteFade.active && gPaletteFade.mode == 0 && (gPaletteFadeSelectedPalettes & (1 << 2));

    if (gPaletteFade.active && gPaletteFade.mode != 0)
        return;
    if (fading)
        y = gPaletteFade.y;
    BuildPalette();
    for (i = 0; i < PAL_COUNT; i++)
    {
        u16 color = baked ? MixColor(sPal[i], dimColor, dim) : sPal[i];

        gPlttBufferUnfaded[PalIndex(i)] = color;
        if (fading)
            color = MixColor(color, gPaletteFade.blendColor, y);
        else if (!baked && dim != 0)
            color = MixColor(color, dimColor, dim);
        gPlttBufferFaded[PalIndex(i)] = color;
    }
}

// Buiten een gevecht (evolutie): alleen het landschap zelf, zonder alles wat naar vechters en weer kijkt
void FuBattleBg_UpdateSceneOnly(u32 dim, u16 dimColor, bool32 baked)
{
    sFrame++;
    if (sScene == FU_BG_NONE)
        return;
    UpdateDimmedPalette(dim, dimColor, baked);
    BuildRamp();
    sReady = FALSE;
    BuildLines();
    sReady = TRUE;
}

// Zoveel filmpjes bijwerken als er in de VBlank passen, de rest een beeldje later: vakken van een beweging verspringen zo samen
#define FILM_LAST_LINE 224         // daarna komt lijn 0 weer in beeld
#define FILM_CELLS_PER_LINE 6       // ruim gerekend: gemeten 6 tot 9 cellen per beeldlijn, tegels uit de voorraad erbij
#define FILM_HIGH(bank) (bank) << 12, (bank) << 12 | 1 << 10, (bank) << 12 | 2 << 10, (bank) << 12 | 3 << 10
static const u16 sFilmCellHigh[16] = { FILM_HIGH(2), FILM_HIGH(3), FILM_HIGH(4), FILM_HIGH(7) };
static void LoadStockTiles(const struct FuBgScene *scene, u32 tile, u32 count, u32 slot)
{
    if (count != 0)
        CpuFastCopy(&scene->stock[(tile - scene->fixedTiles) * (TILE_SIZE_4BPP / sizeof(u32))], (void *)(BG_CHAR_ADDR(2) + slot * TILE_SIZE_4BPP), count * TILE_SIZE_4BPP);
}

static void UpdateFilms(void)
{
    const struct FuBgScene *scene = &sFuBgScenes[sScene];
    u32 i, x, y;

    for (i = 0; i < scene->filmCount; i++)
    {
        const struct FuBgFilm *film = &scene->films[i];
        u32 length = film->stepCount * film->speed, at = (sFrame - sFilmStart + film->phase) % (length + film->wait);
        u32 frame = at < length ? film->steps[at / film->speed] : 0;
        const u16 *src;
        vu16 *dst;
        u32 cell, tile, slot = film->slot, runTile = 0, runCount = 0; // opeenvolgende tegels in een keer: scheelt tijd in de VBlank

        if (sFilmShown[i] == frame)
            continue;
        if (REG_VCOUNT < DISPLAY_HEIGHT || REG_VCOUNT + film->width * film->height / FILM_CELLS_PER_LINE > FILM_LAST_LINE)
            return;
        sFilmShown[i] = frame;
        src = film->map[sTone] + frame * film->width * film->height;
        dst = (vu16 *)BG_SCREEN_ADDR(26) + film->y * 32 + film->x;
        for (y = 0; y < film->height; y++, dst += 32)
        {
            for (x = 0; x < film->width; x++)
            {
                cell = *src++;
                tile = FILM_CELL_TILE(cell);
                if (scene->stock != NULL && tile >= scene->fixedTiles)
                {
                    if (tile != runTile + runCount)
                    {
                        LoadStockTiles(scene, runTile, runCount, slot - runCount);
                        runTile = tile;
                        runCount = 0;
                    }
                    runCount++;
                    tile = slot++;
                }
                dst[x] = dst[x + 32 * 32] = tile | FILM_CELL_HIGH(cell); // het beeld staat twee keer naast elkaar
            }
        }
        LoadStockTiles(scene, runTile, runCount, slot - runCount);
    }
}

// Na het zetten van de gewone registers: lijn 0 zelf, de rest doet de interrupt
void FuBattleBg_VBlank(void)
{
    const struct FuBgLine *line;

    if (sSwapState == SWAP_VBLANK && sReady)
        SwapInVBlank();
    if (sReady)
    {
        sShown = sLines[sBack];
        sBack ^= 1;
        sReady = FALSE;
    }
    else if (sScene == FU_BG_NONE || sShown == NULL)
    {
        sShown = NULL;
        return;
    }
    if (sScene != FU_BG_NONE && sSwapState != SWAP_BUSY && sSwapState != SWAP_VBLANK && sSwapState != SWAP_DONE)
        UpdateFilms();
    line = sShown;
    sShowScroll = !(gScanlineEffect.state != 0 && gScanlineEffect.dmaDest == &REG_BG3HOFS); // een move laat de achtergrond al golven
    sShowAlpha = sBlendOn;
    if (gIntrTable[3] != HBlank_FuBattleBg)
        sOldHBlank = gIntrTable[3];
    gIntrTable[3] = HBlank_FuBattleBg;
    ((vu16 *)BG_PLTT)[2 * 16 + RAMP_SLOT] = line->color;
    ((vu16 *)BG_PLTT)[3 * 16 + RAMP_SLOT] = line->color;
    ((vu16 *)BG_PLTT)[4 * 16 + RAMP_SLOT] = line->color;
    ((vu16 *)BG_PLTT)[7 * 16 + RAMP_SLOT] = line->color;
    if (sShowScroll)
        *(vu32 *)REG_ADDR_BG3HOFS = line->scroll;
    if (sShowAlpha)
        REG_BLDALPHA = line->alpha;
    REG_DISPSTAT |= DISPSTAT_HBLANK_INTR;
}
