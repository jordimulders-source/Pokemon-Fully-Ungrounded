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
	call CreateIngrainRoots
	playsewithpan SE_M_PETAL_DANCE, SOUND_PAN_ATTACKER
	monbg ANIM_ATTACKER
	call FloralHealingSpores
	waitforvisualfinish
	clearmonbg ANIM_ATTACKER
	delay 1
	call CreateIngrainOrbs
	waitforvisualfinish
	playsewithpan SE_M_STAT_INCREASE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_StatusClearedEffect, 2, 1
	waitforvisualfinish
	playsewithpan SE_M_ABSORB_2, SOUND_PAN_TARGET
	createsprite gGrantingStarsSpriteTemplate, ANIM_ATTACKER, 16, -15, 0, ANIM_TARGET, 0, 32, 60, 1
	delay 8
	createsprite gGrantingStarsSpriteTemplate, ANIM_ATTACKER, 16, 12, -5, ANIM_TARGET, 0, 32, 60, 1
	waitforvisualfinish
	simple_palette_blend unused_subpriority_offset=0, selector=F_PAL_BG, delay=0, initial_blend_y=6, target_blend_y=0, color=RGB(13, 31, 12)
	delay 1
	end
