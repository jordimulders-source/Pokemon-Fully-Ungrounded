#ifndef GUARD_FU_BAG_H
#define GUARD_FU_BAG_H

// Fully Ungrounded: tas als raster (keuze Tas 2). De spelregels staan in item_menu.c.
#define FU_BAG_COLS 6
#define FU_BAG_ROWS 3
#define FU_BAG_MESSAGE_WIDTH 172 // ruimte voor een vraag in de strook onderin, links van de keuzevakjes

enum { FU_BAG_MOVED, FU_BAG_NOTHING, FU_BAG_PREV_POCKET, FU_BAG_NEXT_POCKET };

void FuBag_LoadGraphics(void);
void FuBag_CreateSprites(void);
void FuBag_VBlank(void);
void FuBag_FixPosition(u32 pocket, u32 count);
void FuBag_Draw(void);
void FuBag_DrawFooter(bool32 description);
void FuBag_Message(const u8 *str);
void FuBag_SetGrabbed(s32 pos); // -1 = niets opgepakt
u32 FuBag_Input(bool32 canSwitchPocket);

#endif // GUARD_FU_BAG_H
