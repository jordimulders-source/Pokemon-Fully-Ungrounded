#include "global.h"
#include "fu_item_screen.h"
#include "fu_ui.h"
#include "item.h"
#include "move.h"
#include "party_menu.h"
#include "palette.h"
#include "string_util.h"
#include "text.h"
#include "window.h"
#include "constants/items.h"
#include "constants/rgb.h"

// Fully Ungrounded: gedeelde onderdelen van de tas en de winkel (raster met itemiconen, strook met uitleg).

#define WIN FU_ITEM_WIN
#define INFO_X 92 // rechterdeel van de strook

static const u8 sNavy[3] = {32, 36, 56};
static const u8 sStripe[3] = {38, 43, 67};
static const u8 sLabel[3] = {168, 176, 208};
static const u8 sCell[3] = {24, 27, 43};
static const u8 sRim[3] = {72, 80, 112};
static const u8 sRed[3] = {255, 136, 120};

void FuItem_LoadPalette(const u8 *accent)
{
    u16 pal[16] = {0};

    pal[C_NAVY] = FuMix(sNavy, 256, FALSE);
    pal[C_STRIPE] = FuMix(sStripe, 256, FALSE);
    pal[C_WHITE] = RGB_WHITE;
    pal[C_DARK] = RGB2(1, 1, 3);
    pal[C_LABEL] = FuMix(sLabel, 256, FALSE);
    pal[C_ACCENT] = FuMix(accent, 256, FALSE);
    pal[C_CELL] = FuMix(sCell, 256, FALSE);
    pal[C_LINE] = FuMix(accent, 64, TRUE);
    pal[C_ACTIVE] = FuMix(accent, 154, FALSE);
    pal[C_RIM] = FuMix(sRim, 256, FALSE);
    pal[C_SHADE] = FuMix(accent, 80, FALSE);
    pal[C_RED] = FuMix(sRed, 256, FALSE);
    LoadPalette(pal, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
}

void FuItem_DrawCell(u32 x, u32 y, u32 h, bool32 active)
{
    u32 rim = active ? C_WHITE : C_RIM;

    FuPx(WIN, rim, x + 1, y, FU_CELL_W - 2, h);
    FuPx(WIN, rim, x, y + 1, FU_CELL_W, h - 2);
    FuPx(WIN, active ? C_ACTIVE : C_CELL, x + 1, y + 1, FU_CELL_W - 2, h - 2);
}

void FuItem_DrawFooterBox(void)
{
    FuPx(WIN, C_LINE, 0, FU_FOOTER_Y - 1, DISPLAY_WIDTH, 1);
    FuPx(WIN, C_DARK, 0, FU_FOOTER_Y, DISPLAY_WIDTH, DISPLAY_HEIGHT - FU_FOOTER_Y);
}

// drukt regels af met 13 pixels ertussen, zodat er drie in de strook passen
void FuItem_PrintLines(u32 font, u32 x, u32 color, const u8 *str)
{
    u8 line[100];

    for (u32 y = FU_FOOTER_Y; y < DISPLAY_HEIGHT - 12; y += 13)
    {
        u32 n = 0;

        while (*str != EOS && *str != CHAR_NEWLINE && n < sizeof(line) - 1)
            line[n++] = *str++;
        line[n] = EOS;
        FuPrint(WIN, font, x, y, color, C_DARK, line);
        if (*str++ == EOS)
            return;
    }
}

void FuItem_PrintName(const u8 *name)
{
    FuPrint(WIN, GetFontIdToFit(name, FONT_NORMAL, 0, 78), 8, FU_FOOTER_Y, C_WHITE, C_SHADE, name);
}

u8 *FuItem_Number(u8 *dst, const u8 *label, u32 value)
{
    dst = StringCopy(dst, label);
    if (value == 0)
        return StringCopy(dst, COMPOUND_STRING("-"));
    return ConvertIntToDecimalStringN(dst, value, STR_CONV_MODE_LEFT_ALIGN, 3);
}

u8 *FuItem_Price(u8 *dst, u32 amount, bool32 bp)
{
    if (!bp)
        dst = StringCopy(dst, COMPOUND_STRING("¥"));
    dst = ConvertIntToDecimalStringN(dst, amount, STR_CONV_MODE_LEFT_ALIGN, 6);
    return bp ? StringCopy(dst, COMPOUND_STRING(" BP")) : dst;
}

// type, nummer, power, accuracy en PP van de move in een TM of HM
void FuItem_PrintMoveInfo(enum Item item)
{
    enum Move move = ItemIdToBattleMoveId(item);
    u32 power = GetMovePower(move), index = GetItemTMHMIndex(item);
    u8 text[40], *end;

    FuRim(WIN, 7, FU_FOOTER_Y + 15, FU_CHIP_W, 14, C_RIM);
    FuTypeChip(WIN, GetMoveType(move), 7, FU_FOOTER_Y + 15, 0, C_TYPE, C_WHITE, C_DARK);
    if (index > NUM_TECHNICAL_MACHINES)
        FuItem_Number(text, COMPOUND_STRING("HM"), index - NUM_TECHNICAL_MACHINES);
    else
        FuItem_Number(text, COMPOUND_STRING("TM"), index);
    FuPrint(WIN, FONT_SMALL_NARROWER, 65, FU_FOOTER_Y + 15, C_LABEL, C_DARK, text);
    end = FuItem_Number(text, COMPOUND_STRING("Pow "), power <= 1 ? 0 : power);
    end = FuItem_Number(end, COMPOUND_STRING(" Acc "), GetMoveAccuracy(move));
    FuItem_Number(end, COMPOUND_STRING(" PP "), GetMovePP(move));
    FuPrint(WIN, FONT_SMALL_NARROWER, 8, FU_FOOTER_Y + 28, C_LABEL, C_DARK, text);
}

// korte melding op de plek van de uitleg; blijft staan tot de cursor beweegt, dus geen wachttijd
void FuItem_Note(const u8 *str)
{
    FuPx(WIN, C_DARK, INFO_X, FU_FOOTER_Y, DISPLAY_WIDTH - INFO_X, DISPLAY_HEIGHT - FU_FOOTER_Y);
    FuItem_PrintLines(FONT_NORMAL, INFO_X, C_LINE, str);
    CopyWindowToVram(WIN, COPYWIN_GFX);
}

// kopen en verkopen: aantal met pijltjes, het totaal en wat er daarna in de portemonnee zit
void FuItem_DrawQuantity(const u8 *name, s32 owned, u32 count, u32 total, u32 after, bool32 bp, const u8 *action)
{
    u8 text[40];

    FuItem_DrawFooterBox();
    FuItem_PrintName(name);
    if (owned >= 0) // decoraties gaan niet in de tas
    {
        ConvertIntToDecimalStringN(StringCopy(text, COMPOUND_STRING("In bag ")), owned, STR_CONV_MODE_LEFT_ALIGN, 3);
        FuPrint(WIN, FONT_SMALL, 8, FU_FOOTER_Y + 15, C_LABEL, C_DARK, text);
    }

    for (u32 i = 0; i < 4; i++)
    {
        FuPx(WIN, C_WHITE, INFO_X + 17 - i, FU_FOOTER_Y + 3 + i, 2 + 2 * i, 1);
        FuPx(WIN, C_WHITE, INFO_X + 17 - i, FU_FOOTER_Y + 37 - i, 2 + 2 * i, 1);
    }
    FuButton(WIN, INFO_X, FU_FOOTER_Y + 10, FU_CELL_W, 20, C_ACCENT, C_ACTIVE, C_LINE, C_WHITE);
    ConvertIntToDecimalStringN(StringCopy(text, COMPOUND_STRING("x")), count, STR_CONV_MODE_LEFT_ALIGN, 3);
    FuPrint(WIN, FONT_NORMAL, INFO_X + (FU_CELL_W - GetStringWidth(FONT_NORMAL, text, 0)) / 2, FU_FOOTER_Y + 12, C_WHITE, C_SHADE, text);

    FuPrint(WIN, FONT_SMALL, INFO_X + 46, FU_FOOTER_Y + 1, C_LABEL, C_DARK, COMPOUND_STRING("Total"));
    FuItem_Price(text, total, bp);
    FuPrintRight(WIN, FONT_NORMAL, 234, FU_FOOTER_Y, C_WHITE, C_SHADE, text);
    FuPrint(WIN, FONT_SMALL, INFO_X + 46, FU_FOOTER_Y + 14, C_LABEL, C_DARK, COMPOUND_STRING("You'll have"));
    FuItem_Price(text, after, bp);
    FuPrintRight(WIN, FONT_SMALL, 234, FU_FOOTER_Y + 14, C_LABEL, C_DARK, text);
    FuPrintRight(WIN, FONT_SMALL, 234, FU_FOOTER_Y + 27, C_LINE, C_DARK, action);
    CopyWindowToVram(WIN, COPYWIN_GFX);
}

void FuItem_CopyIconToSprite(const u32 *icon, u32 objTile)
{
    for (u32 row = 0; row < 3; row++)
        CpuFastCopy(icon + row * 24, (void *)(OBJ_VRAM0 + (objTile + row * 4) * TILE_SIZE_4BPP), 0x60);
}
