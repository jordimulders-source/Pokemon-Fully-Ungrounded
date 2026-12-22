#include "global.h"
#include "option_menu.h"
#include "battle_music_options.h"
#include "bg.h"
#include "event_data.h"
#include "fu_item_screen.h"
#include "fu_ui.h"
#include "gpu_regs.h"
#include "main.h"
#include "menu.h"
#include "menu_helpers.h"
#include "overworld.h"
#include "palette.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "text_window.h"
#include "window.h"
#include "gba/m4a_internal.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "constants/vars.h"

// Fully Ungrounded: optiescherm in de eigen stijl. Alle keuzes staan naast elkaar, onderaan staat wat
// de gekozen stand doet; bij het kader een voorbeeld, bij de muziek speelt A het nummer af.
// B bewaart en sluit.

enum
{
    OPT_TEXT_SPEED,
    OPT_ANIMATIONS,
    OPT_BATTLE_STYLE,
    OPT_SOUND,
    OPT_BUTTONS,
    OPT_FRAME,
    OPT_WILD_MUSIC,
    OPT_TRAINER_MUSIC,
    OPT_COUNT
};

enum { WIN = FU_ITEM_WIN, WIN_FRAME }; // het hele beeld; het voorbeeld van het kader

#define ROW_Y(row) (20 + (row) * 13)
#define ROW_H 13
#define VALUE_X 88
#define FOOT_Y 126
#define FRAME_TILE 0x60 // na de 56 tegels van WIN_FRAME

struct Option
{
    const u8 *name;
    const u8 *choices[4];
    const u8 *help[4];
};

static const u8 sSlate[3] = {112, 124, 168};

static const struct Option sOptions[OPT_COUNT] =
{
    [OPT_TEXT_SPEED] = {
        COMPOUND_STRING("Text speed"),
        {COMPOUND_STRING("Slow"), COMPOUND_STRING("Mid"), COMPOUND_STRING("Fast"), COMPOUND_STRING("Instant")},
        {COMPOUND_STRING("Text appears slowly."), COMPOUND_STRING("Text appears at a normal pace."),
         COMPOUND_STRING("Text appears quickly."), COMPOUND_STRING("Text appears all at once.")}},
    [OPT_ANIMATIONS] = {
        COMPOUND_STRING("Animations"),
        {COMPOUND_STRING("On"), COMPOUND_STRING("Off")},
        {COMPOUND_STRING("Moves are animated in battle."), COMPOUND_STRING("Moves aren't animated in battle.")}},
    [OPT_BATTLE_STYLE] = {
        COMPOUND_STRING("Battle style"),
        {COMPOUND_STRING("Shift"), COMPOUND_STRING("Set")},
        {COMPOUND_STRING("When a Trainer sends out a new\nPokémon, you may switch too."),
         COMPOUND_STRING("When a Trainer sends out a new\nPokémon, yours stays in.")}},
    [OPT_SOUND] = {
        COMPOUND_STRING("Sound"),
        {COMPOUND_STRING("Mono"), COMPOUND_STRING("Stereo")},
        {COMPOUND_STRING("For a single speaker."), COMPOUND_STRING("For headphones.")}},
    [OPT_BUTTONS] = {
        COMPOUND_STRING("Buttons"),
        {COMPOUND_STRING("Normal"), COMPOUND_STRING("L/R"), COMPOUND_STRING("L=A")},
        {COMPOUND_STRING("L shows move info in battle."), COMPOUND_STRING("Like Normal, but L and R also turn\npages in more menus."),
         COMPOUND_STRING("L does the same as A.\nNo move info in battle.")}},
    [OPT_FRAME] = {COMPOUND_STRING("Frame")},
    [OPT_WILD_MUSIC] = {COMPOUND_STRING("Wild music")},
    [OPT_TRAINER_MUSIC] = {COMPOUND_STRING("Trainer music")},
};

