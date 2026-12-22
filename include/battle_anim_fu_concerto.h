#ifndef GUARD_BATTLE_ANIM_FU_CONCERTO_H
#define GUARD_BATTLE_ANIM_FU_CONCERTO_H

// FU: animatie van Concerto (signature Krickestro) (src/battle_anim_fu_concerto.c).
void AnimTask_FuConcertoInit(u8 taskId);
void AnimTask_FuConcertoMusic(u8 taskId);
void AnimTask_FuConcertoMusicEnd(u8 taskId);
void AnimTask_FuConcertoPlayer(u8 taskId);
void AnimTask_FuConcertoLeave(u8 taskId);
void AnimTask_FuConcertoCrash(u8 taskId);
void AnimTask_FuConcertoBaton(u8 taskId);
void AnimTask_FuConcertoStaff(u8 taskId);
void AnimTask_FuConcertoNotes(u8 taskId);
void AnimTask_FuConcertoHit(u8 taskId);
void AnimTask_FuConcertoPetals(u8 taskId);

#endif // GUARD_BATTLE_ANIM_FU_CONCERTO_H
