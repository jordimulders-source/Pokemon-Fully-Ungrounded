#ifndef GUARD_BATTLE_ANIM_FU_E_H
#define GUARD_BATTLE_ANIM_FU_E_H

// FU: animaties van Re-entry, Moonfall en Supernova (src/battle_anim_fu_e.c).
extern const struct SpriteTemplate gFuEDebrisSpriteTemplate;
extern const struct SpriteTemplate gFuEEmberSpriteTemplate;
extern const struct SpriteTemplate gFuEFirePlumeSpriteTemplate;
extern const struct SpriteTemplate gFuEDustSpriteTemplate;
extern const struct SpriteTemplate gFuESparkSpriteTemplate;
extern const struct SpriteTemplate gFuEStarSpriteTemplate;
extern const struct SpriteTemplate gFuECosmicRingSpriteTemplate;
extern const struct SpriteTemplate gFuEThinRingSpriteTemplate;
extern const struct SpriteTemplate gFuEMoonSpriteTemplate;
extern const struct SpriteTemplate gFuECosmicGlowSpriteTemplate;
extern const struct SpriteTemplate gFuEGlowSpriteTemplate;
void AnimTask_FuEBgDim(u8 taskId);
void AnimTask_FuEBgDimEnd(u8 taskId);
void AnimTask_FuEBurst(u8 taskId);
void AnimTask_FuEGroundDust(u8 taskId);
void AnimTask_FuESquash(u8 taskId);
void AnimTask_FuEReEntryLaunch(u8 taskId);
void AnimTask_FuEReEntryBurn(u8 taskId);
void AnimTask_FuEReEntryPlunge(u8 taskId);
void AnimTask_FuEBounceBack(u8 taskId);
void AnimTask_FuECoolDown(u8 taskId);
void AnimTask_FuEMoonfall(u8 taskId);
void AnimTask_FuEMoonfallEnd(u8 taskId);
void AnimTask_FuEStarSwell(u8 taskId);
void AnimTask_FuEStarCollapse(u8 taskId);
void AnimTask_FuEStarDash(u8 taskId);
void AnimTask_FuEStarSpent(u8 taskId);

#endif // GUARD_BATTLE_ANIM_FU_E_H
