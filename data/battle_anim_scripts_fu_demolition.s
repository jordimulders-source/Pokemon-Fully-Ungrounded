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

@ FU: animatie van Demolition (signature Bibuilder); onderdelen in src/battle_anim_fu_demolition.c.
@ Zijn dam staat er zoals hij hem gebouwd heeft (1-3 lagen). Hij slaat hem kapot en de stammen vliegen
@ tollend op het doelwit, met het water erachteraan; bij een volle dam een hele vloedgolf.
@ Zonder dam: een stam en een plens water. Beide battlers blijven op hun plek (docs/lessen/CODE.md).
gBattleAnimMove_Demolition::
	createvisualtask AnimTask_FuDemolitionLayers, 2
	delay 1
	jumpreteq 1, FuDemolition_Dam1
	jumpreteq 2, FuDemolition_Dam2
	jumpreteq 3, FuDemolition_Dam3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 0, 11, -14, 6, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	delay 8
	call FuDemolition_Hit1
	delay 4
	call RisingWaterHitEffect
	waitforvisualfinish
	end

FuDemolition_Dam1:
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, -36, 20, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, -12, 20, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, 12, 20, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, 36, 20, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamBranchSpriteTemplate, ANIM_ATTACKER, 2, -20, 12, 0, 0, 1, 30, 2, 0
	call FuDemolition_Smash
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, -36, 20, -14, 6, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, -12, 20, 12, -8, 22, -36
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 12, 20, -4, -14, 22, -42
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 36, 20, 16, 8, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionBranchSpriteTemplate, ANIM_ATTACKER, 3, -20, 12, 0, 0, 22, -36
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	delay 8
	call FuDemolition_Hit1
	delay 4
	call FuDemolition_Hit2
	delay 4
	call RisingWaterHitEffect
	waitforvisualfinish
	end

FuDemolition_Dam2:
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, -36, 20, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, -12, 20, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, 12, 20, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, 36, 20, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamBranchSpriteTemplate, ANIM_ATTACKER, 2, -20, 12, 0, 0, 1, 30, 2, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, -24, 11, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, 0, 11, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, 24, 11, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamBranchSpriteTemplate, ANIM_ATTACKER, 2, 10, 3, 0, 0, 1, 30, 1, 0
	call FuDemolition_Smash
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, -24, 11, -14, 6, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 0, 11, 12, -8, 22, -36
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 24, 11, -4, -14, 22, -42
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionBranchSpriteTemplate, ANIM_ATTACKER, 3, 10, 3, 16, 8, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, -36, 20, -14, 6, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, -12, 20, 12, -8, 22, -36
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 12, 20, -4, -14, 22, -42
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 36, 20, 16, 8, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	call FuDemolition_Hit2
	createsprite gFuDemolitionBranchSpriteTemplate, ANIM_ATTACKER, 3, -20, 12, 0, 0, 22, -36
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	delay 8
	call FuDemolition_Hit1
	delay 4
	call FuDemolition_Hit2
	delay 4
	call FuDemolition_Hit3
	delay 4
	call RisingWaterHitEffect
	waitforvisualfinish
	end

FuDemolition_Dam3:
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, -36, 20, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, -12, 20, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, 12, 20, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, 36, 20, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamBranchSpriteTemplate, ANIM_ATTACKER, 2, -20, 12, 0, 0, 1, 30, 2, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, -24, 11, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, 0, 11, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, 24, 11, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamBranchSpriteTemplate, ANIM_ATTACKER, 2, 10, 3, 0, 0, 1, 30, 1, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, -36, 2, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, -12, 2, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, 12, 2, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamLogSpriteTemplate, ANIM_ATTACKER, 3, 36, 2, 0, 0, 1, 30, 0, 0
	createsprite gBeaverDamBranchSpriteTemplate, ANIM_ATTACKER, 2, -6, -6, 0, 0, 1, 30, 3, 0
	call FuDemolition_Smash
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, -36, 2, -14, 6, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, -12, 2, 12, -8, 22, -36
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 12, 2, -4, -14, 22, -42
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 36, 2, 16, 8, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionBranchSpriteTemplate, ANIM_ATTACKER, 3, -6, -6, 0, 0, 22, -36
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, -24, 11, -14, 6, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 0, 11, 12, -8, 22, -36
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 24, 11, -4, -14, 22, -42
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	call FuDemolition_Hit2
	createsprite gFuDemolitionBranchSpriteTemplate, ANIM_ATTACKER, 3, 10, 3, 16, 8, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, -36, 20, -14, 6, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, -12, 20, 12, -8, 22, -36
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	call FuDemolition_Hit3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 12, 20, -4, -14, 22, -42
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuDemolitionLogSpriteTemplate, ANIM_ATTACKER, 3, 36, 20, 16, 8, 22, -30
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	call FuDemolition_Hit1
	createsprite gFuDemolitionBranchSpriteTemplate, ANIM_ATTACKER, 3, -20, 12, 0, 0, 22, -36
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 3
	createvisualtask AnimTask_CreateSurfWave, 2, ANIM_SURF_PAL_SURF
	panse SE_M_SURF, SOUND_PAN_ATTACKER, SOUND_PAN_TARGET, +2, 0
	delay 8
	call FuDemolition_Hit1
	delay 5
	call FuDemolition_Hit2
	delay 5
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 4, 0, 16, 1
	waitforvisualfinish
	end

@ twee klappen op zijn eigen dam; na de tweede (frame 30) breekt hij
FuDemolition_Smash:
	delay 10
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	create_basic_hitsplat_sprite ANIM_ATTACKER, 2, x=-10, y=4, relative_to=ANIM_ATTACKER, animation=2
	createvisualtask AnimTask_ShakeMon, 2, ANIM_ATTACKER, 1, 0, 4, 1
	delay 14
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_ATTACKER
	create_basic_hitsplat_sprite ANIM_ATTACKER, 2, x=8, y=0, relative_to=ANIM_ATTACKER, animation=0
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 8, 1, 1, RGB_WHITE
	delay 6
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	return

FuDemolition_Hit1:
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_ATTACKER, 2, x=-10, y=4, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 3, 0, 3, 1
	createsprite gWoodHammerSmallSpriteTemplate, ANIM_TARGET, 2, -10, 4, 20, -24, 14, 1
	createsprite gWoodHammerSmallSpriteTemplate, ANIM_TARGET, 2, -10, 4, -20, -24, 14, 0
	return

FuDemolition_Hit2:
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_ATTACKER, 2, x=12, y=-6, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 3, 0, 3, 1
	createsprite gWoodHammerSmallSpriteTemplate, ANIM_TARGET, 2, 12, -6, 20, -24, 14, 1
	createsprite gWoodHammerSmallSpriteTemplate, ANIM_TARGET, 2, 12, -6, -20, -24, 14, 0
	return

FuDemolition_Hit3:
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_ATTACKER, 2, x=0, y=-12, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 3, 0, 3, 1
	createsprite gWoodHammerSmallSpriteTemplate, ANIM_TARGET, 2, 0, -12, 20, -24, 14, 1
	createsprite gWoodHammerSmallSpriteTemplate, ANIM_TARGET, 2, 0, -12, -20, -24, 14, 0
	return
