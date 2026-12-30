#ifndef GUARD_FU_ECOLOGIE_H
#define GUARD_FU_ECOLOGIE_H

#include "wild_encounter.h"

// Levend Sielo (proef, 30 dec): soorten worden schaars op een route die je leegvangt, zie src/fu_ecologie.c
#define FU_ECO_FULL     12  // zoveel jacht en de soort is van de route verdwenen
#define FU_ECO_AWAY     18  // stand vlak na het verdwijnen: eerst een paar dagen weg
#define FU_ECO_RARE      8  // laagste stand voor wie niet mag verdwijnen (een derde van de gewone kans)
#define FU_ECO_REST      3  // herstel per dag rust
#define FU_ECO_MIN_LEFT  6  // zoveel soorten blijven er altijd op een route
#define FU_ECO_KO        1
#define FU_ECO_CATCH     2

bool32 FuEco_IsSlotGone(const struct WildPokemon *wildMon, u32 slot);
bool32 FuEco_AcceptSlot(u32 slot);
void FuEco_Hunt(u32 mapGroup, u32 mapNum, enum Species species, u32 amount);
void FuEco_AfterWildBattle(void);
void FuEco_UpdateDay(void);
void FuEco_Rest(u32 days);
void FuEco_DebugEmptyNext(void);

#endif // GUARD_FU_ECOLOGIE_H
