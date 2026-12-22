#include "global.h"
#include "battle.h"
#include "battle_main.h"
#include "battle_util.h"
#include "bg.h"
#include "chooseboxmon.h"
#include "event_data.h"
#include "field_screen_effect.h"
#include "fu_item_screen.h"
#include "fu_ui.h"
#include "gpu_regs.h"
#include "item.h"
#include "line_break.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "move.h"
#include "move_relearner.h"
#include "overworld.h"
#include "palette.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "pokemon_summary_screen.h"
#include "party_menu.h"
#include "scanline_effect.h"
#include "script.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/party_menu.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "data/tutor_moves.h"

// Fully Ungrounded: moves terugleren op één scherm. Links de moves die hij kan leren, rechts de vier
// die hij kent, onderin de uitleg. A kiest een move, nog een keer A vervangt er een (of hij gaat meteen
// in een lege plek); geen ja/nee-vragen. L/R wisselt van bron, Select sorteert, links/rechts bladert.

#define WIN FU_ITEM_WIN
#define ROWS 6
#define ROW_Y(i) (24 + (i) * 16)
#define ROW_H 15
#define LIST_X 4
#define LIST_W 118
#define SCROLL_X 124
#define KNOWN_X 132
#define KNOWN_W 104
#define KNOWN_ROW(slot) (2 + (slot))
#define FOOTER_Y 120
#define PAL_ROW(i) (1 + (i)) // elke rij een eigen palet, zodat elk type zijn eigen kleur heeft
#define PAL_FOOTER 7
#define C_LIST_TYPE 12
#define C_MON_TYPE 13
#define C_KNOWN_TYPE 14
#define C_GREEN C_STRIPE     // alleen in PAL_FOOTER
#define ICON_X 148
#define ICON_Y 36

enum { SORT_DEFAULT, SORT_POWER, SORT_TYPE, SORT_NAME, SORT_COUNT };

struct RelearnType
{
    bool32 (*isActive)(void);
    bool32 (*hasMoveToRelearn)(struct BoxPokemon *);
    u32 (*getMoves)(struct BoxPokemon *, u16 *);
    const u8 *name;
};

static EWRAM_DATA struct
{
    u16 moves[MAX_RELEARNER_MOVES];
    u16 scratch[MAX_RELEARNER_MOVES];
    struct BoxPokemon copy;
    struct BoxPokemon *boxMon;
    u8 count;
    u8 offset;
    u8 cursor;     // plek in de lijst
    u8 slot;       // plek bij de bekende moves
    u8 newSlot;    // net geleerd; MAX_MON_MOVES = geen
    u8 mode;       // gRelearnMode
    bool8 picking; // kiest welke move weg mag
} *sRelearner = NULL;

static EWRAM_DATA u8 sSort = SORT_DEFAULT;
EWRAM_DATA enum MoveRelearnerStates gMoveRelearnerState = MOVE_RELEARNER_LEVEL_UP_MOVES;
EWRAM_DATA enum RelearnMode gRelearnMode = RELEARN_MODE_NONE;

static bool32 IsLevelUpMoveRelearnerActive(void);
static bool32 IsEggMoveRelearnerActive(void);
static bool32 IsTMMoveRelearnerActive(void);
static bool32 IsTutorMoveRelearnerActive(void);
static bool32 HasRelearnerLevelUpMoves(struct BoxPokemon *boxMon);
static bool32 HasRelearnerEggMoves(struct BoxPokemon *boxMon);
static bool32 HasRelearnerTMMoves(struct BoxPokemon *boxMon);
static bool32 HasRelearnerTutorMoves(struct BoxPokemon *boxMon);
static u32 GetRelearnerLevelUpMoves(struct BoxPokemon *mon, u16 *moves);
static u32 GetRelearnerEggMoves(struct BoxPokemon *mon, u16 *moves);
static u32 GetRelearnerTMMoves(struct BoxPokemon *mon, u16 *moves);
static u32 GetRelearnerTutorMoves(struct BoxPokemon *mon, u16 *moves);

static const struct RelearnType sRelearnTypes[MOVE_RELEARNER_COUNT] =
{
    [MOVE_RELEARNER_LEVEL_UP_MOVES] = {
        .isActive = IsLevelUpMoveRelearnerActive,
        .hasMoveToRelearn = HasRelearnerLevelUpMoves,
        .getMoves = GetRelearnerLevelUpMoves,
        .name = COMPOUND_STRING("Level"),
    },
    [MOVE_RELEARNER_EGG_MOVES] = {
        .isActive = IsEggMoveRelearnerActive,
        .hasMoveToRelearn = HasRelearnerEggMoves,
        .getMoves = GetRelearnerEggMoves,
        .name = COMPOUND_STRING("Egg"),
    },
    [MOVE_RELEARNER_TM_MOVES] = {
        .isActive = IsTMMoveRelearnerActive,
        .hasMoveToRelearn = HasRelearnerTMMoves,
        .getMoves = GetRelearnerTMMoves,
        .name = COMPOUND_STRING("TM"),
    },
    [MOVE_RELEARNER_TUTOR_MOVES] = {
        .isActive = IsTutorMoveRelearnerActive,
        .hasMoveToRelearn = HasRelearnerTutorMoves,
        .getMoves = GetRelearnerTutorMoves,
        .name = COMPOUND_STRING("Tutor"),
    },
};

