#include "global.h"
#include "battle.h"
#include "battle_bg.h"
#include "battle_message.h"
#include "bg.h"
#include "fu_battle_ui.h"
#include "graphics.h"
#include "international_string_util.h"
#include "main.h"
#include "menu.h"
#include "palette.h"
#include "sound.h"
#include "string_util.h"
#include "strings.h"
#include "text.h"
#include "window.h"
#include "constants/battle.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "data/fu_battle_ui_types.h"

// Fully Ungrounded: de menustrook onderin het gevecht.
// Actiemenu: vier gekleurde knoppen naast elkaar in één venster (palet 14).
// Movemenu: vier knoppen in de kleur van het type (palet 10-13) met het typesymbool; L opent erboven een inforegel (palet 5)
// en het vak met accuracy en uitleg.

#define FONT_ACTION (FU_BUTTON_FONT_BOLD ? FONT_FU_BOLD : FONT_NORMAL)
#define FONT_MOVE   (FU_BUTTON_FONT_BOLD ? FONT_FU_BOLD_NARROW : FONT_NARROW)

#define PAL_MOVES  10
#define PAL_ACTION 14
#define PAL_TEXT   5

// palet van een moveknop
enum { M_NAVY = 1, M_WHITE, M_SHADOW, M_BASE, M_LOWER, M_LIGHT, M_EDGE, M_LINE, M_DARK };
// palet van het actiemenu: gedeeld navy, wit en donker, daarna drie tinten per knop
enum { A_NAVY = 1, A_WHITE, A_DARK, A_FIRST };
// palet 5 (graphics/battle_interface/text.pal)
enum { T_LINE = 5, T_LABEL, T_TYPE, T_GOOD, T_BAD, T_DARK, T_PP = 12, T_WHITE, T_NAVY, T_SHADOW };

static const u16 sFrameGfx[] = INCGFX_U16("graphics/battle_interface/fu_frame.png", ".4bpp");

static const u8 sNavy[3] = {32, 36, 56};

struct ActionButton
{
    u8 x, width;
    u8 color[3];
};

// op volgorde van gActionSelectionCursor: Battle, Bag, Pokémon, Run
static const struct ActionButton sActionButtons[4] =
{
    {4,   66, {208, 64, 64}},
    {140, 46, {216, 144, 48}},
    {73,  64, {64, 152, 88}},
    {189, 47, {72, 120, 200}},
};
static const u8 sActionOrder[4] = {0, 2, 1, 3}; // van links naar rechts

struct MoveInfoState
{
    const u8 *effIcon;
    u8 effTone;
    u8 type;
    u8 category;
    u8 power;
    u8 pp, maxPp;
};

static EWRAM_DATA struct MoveInfoState sInfo = {0};
static EWRAM_DATA bool8 sInfoOpen = FALSE;
static EWRAM_DATA u8 sSlotTypes[MAX_MON_MOVES] = {0};

// Bij het wisselen van indeling wordt alles eerst getekend en dan in één keer getoond, anders zie je de halve wissel.
static EWRAM_DATA bool8 sBatch = FALSE;
static EWRAM_DATA u32 sBatchWindows = 0;

static void ShowWindow(u32 win, u32 mode)
{
    if (sBatch)
        sBatchWindows |= 1 << win;
    else
        CopyWindowToVram(win, mode);
}

void FuUi_BeginBatch(void)
{
    sBatch = TRUE;
    sBatchWindows = 0;
}

void FuUi_EndBatch(void)
{
    sBatch = FALSE;
    for (u32 win = 0; win < 32; win++)
        if (sBatchWindows & (1 << win))
            CopyWindowToVram(win, COPYWIN_GFX);
    CopyBgTilemapBufferToVram(0);
}

static u16 Mix(const u8 *c, u32 times256, bool32 toWhite)
{
    u32 v[3];
    for (u32 i = 0; i < 3; i++)
        v[i] = (toWhite ? c[i] + (((255 - c[i]) * times256) >> 8) : (c[i] * times256) >> 8) >> 3;
    return RGB2(v[0], v[1], v[2]);
}

static void Px(u32 win, u32 color, u32 x, u32 y, u32 w, u32 h)
{
    FillWindowPixelRect(win, PIXEL_FILL(color), x, y, w, h);
}

