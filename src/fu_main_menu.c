#include "global.h"
#include "bg.h"
#include "event_data.h"
#include "fu_item_screen.h"
#include "fu_ui.h"
#include "gpu_regs.h"
#include "link.h"
#include "main.h"
#include "main_menu.h"
#include "menu.h"
#include "menu_helpers.h"
#include "mystery_gift_menu.h"
#include "option_menu.h"
#include "overworld.h"
#include "palette.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "region_map.h"
#include "rtc.h"
#include "save.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "title_screen.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// Fully Ungrounded: het hoofdmenu na het titelscherm. De berg blijft gedimd doorlopen op hetzelfde uur van de dag;
// daarvoor schuift de kaart met je avontuur (= Continue) omhoog, met New Game en Options eronder.
// Zonder save staat het logo op de plek van de kaart. Alles staat op één venster (BG0).

enum { WIN = FU_ITEM_WIN };
enum { ACTION_CONTINUE, ACTION_NEW_GAME, ACTION_MYSTERY_GIFT, ACTION_OPTIONS, ACTION_TITLE };

// kleuren naast die van fu_item_screen.h
#define C_BLUE 12
#define C_BLUE_LOW 13
#define C_BLUE_LIGHT 14

#define PAL_MENU 15
#define BLANK_TILE 80 // hiervoor liggen de tegels van de lucht (title_screen.c)
#define CARD_X 12
#define CARD_Y 12
#define CARD_W 216
#define CARD_H 90
#define TITLE_W 72
#define SLIDE_STEPS 12
#define MESSAGE_NONE 0xFF

static const struct BgTemplate sBgTemplates[] =
{
    {.bg = 0, .charBaseIndex = 1, .mapBaseIndex = 31, .priority = 0, .baseTile = 0},
};

static const struct WindowTemplate sWindowTemplates[] =
{
    [WIN] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = PAL_MENU, .baseBlock = BLANK_TILE + 1},
    DUMMY_WIN_TEMPLATE
};

enum { MSG_ERASED, MSG_CORRUPTED, MSG_NO_FLASH, MSG_BATTERY, MSG_WIRELESS };

static const u8 *const sMessages[] =
{
    [MSG_ERASED] = COMPOUND_STRING("The save file has been erased\ndue to corruption or damage."),
    [MSG_CORRUPTED] = COMPOUND_STRING("The save file is corrupted. The\nprevious save file will be loaded."),
    [MSG_NO_FLASH] = COMPOUND_STRING("No save memory was found.\nThe game can't be saved."),
    [MSG_BATTERY] = COMPOUND_STRING("The internal battery has run dry.\nThe game can be played, but events\nbased on the clock won't occur."),
    [MSG_WIRELESS] = COMPOUND_STRING("The Wireless Adapter is not\nconnected."),
};

static const u8 *const sLabels[] =
{
    [ACTION_CONTINUE] = COMPOUND_STRING("Continue"),
    [ACTION_NEW_GAME] = COMPOUND_STRING("New Game"),
    [ACTION_MYSTERY_GIFT] = COMPOUND_STRING("Mystery Gift"),
    [ACTION_OPTIONS] = COMPOUND_STRING("Options"),
};

struct MainMenu
{
    u8 items[4];
    u8 count;
    u8 cursor;
    u8 messages[2]; // meldingen die nog weggedrukt moeten worden
    u8 slide;
    u8 action;
    u8 icons[PARTY_SIZE];
    bool8 hasSave;
};

static EWRAM_DATA struct MainMenu sMenu = {0};
static EWRAM_DATA bool8 sFromOptions = FALSE;