static const u8 sAccent[3] = {72, 128, 216};

static const struct BgTemplate sBgTemplates[] =
{
    {.bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 2, .baseTile = 0},
};

static const struct WindowTemplate sWindowTemplates[] =
{
    [WIN] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = 0, .baseBlock = 1},
    DUMMY_WIN_TEMPLATE
};

// ---------- gegevens ----------

static bool32 IsSourceUsable(enum MoveRelearnerStates state)
{
    return sRelearner->mode == RELEARN_MODE_SCRIPT || sRelearnTypes[state].isActive();
}

static enum Move KnownMove(u32 slot)
{
    return GetBoxMonData(sRelearner->boxMon, MON_DATA_MOVE1 + slot);
}

static enum Move SelectedMove(void)
{
    return sRelearner->count ? sRelearner->moves[sRelearner->cursor] : MOVE_NONE;
}

// hoort b voor a te staan?
static bool32 ShouldSwap(enum Move a, enum Move b)
{
    switch (sSort)
    {
    case SORT_POWER:
        return GetMovePower(b) > GetMovePower(a);
    case SORT_TYPE:
        if (GetMoveType(a) != GetMoveType(b))
            return GetMoveType(b) < GetMoveType(a);
        return GetMovePower(b) > GetMovePower(a);
    default:
        return StringCompare(GetMoveName(b), GetMoveName(a)) < 0;
    }
}

static void BuildList(void)
{
    u16 *moves = sRelearner->moves;
    u32 count = sRelearnTypes[gMoveRelearnerState].getMoves(sRelearner->boxMon, moves);

    if (sSort == SORT_DEFAULT)
    {
        // level-up: de nieuwste bovenaan; TM's en de rest in hun eigen volgorde
        if (gMoveRelearnerState == MOVE_RELEARNER_LEVEL_UP_MOVES)
        {
            for (u32 i = 0; i < count / 2; i++)
            {
                u16 move = moves[i];
                moves[i] = moves[count - 1 - i];
                moves[count - 1 - i] = move;
            }
        }
    }
    else
    {
        for (u32 i = 1; i < count; i++)
        {
            u16 move = moves[i];
            u32 j = i;

            for (; j > 0 && ShouldSwap(moves[j - 1], move); j--)
                moves[j] = moves[j - 1];
            moves[j] = move;
        }
    }
    sRelearner->count = count;
    if (sRelearner->cursor >= count)
        sRelearner->cursor = count ? count - 1 : 0;
}

static void ClampOffset(void)
{
    if (sRelearner->cursor < sRelearner->offset)
        sRelearner->offset = sRelearner->cursor;
    else if (sRelearner->cursor >= sRelearner->offset + ROWS)
        sRelearner->offset = sRelearner->cursor - ROWS + 1;
    if (sRelearner->offset + ROWS > sRelearner->count)
        sRelearner->offset = sRelearner->count > ROWS ? sRelearner->count - ROWS : 0;
}

// kan hij deze move na het vergeten hier weer terughalen?
static bool32 CanGetBack(u32 slot)
{
    enum Move move = KnownMove(slot);
    u32 none = MOVE_NONE;

    sRelearner->copy = *sRelearner->boxMon;
    SetBoxMonData(&sRelearner->copy, MON_DATA_MOVE1 + slot, &none);
    for (u32 state = 0; state < MOVE_RELEARNER_COUNT; state++)
    {
        u32 count;

        if (!IsSourceUsable(state))
            continue;
        count = sRelearnTypes[state].getMoves(&sRelearner->copy, sRelearner->scratch);
        for (u32 i = 0; i < count; i++)
            if (sRelearner->scratch[i] == move)
                return TRUE;
    }
    return FALSE;
}

// ---------- tekenen ----------

static u32 CountSources(void)
{
    u32 n = 0;

    for (u32 state = 0; state < MOVE_RELEARNER_COUNT; state++)
        n += IsSourceUsable(state);
    return n;
}

