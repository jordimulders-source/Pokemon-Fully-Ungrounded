#ifndef GUARD_FU_ARRIVAL_H
#define GUARD_FU_ARRIVAL_H

bool32 FuArrival_StartSweepOut(void);
bool32 FuArrival_IsSweepingOut(void);
bool32 FuArrival_TryPlay(void);
void FuArrival_CoverLoading(void);
void FuArrival_TintFadeStart(void);
void FuArrival_StartSweepIn(void);
void FuArrival_FieldVBlank(void);
bool32 FuArrival_IsArriving(void);

#endif // GUARD_FU_ARRIVAL_H
