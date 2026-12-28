#ifndef GUARD_FU_EVOLUTION_LIGHT_H
#define GUARD_FU_EVOLUTION_LIGHT_H

// De evolutie speelt in het landschap waar je bent (docs/concept/PRESENTATIE.md)
#define EVO_BG_X       56 // schuift het platform van de tegenstander naar het midden van het scherm
#define EVO_BG_PALS    0x809C // achtergrondpaletten 2, 3, 4, 7 en 15 (zie fu_battle_bg.c)
#define EVO_DIM        11
#define EVO_DIM_COLOR  RGB(3, 2, 7)

void FuEvoLight_SavePalette(void);
void FuEvoLight_DimLandscape(void);
void FuEvoLight_UpdateLandscape(void);
void FuEvoLight_RestorePalette(void);
void FuEvoLight_KeepDimmed(void);
void FuEvoLight_Start(enum Species species);
void FuEvoLight_Stop(void);
s32 FuEvoLight_GetMonY(enum Species species);

#endif // GUARD_FU_EVOLUTION_LIGHT_H