static void Print(u32 win, u32 font, s32 x, s32 y, u32 fg, u32 shadow, const u8 *str)
{
    u8 color[3] = {0, fg, shadow};
    AddTextPrinterParameterized4(win, font, x, y, 0, 0, color, TEXT_SKIP_DRAW, str);
}

static u32 PrintRight(u32 win, u32 font, s32 right, s32 y, u32 fg, u32 shadow, const u8 *str)
{
    s32 x = right - GetStringWidth(font, str, 0);
    Print(win, font, x, y, fg, shadow, str);
    return x;
}

// afgeschuind vlak met rand, lichte bovenlijn en een donkerder onderste derde
static void Button(u32 win, u32 x, u32 y, u32 w, u32 h, u32 base, u32 lower, u32 light, u32 edge)
{
    Px(win, edge, x + 2, y, w - 4, h);
    Px(win, edge, x, y + 2, w, h - 4);
    Px(win, edge, x + 1, y + 1, w - 2, h - 2);
    Px(win, base, x + 1, y + 2, w - 2, h - 4);
    Px(win, light, x + 2, y + 1, w - 4, 1);
    Px(win, lower, x + 1, y + h - h / 3, w - 2, h / 3 - 2);
    Px(win, lower, x + 2, y + h - 2, w - 4, 1);
}

// lijn van één pixel om een knop
static void Rim(u32 win, u32 x, u32 y, u32 w, u32 h, u32 color)
{
    Px(win, color, x + 1, y - 1, w - 2, 1);
    Px(win, color, x + 1, y + h, w - 2, 1);
    Px(win, color, x - 1, y + 1, 1, h - 2);
    Px(win, color, x + w, y + 1, 1, h - 2);
    Px(win, color, x, y, 1, 1);
    Px(win, color, x + w - 1, y, 1, 1);
    Px(win, color, x, y + h - 1, 1, 1);
    Px(win, color, x + w - 1, y + h - 1, 1, 1);
}

void FuUi_LoadWindowFrame(void)
{
    LoadBgTiles(0, sFrameGfx, 9 * TILE_SIZE_4BPP, 0x12);
    LoadBgTiles(0, sFrameGfx, 9 * TILE_SIZE_4BPP, 0x22);
}

// ---------- actiemenu ----------

#define ACTION_Y 6
#define ACTION_H 22

static void DrawActionMenu(const u8 *const *labels)
{
    u16 pal[16] = {0};

    pal[A_NAVY] = Mix(sNavy, 256, FALSE);
    pal[A_WHITE] = RGB_WHITE;
    pal[A_DARK] = RGB2(1, 1, 3);
    FillWindowPixelBuffer(B_WIN_ACTION_MENU, PIXEL_FILL(A_NAVY));
    for (u32 i = 0; i < 4; i++)
    {
        const struct ActionButton *b = &sActionButtons[i];
        u32 c = A_FIRST + i * 3;
        u32 font = GetFontIdToFit(labels[i], FONT_ACTION, 0, b->width - 6);

        pal[c] = Mix(b->color, 256, FALSE);
        pal[c + 1] = Mix(b->color, 218, FALSE);
        pal[c + 2] = Mix(b->color, 100, TRUE);
        Button(B_WIN_ACTION_MENU, b->x, ACTION_Y, b->width, ACTION_H, c, c + 1, c + 2, A_DARK);
        Print(B_WIN_ACTION_MENU, font, b->x + (b->width - GetStringWidth(font, labels[i], 0) + 1) / 2, ACTION_Y + 3, A_WHITE, A_DARK, labels[i]);
    }
    LoadPalette(pal, BG_PLTT_ID(PAL_ACTION), PLTT_SIZE_4BPP);
    PutWindowTilemap(B_WIN_ACTION_MENU);
    ShowWindow(B_WIN_ACTION_MENU, COPYWIN_FULL);
}

void FuUi_ActionButtonRim(u32 action, bool32 selected)
{
    const struct ActionButton *b = &sActionButtons[action & 3];

    Rim(B_WIN_ACTION_MENU, b->x, ACTION_Y, b->width, ACTION_H, selected ? A_WHITE : A_NAVY);
    ShowWindow(B_WIN_ACTION_MENU, COPYWIN_GFX);
}