static void DrawHeader(const u8 *note, u32 color)
{
    static const u8 *const sSortNames[] = {NULL, COMPOUND_STRING("Power"), COMPOUND_STRING("Type"), COMPOUND_STRING("A-Z")};
    u32 x = 236, sources = CountSources();

    FuHeader(WIN, C_ACCENT, C_LINE, C_WHITE, C_DARK, COMPOUND_STRING("Relearn"));
    if (note != NULL)
    {
        FuPrintRight(WIN, GetFontIdToFit(note, FONT_SMALL, 0, 150), x, 1, color, C_DARK, note);
        return;
    }
    if (sources > 1)
    {
        for (s32 i = MOVE_RELEARNER_COUNT - 1; i >= 0; i--)
        {
            bool32 active = i == gMoveRelearnerState;
            u32 w = GetStringWidth(FONT_SMALL, sRelearnTypes[i].name, 0) + 6;

            if (!IsSourceUsable(i))
                continue;
            x -= w;
            if (active)
                FuPx(WIN, C_ACCENT, x, 2, w, 13);
            FuPrint(WIN, FONT_SMALL, x + 3, 1, active ? C_WHITE : C_LABEL, active ? C_SHADE : C_DARK, sRelearnTypes[i].name);
            x -= 2;
        }
        x -= 6;
    }
    if (sources <= 2)
    {
        u8 text[24];
        const u8 *name = sSortNames[sSort];

        if (name == NULL)
            name = gMoveRelearnerState == MOVE_RELEARNER_LEVEL_UP_MOVES ? COMPOUND_STRING("Newest") : COMPOUND_STRING("Number");
        StringCopy(StringCopy(text, COMPOUND_STRING("Select: ")), name);
        FuPrintRight(WIN, FONT_SMALL, x, 1, C_LABEL, C_DARK, text);
    }
}

static void PrintPower(u32 right, u32 y, u32 color, enum Move move)
{
    u8 text[8];

    FuItem_Number(text, gText_EmptyString2, GetMovePower(move) <= 1 ? 0 : GetMovePower(move));
    FuPrintRight(WIN, FONT_SMALL, right, y, color, C_DARK, text);
}

static void DrawMoveRow(u32 row, u32 x, u32 w, enum Move move, u32 typeColor, u32 fill, u32 textColor)
{
    u32 y = ROW_Y(row);

    FuPx(WIN, fill, x + 1, y, w - 2, ROW_H);
    FuPx(WIN, fill, x, y + 1, w, ROW_H - 2);
    if (move == MOVE_NONE)
        return;
    FuTypeSymbol(WIN, GetMoveType(move), x + 2, y + 2, PAL_ROW(row), typeColor, C_WHITE, C_DARK);
    FuPrint(WIN, GetFontIdToFit(GetMoveName(move), FONT_NORMAL, 0, w - 38), x + 17, y, textColor, C_DARK, GetMoveName(move));
    PrintPower(x + w - 3, y, textColor == C_WHITE ? C_LABEL : textColor, move);
}

static void DrawList(void)
{
    FuStripes(WIN, C_NAVY, C_STRIPE, 0, FU_HEADER_H, 16, FOOTER_Y - FU_HEADER_H);
    for (u32 row = 0; row < ROWS; row++)
    {
        u32 i = sRelearner->offset + row;
        u32 fill = C_CELL;

        if (i >= sRelearner->count)
            break;
        if (i == sRelearner->cursor)
            fill = sRelearner->picking ? C_ACTIVE : C_ACCENT;
        DrawMoveRow(row, LIST_X, LIST_W, sRelearner->moves[i], C_LIST_TYPE, fill, C_WHITE);
        if (i == sRelearner->cursor && !sRelearner->picking)
            FuRim(WIN, LIST_X, ROW_Y(row), LIST_W, ROW_H, C_WHITE);
    }
    if (sRelearner->count == 0)
        FuPrint(WIN, FONT_SMALL, LIST_X + 6, ROW_Y(0), C_LABEL, C_DARK, COMPOUND_STRING("Nothing left to learn."));
    if (sRelearner->count > ROWS)
    {
        u32 h = ROWS * 16 - 1;
        u32 thumb = max(6, h * ROWS / sRelearner->count);

        FuPx(WIN, C_DARK, SCROLL_X, ROW_Y(0), 2, h);
        FuPx(WIN, C_LABEL, SCROLL_X, ROW_Y(0) + (h - thumb) * sRelearner->offset / (sRelearner->count - ROWS), 2, thumb);
    }
}

