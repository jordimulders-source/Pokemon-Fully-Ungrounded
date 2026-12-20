#ifndef GUARD_BATTLE_ANIM_FU_C_H
#define GUARD_BATTLE_ANIM_FU_C_H

// FU: animaties van Orbital Strike, Docking en Event Horizon (src/battle_anim_fu_c.c).
extern const struct SpriteTemplate gFuOrbitalStrikeReticleSpriteTemplate;
extern const struct SpriteTemplate gFuOrbitalStrikeBeamSpriteTemplate;
extern const struct SpriteTemplate gFuDockingModuleSpriteTemplate;
extern const struct SpriteTemplate gFuEventHorizonHoleSpriteTemplate;
extern const struct SpriteTemplate gFuEventHorizonDiskSpriteTemplate;
extern const struct SpriteTemplate gFuEventHorizonSpiralSpriteTemplate;
void AnimTask_FuEventHorizonPull(u8 taskId);

#endif // GUARD_BATTLE_ANIM_FU_C_H
