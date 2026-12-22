#ifndef GUARD_FU_UI_H
#define GUARD_FU_UI_H

// kleur c (RGB 0-255) donkerder (deel van 256) of lichter mengen
u16 FuMix(const u8 *c, u32 times256, bool32 toWhite);
void FuPx(u32 win, u32 color, u32 x, u32 y, u32 w, u32 h);
void FuPrint(u32 win, u32 font, s32 x, s32 y, u32 fg, u32 shadow, const u8 *str);
u32 FuPrintRight(u32 win, u32 font, s32 right, s32 y, u32 fg, u32 shadow, const u8 *str);
void FuButton(u32 win, u32 x, u32 y, u32 w, u32 h, u32 base, u32 lower, u32 light, u32 edge);
void FuRim(u32 win, u32 x, u32 y, u32 w, u32 h, u32 color);

#define FU_HEADER_H 18
#define FU_CHIP_W 56
void FuStripes(u32 win, u32 c1, u32 c2, u32 left, u32 y0, u32 width, u32 h);
void FuHeader(u32 win, u32 color, u32 line, u32 white, u32 dark, const u8 *title);
const u8 *FuTypeColor(enum Type type);
void FuTypeButton(u32 win, enum Type type, u32 x, u32 y, u32 w, u32 h, u32 palNum, u32 color, u32 white, u32 dark);
void FuTypeChip(u32 win, enum Type type, u32 x, u32 y, u32 palNum, u32 color, u32 white, u32 dark);
void FuTypeSymbol(u32 win, enum Type type, u32 x, u32 y, u32 palNum, u32 color, u32 white, u32 dark);
const void *FuMenuFrameTiles(void);
void FuLoadMenuFrame(u32 bg, u32 tile, u32 framePal, u32 textPal, u16 accent);

#endif // GUARD_FU_UI_H