static void DrawCard(bool32 active)
{
    u8 text[24], *end;
    const struct MapHeader *map;

    FuPx(WIN, active ? C_WHITE : C_RIM, CARD_X, CARD_Y, CARD_W, CARD_H);
    FuPx(WIN, C_NAVY, CARD_X + 1, CARD_Y + 1, CARD_W - 2, CARD_H - 2);
    for (u32 y = 0; y < 17; y++)
        FuPx(WIN, active ? C_ACCENT : C_ACTIVE, CARD_X + 1, CARD_Y + 1 + y, TITLE_W + 16 - y, 1);
    FuPrint(WIN, FONT_NORMAL, CARD_X + 8, CARD_Y + 2, C_WHITE, C_DARK, sLabels[ACTION_CONTINUE]);

    map = Overworld_GetMapHeaderByGroupAndId(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum);
    GetMapNameGeneric(gStringVar4, map->regionMapSectionId);
    FuPrintRight(WIN, GetFontIdToFit(gStringVar4, FONT_NORMAL, 0, CARD_W - TITLE_W - 32), CARD_X + CARD_W - 8, CARD_Y + 2, C_LABEL, C_DARK, gStringVar4);

    for (u32 i = 0; i < 4; i++)
    {
        static const u8 *const sNames[] = {COMPOUND_STRING("Name"), COMPOUND_STRING("Time"), COMPOUND_STRING("Badges"), COMPOUND_STRING("Pokédex")};
        u32 x = CARD_X + 10 + (i % 2) * 104, y = CARD_Y + 56 + (i / 2) * 15, badges = 0;

        switch (i)
        {
        case 0:
            StringCopy(text, gSaveBlock2Ptr->playerName);
            break;
        case 1:
            end = ConvertIntToDecimalStringN(text, gSaveBlock2Ptr->playTimeHours, STR_CONV_MODE_LEFT_ALIGN, 3);
            *end++ = CHAR_COLON;
            ConvertIntToDecimalStringN(end, gSaveBlock2Ptr->playTimeMinutes, STR_CONV_MODE_LEADING_ZEROS, 2);
            break;
        case 2:
            for (u32 b = 0; b < NUM_BADGES; b++)
                badges += FlagGet(FLAG_BADGE01_GET + b) != 0;
            ConvertIntToDecimalStringN(text, badges, STR_CONV_MODE_LEFT_ALIGN, 1);
            break;
        default:
            if (!FlagGet(FLAG_SYS_POKEDEX_GET))
                continue;
            ConvertIntToDecimalStringN(text, GetNationalPokedexCount(FLAG_GET_CAUGHT), STR_CONV_MODE_LEFT_ALIGN, 4);
            break;
        }
        FuPrint(WIN, FONT_NORMAL, x, y, C_LABEL, C_DARK, sNames[i]);
        FuPrintRight(WIN, FONT_NORMAL, x + 92, y, C_WHITE, C_DARK, text);
    }
}

static void DrawItems(void)
{
    u32 buttons = sMenu.count - sMenu.hasSave;
    u32 h = (buttons > 2) ? 16 : 19, step = h + ((buttons > 2) ? 1 : 4), y = (buttons > 2) ? 105 : 108;

    for (u32 i = 0; i < sMenu.count; i++)
    {
        bool32 active = (i == sMenu.cursor);

        if (sMenu.items[i] == ACTION_CONTINUE)
        {
            DrawCard(active);
            continue;
        }
        if (sMenu.items[i] == ACTION_NEW_GAME)
            FuButton(WIN, CARD_X, y, CARD_W, h, C_BLUE, C_BLUE_LOW, C_BLUE_LIGHT, active ? C_WHITE : C_DARK);
        else
            FuButton(WIN, CARD_X, y, CARD_W, h, C_RIM, C_STRIPE, C_LABEL, active ? C_WHITE : C_DARK);
        FuPrint(WIN, FONT_NORMAL, CARD_X + 8, y + (h - 15) / 2, C_WHITE, C_DARK, sLabels[sMenu.items[i]]);
        y += step;
    }
}

// de team-iconen bewegen alleen als de kaart gekozen is
static void SpriteCB_TeamIcon(struct Sprite *sprite)
{
    if (sMenu.items[sMenu.cursor] == ACTION_CONTINUE)
        UpdateMonIconFrame(sprite);
}

static void CreateIcons(void)
{
    LoadMonIconPalettes();
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gSaveBlock1Ptr->playerParty[i]; // het team zelf wordt pas bij Continue geladen
        enum Species species = GetMonData(mon, MON_DATA_SPECIES_OR_EGG);

        sMenu.icons[i] = MAX_SPRITES;
        if (i >= gSaveBlock1Ptr->playerPartyCount || species == SPECIES_NONE)
            continue;
        sMenu.icons[i] = CreateMonIcon(species, SpriteCB_TeamIcon, CARD_X + 25 + i * 33, CARD_Y + 36, 0, GetMonData(mon, MON_DATA_PERSONALITY));
        if (sMenu.icons[i] != MAX_SPRITES)
            gSprites[sMenu.icons[i]].oam.priority = 0;
    }
}

