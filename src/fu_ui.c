#include "global.h"
#include "fu_ui.h"
#include "bg.h"
#include "menu.h"
#include "palette.h"
#include "text.h"
#include "window.h"
#include "constants/rgb.h"
#include "battle_main.h"
#include "data.h"
#include "data/fu_battle_ui_types.h"

// Fully Ungrounded: gedeeld tekengereedschap van de eigen interface (gevecht, startmenu, ...).

u16 FuMix(const u8 *c, u32 times256, bool32 toWhite)
{
    u32 v[3];
    for (u32 i = 0; i < 3; i++)
        v[i] = (toWhite ? c[i] + (((255 - c[i]) * times256) >> 8) : (c[i] * times256) >> 8) >> 3;
    return RGB2(v[0], v[1], v[2]);
}

void FuPx(u32 win, u32 color, u32 x, u32 y, u32 w, u32 h)
{
    // zelfde als FillWindowPixelRect, maar per tegelrij van 8 pixels tegelijk (veel sneller)
    u32 stride = gWindows[win].window.width;
    u32 fill = color * 0x11111111;
    u32 right = min(x + w, stride * 8);
    u32 bottom = min(y + h, gWindows[win].window.height * 8);
    u32 first, last, maskFirst, maskLast;

    if (x >= right)
        return;
    first = x / 8;
    last = (right - 1) / 8;
    maskFirst = 0xFFFFFFFF << (x % 8 * 4);
    maskLast = 0xFFFFFFFF >> ((7 - (right - 1) % 8) * 4);
    if (first == last)
        maskFirst &= maskLast;
    for (; y < bottom; y++)
    {
        u32 *row = (u32 *)gWindows[win].tileData + (y / 8 * stride + first) * 8 + y % 8;

        *row = (*row & ~maskFirst) | (fill & maskFirst);
        if (first == last)
            continue;
        row += 8;
        for (u32 t = first + 1; t < last; t++, row += 8)
            *row = fill;
        *row = (*row & ~maskLast) | (fill & maskLast);
    }
}

void FuPrint(u32 win, u32 font, s32 x, s32 y, u32 fg, u32 shadow, const u8 *str)
{
    u8 color[3] = {0, fg, shadow};
    union TextColor saved = SaveTextColors(); // anders verkleurt een melding die nog loopt
    AddTextPrinterParameterized4(win, font, x, y, 0, 0, color, TEXT_SKIP_DRAW, str);
    RestoreTextColors(saved);
}

u32 FuPrintRight(u32 win, u32 font, s32 right, s32 y, u32 fg, u32 shadow, const u8 *str)
{
    s32 x = right - GetStringWidth(font, str, 0);
    FuPrint(win, font, x, y, fg, shadow, str);
    return x;
}

// afgeschuind vlak met rand, lichte bovenlijn en een donkerder onderste derde
void FuButton(u32 win, u32 x, u32 y, u32 w, u32 h, u32 base, u32 lower, u32 light, u32 edge)
{
    FuPx(win, edge, x + 2, y, w - 4, h);
    FuPx(win, edge, x, y + 2, w, h - 4);
    FuPx(win, edge, x + 1, y + 1, w - 2, h - 2);
    FuPx(win, base, x + 1, y + 2, w - 2, h - 4);
    FuPx(win, light, x + 2, y + 1, w - 4, 1);
    FuPx(win, lower, x + 1, y + h - h / 3, w - 2, h / 3 - 2);
    FuPx(win, lower, x + 2, y + h - 2, w - 4, 1);
}

// lijn van één pixel om een knop
void FuRim(u32 win, u32 x, u32 y, u32 w, u32 h, u32 color)
{
    FuPx(win, color, x + 1, y - 1, w - 2, 1);
    FuPx(win, color, x + 1, y + h, w - 2, 1);
    FuPx(win, color, x - 1, y + 1, 1, h - 2);
    FuPx(win, color, x + w, y + 1, 1, h - 2);
    FuPx(win, color, x, y, 1, 1);
    FuPx(win, color, x + w - 1, y, 1, 1);
    FuPx(win, color, x, y + h - 1, 1, 1);
    FuPx(win, color, x + w - 1, y + h - 1, 1, 1);
}

