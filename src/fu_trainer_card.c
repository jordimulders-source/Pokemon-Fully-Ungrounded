#include "global.h"
#include "bg.h"
#include "contest_util.h"
#include "constants/contest.h"
#include "data.h"
#include "decompress.h"
#include "event_data.h"
#include "fu_item_screen.h"
#include "fu_ui.h"
#include "gpu_regs.h"
#include "main.h"
#include "menu.h"
#include "menu_helpers.h"
#include "money.h"
#include "overworld.h"
#include "palette.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "trainer_card.h"
#include "trainer_pokemon_sprites.h"
#include "window.h"
#include "constants/flags.h"
#include "constants/game_stat.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// Fully Ungrounded: de eigen trainerkaart. Voorkant: trainer, geld, tijd, Pokédex, badges en team;
// achterkant: tellers. A draait de kaart om. Alles staat op BG0, zodat het omdraaien één verticale
// inkrimping is. De kleur van de kaart gaat mee met het aantal sterren.

enum { WIN = FU_ITEM_WIN, WIN_PIC };

#define C_GOLD 13
#define PIC_TILE 601
#define BADGE_TILE 680
#define PAL_PIC 1
#define PAL_BADGE 2
#define PAL_NO_BADGE 3
#define BADGE_ROW 12
#define BADGE_COL(i) (6 + (i) * 3)
#define TEXT_X 84
#define VALUE_RIGHT 232
#define TIME_Y 56
#define FOOT_Y 147
#define CARD_MID 82
#define CARD_HALF 65 // regels 18 t/m 146
#define FLIP_STEPS 8

u32 CountPlayerTrainerStars(void)
{
    u8 stars = 0;

    if (GetGameStat(GAME_STAT_ENTERED_HOF))
        stars++;
    if (HasAllRegionalMons())
        stars++;

    if (IS_FRLG)
    {
        if (HasAllMons())
            stars++;
#if FREE_POKEMON_JUMP == FALSE
        if (gSaveBlock2Ptr->berryPick.berriesPicked >= 200 && gSaveBlock2Ptr->pokeJump.jumpsInRow >= 200)
            stars++;
#endif // FREE_POKEMON_JUMP
    }
    else
    {
        if (CountPlayerMuseumPaintings() >= CONTEST_CATEGORIES_COUNT)
            stars++;
    }

    return stars;
}

static const u8 sCardColors[][3] = // 0 t/m 4 sterren
{
    {72, 128, 216}, {184, 112, 64}, {208, 96, 88}, {144, 156, 180}, {216, 164, 40},
};

static const u16 sBadge_Pal[] = INCGFX_U16("graphics/trainer_card/badges.png", ".gbapal");
static const u32 sBadge_Gfx[] = INCGFX_U32("graphics/trainer_card/badges.png", ".4bpp.smol");
static const u8 sStar[9] = {0x10, 0x10, 0x38, 0xFE, 0x7C, 0x38, 0x6C, 0x44, 0x00};

static const struct BgTemplate sBgTemplates[] =
{
    {.bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 2, .baseTile = 0},
};

static const struct WindowTemplate sWindowTemplates[] =
{
    [WIN] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = 0, .baseBlock = 1},
    [WIN_PIC] = {.bg = 0, .tilemapLeft = 1, .tilemapTop = 3, .width = 8, .height = 8, .paletteNum = PAL_PIC, .baseBlock = PIC_TILE},
    DUMMY_WIN_TEMPLATE
};

static const struct { const u8 *name; u8 stat; } sRecords[] =
{
    {COMPOUND_STRING("Steps taken"),          GAME_STAT_STEPS},
    {COMPOUND_STRING("Wild battles"),         GAME_STAT_WILD_BATTLES},
    {COMPOUND_STRING("Trainer battles"),      GAME_STAT_TRAINER_BATTLES},
    {COMPOUND_STRING("Pokémon caught"),       GAME_STAT_POKEMON_CAPTURES},
    {COMPOUND_STRING("Pokémon evolved"),      GAME_STAT_EVOLVED_POKEMON},
    {COMPOUND_STRING("Eggs hatched"),         GAME_STAT_HATCHED_EGGS},
    {COMPOUND_STRING("Pokémon Center visits"), GAME_STAT_USED_POKECENTER},
    {COMPOUND_STRING("Times Splash was used"), GAME_STAT_USED_SPLASH},
};

static EWRAM_DATA MainCallback sCallback = NULL;
static EWRAM_DATA u8 sIcons[PARTY_SIZE] = {0};
static EWRAM_DATA bool8 sBack = FALSE;

#define tTimer data[0]

