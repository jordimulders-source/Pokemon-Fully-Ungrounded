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

@ FU: animatie van Bicycle Kick (signature Hitmonlee (regional)); onderdelen in src/battle_anim_fu_bicycle_kick.c.
@ Hitmonlee blijft stilstaan (Jordi, 22 dec). Vlammen laaien om hem op, zijn schoppende been gaat naar het doelwit,
@ hangt even achterover en haalt om: de voet trekt een boog van vuur en komt op het doelwit neer.
gBattleAnimMove_BicycleKick::
	createvisualtask AnimTask_FuBicycleLoadPal, 2
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 0, 7, RGB(8, 1, 0)
	delay 1
	playsewithpan SE_M_FLAME_WHEEL, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuBicycleBurst, 2, ANIM_ATTACKER, 10, 28, FALSE
	delay 4
	createvisualtask AnimTask_FuBicycleKick, 2
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	delay 23
	@ de omhaal
	playsewithpan SE_M_FLAME_WHEEL2, SOUND_PAN_TARGET
	delay 8
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuBicycleBurst, 2, ANIM_TARGET, 15, 56, TRUE
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 12, 2, 4, RGB(31, 26, 14)
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 5, 0, 12, 1
	delay 10
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 7, 0, RGB(8, 1, 0)
	waitforvisualfinish
	end