static void ShowIcons(bool32 show)
{
    for (u32 i = 0; sMenu.hasSave && i < PARTY_SIZE; i++)
    {
        if (sMenu.icons[i] != MAX_SPRITES)
            gSprites[sMenu.icons[i]].invisible = !show;
    }
}

static void DrawMenu(void)
{
    bool32 message = sMenu.messages[0] != MESSAGE_NONE;

    FillWindowPixelBuffer(WIN, PIXEL_FILL(0));
    if (message)
    {
        FuPx(WIN, C_WHITE, CARD_X, 88, CARD_W, 64);
        FuPx(WIN, C_NAVY, CARD_X + 1, 89, CARD_W - 2, 62);
        FuPrint(WIN, FONT_NORMAL, CARD_X + 8, 91, C_WHITE, C_DARK, sMessages[sMenu.messages[0]]);
        FuPrintRight(WIN, FONT_SMALL, CARD_X + CARD_W - 8, 137, C_LINE, C_DARK, COMPOUND_STRING("A OK"));
    }
    else
    {
        DrawItems();
    }
    ShowIcons(!message);
    CopyWindowToVram(WIN, COPYWIN_GFX);
}

static void SetSlide(void)
{
    u32 left = SLIDE_STEPS - sMenu.slide, y = left * left / 3;

    ChangeBgY(0, -(y << 8), BG_COORD_SET);
    for (u32 i = 0; sMenu.hasSave && i < PARTY_SIZE; i++)
    {
        if (sMenu.icons[i] != MAX_SPRITES)
            gSprites[sMenu.icons[i]].y2 = y;
    }
}

static void Task_Leave(u8 taskId)
{
    static const MainCallback sCallbacks[] =
    {
        [ACTION_CONTINUE] = CB2_ContinueSavedGame,
        [ACTION_NEW_GAME] = CB2_NewGameFromMainMenu,
        [ACTION_MYSTERY_GIFT] = CB2_InitMysteryGift,
        [ACTION_OPTIONS] = CB2_InitOptionMenu,
        [ACTION_TITLE] = CB2_InitTitleScreen,
    };

    if (gPaletteFade.active)
        return;
    DestroyTask(taskId);
    SetVBlankCallback(NULL);
    TitleBackdrop_Stop();
    FreeAllWindowBuffers();
    gPlttBufferUnfaded[0] = gPlttBufferFaded[0] = RGB_BLACK;
    sFromOptions = (sMenu.action == ACTION_OPTIONS);
    gMain.savedCallback = CB2_InitMainMenu; // terug uit de opties
    SetMainCallback2(sCallbacks[sMenu.action]);
}

static void Leave(u8 taskId, u32 action)
{
    PlaySE(action == ACTION_TITLE ? SE_SELECT : SE_RG_BALL_CLICK);
    sMenu.action = action;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    gTasks[taskId].func = Task_Leave;
}

static void Task_Menu(u8 taskId)
{
    if (sMenu.slide < SLIDE_STEPS)
    {
        sMenu.slide++;
        SetSlide();
    }
    if (gPaletteFade.active)
        return;

    if (sMenu.messages[0] != MESSAGE_NONE)
    {
        if (JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON))
        {
            PlaySE(SE_SELECT);
            sMenu.messages[0] = sMenu.messages[1];
            sMenu.messages[1] = MESSAGE_NONE;
            DrawMenu();
        }
    }
    else if (JOY_NEW(A_BUTTON | START_BUTTON))
    {
        if (sMenu.items[sMenu.cursor] == ACTION_MYSTERY_GIFT && !IsWirelessAdapterConnected())
        {
            PlaySE(SE_FAILURE);
            sMenu.messages[0] = MSG_WIRELESS;
            DrawMenu();
            return;
        }
        Leave(taskId, sMenu.items[sMenu.cursor]);
    }
    else if (JOY_NEW(B_BUTTON))
    {
        Leave(taskId, ACTION_TITLE);
    }
    else if (JOY_NEW(DPAD_UP | DPAD_DOWN))
    {
        PlaySE(SE_SELECT);
        sMenu.cursor = (sMenu.cursor + (JOY_NEW(DPAD_UP) ? sMenu.count - 1 : 1)) % sMenu.count;
        DrawItems();
        CopyWindowToVram(WIN, COPYWIN_GFX);
    }
}

