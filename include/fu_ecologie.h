#ifndef GUARD_FU_ECOLOGIE_H
#define GUARD_FU_ECOLOGIE_H

#include "wild_encounter.h"

// Levend Sielo: rondtrekkers, seizoenen, dag en nacht. Alles volgt uit de klok; er staat niets in de save.
bool32 FuEco_AcceptSlot(u32 slot, enum WildPokemonArea area);
bool32 FuEco_PickGuest(enum WildPokemonArea area, u16 *species, u8 *level);
bool32 FuEco_IsHere(const struct WildPokemonHeader *header, enum WildPokemonArea area, enum Species species);
bool32 FuEco_IsGuest(const struct WildPokemonHeader *header, enum Species species);
u32 FuEco_GetPercent(u32 mapGroup, u32 mapNum, enum WildPokemonArea area, enum Species species);
u32 FuEco_GetWeather(u32 mapGroup, u32 mapNum, u32 weather);
void FuEco_GetWhenText(u8 *dst, enum Species species);
void FuEco_DebugAdvance(u32 hours);

#endif // GUARD_FU_ECOLOGIE_H