// De knoppen staan op één rij: links/rechts door de rij, omhoog/omlaag doet hetzelfde.
bool32 FuUi_HandleActionDpad(u8 *cursor)
{
    s32 pos, step;

    if (JOY_NEW(DPAD_LEFT | DPAD_UP))
        step = -1;
    else if (JOY_NEW(DPAD_RIGHT | DPAD_DOWN))
        step = 1;
    else
        return FALSE;

    for (pos = 0; pos < 3 && sActionOrder[pos] != *cursor; pos++)
        ;
    pos += step;
    if (pos >= 0 && pos < 4)
    {
        PlaySE(SE_RG_BALL_CLICK);
        FuUi_ActionButtonRim(*cursor, FALSE);
        *cursor = sActionOrder[pos];
        FuUi_ActionButtonRim(*cursor, TRUE);
    }
    return TRUE;
}

// ---------- vraag en inforegel ----------

static void ClearTopLine(u32 win)
{
    FillWindowPixelBuffer(win, PIXEL_FILL(T_NAVY));
    Px(win, T_DARK, 0, 0, DISPLAY_WIDTH, 1);
    Px(win, T_LINE, 0, 1, DISPLAY_WIDTH, 1);
}

static void DrawPrompt(const u8 *text)
{
    u8 line[100];
    u32 i;

    // alles op één regel
    for (i = 0; i < ARRAY_COUNT(line) - 1 && text[i] != EOS; i++)
        line[i] = (text[i] == CHAR_NEWLINE) ? CHAR_SPACE : text[i];
    line[i] = EOS;

    ClearTopLine(B_WIN_ACTION_PROMPT);
    Print(B_WIN_ACTION_PROMPT, GetFontIdToFit(line, FONT_NORMAL, 0, DISPLAY_WIDTH - 12), 8, 2, T_WHITE, T_SHADOW, line);
    PutWindowTilemap(B_WIN_ACTION_PROMPT);
    ShowWindow(B_WIN_ACTION_PROMPT, COPYWIN_FULL);
}

void FuUi_SetEffectiveness(const u8 *icon, u32 tone)
{
    sInfo.effIcon = icon;
    sInfo.effTone = tone;
}

void FuUi_DrawMoveInfo(enum Type type, u32 category, u32 power, u32 pp, u32 maxPp)
{
    sInfo.type = type;
    sInfo.category = category;
    sInfo.power = power;
    sInfo.pp = pp;
    sInfo.maxPp = maxPp;
    FuUi_RedrawMoveInfo();
}

// Tekent de inforegel, maar alleen als hij open staat (L).
void FuUi_RedrawMoveInfo(void)
{
    static const u8 *const sCategories[] =
    {
        [DAMAGE_CATEGORY_PHYSICAL] = COMPOUND_STRING("Physical"),
        [DAMAGE_CATEGORY_SPECIAL] = COMPOUND_STRING("Special"),
        [DAMAGE_CATEGORY_STATUS] = COMPOUND_STRING("Status"),
    };
    static const u8 sTones[] = {[FU_EFF_NEUTRAL] = T_WHITE, [FU_EFF_GOOD] = T_GOOD, [FU_EFF_BAD] = T_BAD};
    u8 text[12], *end;
    u32 win = B_WIN_PP;
    u16 color = Mix(sTypeColors[sInfo.type], 140, TRUE);

    if (!sInfoOpen)
        return;

    LoadPalette(&color, BG_PLTT_ID(PAL_TEXT) + T_TYPE, PLTT_SIZEOF(1));
    if (sInfo.pp == 0)
        color = RGB2(31, 14, 12);
    else if (sInfo.pp * 4 <= sInfo.maxPp && sInfo.maxPp > 1)
        color = RGB2(31, 20, 8);
    else if (sInfo.pp * 2 <= sInfo.maxPp && sInfo.maxPp > 1)
        color = RGB2(31, 27, 10);
    else
        color = RGB_WHITE;
    LoadPalette(&color, BG_PLTT_ID(PAL_TEXT) + T_PP, PLTT_SIZEOF(1));

    ClearTopLine(win);
    Print(win, FONT_SMALL, 6, 1, T_TYPE, T_SHADOW, gTypesInfo[sInfo.type].name);
    Print(win, FONT_SMALL, 50, 1, T_LABEL, T_SHADOW, sCategories[sInfo.category]);
    Print(win, FONT_SMALL, 102, 1, T_LABEL, T_SHADOW, COMPOUND_STRING("Power"));
    if (sInfo.power < 2)
        StringCopy(text, COMPOUND_STRING("-"));
    else
        ConvertIntToDecimalStringN(text, sInfo.power, STR_CONV_MODE_LEFT_ALIGN, 3);
    PrintRight(win, FONT_SMALL, 148, 1, T_WHITE, T_SHADOW, text);
    if (sInfo.effIcon != NULL)
        Print(win, FONT_NORMAL, 157, 1, sTones[sInfo.effTone], T_SHADOW, sInfo.effIcon);
    Print(win, FONT_SMALL, 180, 1, T_LABEL, T_SHADOW, COMPOUND_STRING("PP"));
    end = ConvertIntToDecimalStringN(text, sInfo.pp, STR_CONV_MODE_LEFT_ALIGN, 2);
    *end++ = CHAR_SLASH;
    ConvertIntToDecimalStringN(end, sInfo.maxPp, STR_CONV_MODE_LEFT_ALIGN, 2);
    PrintRight(win, FONT_SMALL, 234, 1, T_PP, T_SHADOW, text);
    PutWindowTilemap(win);
    ShowWindow(win, COPYWIN_FULL);
}