static void AddMessage(u32 message)
{
    sMenu.messages[sMenu.messages[0] != MESSAGE_NONE] = message;
}

static void SetUpItems(void)
{
    memset(&sMenu, 0, sizeof(sMenu));
    sMenu.messages[0] = sMenu.messages[1] = MESSAGE_NONE;
    sMenu.hasSave = (gSaveFileStatus == SAVE_STATUS_OK || gSaveFileStatus == SAVE_STATUS_ERROR);
    if (sMenu.hasSave)
        sMenu.items[sMenu.count++] = ACTION_CONTINUE;
    sMenu.items[sMenu.count++] = ACTION_NEW_GAME;
    if (sMenu.hasSave && IsMysteryGiftEnabled())
        sMenu.items[sMenu.count++] = ACTION_MYSTERY_GIFT;
    sMenu.items[sMenu.count++] = ACTION_OPTIONS;

    if (sFromOptions)
    {
        sMenu.cursor = sMenu.count - 1;
        sFromOptions = FALSE;
        return; // de meldingen zijn al geweest
    }
    if (gSaveFileStatus == SAVE_STATUS_CORRUPT)
        AddMessage(MSG_ERASED);
    else if (gSaveFileStatus == SAVE_STATUS_ERROR)
        AddMessage(MSG_CORRUPTED);
    else if (gSaveFileStatus == SAVE_STATUS_NO_FLASH)
        AddMessage(MSG_NO_FLASH);
    if (RtcGetErrorStatus() & RTC_ERR_FLAG_MASK)
        AddMessage(MSG_BATTERY);
}

static void LoadMenuPalette(void)
{
    static const u8 sGreen[3] = {56, 144, 88};
    static const u8 sBlue[3] = {48, 96, 176};
    u16 pal[16];

    // FuItem_LoadPalette schrijft in palet 0; dat is hier van de lucht, die er daarna overheen komt
    FuItem_LoadPalette(sGreen);
    CpuCopy16(&gPlttBufferUnfaded[BG_PLTT_ID(0)], pal, sizeof(pal));
    pal[C_BLUE] = FuMix(sBlue, 256, FALSE);
    pal[C_BLUE_LOW] = FuMix(sBlue, 205, FALSE);
    pal[C_BLUE_LIGHT] = FuMix(sBlue, 100, TRUE);
    LoadPalette(pal, BG_PLTT_ID(PAL_MENU), PLTT_SIZE_4BPP);
}

static void CB2_MainMenu(void)
{
    RunTasks();
    TitleBackdrop_Update();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static void VBlankCB_MainMenu(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    TitleBackdrop_VBlank();
}

void CB2_InitFuMainMenu(void)
{
    SetVBlankHBlankCallbacksToNull();
    ScanlineEffect_Stop();
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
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
    InitWindows(sWindowTemplates);
    DeactivateAllTextPrinters();

    SetUpItems();
    LoadMenuPalette();
    TitleBackdrop_Init(!sMenu.hasSave);
    if (sMenu.hasSave)
        CreateIcons();
    FillBgTilemapBufferRect(0, BLANK_TILE, 0, 0, 32, 32, PAL_MENU);
    PutWindowTilemap(WIN);
    DrawMenu();
    CopyBgTilemapBufferToVram(0);
    SetSlide();

    CreateTask(Task_Menu, 0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    EnableInterrupts(INTR_FLAG_VBLANK);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG1_ON | DISPCNT_BG2_ON | DISPCNT_BG3_ON); // na ShowBg, die kent alleen BG0
    SetVBlankCallback(VBlankCB_MainMenu);
    SetMainCallback2(CB2_MainMenu);
}
