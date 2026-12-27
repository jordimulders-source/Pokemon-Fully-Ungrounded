#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_interface.h"
#include "battle_main.h"
#include "battle_setup.h"
#include "bg.h"
#include "contest.h"
#include "decompress.h"
#include "fu_battle_bg.h"
#include "gpu_regs.h"
#include "main.h"
#include "overworld.h"
#include "palette.h"
#include "pokemon.h"
#include "random.h"
#include "rtc.h"
#include "scanline_effect.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle.h"
#include "constants/map_types.h"
#include "constants/region_map_sections.h"
#include "constants/rgb.h"
#include "constants/trainers.h"

// Fully Ungrounded: levende gevechtsachtergronden. Een scene vervangt alleen het beeld; gBattleEnvironment (Nature Power, Camouflage)
// blijft gewoon wat het was. Beweging: kleurkringen, banden lucht die schuiven (VCount-interrupt, dus de scanline-effecten van moves
// blijven vrij), dag/avond/nacht, kleur die meegaat met het weer, en vlokken als sprites.
// Beeld en tabellen: tools/grounded/gevechtsachtergronden.py. Uitleg: docs/concept/GEVECHTSACHTERGRONDEN.md.

#define MAX_BANDS  4
#define MAX_CYCLE  8
#define PAL_START  BG_PLTT_ID(2)
#define PAL_COUNT  48
#define WEATHER_MIX_MAX 7
#define FLAG_FLAKES     (1 << 0)
#define FLAG_LAST_MON   (1 << 1) // geen dag en nacht; de tweede kleurstelling komt bij de laatste Pokemon van een trainer
#define FLAKE_COUNT 12
#define TAG_FLAKE   0xF0B6

struct FuBgBand { u8 line; u8 speed; }; // speed: zestiende pixels per beeldje
struct FuBgCycle
{
    u8 count;
    u8 speed;                      // beeldjes per stap
    u8 slot[MAX_CYCLE];            // plek in de drie paletten; 0 = komt in dit palet niet voor
    u16 color[3][MAX_CYCLE];
};
struct FuBgScene
{
    const u32 *tiles;
    const u32 *map;
    const u16 (*pal)[PAL_COUNT];
    const struct FuBgCycle *cycles;
    u8 bandCount;
    struct FuBgBand bands[MAX_BANDS];
    u8 flags;
    u16 shadow[3];                 // schaduw onder zwevende tegenstanders
};

#include "data/fu_battle_bg.h"

static const struct { u16 mapsec; u8 scene; } sSceneByMapsec[] =
{
    { MAPSEC_ZOUTVLAKTE,       FU_BG_SALTERRA },
    { MAPSEC_JUNGLE_AFDALING,  FU_BG_JUNGLE },
    { MAPSEC_DIEPE_JUNGLE,     FU_BG_JUNGLE },
    { MAPSEC_KRUINWOUD,        FU_BG_JUNGLE },
    { MAPSEC_SNEEUWBERGEN,     FU_BG_HELADO },
    { MAPSEC_SNEEUWTOPPEN,     FU_BG_HELADO },
};

EWRAM_DATA u8 gFuBattleBgForce = 0;
static EWRAM_DATA u8 sScene = 0;       // scene die nu in beeld staat; 0 = gewone achtergrond
static EWRAM_DATA u8 sChosen = 0;      // keuze voor dit gevecht + 1; 0 = nog niet gekozen
static EWRAM_DATA u8 sTone = 0;        // 0 dag, 1 avond (of laatste Pokemon), 2 nacht
static EWRAM_DATA u8 sToneMix = 0;     // 0..16, alleen voor FLAG_LAST_MON
static EWRAM_DATA u8 sWeatherMix = 0;
static EWRAM_DATA u16 sWeatherColor = 0;
static EWRAM_DATA u32 sFrame = 0;
static EWRAM_DATA u16 sPal[PAL_COUNT] = {0};
static EWRAM_DATA u8 sFlakes[FLAKE_COUNT] = {0};
static EWRAM_DATA u16 sBandScroll[MAX_BANDS] = {0}; // door de VBlank klaargezet, gelezen in de interrupt
static EWRAM_DATA u8 sBandNext = 0;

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
    if (gMapHeader.mapType == MAP_TYPE_INDOOR) // de Cosmic-gym van Astrazonas
        return (gMapHeader.regionMapSectionId == MAPSEC_DIEPE_JUNGLE && (gBattleTypeFlags & BATTLE_TYPE_TRAINER)) ? FU_BG_KOSMOS : FU_BG_NONE;
    if (gMapHeader.mapType == MAP_TYPE_UNDERGROUND || gMapHeader.mapType == MAP_TYPE_UNDERWATER)
        return FU_BG_NONE;
    if (gBattleEnvironment == BATTLE_ENVIRONMENT_WATER || gBattleEnvironment == BATTLE_ENVIRONMENT_POND)
        return FU_BG_NONE;
    for (i = 0; i < ARRAY_COUNT(sSceneByMapsec); i++)
    {
        if (gMapHeader.regionMapSectionId == sSceneByMapsec[i].mapsec)
            return sSceneByMapsec[i].scene;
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
        u32 step = (sFrame / cycle->speed) % cycle->count;
        for (i = 0; i < cycle->count; i++)
        {
            u32 from = (i + step) % cycle->count;
            if (cycle->slot[i] != 0)
                sPal[cycle->slot[i]] = ToneColor(&cycle->color[0][from], &cycle->color[1][from], &cycle->color[2][from]);
        }
    }
    if (sWeatherMix != 0)
    {
        for (i = 0; i < PAL_COUNT; i++)
            sPal[i] = MixColor(sPal[i], sWeatherColor, sWeatherMix);
    }
}

