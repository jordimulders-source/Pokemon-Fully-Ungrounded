#include "global.h"
#include "bg.h"
#include "decompress.h"
#include "fu_battle_bg.h"
#include "fu_evolution_light.h"
#include "fu_ui.h"
#include "gpu_regs.h"
#include "palette.h"
#include "pokemon.h"
#include "task.h"
#include "trig.h"
#include "constants/rgb.h"

// Fully Ungrounded: licht achter een evoluerende Pokemon, over het verduisterde landschap heen.
// Het draaien is alleen een paletwissel; de kleur is het type van de Pokemon. Tekening: tools/grounded/evolutielicht.py.

#define LIGHT_PAL     10
#define LIGHT_ALPHA   12
#define PHASES        4
#define PHASE_FRAMES  12 // beeldjes per kwart straal
#define FIRST_TILE    1  // tegel 0 blijft leeg
#define tTimer        data[0]
#define tAlpha        data[1]
#define tStopping     data[2]

static const u32 sLight_Gfx[] = INCGFX_U32("graphics/evolution_scene/fu_licht.png", ".4bpp.smol");
static const u8 sBgPals[] = { 2, 3, 4, 7, 15 };

static EWRAM_DATA u16 sSavedPalette[ARRAY_COUNT(sBgPals)][16] = {0};
static EWRAM_DATA u8 sColor[3] = {0};
static EWRAM_DATA bool8 sFlash = FALSE;
static EWRAM_DATA bool8 sDim = FALSE;   // het landschap is donker, of onderweg daarheen
static EWRAM_DATA bool8 sBaked = FALSE; // zie FuBattleBg_UpdateSceneOnly

void FuEvoLight_DimLandscape(void)
{
    sDim = TRUE;
    BeginNormalPaletteFade(EVO_BG_PALS, 4, 0, EVO_DIM, EVO_DIM_COLOR);
}

void FuEvoLight_UpdateLandscape(void)
{
    FuBattleBg_UpdateSceneOnly(sDim ? EVO_DIM : 0, EVO_DIM_COLOR, sBaked);
}

void FuEvoLight_SavePalette(void)
{
    u32 i;

    sDim = sBaked = FALSE;

    for (i = 0; i < ARRAY_COUNT(sBgPals); i++)
        CpuCopy16(&gPlttBufferUnfaded[BG_PLTT_ID(sBgPals[i])], sSavedPalette[i], PLTT_SIZE_4BPP);
}

void FuEvoLight_RestorePalette(void)
{
    u32 i;

    sDim = sBaked = FALSE;

    for (i = 0; i < ARRAY_COUNT(sBgPals); i++)
        CpuCopy16(sSavedPalette[i], &gPlttBufferUnfaded[BG_PLTT_ID(sBgPals[i])], PLTT_SIZE_4BPP);
}

// Voor de witte flits: die moet uit het donkere landschap komen en er ook weer in eindigen
void FuEvoLight_KeepDimmed(void)
{
    u32 i;

    sFlash = sBaked = TRUE;
    for (i = 0; i < ARRAY_COUNT(sBgPals); i++)
        CpuCopy16(&gPlttBufferFaded[BG_PLTT_ID(sBgPals[i])], &gPlttBufferUnfaded[BG_PLTT_ID(sBgPals[i])], PLTT_SIZE_4BPP);
}

// Zelfde hoogte als een tegenstander in een gevecht, dus met de voeten op het platform
s32 FuEvoLight_GetMonY(enum Species species)
{
    return 40 + gSpeciesInfo[species].frontPicYOffset - gSpeciesInfo[species].enemyMonElevation;
}

static u16 LightColor(u32 strength) // 0..256
{
    return RGB2((sColor[0] * strength) >> 11, (sColor[1] * strength) >> 11, (sColor[2] * strength) >> 11);
}

