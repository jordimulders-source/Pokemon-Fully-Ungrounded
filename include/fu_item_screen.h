#ifndef GUARD_FU_ITEM_SCREEN_H
#define GUARD_FU_ITEM_SCREEN_H

// Fully Ungrounded: wat de tas (fu_bag.c) en de winkel (shop.c) delen. Beide tekenen op venster 0,
// dat het hele beeld vult, met BG-palet 0 in deze volgorde.
enum { C_NAVY = 1, C_STRIPE, C_WHITE, C_DARK, C_LABEL, C_ACCENT, C_CELL, C_LINE, C_ACTIVE, C_RIM, C_SHADE, C_TYPE, C_RED = 15 };

#define FU_ITEM_WIN 0
#define FU_FOOTER_Y 118
#define FU_CELL_W 36
#define FU_CELL_X(col) (2 + (col) * 40)
#define FU_ICON_SIZE 0x120 // 3 bij 3 tegels

void FuItem_LoadPalette(const u8 *accent);
void FuItem_DrawCell(u32 x, u32 y, u32 h, bool32 active);
void FuItem_DrawFooterBox(void);
void FuItem_PrintLines(u32 font, u32 x, u32 color, const u8 *str);
void FuItem_PrintName(const u8 *name);
void FuItem_PrintMoveInfo(enum Item item);
void FuItem_Note(const u8 *str);
void FuItem_DrawQuantity(const u8 *name, s32 owned, u32 count, u32 total, u32 after, bool32 bp, const u8 *action);
u8 *FuItem_Number(u8 *dst, const u8 *label, u32 value);
u8 *FuItem_Price(u8 *dst, u32 amount, bool32 bp);
void FuItem_CopyIconToSprite(const u32 *icon, u32 objTile);

#endif // GUARD_FU_ITEM_SCREEN_H