static u32 CountOpponentsLeft(void)
{
    u32 i, count = 0;

    for (i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_OPPONENT_A][i];
        if (GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE && !GetMonData(mon, MON_DATA_IS_EGG) && GetMonData(mon, MON_DATA_HP) != 0)
            count++;
    }
    return count;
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

    if ((sFuBgScenes[sScene].flags & FLAG_LAST_MON) && sFrame % 32 == 0)
        sTone = (gBattleTypeFlags & BATTLE_TYPE_TRAINER) && CountOpponentsLeft() == 1;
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
static const struct SpriteSheet sFlakeSheet = { sFlakeGfx, sizeof(sFlakeGfx), TAG_FLAKE };
static const u16 sFlakePal[16] = { RGB_BLACK, RGB(31, 31, 31) };
static const struct SpritePalette sFlakePalette = { sFlakePal, TAG_FLAKE };
static const struct OamData sFlakeOam = { .shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 2 };
static const union AnimCmd sFlakeAnimBig[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sFlakeAnimSmall[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd *const sFlakeAnims[] = { sFlakeAnimBig, sFlakeAnimSmall };

static void SpriteCB_Flake(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[1];
    sprite->data[2] = (sprite->data[2] + 1) & 0xFF;
    sprite->data[3] += 3;
    sprite->y = (sprite->data[0] >> 4) - 4;
    sprite->x2 = Sin(sprite->data[2], 6) - (sprite->data[3] >> 4) % 256;
    if (sprite->x + sprite->x2 < -8)
        sprite->x2 += 256;
    if (sprite->y > 112) // onder het gevecht begint het menu
        sprite->data[0] = 0;
    sprite->invisible = (sprite->y > 108);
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

// Alleen aan het actiemenu en tussen aanvallen: tijdens een move-animatie zijn sprites en paletten voor de aanval.
static void UpdateFlakes(void)
{
    u32 i;
    bool32 want = (sFuBgScenes[sScene].flags & FLAG_FLAKES) && !gAnimScriptActive && !gPaletteFade.active
               && gIntroSlideFlags == 0 && (gBattleMainFunc == BattleTurnPassed || gHealthboxSpriteIds[0] < MAX_SPRITES);

    if (!want)
    {
        if (FlakesPresent())
            RemoveFlakes();
        return;
    }
    if (FlakesPresent() || gBattlersCount == 0)
        return;
    if (LoadSpriteSheet(&sFlakeSheet) == 0)
        return;
    if (LoadSpritePalette(&sFlakePalette) == 0xFF)
    {
        FreeSpriteTilesByTag(TAG_FLAKE);
        return;
    }
    for (i = 0; i < FLAKE_COUNT; i++)
    {
        u32 id = CreateSprite(&sFlakeTemplate, (i * 97) % 240, 0, 200);
        sFlakes[i] = id;
        if (id >= MAX_SPRITES)
            continue;
        gSprites[id].data[0] = ((i * 53) % 112) << 4;
        gSprites[id].data[1] = 5 + i % 4 * 2;
        gSprites[id].data[2] = i * 37;
        gSprites[id].data[3] = (i * 61) << 4;
        StartSpriteAnim(&gSprites[id], i & 1);
    }
}

// ---------------------------------------------------------------- aansluiting op het gevecht

void FuBattleBg_Reset(void)
{
    u32 i;

    sScene = sChosen = sTone = sToneMix = sWeatherMix = 0;
    sWeatherColor = 0;
    for (i = 0; i < FLAKE_COUNT; i++)
        sFlakes[i] = MAX_SPRITES;
}

bool32 FuBattleBg_IsActive(void)
{
    return sScene != FU_BG_NONE;
}

// Een andere achtergrond (move, terrein) neemt het videogeheugen over
void FuBattleBg_Stop(void)
{
    sScene = FU_BG_NONE;
}

// Tekent de scene van deze plek; FALSE = geen scene, dan tekent battle_bg.c de gewone achtergrond
bool32 FuBattleBg_Load(void)
{
    if (sChosen == 0)
        sChosen = ChooseScene() + 1;
    sScene = (gFieldStatuses & STATUS_FIELD_GLITCH_CITY) ? FU_BG_NONE : sChosen - 1; // Glitch City gebruikt de tegels vanaf 256 zelf
    if (sScene == FU_BG_NONE)
        return FALSE;
    if (!(sFuBgScenes[sScene].flags & FLAG_LAST_MON))
        sTone = ToneByClock();
    DecompressDataWithHeaderVram(sFuBgScenes[sScene].tiles, (void *)BG_CHAR_ADDR(2));
    DecompressDataWithHeaderVram(sFuBgScenes[sScene].map, (void *)BG_SCREEN_ADDR(26));
    BuildPalette();
    LoadPalette(sPal, PAL_START, PAL_COUNT * sizeof(u16));
    return TRUE;
}

void FuBattleBg_Update(void)
{
    u32 i;

    sFrame++;
    UpdateShadowColor();
    if (sScene == FU_BG_NONE)
    {
        if (FlakesPresent())
            RemoveFlakes();
        return;
    }
    UpdateMood();
    UpdateFlakes();
    if (gPaletteFade.active)
        return;
    // Zolang een move of overgang de kleuren van de achtergrond vasthoudt, blijven we eraf
    for (i = 0; i < PAL_COUNT; i++)
    {
        if (gPlttBufferFaded[PAL_START + i] != gPlttBufferUnfaded[PAL_START + i])
            return;
    }
    BuildPalette();
    CpuCopy16(sPal, &gPlttBufferUnfaded[PAL_START], sizeof(sPal));
    CpuCopy16(sPal, &gPlttBufferFaded[PAL_START], sizeof(sPal));
}

#define DISPSTAT_LINE(line) REG_DISPSTAT = (REG_DISPSTAT & 0xFF) | ((line) << 8)

// Na het zetten van de gewone registers: eerste band en de volgende grens klaarzetten
void FuBattleBg_VBlank(void)
{
    const struct FuBgScene *scene = &sFuBgScenes[sScene];
    u32 i;

    sBandNext = 0;
    if (sScene == FU_BG_NONE || scene->bandCount < 2)
        return;
    if (gScanlineEffect.state != 0 && gScanlineEffect.dmaDest == &REG_BG3HOFS) // een move laat de achtergrond al golven
        return;
    for (i = 0; i < scene->bandCount; i++)
        sBandScroll[i] = gBattle_BG3_X + ((sFrame * scene->bands[i].speed / 16) & 0xFF);
    REG_BG3HOFS = sBandScroll[0];
    sBandNext = 1;
    DISPSTAT_LINE(scene->bands[1].line - 1);
}

// Geeft TRUE als deze interrupt van een band was (en dus niet van het geluid op lijn 150)
bool32 FuBattleBg_VCount(void)
{
    const struct FuBgScene *scene;

    if (sBandNext == 0 || (REG_VCOUNT & 0xFF) >= 140)
        return FALSE;
    scene = &sFuBgScenes[sScene];
    while (sBandNext < scene->bandCount && scene->bands[sBandNext].line - 1 <= REG_VCOUNT)
    {
        while (!(REG_DISPSTAT & DISPSTAT_HBLANK)) // pas buiten beeld verschuiven: geen haperende rand
            ;
        REG_BG3HOFS = sBandScroll[sBandNext++];
    }
    if (sBandNext < scene->bandCount)
    {
        DISPSTAT_LINE(scene->bands[sBandNext].line - 1);
    }
    else
    {
        sBandNext = 0;
        DISPSTAT_LINE(150);
    }
    return TRUE;
}