// Vak achter de L-knop: alleen wat niet al in de inforegel staat.
void FuUi_DrawMoveDescription(const u8 *description, u32 accuracy)
{
    u8 line[64], number[4];
    u32 win = B_WIN_MOVE_DESCRIPTION;
    u32 font = GetFontIdToFit(description, FONT_NORMAL, 0, WindowWidthPx(win) - 4);
    u32 y = 10;

    if (accuracy < 2)
        StringCopy(number, COMPOUND_STRING("-"));
    else
        ConvertIntToDecimalStringN(number, accuracy, STR_CONV_MODE_LEFT_ALIGN, 3);

    FillWindowPixelBuffer(win, PIXEL_FILL(T_NAVY));
    Print(win, FONT_SMALL, 2, 0, T_LABEL, T_SHADOW, COMPOUND_STRING("Accuracy"));
    Print(win, FONT_SMALL, 46, 0, T_WHITE, T_SHADOW, number);
    while (TRUE)
    {
        u32 i;
        for (i = 0; i < ARRAY_COUNT(line) - 1 && *description != EOS && *description != CHAR_NEWLINE; i++)
            line[i] = *description++;
        line[i] = EOS;
        Print(win, font, 2, y, T_WHITE, T_SHADOW, line);
        y += 14;
        if (*description != CHAR_NEWLINE)
            break;
        description++;
    }
}

// Los van het tekenen, zodat de rand pas verschijnt als de tekst klaar is.
void FuUi_ShowMoveDescription(void)
{
    PutWindowTilemap(B_WIN_MOVE_DESCRIPTION);
    ShowWindow(B_WIN_MOVE_DESCRIPTION, COPYWIN_FULL);
}

// ---------- moveknoppen ----------

// Dicht: twee rijen hoge knoppen over de hele strook. Open (L): inforegel met daaronder lagere knoppen.
#define MOVE_X(slot) (((slot) & 1) ? 2 : 4)
#define MOVE_Y(slot) (sInfoOpen ? 1 : ((slot) & 2) ? 2 : 5)
#define MOVE_W 114
#define MOVE_H (sInfoOpen ? 14 : 18)

void FuUi_SetInfoOpen(bool32 open)
{
    sInfoOpen = open;
    for (u32 slot = 0; slot < MAX_MON_MOVES; slot++)
    {
        // het venster is aangemaakt met drie rijen; daar passen beide indelingen in
        struct WindowTemplate *window = &gWindows[B_WIN_MOVE_NAME_1 + slot].window;
        window->height = open ? 2 : 3;
        window->tilemapTop = open ? 56 + (slot & 2) : 54 + (slot & 2) / 2 * 3;
    }
}

bool32 FuUi_IsInfoOpen(void)
{
    return sInfoOpen;
}

void FuUi_SetMoveSlot(u32 slot, enum Type type)
{
    sSlotTypes[slot] = type;
}

