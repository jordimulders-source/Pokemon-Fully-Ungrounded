#ifndef GUARD_BATTLE_ANIM_FU_A_H
#define GUARD_BATTLE_ANIM_FU_A_H

// FU: animaties van Stardust, Shooting Star, Orbit en Pulsar (src/battle_anim_fu_a.c)
extern const struct SpriteTemplate gFuCosmicStarOnMonSpriteTemplate;
extern const struct SpriteTemplate gFuCometSpriteTemplate;
extern const struct SpriteTemplate gFuCosmicRingSpriteTemplate;
extern const struct SpriteTemplate gFuPulsarCoreSpriteTemplate;
extern const struct SpriteTemplate gFuPulseBoltSpriteTemplate;

void AnimTask_FuStardust(u8 taskId);
void AnimTask_FuShootingStarLaunch(u8 taskId);
void AnimTask_FuShootingStarReturn(u8 taskId);
void AnimTask_FuOrbit(u8 taskId);
void AnimTask_FuFlash(u8 taskId);

#endif // GUARD_BATTLE_ANIM_FU_A_H
