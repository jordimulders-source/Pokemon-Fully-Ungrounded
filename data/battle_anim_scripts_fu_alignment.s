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

@ FU: animatie van Alignment (signature Regicosmo); onderdelen in src/battle_anim_fu_alignment.c.
@ Beurt 1: de zes hemellichamen draaien om de gebruiker en verdwijnen in de ruimte. Twee beurten later gaan ze een voor
@ een op een lijn naar het doelwit staan en schiet het licht door de hele rij.
gBattleAnimMove_Alignment::
	choosetwoturnanim AlignmentSetUp AlignmentHit
AlignmentSetUp:
	fadetobg BG_COSMIC
	waitbgfadeout
	waitbgfadein
	playsewithpan SE_M_COSMIC_POWER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuAlignRise, 2
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 8, 10, 1, RGB(20, 31, 30)
	delay 44
	loopsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER, 8, 3
	waitforvisualfinish
	goto AlignmentEnd
AlignmentHit:
	createvisualtask AnimTask_SetAnimTargetToBattlerTarget, 2
	fadetobg BG_COSMIC
	waitbgfadeout
	waitbgfadein
	createvisualtask AnimTask_FuAlignLine, 2
	delay 14
	playsewithpan SE_NOTE_C, SOUND_PAN_ATTACKER
	delay 9
	playsewithpan SE_NOTE_D, SOUND_PAN_ATTACKER
	delay 9
	playsewithpan SE_NOTE_E, SOUND_PAN_MIDDLE
	delay 9
	playsewithpan SE_NOTE_F, SOUND_PAN_MIDDLE
	delay 9
	playsewithpan SE_NOTE_G, SOUND_PAN_TARGET
	delay 9
	playsewithpan SE_NOTE_A, SOUND_PAN_TARGET
	delay 13
	@ op een lijn: het licht gaat erdoorheen
	playsewithpan SE_M_HYPER_BEAM2, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 8, 3, 1, RGB(20, 31, 30)
	call AlignmentLight
	call AlignmentLight
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 18, 1
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 13, 16, 1, RGB(24, 31, 31)
	createsprite gFuCosmicRingSpriteTemplate, ANIM_TARGET, 2, 0, 0, ANIM_TARGET, 0
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	call AlignmentLight
	createsprite gFuCosmicStarOnMonSpriteTemplate, ANIM_TARGET, 1, 0, 0, ANIM_TARGET, 0, 0
	call AlignmentLight
	createsprite gFuCosmicRingSpriteTemplate, ANIM_TARGET, 2, 0, 0, ANIM_TARGET, 0
	waitforvisualfinish
AlignmentEnd:
	restorebg
	waitbgfadeout
	waitbgfadein
	stopsound
	end
AlignmentLight:
	createsprite gFuPulseBoltSpriteTemplate, ANIM_TARGET, 1, 0, 0, 10, 0
	delay 1
	createsprite gFuPulseBoltSpriteTemplate, ANIM_TARGET, 1, 0, 0, 10, 0
	delay 1
	createsprite gFuPulseBoltSpriteTemplate, ANIM_TARGET, 1, 0, 0, 10, 0
	delay 1
	createsprite gFuPulseBoltSpriteTemplate, ANIM_TARGET, 1, 0, 0, 10, 0
	delay 1
	createsprite gFuPulseBoltSpriteTemplate, ANIM_TARGET, 1, 0, 0, 10, 0
	delay 1
	createsprite gFuPulseBoltSpriteTemplate, ANIM_TARGET, 1, 0, 0, 10, 0
	delay 1
	return