static const struct BgTemplate sBgTemplates[] =
{
    {.bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 2, .baseTile = 0},
    {.bg = 1, .charBaseIndex = 2, .mapBaseIndex = 30, .priority = 1, .baseTile = 0},
};

static const struct WindowTemplate sWindowTemplates[] =
{
    [WIN] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = 0, .baseBlock = 1},
    [WIN_FRAME] = {.bg = 1, .tilemapLeft = 1, .tilemapTop = 17, .width = 28, .height = 2, .paletteNum = 2, .baseBlock = 1},
    DUMMY_WIN_TEMPLATE
};

static EWRAM_DATA u8 sValues[OPT_COUNT] = {0};
static EWRAM_DATA u8 sRow = 0;
static EWRAM_DATA bool8 sPlayedMusic = FALSE;

static void Task_Options(u8 taskId);

static const struct BattleMusicOption *MusicList(u32 opt)
{
    return opt == OPT_WILD_MUSIC ? gWildBattleMusicOptions : gTrainerBattleMusicOptions;
}

static u32 CountChoices(u32 opt)
{
    u32 n = 0;

    if (opt == OPT_FRAME)
        return WINDOW_FRAMES_COUNT;
    if (opt == OPT_WILD_MUSIC)
        return gWildBattleMusicOptionsCount;
    if (opt == OPT_TRAINER_MUSIC)
        return gTrainerBattleMusicOptionsCount;
    while (n < ARRAY_COUNT(sOptions[opt].choices) && sOptions[opt].choices[n] != NULL)
        n++;
    return n;
}

static void DrawArrow(u32 x, u32 y, bool32 right)
{
    for (u32 i = 0; i < 4; i++)
        FuPx(WIN, C_WHITE, right ? x + i : x + 3 - i, y + i, 1, 7 - 2 * i);
}

// keuze op een blokje: gekozen gevuld (wit op de actieve rij), anders alleen tekst; geeft de breedte
static u32 DrawChoice(u32 x, u32 y, const u8 *str, bool32 chosen, bool32 active)
{
    u32 w = GetStringWidth(FONT_NORMAL, str, 0) + 8;
    u32 fill = active ? C_WHITE : C_ACCENT;

    if (!chosen)
    {
        FuPrint(WIN, FONT_NORMAL, x + 4, y - 1, C_LABEL, C_DARK, str);
        return w;
    }
    FuPx(WIN, fill, x + 1, y + 1, w - 2, ROW_H - 2);
    FuPx(WIN, fill, x, y + 2, w, ROW_H - 4);
    FuPrint(WIN, FONT_NORMAL, x + 4, y - 1, active ? C_DARK : C_WHITE, active ? C_LABEL : C_SHADE, str);
    return w;
}

static void DrawRow(u32 opt)
{
    bool32 active = opt == sRow;
    u32 y = ROW_Y(opt), x = VALUE_X;

    if (active)
        FuPx(WIN, C_ACTIVE, 4, y, DISPLAY_WIDTH - 8, ROW_H);
    else
        FuStripes(WIN, C_NAVY, C_STRIPE, 0, y, DISPLAY_WIDTH / 8, ROW_H);
    FuPrint(WIN, FONT_NORMAL, 8, y - 1, active ? C_WHITE : C_LABEL, C_DARK, sOptions[opt].name);

    if (sOptions[opt].choices[0] == NULL)
    {
        u8 number[4];
        const u8 *str = number;

        if (opt == OPT_FRAME)
            ConvertIntToDecimalStringN(number, sValues[opt] + 1, STR_CONV_MODE_LEFT_ALIGN, 2);
        else
            str = MusicList(opt)[sValues[opt]].name;
        x += DrawChoice(x, y, str, TRUE, active);
        if (active)
        {
            DrawArrow(VALUE_X - 7, y + 3, FALSE);
            DrawArrow(x + 3, y + 3, TRUE);
        }
        return;
    }

    for (u32 i = 0; i < CountChoices(opt); i++)
        x += DrawChoice(x, y, sOptions[opt].choices[i], i == sValues[opt], active) + 2;
}

