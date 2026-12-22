#ifndef GUARD_FU_POKEDEX_H
#define GUARD_FU_POKEDEX_H

// Fully Ungrounded: Pokédex in de eigen stijl (lijst, info en stats). FALSE = het oude Emerald-scherm.
#define FU_POKEDEX TRUE

enum { FU_DEX_TAB_INFO, FU_DEX_TAB_STATS, FU_DEX_TAB_SCREENS }; // daarna AREA_SCREEN, CRY_SCREEN, ...
#define FU_DEX_TAB_COUNT (FU_DEX_TAB_SCREENS + SCREEN_COUNT)

bool32 FuDex_LoadList(u32 page);
u32 FuDex_ListInput(u32 selected);
u32 FuDex_JumpToEnd(u32 selected);
void FuDex_UpdateListPic(void);

void FuDex_ResetTabs(void);
void FuDex_DrawInfoScreen(enum Species species, u32 number, bool32 owned);
bool32 FuDex_HandleTabs(enum Species species, u32 number, bool32 owned);
s32 FuDex_SelectedScreen(void);
void FuDex_LeaveInfoScreen(void);
void FuDex_DrawCryScreen(enum Species species, u32 number, bool32 owned);
void FuDex_LoadCryPalettes(void);
void FuDex_DrawSizeScreen(enum Species species, u32 number, bool32 owned);
void FuDex_DrawAreaBars(enum Species species, bool32 unknown);

struct FuDexColors
{
    const u8 *name;
    const u8 *line;
    u32 slot, count;
    u32 seen, caught; // bit per slot
    bool32 up, down;
};
void FuDex_DrawColorsScreen(enum Species species, u32 number, bool32 owned, const struct FuDexColors *colors);
void FuDex_DrawCaughtMon(enum Species species, u32 number);

#endif // GUARD_FU_POKEDEX_H
