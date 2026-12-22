#include "global.h"
#include "fu_ui.h"
#include "menu.h"
#include "text.h"
#include "window.h"
#include "constants/rgb.h"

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
