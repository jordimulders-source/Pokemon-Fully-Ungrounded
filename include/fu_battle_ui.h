#ifndef GUARD_FU_BATTLE_UI_H
#define GUARD_FU_BATTLE_UI_H

// Fully Ungrounded: eigen gevechtsinterface (richting B, docs/concept/PRESENTATIE.md).
// Graphics, fonts en typekleuren komen uit tools/grounded/gevechtsinterface.py.

// TRUE = vet font op de gekleurde knoppen, FALSE = het gewone, dunne font.
#ifndef FU_BUTTON_FONT_BOLD
#define FU_BUTTON_FONT_BOLD FALSE
#endif

void FuUi_LoadWindowFrame(void);
bool32 FuUi_PutTextOnWindow(const u8 *text, u32 windowId);
void FuUi_SetInfoOpen(bool32 open);
bool32 FuUi_IsInfoOpen(void);
void FuUi_SetMoveSlot(u32 slot, enum Type type);
void FuUi_MoveButtonRim(u32 slot, bool32 selected);
void FuUi_ActionButtonRim(u32 action, bool32 selected);
bool32 FuUi_HandleActionDpad(u8 *cursor);
void FuUi_SetEffectiveness(const u8 *icon, u32 tone);
void FuUi_DrawMoveInfo(enum Type type, u32 category, u32 power, u32 pp, u32 maxPp);
void FuUi_RedrawMoveInfo(void);
void FuUi_DrawMoveDescription(const u8 *description, u32 accuracy);
void FuUi_ShowMoveDescription(void);
void FuUi_BeginBatch(void);
void FuUi_EndBatch(void);

enum { FU_EFF_NEUTRAL, FU_EFF_GOOD, FU_EFF_BAD };

#endif // GUARD_FU_BATTLE_UI_H
