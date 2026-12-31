#ifndef GUARD_GROUNDED_FORMS_H
#define GUARD_GROUNDED_FORMS_H

#include "rtc.h"

enum SieloSeason { SEASON_SPRING, SEASON_SUMMER, SEASON_AUTUMN, SEASON_WINTER };

// Project Grounded: vormen die van toeval of het seizoen afhangen.
enum Month GetSieloMonth(void);          // maand in Sielo: elke dag op de klok is een maand
enum SieloSeason GetSieloSeason(void);   // januari is zomer; elk seizoen duurt drie dagen
u32 GetRandomPatternForm(u32 species);   // Scatterbug/Spewpa/Vivillon: willekeurig patroon
u32 GetSeasonalForm(u32 species);        // Deerling/Sawsbuck: seizoen van Sielo
u32 GetWildEncounterForm(u32 species);   // beide toegepast op een wilde ontmoeting
void SeasonalFormUpdateParty(void);      // Deerling/Sawsbuck in het team volgen het seizoen (Gen 5)

#endif // GUARD_GROUNDED_FORMS_H
