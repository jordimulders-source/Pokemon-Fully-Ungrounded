#ifndef GUARD_GYM_LONT_H
#define GUARD_GYM_LONT_H

extern const u8 Woestijndorp_Gym_EventScript_Kwijt[];

void SpawnCameraObject(void);   // field_specials.c
void RemoveCameraObject(void);
void LontTekenSpoor(u32 offset, s32 x, s32 y, u32 laag);
void LontLaden(void);
void LontHervat(void);
void LontVat(void);
void LontIetsVerbrand(void);
void LontZaalTerug(void);
void LontAansteken(void);

#endif // GUARD_GYM_LONT_H