// Schuine banen, direct in de tegels van het venster; x en breedte in tegels.
void FuStripes(u32 win, u32 c1, u32 c2, u32 left, u32 y0, u32 width, u32 h)
{
    u32 stride = gWindows[win].window.width;
    u32 *tiles = (u32 *)gWindows[win].tileData;
    u32 rows[6] = {0}; // het patroon herhaalt om de 48 pixels en schuift per regel één pixel op

    for (u32 x = 0; x < 48; x++)
        rows[x / 8] |= ((x + y0) % 48 < 24 ? c1 : c2) << (x % 8 * 4);

    for (u32 y = y0; y < y0 + h; y++)
    {
        u32 *row = tiles + (y / 8 * stride + left) * 8 + y % 8;
        u32 t = left % 6, first = rows[0];

        for (u32 i = 0; i < width; i++, row += 8)
        {
            *row = rows[t];
            if (++t == 6)
                t = 0;
        }
        for (t = 0; t < 5; t++)
            rows[t] = (rows[t] >> 4) | (rows[t + 1] << 28);
        rows[5] = (rows[5] >> 4) | (first << 28);
    }
}

// Kop van een eigen scherm: donkere balk met de titel op een schuin gekleurd vlak.
void FuHeader(u32 win, u32 color, u32 line, u32 white, u32 dark, const u8 *title)
{
    u32 w = GetStringWidth(FONT_NORMAL, title, 0) + 34;

    FuPx(win, dark, 0, 0, DISPLAY_WIDTH, FU_HEADER_H - 1);
    for (u32 y = 0; y < FU_HEADER_H - 1; y++)
        FuPx(win, color, 0, y, w - y, 1);
    FuPx(win, line, 0, FU_HEADER_H - 1, DISPLAY_WIDTH, 1);
    FuPrint(win, FONT_NORMAL, 8, 1, white, dark, title);
}

const u8 *FuTypeColor(enum Type type)
{
    return sTypeColors[type];
}

static void DrawTypeSymbol(u32 win, enum Type type, u32 x, u32 y, u32 white)
{
    for (u32 j = 0; j < 8; j++)
        for (u32 i = 0; i < 8; i++)
            if (sTypeSymbols[type][j] & (1 << i))
                FuPx(win, white, x + i, y + j, 1, 1);
}

// Knop in de kleur van een type met het symbool links; gebruikt drie kleuren vanaf color in BG-palet pal.
void FuTypeButton(u32 win, enum Type type, u32 x, u32 y, u32 w, u32 h, u32 palNum, u32 color, u32 white, u32 dark)
{
    u16 pal[3];

    pal[0] = FuMix(sTypeColors[type], 256, FALSE);
    pal[1] = FuMix(sTypeColors[type], 218, FALSE);
    pal[2] = FuMix(sTypeColors[type], 100, TRUE);
    LoadPalette(pal, BG_PLTT_ID(palNum) + color, sizeof(pal));
    FuButton(win, x, y, w, h, color, color + 1, color + 2, dark);
    FuPx(win, dark, x + 2, y + 1, 11, h - 2);
    DrawTypeSymbol(win, type, x + 4, y + (h - 8) / 2, white);
}

// Typeblokje van FU_CHIP_W bij 14
void FuTypeChip(u32 win, enum Type type, u32 x, u32 y, u32 palNum, u32 color, u32 white, u32 dark)
{
    FuTypeButton(win, type, x, y, FU_CHIP_W, 14, palNum, color, white, dark);
    FuPrint(win, GetFontIdToFit(gTypesInfo[type].name, FONT_SMALL, 0, FU_CHIP_W - 19), x + 16, y, white, dark, gTypesInfo[type].name);
}

// Alleen het symbool op een blokje van 12 bij 12 in de kleur van het type
void FuTypeSymbol(u32 win, enum Type type, u32 x, u32 y, u32 palNum, u32 color, u32 white, u32 dark)
{
    u16 pal = FuMix(sTypeColors[type], 256, FALSE);

    LoadPalette(&pal, BG_PLTT_ID(palNum) + color, sizeof(pal));
    FuPx(win, dark, x + 1, y, 10, 12);
    FuPx(win, dark, x, y + 1, 12, 10);
    FuPx(win, color, x + 1, y + 1, 10, 10);
    DrawTypeSymbol(win, type, x + 2, y + 2, white);
}

