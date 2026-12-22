#ifndef GUARD_FU_UI_H
#define GUARD_FU_UI_H

// kleur c (RGB 0-255) donkerder (deel van 256) of lichter mengen
u16 FuMix(const u8 *c, u32 times256, bool32 toWhite);
void FuPx(u32 win, u32 color, u32 x, u32 y, u32 w, u32 h);
void FuPrint(u32 win, u32 font, s32 x, s32 y, u32 fg, u32 shadow, const u8 *str);
u32 FuPrintRight(u32 win, u32 font, s32 right, s32 y, u32 fg, u32 shadow, const u8 *str);
void FuButton(u32 win, u32 x, u32 y, u32 w, u32 h, u32 base, u32 lower, u32 light, u32 edge);
void FuRim(u32 win, u32 x, u32 y, u32 w, u32 h, u32 color);

#endif // GUARD_FU_UI_H
