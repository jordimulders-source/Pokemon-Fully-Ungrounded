#ifndef GUARD_GYM_PLANETEN_H
#define GUARD_GYM_PLANETEN_H

void PlanetenHervat(void);                                              // special, MAP_SCRIPT_ON_RESUME
void Planeten_SpelerBeweegt(u32 actie);                                 // field_player_avatar.c: gewone stap op het plateau
bool32 Planeten_Bezig(void);                                            // TRUE zolang er iets beweegt waar de speler op meerijdt
bool32 Planeten_Stap(enum Direction richting, u16 newKeys, u16 heldKeys); // TRUE als de gym de invoer afhandelt

#endif // GUARD_GYM_PLANETEN_H