// randtegels van de keuzevakjes: 1 = vulling, 2 = lichte lijn, 3 = donkere lijn
#define FRAME_SIDE(a, b, c, d, e, f, g, h) (a | (b << 4) | (c << 8) | (d << 12) | (e << 16) | (f << 20) | (g << 24) | ((u32)h << 28))
static const u32 sFrame_Gfx[9][8] =
{
    {0, 0, 0, FRAME_SIDE(0,0,0,0,0,3,3,3), FRAME_SIDE(0,0,0,0,3,2,2,2), FRAME_SIDE(0,0,0,3,2,1,1,1), FRAME_SIDE(0,0,0,3,2,1,1,1), FRAME_SIDE(0,0,0,3,2,1,1,1)},
    {0, 0, 0, 0x33333333, 0x22222222, 0x11111111, 0x11111111, 0x11111111},
    {0, 0, 0, FRAME_SIDE(3,3,3,0,0,0,0,0), FRAME_SIDE(2,2,2,3,0,0,0,0), FRAME_SIDE(1,1,1,2,3,0,0,0), FRAME_SIDE(1,1,1,2,3,0,0,0), FRAME_SIDE(1,1,1,2,3,0,0,0)},
    {[0 ... 7] = FRAME_SIDE(0,0,0,3,2,1,1,1)},
    {[0 ... 7] = 0x11111111},
    {[0 ... 7] = FRAME_SIDE(1,1,1,2,3,0,0,0)},
    {FRAME_SIDE(0,0,0,3,2,1,1,1), FRAME_SIDE(0,0,0,3,2,1,1,1), FRAME_SIDE(0,0,0,3,2,1,1,1), FRAME_SIDE(0,0,0,0,3,2,2,2), FRAME_SIDE(0,0,0,0,0,3,3,3), 0, 0, 0},
    {0x11111111, 0x11111111, 0x11111111, 0x22222222, 0x33333333, 0, 0, 0},
    {FRAME_SIDE(1,1,1,2,3,0,0,0), FRAME_SIDE(1,1,1,2,3,0,0,0), FRAME_SIDE(1,1,1,2,3,0,0,0), FRAME_SIDE(2,2,2,3,0,0,0,0), FRAME_SIDE(3,3,3,0,0,0,0,0), 0, 0, 0},
};

// dezelfde rand voor vensters die uit sprites bestaan (markeringen in de pc)
const void *FuMenuFrameTiles(void)
{
    return sFrame_Gfx;
}

// Donkere keuzevakjes en meldingen: negen randtegels vanaf tile, een randpalet en een tekstpalet
// met dezelfde kleurnummers als het gewone menu (1 = achtergrond, 2 = tekst, 3 = schaduw).
void FuLoadMenuFrame(u32 bg, u32 tile, u32 framePal, u32 textPal, u16 accent)
{
    static const u8 sNavy[3] = {32, 36, 56};
    u16 pal[4] = {0, FuMix(sNavy, 256, FALSE), RGB_WHITE, RGB2(1, 1, 3)};
    static const u16 sBlue[] = {RGB2(19, 25, 31), RGB2(1, 1, 3)};
    static const u16 sRed[] = {RGB2(31, 14, 12), RGB2(1, 1, 3)};

    LoadPalette(&gStandardMenuPalette, BG_PLTT_ID(textPal), PLTT_SIZE_4BPP);
    LoadPalette(pal, BG_PLTT_ID(textPal), sizeof(pal));
    LoadPalette(sRed, BG_PLTT_ID(textPal) + TEXT_COLOR_RED, sizeof(sRed));
    LoadPalette(sBlue, BG_PLTT_ID(textPal) + TEXT_COLOR_BLUE, sizeof(sBlue));
    pal[2] = accent;
    LoadPalette(pal, BG_PLTT_ID(framePal), sizeof(pal));
    LoadBgTiles(bg, sFrame_Gfx, sizeof(sFrame_Gfx), tile);
}
