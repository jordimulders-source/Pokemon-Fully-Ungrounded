#ifndef GUARD_BATTLE_ANIM_FU_GLITCH_CITY_H
#define GUARD_BATTLE_ANIM_FU_GLITCH_CITY_H

// FU: animatie van Glitch City (signature Malhydra) (src/battle_anim_fu_glitch_city.c).
void AnimTask_FuGCScan(u8 taskId);
void AnimTask_FuGCTear(u8 taskId);
void AnimTask_FuGCInfect(u8 taskId);
void AnimTask_FuGCCity(u8 taskId);
void AnimTask_FuGCTypeTable(u8 taskId);
void AnimTask_FuGCBlocks(u8 taskId);
void AnimTask_FuGCBgFlash(u8 taskId);
void AnimTask_FuGCRestore(u8 taskId);

// Zolang Glitch City duurt blijven er kapotte blokken in de gevechtsachtergrond staan (aangeroepen vanuit battle_bg.c).
void FuGlitch_CorruptBattleBg(void);

#endif // GUARD_BATTLE_ANIM_FU_GLITCH_CITY_H