static void DrawKnown(void)
{
    struct BoxPokemon *boxMon = sRelearner->boxMon;
    enum Species species = GetBoxMonData(boxMon, MON_DATA_SPECIES);
    u8 text[32];

    FuPx(WIN, C_DARK, 128, FU_HEADER_H, DISPLAY_WIDTH - 128, FOOTER_Y - FU_HEADER_H);
    FuPx(WIN, C_LINE, 128, FU_HEADER_H, 1, FOOTER_Y - FU_HEADER_H);
    GetBoxMonData(boxMon, MON_DATA_NICKNAME, text);
    StringGet_Nickname(text);
    FuPrint(WIN, GetFontIdToFit(text, FONT_NORMAL, 0, 68), 168, ROW_Y(0) - 2, C_WHITE, C_DARK, text);
    ConvertIntToDecimalStringN(StringCopy(text, COMPOUND_STRING("Lv")), GetLevelFromBoxMonExp(boxMon), STR_CONV_MODE_LEFT_ALIGN, 3);
    FuPrint(WIN, FONT_SMALL, 168, ROW_Y(1) - 2, C_LABEL, C_DARK, text);
    // de types van de Pokémon zelf: zo zie je meteen welke moves daarbij passen
    FuTypeSymbol(WIN, GetSpeciesType(species, 0), 200, ROW_Y(1), PAL_ROW(1), C_MON_TYPE, C_WHITE, C_NAVY);
    if (GetSpeciesType(species, 1) != GetSpeciesType(species, 0))
        FuTypeSymbol(WIN, GetSpeciesType(species, 1), 215, ROW_Y(1), PAL_ROW(1), C_KNOWN_TYPE, C_WHITE, C_NAVY);

    for (u32 slot = 0; slot < MAX_MON_MOVES; slot++)
    {
        enum Move move = KnownMove(slot);
        bool32 active = sRelearner->picking && slot == sRelearner->slot;
        u32 row = KNOWN_ROW(slot);

        DrawMoveRow(row, KNOWN_X, KNOWN_W, move, C_KNOWN_TYPE, active ? C_ACCENT : C_NAVY, C_WHITE);
        if (move == MOVE_NONE)
            FuPrint(WIN, FONT_SMALL, KNOWN_X + 17, ROW_Y(row), C_RIM, C_DARK, COMPOUND_STRING("Free slot"));
        if (active)
            FuRim(WIN, KNOWN_X, ROW_Y(row), KNOWN_W, ROW_H, C_WHITE);
        else if (slot == sRelearner->newSlot)
            FuRim(WIN, KNOWN_X, ROW_Y(row), KNOWN_W, ROW_H, C_LINE);
    }
}

static void PrintDescription(enum Move move)
{
    u8 *text = Alloc(256);

    if (text == NULL)
        return;
    StringCopy(text, GetMoveDescription(move));
    for (u8 *c = text; *c != EOS; c++)
        if (*c == CHAR_NEWLINE)
            *c = CHAR_SPACE;
    BreakStringAutomatic(text, 228, 2, FONT_SMALL, HIDE_SCROLL_PROMPT);
    FuPrint(WIN, FONT_SMALL, 6, FOOTER_Y + 14, C_WHITE, C_DARK, text);
    Free(text);
}

static u32 PrintCompare(u32 x, const u8 *label, u32 old, u32 new)
{
    u8 text[16];
    u32 color = C_WHITE;

    if (old != 0 && new != 0 && old != new) // een streepje is niet beter of slechter
        color = new > old ? C_GREEN : C_RED;
    FuPrint(WIN, FONT_SMALL, x, FOOTER_Y + 1, C_LABEL, C_DARK, label);
    x += GetStringWidth(FONT_SMALL, label, 0) + 3;
    StringCopy(FuItem_Number(text, gText_EmptyString2, old), COMPOUND_STRING("{RIGHT_ARROW}"));
    FuPrint(WIN, FONT_SMALL, x, FOOTER_Y + 1, C_LABEL, C_DARK, text);
    x += GetStringWidth(FONT_SMALL, text, 0);
    FuItem_Number(text, gText_EmptyString2, new);
    FuPrint(WIN, FONT_SMALL, x, FOOTER_Y + 1, color, C_DARK, text);
    return x + GetStringWidth(FONT_SMALL, text, 0) + 8;
}

static u32 ShownPower(enum Move move)
{
    return GetMovePower(move) <= 1 ? 0 : GetMovePower(move);
}