static void UpdateLightPalette(u32 timer)
{
    static const u16 sBrightness[PHASES] = { 256, 150, 20, 110 };
    static const u16 sReach[3] = { 256, 160, 72 };
    u32 phase, reach, step = timer / PHASE_FRAMES, part = timer % PHASE_FRAMES;
    u32 pulse = 150 + (gSineTable[(timer * 3) & 0xFF] >> 3);
    u16 pal[16] = {0};

    for (phase = 0; phase < PHASES; phase++)
    {
        u32 from = sBrightness[(phase - step) % PHASES], to = sBrightness[(phase - step - 1) % PHASES];
        u32 level = (from * (PHASE_FRAMES - part) + to * part) / PHASE_FRAMES;

        for (reach = 0; reach < ARRAY_COUNT(sReach); reach++)
            pal[1 + phase * 3 + reach] = LightColor((level * sReach[reach]) >> 8);
    }
    pal[13] = LightColor(pulse);
    pal[14] = LightColor(256);

    CpuCopy16(pal, &gPlttBufferUnfaded[BG_PLTT_ID(LIGHT_PAL)], PLTT_SIZE_4BPP);
    if (!sFlash || !gPaletteFade.active) // alleen de witte flits vervaagt ook dit palet; dan maakt de fade zelf de getoonde kleuren
        CpuCopy16(pal, &gPlttBufferFaded[BG_PLTT_ID(LIGHT_PAL)], PLTT_SIZE_4BPP);
}

static void Task_EvoLight(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    tTimer++;
    if (tStopping)
    {
        if (tAlpha != 0)
        {
            tAlpha--;
        }
        else
        {
            SetGpuReg(REG_OFFSET_BLDCNT, 0);
            SetGpuReg(REG_OFFSET_BLDALPHA, 0);
            ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG1_ON);
            SetBgAttribute(1, BG_ATTR_PRIORITY, 0);
            FillPalette(RGB_BLACK, BG_PLTT_ID(LIGHT_PAL), PLTT_SIZE_4BPP);
            DestroyTask(taskId);
            return;
        }
    }
    else if (tAlpha < LIGHT_ALPHA && (tTimer & 1))
    {
        tAlpha++;
    }
    SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(tAlpha, 16)); // optellen, dus echt licht
    UpdateLightPalette(tTimer);
}

void FuEvoLight_Start(enum Species species)
{
    u32 x, y, type = GetSpeciesType(species, 0);
    u16 *map = (u16 *)BG_SCREEN_ADDR(28);

    if (type == TYPE_NORMAL && GetSpeciesType(species, 1) != TYPE_NORMAL) // Normal is bijna grijs: dan liever het tweede type
        type = GetSpeciesType(species, 1);
    memcpy(sColor, FuTypeColor(type), sizeof(sColor));
    sFlash = FALSE;

    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG1 | BLDCNT_EFFECT_BLEND | BLDCNT_TGT2_BG3 | BLDCNT_TGT2_BD);
    SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(0, 16));
    CpuFill16(0, (void *)BG_CHAR_ADDR(1), TILE_SIZE_4BPP);
    DecompressDataWithHeaderVram(sLight_Gfx, (void *)(BG_CHAR_ADDR(1) + FIRST_TILE * TILE_SIZE_4BPP));
    CpuFill16(0, map, BG_SCREEN_SIZE);
    for (y = 0; y < 14; y++)
    {
        for (x = 0; x < 30; x++)
            map[y * 32 + x] = (FIRST_TILE + y * 30 + x) | (LIGHT_PAL << 12);
    }
    SetBgAttribute(1, BG_ATTR_PRIORITY, 2);
    ShowBg(1);
    CreateTask(Task_EvoLight, 5);
}

void FuEvoLight_Stop(void)
{
    u32 taskId = FindTaskIdByFunc(Task_EvoLight);

    if (taskId != TASK_NONE)
        gTasks[taskId].tStopping = TRUE;
}
