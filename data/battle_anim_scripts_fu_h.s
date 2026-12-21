#include "config/general.h"
#include "config/battle.h"
#include "constants/battle.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "constants/sound.h"
#include "constants/moves.h"
#include "constants/pokemon.h"
#include "constants/items.h"
	.include "asm/macros.inc"
	.include "asm/macros/battle_anim_script.inc"
	.include "constants/constants.inc"

	.section script_data, "aw", %progbits

@ FU: animatie van Herbal Gift (signature Curiqui). Curiqui laat uit het niets wortels en kruiden groeien,
@ de bloemen en bladeren dwarrelen als geschenk neer, daarna genezende bellen en glinsters op het doelwit.

gBattleAnimMove_HerbalGift::
	simple_palette_blend unused_subpriority_offset=0, selector=F_PAL_BG, delay=0, initial_blend_y=0, target_blend_y=6, color=RGB(13, 31, 12)
	delay 1
	create_ingrain_root_sprite ANIM_ATTACKER, 2, offset_x=16, offset_y=26, subpriority=-1, animation=2, duration=70
	playsewithpan SE_M_SCRATCH, SOUND_PAN_ATTACKER
	delay 4
	create_ingrain_root_sprite ANIM_ATTACKER, 2, offset_x=-32, offset_y=20, subpriority=1, animation=1, duration=66
	delay 4
	create_ingrain_root_sprite ANIM_ATTACKER, 2, offset_x=32, offset_y=22, subpriority=1, animation=0, duration=62
	delay 4
	create_ingrain_root_sprite ANIM_ATTACKER, 2, offset_x=-16, offset_y=25, subpriority=-1, animation=3, duration=58
	playsewithpan SE_M_PETAL_DANCE, SOUND_PAN_ATTACKER
	createsprite gFloralHealingFlowerTemplate, ANIM_ATTACKER, 2, 0, -20, 85, 60, 0
	createsprite gSweetScentPetalSpriteTemplate, ANIM_ATTACKER, 2, 70, 1, 64
	delay 2
	createsprite gFloralHealingWindLeavesTemplate, ANIM_ATTACKER, 2, 60, 0, 64
	delay 2
	createsprite gSweetScentPetalSpriteTemplate, ANIM_ATTACKER, 2, 80, 1, 64
	delay 3
	createsprite gFloralHealingFlowerTemplate, ANIM_ATTACKER, 2, 0, -10, 170, 60, 0
	createsprite gFloralHealingWindLeavesTemplate, ANIM_ATTACKER, 2, 90, 0, 64
	delay 2
	createsprite gSweetScentPetalSpriteTemplate, ANIM_ATTACKER, 2, 48, 0, 64
	delay 30
	playsewithpan SE_M_STAT_INCREASE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_StatusClearedEffect, 2, 1
	delay 16
	playsewithpan SE_M_ABSORB_2, SOUND_PAN_TARGET
	createsprite gGrantingStarsSpriteTemplate, ANIM_ATTACKER, 16, -15, 0, ANIM_TARGET, 0, 32, 40, 1
	delay 6
	createsprite gGrantingStarsSpriteTemplate, ANIM_ATTACKER, 16, 12, -5, ANIM_TARGET, 0, 32, 40, 1
	waitforvisualfinish
	simple_palette_blend unused_subpriority_offset=0, selector=F_PAL_BG, delay=0, initial_blend_y=6, target_blend_y=0, color=RGB(13, 31, 12)
	delay 1
	end

@ FU: animatie van Crown Flare (signature Sunperor). De kroon op zijn kop laait op als vuur en groeit
@ in drie golven (zijn Sp. Atk stijgt), daarna vliegen drie vuurballen naar het doelwit.
@ De sprite van de gebruiker blijft staan (alleen kleur), zie docs/lessen/CODE.md.

gBattleAnimMove_CrownFlare::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 0, 8, RGB(31, 18, 4)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 1, 0, 6, RGB(31, 24, 6)
	waitforvisualfinish
	loopsewithpan SE_M_SACRED_FIRE, SOUND_PAN_ATTACKER, 7, 3
	call CrownFlareWave1
	delay 8
	call CrownFlareWave2
	delay 8
	call CrownFlareWave3
	delay 10
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 1, 6, 0, RGB(31, 24, 6)
	loopsewithpan SE_M_EMBER, SOUND_PAN_ATTACKER, 5, 2
	createsprite gEmberSpriteTemplate, ANIM_TARGET, 2, 0, -20, -16, 24, 20, 1
	delay 4
	createsprite gEmberSpriteTemplate, ANIM_TARGET, 2, 0, -20, 0, 24, 20, 1
	delay 4
	createsprite gEmberSpriteTemplate, ANIM_TARGET, 2, 0, -20, 16, 24, 20, 1
	delay 16
	playsewithpan SE_M_FLAME_WHEEL, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 0, 2, 16, 1
	createsprite gEmberFlareSpriteTemplate, ANIM_TARGET, 2, -24, 24, 24, 24, 20, ANIM_TARGET, 1
	delay 4
	createsprite gEmberFlareSpriteTemplate, ANIM_TARGET, 2, -24, 24, 24, 24, 20, ANIM_TARGET, 1
	delay 4
	createsprite gEmberFlareSpriteTemplate, ANIM_TARGET, 2, -24, 24, 24, 24, 20, ANIM_TARGET, 1
	waitforvisualfinish
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 8, 0, RGB(31, 18, 4)
	waitforvisualfinish
	end

@ x, y (t.o.v. het midden van de gebruiker), levensduur, bewegingsframes, dx, dy
CrownFlareWave1:
	createsprite gFirePlumeSpriteTemplate, ANIM_ATTACKER, 66, -10, -22, 18, 5, -1, -1
	createsprite gFirePlumeSpriteTemplate, ANIM_ATTACKER, 66, 0, -26, 18, 5, 0, -1
	createsprite gFirePlumeSpriteTemplate, ANIM_ATTACKER, 66, 10, -22, 18, 5, 1, -1
	return

CrownFlareWave2:
	createsprite gFirePlumeSpriteTemplate, ANIM_ATTACKER, 66, -18, -20, 22, 7, -1, -1
	createsprite gFirePlumeSpriteTemplate, ANIM_ATTACKER, 66, -8, -26, 22, 7, 0, -2
	createsprite gFirePlumeSpriteTemplate, ANIM_ATTACKER, 66, 8, -26, 22, 7, 0, -2
	createsprite gFirePlumeSpriteTemplate, ANIM_ATTACKER, 66, 18, -20, 22, 7, 1, -1
	return

CrownFlareWave3:
	createsprite gFirePlumeSpriteTemplate, ANIM_ATTACKER, 66, -26, -18, 26, 9, -1, -1
	createsprite gFirePlumeSpriteTemplate, ANIM_ATTACKER, 66, -14, -26, 26, 9, -1, -2
	createsprite gFirePlumeSpriteTemplate, ANIM_ATTACKER, 66, 0, -30, 26, 9, 0, -2
	createsprite gFirePlumeSpriteTemplate, ANIM_ATTACKER, 66, 14, -26, 26, 9, 1, -2
	createsprite gFirePlumeSpriteTemplate, ANIM_ATTACKER, 66, 26, -18, 26, 9, 1, -1
	return
