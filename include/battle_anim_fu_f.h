#ifndef GUARD_BATTLE_ANIM_FU_F_H
#define GUARD_BATTLE_ANIM_FU_F_H

// FU: animaties van Gravity Assist, Barycenter en Liftoff (src/battle_anim_fu_f.c).
extern const struct SpriteTemplate gFuOrbitRingSpriteTemplate;
extern const struct SpriteTemplate gFuBarycenterCoreSpriteTemplate;
extern const struct SpriteTemplate gFuBarycenterStarSpriteTemplate;
extern const struct SpriteTemplate gFuLaunchSmokeSpriteTemplate;
extern const struct SpriteTemplate gFuHoverRingSpriteTemplate;
void AnimTask_FuGravityAssistOrbit(u8 taskId);
void AnimTask_FuFReturn(u8 taskId);
void AnimTask_FuFDash(u8 taskId);
void AnimTask_FuBarycenterSpin(u8 taskId);
void AnimTask_FuBarycenterStream(u8 taskId);
void AnimTask_FuLiftoffRumble(u8 taskId);
void AnimTask_FuLiftoffIgnite(u8 taskId);
void AnimTask_FuLiftoffThrust(u8 taskId);
void AnimTask_FuLiftoffSparkles(u8 taskId);

#endif // GUARD_BATTLE_ANIM_FU_F_H
