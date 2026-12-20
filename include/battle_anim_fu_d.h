#ifndef GUARD_BATTLE_ANIM_FU_D_H
#define GUARD_BATTLE_ANIM_FU_D_H

// FU: animaties van Totality, Crimson Moon en Hero Dive (src/battle_anim_fu_d.c).
extern const struct SpriteTemplate gFuTotalityEclipseSpriteTemplate;
extern const struct SpriteTemplate gFuCrimsonMoonSpriteTemplate;
extern const struct SpriteTemplate gFuCrimsonMoonRingSpriteTemplate;
extern const struct SpriteTemplate gFuCrimsonBeamSpriteTemplate;
extern const struct SpriteTemplate gFuHeroDiveTwinkleSpriteTemplate;
extern const struct SpriteTemplate gFuHeroLockOnSpriteTemplate;
extern const struct SpriteTemplate gFuHeroBurstStarSpriteTemplate;
extern const struct SpriteTemplate gFuHeroBurstSparkleSpriteTemplate;
void AnimTask_FuCrimsonBeams(u8 taskId);
void AnimTask_FuHeroDiveRise(u8 taskId);
void AnimTask_FuHeroDiveDive(u8 taskId);
void AnimTask_FuHeroDiveReturn(u8 taskId);
void AnimTask_FuHeroDiveSquash(u8 taskId);
void AnimTask_FuHeroSpaceSlide(u8 taskId);

#endif // GUARD_BATTLE_ANIM_FU_D_H
