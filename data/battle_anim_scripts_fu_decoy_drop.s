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

@ FU: animatie van Decoy Drop (signature Guarangle); onderdelen in src/battle_anim_fu_decoy_drop.c.
@ Guarangle laat vijf overrijpe vruchten los; ze stuiteren, openen een voor een hun oog en staren het
@ doelwit aan. Vier springen op het doelwit af en spatten open, de vijfde blijft als lokaas liggen,
@ knippert nog een keer en is weg (daarna wisselt Guarangle zelf). Battlers blijven op hun plek.
gBattleAnimMove_DecoyDrop::
	createvisualtask AnimTask_FuKLoadPal, 2
	delay 1
	createvisualtask AnimTask_ShakeMon, 5, ANIM_ATTACKER, 1, 0, 6, 1
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuKFruit, 2, -22, 40, 72, -10, -4, FALSE
	delay 5
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuKFruit, 2, 30, 38, 75, 12, 6, FALSE
	delay 5
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuKFruit, 2, -6, 36, 78, 8, -12, FALSE
	delay 5
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuKFruit, 2, 14, 34, 81, -4, 4, FALSE
	delay 5
	createvisualtask AnimTask_FuKFruit, 2, 3, 32, 126, 0, 0, TRUE
	delay 14
	@ de ogen gaan open
	simple_palette_blend selector=F_PAL_BG, delay=1, initial_blend_y=0, target_blend_y=7, color=RGB_BLACK
	delay 6
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	delay 32
	@ de sprongen: frame 72, 80, 88, 96; inslag 16 later
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	delay 8
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	delay 8
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 2, 0, 18, 1
	playsewithpan SE_M_BUBBLE3, SOUND_PAN_TARGET
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	delay 8
	playsewithpan SE_M_VITAL_THROW2, SOUND_PAN_TARGET
	delay 8
	playsewithpan SE_M_VITAL_THROW2, SOUND_PAN_TARGET
	delay 8
	playsewithpan SE_M_VITAL_THROW2, SOUND_PAN_TARGET
	delay 6
	simple_palette_blend selector=F_PAL_BG, delay=1, initial_blend_y=7, target_blend_y=0, color=RGB_BLACK
	waitforvisualfinish
	end