static void DrawFooter(void)
{
    static const u8 *const sCategories[] =
    {
        [DAMAGE_CATEGORY_PHYSICAL] = COMPOUND_STRING("Physical"),
        [DAMAGE_CATEGORY_SPECIAL] = COMPOUND_STRING("Special"),
        [DAMAGE_CATEGORY_STATUS] = COMPOUND_STRING("Status"),
    };
    enum Move move = SelectedMove();
    u8 text[40], *end;

    FuPx(WIN, C_DARK, 0, FOOTER_Y, DISPLAY_WIDTH, DISPLAY_HEIGHT - FOOTER_Y);
    FuPx(WIN, C_LINE, 0, FOOTER_Y, DISPLAY_WIDTH, 1);
    if (sRelearner->picking)
    {
        // de oude move met wat er verandert
        enum Move old = KnownMove(sRelearner->slot);
        u32 x = 6;

        x = PrintCompare(x, COMPOUND_STRING("Power"), ShownPower(old), ShownPower(move));
        x = PrintCompare(x, COMPOUND_STRING("Acc"), GetMoveAccuracy(old), GetMoveAccuracy(move));
        x = PrintCompare(x, COMPOUND_STRING("PP"), GetMovePP(old), GetMovePP(move));
        FuPrintRight(WIN, FONT_SMALL, 235, FOOTER_Y + 1, C_LABEL, C_DARK, sCategories[GetBattleMoveCategory(old)]);
        PrintDescription(old);
        return;
    }
    if (move == MOVE_NONE)
        return;
    FuRim(WIN, 6, FOOTER_Y + 2, FU_CHIP_W, 13, C_RIM);
    FuTypeButton(WIN, GetMoveType(move), 6, FOOTER_Y + 2, FU_CHIP_W, 13, PAL_FOOTER, C_TYPE, C_WHITE, C_DARK);
    FuPrint(WIN, GetFontIdToFit(gTypesInfo[GetMoveType(move)].name, FONT_SMALL, 0, FU_CHIP_W - 19), 22, FOOTER_Y + 1, C_WHITE, C_DARK, gTypesInfo[GetMoveType(move)].name);
    FuPrint(WIN, FONT_SMALL, 68, FOOTER_Y + 1, C_LABEL, C_DARK, sCategories[GetBattleMoveCategory(move)]);
    end = FuItem_Number(text, COMPOUND_STRING("Power "), ShownPower(move));
    end = FuItem_Number(end, COMPOUND_STRING("  Acc "), GetMoveAccuracy(move));
    FuItem_Number(end, COMPOUND_STRING("  PP "), GetMovePP(move));
    FuPrintRight(WIN, FONT_SMALL, 235, FOOTER_Y + 1, C_WHITE, C_DARK, text);
    PrintDescription(move);
}

static void DrawAll(void)
{
    u8 text[40];

    if (sRelearner->picking)
    {
        if (CanGetBack(sRelearner->slot))
            DrawHeader(COMPOUND_STRING("Replace which move?"), C_WHITE);
        else
            DrawHeader(COMPOUND_STRING("Gone for good if replaced!"), C_RED);
    }
    else if (sRelearner->newSlot != MAX_MON_MOVES)
    {
        StringCopy(StringCopy(StringCopy(text, COMPOUND_STRING("Learned ")), GetMoveName(KnownMove(sRelearner->newSlot))), COMPOUND_STRING("!"));
        DrawHeader(text, C_LINE);
    }
    else
    {
        DrawHeader(NULL, 0);
    }
    DrawList();
    DrawKnown();
    DrawFooter();
    CopyWindowToVram(WIN, COPYWIN_GFX);
}

// ---------- bediening ----------

static void LearnInSlot(u32 slot)
{
    struct BoxPokemon *boxMon = sRelearner->boxMon;
    enum Move move = SelectedMove();
    u32 pp = GetMovePP(move), oldPp = GetBoxMonData(boxMon, MON_DATA_PP1 + slot);

    if (KnownMove(slot) == MOVE_NONE)
        oldPp = 0;
    RemoveBoxMonPPBonus(boxMon, slot);
    SetBoxMonData(boxMon, MON_DATA_MOVE1 + slot, &move);
    if (sRelearner->mode == RELEARN_MODE_SCRIPT || P_SUMMARY_MOVE_RELEARNER_FULL_PP || pp < oldPp)
        SetBoxMonData(boxMon, MON_DATA_PP1 + slot, &pp);
    if (sRelearner->mode == RELEARN_MODE_SCRIPT)
        gSpecialVar_Result = TRUE;
    PlaySE(SE_SUCCESS);
    sRelearner->picking = FALSE;
    sRelearner->newSlot = slot;
    BuildList();
    ClampOffset();
    DrawAll();
}

static void MoveCursor(s32 delta, bool32 wrap)
{
    s32 count = sRelearner->count, pos = sRelearner->cursor + delta;

    if (count == 0)
        return;
    if (pos < 0)
        pos = wrap && sRelearner->cursor == 0 ? count - 1 : 0;
    else if (pos >= count)
        pos = wrap && sRelearner->cursor == count - 1 ? 0 : count - 1;
    if (pos == sRelearner->cursor && sRelearner->newSlot == MAX_MON_MOVES)
        return;
    PlaySE(SE_RG_BALL_CLICK);
    sRelearner->cursor = pos;
    sRelearner->newSlot = MAX_MON_MOVES;
    ClampOffset();
    DrawAll();
}

static void RestartList(void)
{
    PlaySE(SE_RG_BALL_CLICK);
    sRelearner->cursor = 0;
    sRelearner->offset = 0;
    sRelearner->newSlot = MAX_MON_MOVES;
    BuildList();
    ClampOffset();
    DrawAll();
}

static void ChangeSource(s32 step)
{
    u32 state = gMoveRelearnerState;

    do
        state = (state + MOVE_RELEARNER_COUNT + step) % MOVE_RELEARNER_COUNT;
    while (!IsSourceUsable(state));
    if (state == gMoveRelearnerState)
        return;
    gMoveRelearnerState = state;
    RestartList();
}