static void PrintRow(u32 x, u32 y, const u8 *label, const u8 *value)
{
    FuPrint(WIN, FONT_NORMAL, x, y, C_LABEL, C_DARK, label);
    FuPrintRight(WIN, FONT_NORMAL, VALUE_RIGHT, y, C_WHITE, C_DARK, value);
}

// speeltijd; de dubbele punt knippert, dus alleen dit stukje wordt opnieuw getekend
static void DrawTime(bool32 colon, bool32 copy)
{
    u8 text[8];
    u32 minutesX = VALUE_RIGHT - 12;

    FuStripes(WIN, C_NAVY, C_STRIPE, 23, TIME_Y, 6, 14);
    ConvertIntToDecimalStringN(text, gSaveBlock2Ptr->playTimeMinutes, STR_CONV_MODE_LEADING_ZEROS, 2);
    FuPrint(WIN, FONT_NORMAL, minutesX, TIME_Y, C_WHITE, C_DARK, text);
    if (colon)
        FuPrint(WIN, FONT_NORMAL, minutesX - 4, TIME_Y, C_WHITE, C_DARK, COMPOUND_STRING(":"));
    ConvertIntToDecimalStringN(text, gSaveBlock2Ptr->playTimeHours, STR_CONV_MODE_LEFT_ALIGN, 3);
    FuPrintRight(WIN, FONT_NORMAL, minutesX - 6, TIME_Y, C_WHITE, C_DARK, text);
    if (copy)
        CopyWindowRectToVram(WIN, COPYWIN_GFX, 23, TIME_Y / 8, 6, 2);
}

static void DrawStars(u32 x, u32 y, u32 count)
{
    for (u32 n = 0; n < count; n++, x += 10)
    {
        for (u32 j = 0; j < ARRAY_COUNT(sStar); j++)
            for (u32 i = 0; i < 8; i++)
                if (sStar[j] & (0x80 >> i))
                    FuPx(WIN, C_GOLD, x + i, y + j, 1, 1);
    }
}

static void DrawFront(void)
{
    u8 text[40], *end;
    u32 stars = CountPlayerTrainerStars();

    FuRim(WIN, 8, 24, 64, 64, C_LINE);
    FuPrint(WIN, FONT_NORMAL, TEXT_X, 22, C_WHITE, C_SHADE, gSaveBlock2Ptr->playerName);
    DrawStars(VALUE_RIGHT - stars * 10, 25, stars);
    FuPx(WIN, C_LINE, TEXT_X, 37, VALUE_RIGHT - TEXT_X, 1);

    FuItem_Price(text, GetMoney(&gSaveBlock1Ptr->money));
    PrintRow(TEXT_X, 41, COMPOUND_STRING("Money"), text);
    FuPrint(WIN, FONT_NORMAL, TEXT_X, TIME_Y, C_LABEL, C_DARK, COMPOUND_STRING("Play time"));
    DrawTime(TRUE, FALSE);
    if (FlagGet(FLAG_SYS_POKEDEX_GET))
    {
        end = ConvertIntToDecimalStringN(text, GetNationalPokedexCount(FLAG_GET_CAUGHT), STR_CONV_MODE_LEFT_ALIGN, 4);
        end = StringCopy(end, COMPOUND_STRING(" caught, "));
        end = ConvertIntToDecimalStringN(end, GetNationalPokedexCount(FLAG_GET_SEEN), STR_CONV_MODE_LEFT_ALIGN, 4);
        StringCopy(end, COMPOUND_STRING(" seen"));
        PrintRow(TEXT_X, 71, COMPOUND_STRING("Pokédex"), text);
    }

    FuPrint(WIN, FONT_NORMAL, 8, 97, C_LABEL, C_DARK, COMPOUND_STRING("Badges"));
    for (u32 i = 0; i < NUM_BADGES; i++)
        FuRim(WIN, BADGE_COL(i) * 8, BADGE_ROW * 8, 16, 16, FlagGet(FLAG_BADGE01_GET + i) ? C_LINE : C_RIM);
    if (gPartiesCount[B_TRAINER_PLAYER] != 0)
        FuPrint(WIN, FONT_NORMAL, 8, 125, C_LABEL, C_DARK, COMPOUND_STRING("Team"));

    PutWindowTilemap(WIN_PIC);
    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        u32 pal = FlagGet(FLAG_BADGE01_GET + i) ? PAL_BADGE : PAL_NO_BADGE;

        WriteSequenceToBgTilemapBuffer(0, BADGE_TILE + i * 2, BADGE_COL(i), BADGE_ROW, 2, 1, pal, 1);
        WriteSequenceToBgTilemapBuffer(0, BADGE_TILE + 16 + i * 2, BADGE_COL(i), BADGE_ROW + 1, 2, 1, pal, 1);
    }
}