static void LoadFramePreview(void)
{
    const struct TilesPal *frame = GetWindowFrameTilesPal(sValues[OPT_FRAME]);

    LoadBgTiles(1, frame->tiles, 0x120, FRAME_TILE);
    LoadPalette(frame->pal, BG_PLTT_ID(1), PLTT_SIZE_4BPP);
}

static void DrawFooter(void)
{
    const u8 *help = NULL;

    FuPx(WIN, C_LINE, 0, FOOT_Y - 1, DISPLAY_WIDTH, 1);
    FuPx(WIN, C_DARK, 0, FOOT_Y, DISPLAY_WIDTH, DISPLAY_HEIGHT - FOOT_Y);
    if (sRow == OPT_FRAME)
    {
        LoadFramePreview();
        ShowBg(1);
        return;
    }
    HideBg(1);
    if (sRow == OPT_WILD_MUSIC || sRow == OPT_TRAINER_MUSIC)
    {
        if (MusicList(sRow)[sValues[sRow]].song == MUS_NONE)
            help = COMPOUND_STRING("The music changes every battle.");
        else
            help = sRow == OPT_WILD_MUSIC ? COMPOUND_STRING("Plays in battles with wild Pokémon.\nA Listen") : COMPOUND_STRING("Plays in battles with Trainers.\nA Listen");
    }
    else
    {
        help = sOptions[sRow].help[sValues[sRow]];
    }
    for (u32 y = FOOT_Y + 2; ; y += 14)
    {
        u8 line[60];
        u32 n = 0;

        while (*help != EOS && *help != CHAR_NEWLINE && n < sizeof(line) - 1)
            line[n++] = *help++;
        line[n] = EOS;
        FuPrint(WIN, FONT_NORMAL, 8, y, C_WHITE, C_SHADE, line);
        if (*help++ != CHAR_NEWLINE)
            break;
    }
}

static void PlayChosenMusic(void)
{
    u32 song = MusicList(sRow)[sValues[sRow]].song;

    if (song == MUS_NONE)
        return;
    PlayNewMapMusic(song);
    sPlayedMusic = TRUE;
}

static void ChangeValue(s32 step)
{
    u32 count = CountChoices(sRow);

    sValues[sRow] = (sValues[sRow] + count + step) % count;
    if (sRow == OPT_SOUND)
        SetPokemonCryStereo(sValues[OPT_SOUND]);
    if (sPlayedMusic && sRow >= OPT_WILD_MUSIC)
        PlayChosenMusic();
    else
        PlaySE(SE_SELECT);
    DrawRow(sRow);
    DrawFooter();
    CopyWindowToVram(WIN, COPYWIN_GFX);
}

static void MoveCursor(s32 step)
{
    u32 old = sRow;

    PlaySE(SE_SELECT);
    sRow = (sRow + OPT_COUNT + step) % OPT_COUNT;
    DrawRow(old);
    DrawRow(sRow);
    DrawFooter();
    CopyWindowToVram(WIN, COPYWIN_GFX);
}

static void LoadValues(void)
{
    u32 wild = VarGet(VAR_BATTLE_MUSIC_WILD), trainer = VarGet(VAR_BATTLE_MUSIC_TRAINER);

    sValues[OPT_TEXT_SPEED] = gSaveBlock2Ptr->optionsTextSpeed;
    sValues[OPT_ANIMATIONS] = gSaveBlock2Ptr->optionsBattleSceneOff;
    sValues[OPT_BATTLE_STYLE] = gSaveBlock2Ptr->optionsBattleStyle;
    sValues[OPT_SOUND] = gSaveBlock2Ptr->optionsSound;
    sValues[OPT_BUTTONS] = gSaveBlock2Ptr->optionsButtonMode;
    sValues[OPT_FRAME] = gSaveBlock2Ptr->optionsWindowFrameType;
    sValues[OPT_WILD_MUSIC] = wild;
    sValues[OPT_TRAINER_MUSIC] = trainer;
    for (u32 i = 0; i < OPT_COUNT; i++)
    {
        if (sValues[i] >= CountChoices(i))
            sValues[i] = 0;
    }
}

