#include "global.h"
#include "fu_ui.h"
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
    AddTextPrinterParameterized4(win, font, x, y, 0, 0, color, TEXT_SKIP_DRAW, str);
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

// Typeblokje van FU_CHIP_W bij 14; gebruikt drie kleuren vanaf color in BG-palet pal.
void FuTypeChip(u32 win, enum Type type, u32 x, u32 y, u32 palNum, u32 color, u32 white, u32 dark)
{
    u16 pal[3];

    pal[0] = FuMix(sTypeColors[type], 256, FALSE);
    pal[1] = FuMix(sTypeColors[type], 218, FALSE);
    pal[2] = FuMix(sTypeColors[type], 100, TRUE);
    LoadPalette(pal, BG_PLTT_ID(palNum) + color, sizeof(pal));
    FuButton(win, x, y, FU_CHIP_W, 14, color, color + 1, color + 2, dark);
    FuPx(win, dark, x + 2, y + 1, 11, 12);
    for (u32 j = 0; j < 8; j++)
        for (u32 i = 0; i < 8; i++)
            if (sTypeSymbols[type][j] & (1 << i))
                FuPx(win, white, x + 4 + i, y + 3 + j, 1, 1);
    FuPrint(win, GetFontIdToFit(gTypesInfo[type].name, FONT_SMALL, 0, FU_CHIP_W - 19), x + 16, y, white, dark, gTypesInfo[type].name);
}