static void DrawBack(void)
{
    u8 text[16], *end;
    u32 y = 20;

    for (u32 i = 0; i < ARRAY_COUNT(sRecords); i++, y += 14)
    {
        ConvertIntToDecimalStringN(text, min(GetGameStat(sRecords[i].stat), 9999999), STR_CONV_MODE_LEFT_ALIGN, 7);
        PrintRow(8, y, sRecords[i].name, text);
    }
    if (GetGameStat(GAME_STAT_ENTERED_HOF))
    {
        u32 time = GetGameStat(GAME_STAT_FIRST_HOF_PLAY_TIME);

        end = ConvertIntToDecimalStringN(text, min(time >> 16, 999), STR_CONV_MODE_LEFT_ALIGN, 3);
        end = StringCopy(end, COMPOUND_STRING(":"));
        ConvertIntToDecimalStringN(end, (time >> 8) & 0xFF, STR_CONV_MODE_LEADING_ZEROS, 2);
    }
    else
    {
        StringCopy(text, COMPOUND_STRING("-"));
    }
    PrintRow(8, y, COMPOUND_STRING("Hall of Fame debut"), text);
}

static void DrawSide(void)
{
    FuStripes(WIN, C_NAVY, C_STRIPE, 0, FU_HEADER_H, DISPLAY_WIDTH / 8, FOOT_Y - FU_HEADER_H);
    FuPx(WIN, C_LINE, 0, FOOT_Y - 1, DISPLAY_WIDTH, 1);
    FuPx(WIN, C_DARK, 0, FOOT_Y, DISPLAY_WIDTH, DISPLAY_HEIGHT - FOOT_Y);
    FuPrint(WIN, FONT_SMALL, 8, FOOT_Y, C_LABEL, C_DARK, sBack ? COMPOUND_STRING("A Front   B Back") : COMPOUND_STRING("A Records   B Back"));
    PutWindowTilemap(WIN);
    if (sBack)
        DrawBack();
    else
        DrawFront();
    CopyWindowToVram(WIN, COPYWIN_FULL);
}

static void ShowIcons(bool32 show)
{
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (sIcons[i] != MAX_SPRITES)
            gSprites[sIcons[i]].invisible = !show;
    }
}

static void CreateIcons(void)
{
    LoadMonIconPalettes();
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];
        enum Species species = GetMonData(mon, MON_DATA_SPECIES_OR_EGG);

        sIcons[i] = MAX_SPRITES;
        if (species == SPECIES_NONE)
            continue;
        sIcons[i] = CreateMonIcon(species, SpriteCB_MonIcon, 62 + i * 32, 127, 1, GetMonData(mon, MON_DATA_PERSONALITY));
        if (sIcons[i] != MAX_SPRITES)
            gSprites[sIcons[i]].oam.priority = 0;
    }
}

// knijpt de kaart samen tot half regels rond het midden; daarbuiten een lege regel uit de tegelkaart
static void SetFlipLines(s32 half)
{
    u16 *buffer = gScanlineEffectRegBuffers[gScanlineEffect.srcBuffer];

    for (s32 y = 0; y < DISPLAY_HEIGHT; y++)
    {
        s32 d = y - CARD_MID;

        if (y < FU_HEADER_H || y >= FOOT_Y - 1)
            buffer[y] = 0;
        else if (d > -half && d < half)
            buffer[y] = d * CARD_HALF / half - d;
        else
            buffer[y] = 176 - y;
    }
}

static void Task_Card(u8 taskId);

static void Task_Flip(u8 taskId)
{
    static const u8 sHalf[FLIP_STEPS] = {64, 60, 54, 46, 36, 25, 13, 1};
    s32 t = gTasks[taskId].tTimer++;

    if (t < FLIP_STEPS)
    {
        SetFlipLines(sHalf[t]);
    }
    else if (t == FLIP_STEPS)
    {
        sBack = !sBack;
        SetFlipLines(1); // ook in de andere buffer, voor als het tekenen langer dan een frame duurt
        DrawSide();
    }
    else if (t < 2 * FLIP_STEPS + 1)
    {
        SetFlipLines(sHalf[2 * FLIP_STEPS - t]);
    }
    else
    {
        ScanlineEffect_Stop();
        SetGpuReg(REG_OFFSET_BG0VOFS, 0);
        PlaySE(SE_RG_CARD_OPEN);
        if (!sBack)
            ShowIcons(TRUE);
        gTasks[taskId].tTimer = 0;
        gTasks[taskId].func = Task_Card;
    }
}