static void SaveValues(void)
{
    gSaveBlock2Ptr->optionsTextSpeed = sValues[OPT_TEXT_SPEED];
    gSaveBlock2Ptr->optionsBattleSceneOff = sValues[OPT_ANIMATIONS];
    gSaveBlock2Ptr->optionsBattleStyle = sValues[OPT_BATTLE_STYLE];
    gSaveBlock2Ptr->optionsSound = sValues[OPT_SOUND];
    gSaveBlock2Ptr->optionsButtonMode = sValues[OPT_BUTTONS];
    gSaveBlock2Ptr->optionsWindowFrameType = sValues[OPT_FRAME];
    VarSet(VAR_BATTLE_MUSIC_WILD, sValues[OPT_WILD_MUSIC]);
    VarSet(VAR_BATTLE_MUSIC_TRAINER, sValues[OPT_TRAINER_MUSIC]);
}

static void Task_Close(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    DestroyTask(taskId);
    FreeAllWindowBuffers();
    SetMainCallback2(gMain.savedCallback);
}

static void Task_Options(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_SELECT);
        SaveValues();
        if (sPlayedMusic)
        {
            if (gMain.savedCallback == CB2_ReturnToFieldWithOpenMenu)
                Overworld_PlaySpecialMapMusic();
            else
                FadeOutBGM(4); // hoofdmenu
        }
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        gTasks[taskId].func = Task_Close;
    }
    else if (JOY_REPEAT(DPAD_UP))
    {
        MoveCursor(-1);
    }
    else if (JOY_REPEAT(DPAD_DOWN))
    {
        MoveCursor(1);
    }
    else if (JOY_REPEAT(DPAD_LEFT))
    {
        ChangeValue(-1);
    }
    else if (JOY_REPEAT(DPAD_RIGHT))
    {
        ChangeValue(1);
    }
    else if (JOY_NEW(A_BUTTON))
    {
        if (sRow >= OPT_WILD_MUSIC)
            PlayChosenMusic();
        else
            ChangeValue(1);
    }
}

static void CB2_Options(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static void VBlankCB_Options(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

void CB2_InitOptionMenu(void)
{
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
    for (u32 bg = 0; bg < 2; bg++)
    {
        ChangeBgX(bg, 0, BG_COORD_SET);
        ChangeBgY(bg, 0, BG_COORD_SET);
    }
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    InitWindows(sWindowTemplates);
    DeactivateAllTextPrinters();

    LoadValues();
    sRow = 0;
    sPlayedMusic = FALSE;
    FuItem_LoadPalette(sSlate);
    FuStripes(WIN, C_NAVY, C_STRIPE, 0, 0, DISPLAY_WIDTH / 8, FOOT_Y);
    FuHeader(WIN, C_ACCENT, C_LINE, C_WHITE, C_DARK, COMPOUND_STRING("Options"));
    for (u32 i = 0; i < OPT_COUNT; i++)
        DrawRow(i);

    LoadPalette(gStandardMenuPalette, BG_PLTT_ID(2), PLTT_SIZE_4BPP);
    FillWindowPixelBuffer(WIN_FRAME, PIXEL_FILL(1));
    FuPrint(WIN_FRAME, FONT_NORMAL, 4, 1, 2, 3, COMPOUND_STRING("Small boxes will look like this."));
    PutWindowTilemap(WIN_FRAME);
    DrawTextBorderOuter(WIN_FRAME, FRAME_TILE, 1);
    CopyWindowToVram(WIN_FRAME, COPYWIN_FULL);

    DrawFooter();
    PutWindowTilemap(WIN);
    CopyWindowToVram(WIN, COPYWIN_FULL);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);

    CreateTask(Task_Options, 0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB_Options);
    SetMainCallback2(CB2_Options);
}