static void Task_Close(u8 taskId)
{
    u32 mode = sRelearner->mode;

    if (gPaletteFade.active)
        return;
    DestroyTask(taskId);
    FreeAllWindowBuffers();
    FREE_AND_SET_NULL(sRelearner);
    ResetSpriteData();
    FreeAllSpritePalettes();
    gRelearnMode = RELEARN_MODE_NONE;
    if (mode != RELEARN_MODE_SCRIPT && gInitialSummaryScreenCallback != NULL)
        ShowPokemonSummaryScreen(SUMMARY_MODE_RELEARNER_BATTLE, gParties[B_TRAINER_PLAYER], gSpecialVar_0x8004, gPartiesCount[B_TRAINER_PLAYER] - 1, gInitialSummaryScreenCallback);
    else
        SetMainCallback2(CB2_ReturnToField);
}

static void HandlePicking(void)
{
    if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_RG_BALL_CLICK);
        sRelearner->picking = FALSE;
        DrawAll();
    }
    else if (JOY_NEW(A_BUTTON))
    {
        LearnInSlot(sRelearner->slot);
    }
    else if (JOY_REPEAT(DPAD_UP | DPAD_DOWN))
    {
        PlaySE(SE_RG_BALL_CLICK);
        sRelearner->slot = (sRelearner->slot + (JOY_REPEAT(DPAD_UP) ? MAX_MON_MOVES - 1 : 1)) % MAX_MON_MOVES;
        DrawAll();
    }
}

static void Task_Relearner(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    if (sRelearner->picking)
    {
        HandlePicking();
        return;
    }
    if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_RG_BALL_CLICK);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        gTasks[taskId].func = Task_Close;
    }
    else if (JOY_NEW(A_BUTTON) && sRelearner->count != 0)
    {
        for (u32 slot = 0; slot < MAX_MON_MOVES; slot++)
        {
            if (KnownMove(slot) == MOVE_NONE)
            {
                LearnInSlot(slot);
                return;
            }
        }
        PlaySE(SE_RG_BALL_CLICK);
        sRelearner->picking = TRUE;
        sRelearner->newSlot = MAX_MON_MOVES;
        DrawAll();
    }
    else if (JOY_NEW(SELECT_BUTTON))
    {
        sSort = (sSort + 1) % SORT_COUNT;
        RestartList();
    }
    else if (JOY_NEW(L_BUTTON))
        ChangeSource(-1);
    else if (JOY_NEW(R_BUTTON))
        ChangeSource(1);
    else if (JOY_REPEAT(DPAD_UP))
        MoveCursor(-1, JOY_NEW(DPAD_UP));
    else if (JOY_REPEAT(DPAD_DOWN))
        MoveCursor(1, JOY_NEW(DPAD_DOWN));
    else if (JOY_REPEAT(DPAD_LEFT))
        MoveCursor(-ROWS, FALSE);
    else if (JOY_REPEAT(DPAD_RIGHT))
        MoveCursor(ROWS, FALSE);
}