static void StartFlip(u8 taskId)
{
    static const struct ScanlineEffectParams sParams = {.dmaDest = &REG_BG0VOFS, .dmaControl = SCANLINE_EFFECT_DMACNT_16BIT, .initState = 1};

    PlaySE(SE_RG_CARD_FLIP);
    ShowIcons(FALSE);
    CpuFill32(0, gScanlineEffectRegBuffers, sizeof(gScanlineEffectRegBuffers));
    ScanlineEffect_SetParams(sParams);
    gTasks[taskId].tTimer = 0;
    gTasks[taskId].func = Task_Flip;
}

static void Task_Close(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    DestroyTask(taskId);
    FreeAllWindowBuffers();
    SetMainCallback2(sCallback);
}

static void Task_Card(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_SELECT);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        gTasks[taskId].func = Task_Close;
    }
    else if (JOY_NEW(A_BUTTON | DPAD_LEFT | DPAD_RIGHT))
    {
        StartFlip(taskId);
    }
    else if (!sBack && ++gTasks[taskId].tTimer % 30 == 0)
    {
        DrawTime(gTasks[taskId].tTimer % 60 == 0, TRUE);
        if (gTasks[taskId].tTimer == 60)
            gTasks[taskId].tTimer = 0;
    }
}

static void CB2_Card(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static void VBlankCB_Card(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    ScanlineEffect_InitHBlankDmaTransfer();
}

static void CB2_InitCard(void)
{
    const u8 *accent = sCardColors[min(CountPlayerTrainerStars(), ARRAY_COUNT(sCardColors) - 1)];
    u16 pal[16];
    u8 text[16];

    SetVBlankHBlankCallbacksToNull();
    ScanlineEffect_Stop();
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    DmaClearLarge16(3, (void *)(VRAM), VRAM_SIZE, 0x1000);
    DmaClear32(3, OAM, OAM_SIZE);
    ResetTempTileDataBuffers();
    FreeAllSpritePalettes();
    ResetPaletteFade();
    ResetSpriteData();
    ResetTasks();
    ClearScheduledBgCopiesToVram();

    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    ChangeBgX(0, 0, BG_COORD_SET);
    ChangeBgY(0, 0, BG_COORD_SET);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    InitWindows(sWindowTemplates);
    DeactivateAllTextPrinters();

    sBack = FALSE;
    FuItem_LoadPalette(accent);
    pal[0] = FuMix(accent, 90, FALSE); // achter de trainer en de badges, en rond de draaiende kaart
    LoadPalette(pal, BG_PLTT_ID(0), PLTT_SIZEOF(1));
    pal[0] = RGB2(31, 25, 8);
    LoadPalette(pal, BG_PLTT_ID(0) + C_GOLD, PLTT_SIZEOF(1));
    LoadPalette(sBadge_Pal, BG_PLTT_ID(PAL_BADGE), PLTT_SIZE_4BPP);
    CpuFill16(FuMix(accent, 45, FALSE), pal, sizeof(pal));
    LoadPalette(pal, BG_PLTT_ID(PAL_NO_BADGE), PLTT_SIZE_4BPP);
    DecompressDataWithHeaderVram(sBadge_Gfx, (void *)(BG_CHAR_ADDR(0) + BADGE_TILE * TILE_SIZE_4BPP));

    FillWindowPixelBuffer(WIN_PIC, PIXEL_FILL(0));
    CreateTrainerCardTrainerPicSprite(PlayerGenderToFrontTrainerPicId_Debug(gSaveBlock2Ptr->playerGender, TRUE), TRUE, 0, 0, PAL_PIC, WIN_PIC);
    CopyWindowToVram(WIN_PIC, COPYWIN_GFX);

    FuHeader(WIN, C_ACCENT, C_LINE, C_WHITE, C_DARK, COMPOUND_STRING("Trainer card"));
    ConvertIntToDecimalStringN(StringCopy(text, COMPOUND_STRING("ID ")), gSaveBlock2Ptr->playerTrainerId[0] | (gSaveBlock2Ptr->playerTrainerId[1] << 8), STR_CONV_MODE_LEADING_ZEROS, 5);
    FuPrintRight(WIN, FONT_NORMAL, VALUE_RIGHT, 1, C_LABEL, C_DARK, text);
    DrawSide();
    CreateIcons();

    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    CreateTask(Task_Card, 0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB_Card);
    SetMainCallback2(CB2_Card);
}

void ShowPlayerTrainerCard(void (*callback)(void))
{
    sCallback = callback;
    SetMainCallback2(CB2_InitCard);
}