static void DrawMoveButton(u32 slot, const u8 *name)
{
    u32 win = B_WIN_MOVE_NAME_1 + slot;
    u32 x = MOVE_X(slot), y = MOVE_Y(slot), h = MOVE_H;
    u32 textY = y + (h - 14) / 2 - 1;
    u32 type = sSlotTypes[slot];
    const u8 *color = sTypeColors[type];
    u16 pal[16] = {0};
    // Z-move bekijken: alleen vak 1 is een knop, vak 3 is een kale regel uitleg
    bool32 plain = gBattleStruct->zmove.viewing && slot != 0;

    pal[M_NAVY] = Mix(sNavy, 256, FALSE);
    pal[M_WHITE] = RGB_WHITE;
    pal[M_SHADOW] = Mix(color, 110, FALSE);
    pal[M_BASE] = Mix(color, 256, FALSE);
    pal[M_LOWER] = Mix(color, 218, FALSE);
    pal[M_LIGHT] = Mix(color, 100, TRUE);
    pal[M_EDGE] = Mix(color, 128, FALSE);
    pal[M_LINE] = gPlttBufferUnfaded[BG_PLTT_ID(PAL_TEXT) + T_LINE];
    pal[M_DARK] = gPlttBufferUnfaded[BG_PLTT_ID(PAL_TEXT) + T_DARK];
    LoadPalette(pal, BG_PLTT_ID(PAL_MOVES + slot), PLTT_SIZE_4BPP);

    FillWindowPixelBuffer(win, PIXEL_FILL(M_NAVY));
    if (!sInfoOpen && slot < 2) // bovenrand van de strook
    {
        Px(win, M_DARK, 0, 0, DISPLAY_WIDTH / 2, 1);
        Px(win, M_LINE, 0, 1, DISPLAY_WIDTH / 2, 1);
    }
    if (plain)
    {
        Print(win, GetFontIdToFit(name, FONT_NARROW, 0, MOVE_W - 4), x + 4, textY, M_WHITE, M_SHADOW, name);
    }
    else if (name[0] != EOS && name[0] != CHAR_HYPHEN)
    {
        u32 boxY = y + (h - 12) / 2;

        Button(win, x, y, MOVE_W, h, M_BASE, M_LOWER, M_LIGHT, M_EDGE);
        Px(win, M_EDGE, x + 5, boxY, 10, 12);
        Px(win, M_EDGE, x + 4, boxY + 1, 12, 10);
        for (u32 j = 0; j < 8; j++)
            for (u32 i = 0; i < 8; i++)
                if (sTypeSymbols[type][j] & (1 << i))
                    Px(win, M_WHITE, x + 6 + i, boxY + 2 + j, 1, 1);
        Print(win, GetFontIdToFit(name, FONT_MOVE, 0, MOVE_W - 23), x + 20, textY, M_WHITE, M_SHADOW, name);
    }
    PutWindowTilemap(win);
    ShowWindow(win, COPYWIN_FULL);
}

void FuUi_MoveButtonRim(u32 slot, bool32 selected)
{
    u32 win;

    if (slot >= MAX_MON_MOVES)
        return;
    win = B_WIN_MOVE_NAME_1 + slot;
    Rim(win, MOVE_X(slot), MOVE_Y(slot), MOVE_W, MOVE_H, selected ? M_WHITE : M_NAVY);
    ShowWindow(win, COPYWIN_GFX);
}

// ---------- haakje in BattlePutTextOnWindow ----------

bool32 FuUi_PutTextOnWindow(const u8 *text, u32 windowId)
{
    static const u8 *const sBattleLabels[] = {COMPOUND_STRING("Battle"), COMPOUND_STRING("Bag"), COMPOUND_STRING("Pokémon"), COMPOUND_STRING("Run")};
    static const u8 *const sSafariLabels[] = {COMPOUND_STRING("Ball"), COMPOUND_STRING("Block"), COMPOUND_STRING("Go Near"), COMPOUND_STRING("Run")};

    switch (windowId)
    {
    case B_WIN_ACTION_MENU:
        DrawActionMenu((gBattleTypeFlags & BATTLE_TYPE_SAFARI) ? sSafariLabels : sBattleLabels);
        return TRUE;
    case B_WIN_ACTION_PROMPT:
        DrawPrompt(text);
        return TRUE;
    case B_WIN_MOVE_NAME_1 ... B_WIN_MOVE_NAME_4:
        DrawMoveButton(windowId - B_WIN_MOVE_NAME_1, text);
        return TRUE;
    }
    return FALSE;
}