static void VBlankCB_Relearner(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void CB2_Relearner(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static void LoadPalettes(void)
{
    static const u8 sGreen[3] = {112, 224, 128};
    u16 green = FuMix(sGreen, 256, FALSE);

    FuItem_LoadPalette(sAccent);
    for (u32 i = 1; i <= PAL_FOOTER; i++)
        LoadPalette(&gPlttBufferUnfaded[BG_PLTT_ID(0)], BG_PLTT_ID(i), PLTT_SIZE_4BPP);
    LoadPalette(&green, BG_PLTT_ID(PAL_FOOTER) + C_GREEN, sizeof(green));
}

void CB2_InitLearnMove(void)
{
    struct BoxPokemon *boxMon;
    u32 icon;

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

    sRelearner = AllocZeroed(sizeof(*sRelearner));
    boxMon = sRelearner->boxMon = GetSelectedBoxMonFromPcOrParty();
    sRelearner->mode = gRelearnMode;
    sRelearner->newSlot = MAX_MON_MOVES;
    if (sRelearner->mode == RELEARN_MODE_SCRIPT)
        gSpecialVar_Result = FALSE;
    // begin bij een bron waar iets te leren valt
    for (u32 i = 0; i < MOVE_RELEARNER_COUNT; i++)
    {
        u32 state = (gMoveRelearnerState + i) % MOVE_RELEARNER_COUNT;

        if (IsSourceUsable(state) && sRelearnTypes[state].hasMoveToRelearn(boxMon))
        {
            gMoveRelearnerState = state;
            break;
        }
    }
    BuildList();

    LoadPalettes();
    LoadMonIconPalettes();
    icon = CreateMonIcon(GetBoxMonData(boxMon, MON_DATA_SPECIES), SpriteCB_MonIcon, ICON_X, ICON_Y, 0, GetBoxMonData(boxMon, MON_DATA_PERSONALITY));
    gSprites[icon].oam.priority = 0;
    PutWindowTilemap(WIN);
    for (u32 row = 0; row < ROWS; row++)
        PutWindowRectTilemapOverridePalette(WIN, 0, ROW_Y(row) / 8, DISPLAY_TILE_WIDTH, 2, PAL_ROW(row));
    PutWindowRectTilemapOverridePalette(WIN, 0, FOOTER_Y / 8, DISPLAY_TILE_WIDTH, 5, PAL_FOOTER);
    DrawAll();
    CopyWindowToVram(WIN, COPYWIN_MAP);

    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    CreateTask(Task_Relearner, 0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB_Relearner);
    SetMainCallback2(CB2_Relearner);
}

static void Task_WaitForFadeOut(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        DestroyTask(taskId);
        SetMainCallback2(CB2_InitLearnMove);
        gFieldCallback = FieldCB_ContinueScriptHandleMusic;
    }
}

// Vanuit een script: de Pokémon staat in VAR_0x8004; VAR_RESULT wordt TRUE als hij iets leerde
void TeachMoveRelearnerMove(void)
{
    LockPlayerFieldControls();
    CreateTask(Task_WaitForFadeOut, 10);
    gRelearnMode = RELEARN_MODE_SCRIPT;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
}

// ---------- welke moves ----------

static bool32 IsTmAvailable(enum Item item)
{
    if (P_ENABLE_ALL_TM_MOVES)
        return TRUE;
    if (gRelearnMode == RELEARN_MODE_SCRIPT)
        return TRUE;
    return CheckBagHasItem(item, 1);
}

static u32 GetRelearnerLevelUpMoves(struct BoxPokemon *mon, u16 *moves)
{
    enum Species species = GetBoxMonData(mon, MON_DATA_SPECIES);
    u32 level = (P_ENABLE_ALL_LEVEL_UP_MOVES ? MAX_LEVEL : GetLevelFromBoxMonExp(mon));
    u32 numMoves = 0;
    do
    {
        const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(species);

        for (u32 i = 0; learnset[i].move != LEVEL_UP_MOVE_END; i++)
        {
            if (learnset[i].level > level)
                break;

            if (BoxMonKnowsMove(mon, learnset[i].move))
                continue;

            bool32 alreadyInList = FALSE;
            for (u32 j = 0; j < numMoves; j++)
            {
                if (learnset[i].move == moves[j])
                    alreadyInList = TRUE;
            }
            if (!alreadyInList)
                moves[numMoves++] = learnset[i].move;
        }

        species = (P_PRE_EVO_MOVES ? GetSpeciesPreEvolution(species) : SPECIES_NONE);
    } while (species != SPECIES_NONE);

    return numMoves;
}

static u32 GetRelearnerEggMoves(struct BoxPokemon *mon, u16 *moves)
{
    enum Species species = GetBoxMonData(mon, MON_DATA_SPECIES);
    u32 numMoves = 0;
    while (GetSpeciesPreEvolution(species) != SPECIES_NONE)
        species = GetSpeciesPreEvolution(species);

    const u16 *eggMoves = GetSpeciesEggMoves(species);

    if (eggMoves[0] == MOVE_UNAVAILABLE)
        return 0;

    for (u32 i = 0; eggMoves[i] != MOVE_UNAVAILABLE; i++)
    {
        if (!BoxMonKnowsMove(mon, eggMoves[i]))
            moves[numMoves++] = eggMoves[i];
    }

    return numMoves;
}

static u32 GetRelearnerTMMoves(struct BoxPokemon *mon, u16 *moves)
{
    enum Species species = GetBoxMonData(mon, MON_DATA_SPECIES);
    u32 numMoves = 0;

    for (u32 i = 0; i < NUM_ALL_MACHINES; i++)
    {
        enum Item item = GetTMHMItemId(i + 1);
        enum Move move = GetTMHMMoveId(i + 1);

        if (move == MOVE_NONE)
            continue;

        if (!IsTmAvailable(item))
            continue;

        if (!CanLearnTeachableMove(species, move))
            continue;

        if (!BoxMonKnowsMove(mon, move))
            moves[numMoves++] = move;
    }

    return numMoves;
}

static u32 GetRelearnerTutorMoves(struct BoxPokemon *mon, u16 *moves)
{
    enum Species species = GetBoxMonData(mon, MON_DATA_SPECIES);
    u32 numMoves = 0;

    for (u32 i = 0; gTutorMoves[i] != MOVE_UNAVAILABLE; i++)
    {
        enum Move move = gTutorMoves[i];

        if (!CanLearnTeachableMove(species, move))
            continue;

        if (!BoxMonKnowsMove(mon, move))
            moves[numMoves++] = move;
    }

    return numMoves;
}

void Special_HasMoveToRelearn(void)
{
    struct BoxPokemon *boxmon = GetSelectedBoxMonFromPcOrParty();
    if (HasMoveToRelearn(boxmon, gMoveRelearnerState))
        gSpecialVar_Result = TRUE;
    else
        gSpecialVar_Result = FALSE;
}

// Alleen voor het statusscherm
bool32 CanBoxMonRelearnMoves(struct BoxPokemon *boxMon, enum MoveRelearnerStates state)
{
    gRelearnMode = RELEARN_MODE_NONE; // kan nog op SCRIPT staan als er bij de NPC niets gekozen is
    if (!sRelearnTypes[state].isActive())
        return FALSE;
    if (GetBoxMonData(boxMon, MON_DATA_IS_EGG))
        return FALSE;
    return sRelearnTypes[state].hasMoveToRelearn(boxMon);
}

// Bij een move relearner in de wereld telt elke bron mee (je wisselt daar met L/R)
bool32 HasMoveToRelearn(struct BoxPokemon *boxMon, enum MoveRelearnerStates state)
{
    if (gRelearnMode != RELEARN_MODE_SCRIPT)
        return sRelearnTypes[state].hasMoveToRelearn(boxMon);
    for (u32 i = 0; i < MOVE_RELEARNER_COUNT; i++)
        if (sRelearnTypes[i].hasMoveToRelearn(boxMon))
            return TRUE;
    return FALSE;
}

static bool32 HasRelearnerLevelUpMoves(struct BoxPokemon *boxMon)
{
    enum Species species = GetBoxMonData(boxMon, MON_DATA_SPECIES);
    u32 level = (P_ENABLE_ALL_LEVEL_UP_MOVES == TRUE) ? MAX_LEVEL : GetLevelFromBoxMonExp(boxMon);

    do
    {
        const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(species);

        for (u32 i = 0; learnset[i].move != LEVEL_UP_MOVE_END; i++)
        {
            if (learnset[i].level > level)
                break;

            if (!BoxMonKnowsMove(boxMon, learnset[i].move))
                return TRUE;
        }

        species = (P_PRE_EVO_MOVES ? GetSpeciesPreEvolution(species) : SPECIES_NONE);

    } while (species != SPECIES_NONE);

    return FALSE;
}

static bool32 HasRelearnerEggMoves(struct BoxPokemon *boxMon)
{
    enum Species species = GetBoxMonData(boxMon, MON_DATA_SPECIES);
    while (GetSpeciesPreEvolution(species) != SPECIES_NONE)
        species = GetSpeciesPreEvolution(species);

    const u16 *eggMoves = GetSpeciesEggMoves(species);

    if (eggMoves[0] == MOVE_UNAVAILABLE)
        return FALSE;

    for (u32 i = 0; eggMoves[i] != MOVE_UNAVAILABLE; i++)
    {
        if (!BoxMonKnowsMove(boxMon, eggMoves[i]))
            return TRUE;
    }

    return FALSE;
}

static bool32 HasRelearnerTMMoves(struct BoxPokemon *boxMon)
{
    enum Species species = GetBoxMonData(boxMon, MON_DATA_SPECIES);
    for (u32 i = 0; i < NUM_ALL_MACHINES; i++)
    {
        enum Item item = GetTMHMItemId(i + 1);
        enum Move move = GetTMHMMoveId(i + 1);

        if (move == MOVE_NONE)
            continue;

        bool32 tmAvailable = IsTmAvailable(item);
        if (!tmAvailable)
            continue;

        if (!CanLearnTeachableMove(species, move))
            continue;

        if (!BoxMonKnowsMove(boxMon, move))
            return TRUE;
    }

    return FALSE;
}

static bool32 HasRelearnerTutorMoves(struct BoxPokemon *boxMon)
{
    enum Species species = GetBoxMonData(boxMon, MON_DATA_SPECIES);
    for (u32 i = 0; gTutorMoves[i] != MOVE_UNAVAILABLE; i++)
    {
        enum Move move = gTutorMoves[i];

        if (!CanLearnTeachableMove(species, move))
            continue;

        if (!BoxMonKnowsMove(boxMon, move))
            return TRUE;
    }

    return FALSE;
}

static bool32 IsLevelUpMoveRelearnerActive(void)
{
    return TRUE;
}

static bool32 IsEggMoveRelearnerActive(void)
{
    return (FlagGet(P_FLAG_EGG_MOVES) || P_ENABLE_MOVE_RELEARNERS);
}

static bool32 IsTMMoveRelearnerActive(void)
{
    return (P_TM_MOVES_RELEARNER || P_ENABLE_MOVE_RELEARNERS);
}

static bool32 IsTutorMoveRelearnerActive(void)
{
    return (FlagGet(P_FLAG_TUTOR_MOVES) || P_ENABLE_MOVE_RELEARNERS);
}
