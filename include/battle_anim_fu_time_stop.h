#ifndef GUARD_BATTLE_ANIM_FU_TIME_STOP_H
#define GUARD_BATTLE_ANIM_FU_TIME_STOP_H

// FU: animatie van Time Stop (Grainglass-lijn) (src/battle_anim_fu_time_stop.c).
void AnimTask_FuTimeInit(u8 taskId);
void AnimTask_FuTimeClock(u8 taskId);
void AnimTask_FuTimeSand(u8 taskId);
void AnimTask_FuTimeSetState(u8 taskId);
void AnimTask_FuTimeGray(u8 taskId);
void AnimTask_FuTimeHit(u8 taskId);

#endif // GUARD_BATTLE_ANIM_FU_TIME_STOP_H
