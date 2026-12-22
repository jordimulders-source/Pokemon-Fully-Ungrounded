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

@ FU: animatie van Ice Breaker (signature Hitmonchan (regional)); onderdelen in src/battle_anim_fu_ice_breaker.c.
@ Zijn vuist, een gehakt blok ijs, vriest aan, haalt uit en slaat in op het doelwit; het blok barst en spat uiteen.
@ De grote sprites bewegen niet, alleen het doelwit schudt.
gBattleAnimMove_IceBreaker::
	createvisualtask AnimTask_FuIceBreakerLoadPal, 2
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 0, 7, RGB(3, 7, 16)
	delay 1
	playsewithpan SE_M_ICY_WIND, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuIceBreakerCube, 2
	delay 19
	playsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_ATTACKER
	delay 8
	@ de klap; het blok barst
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 12, 2, 4, RGB_WHITE
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 5, 0, 12, 1
	delay 8
	playsewithpan SE_M_BRICK_BREAK, SOUND_PAN_TARGET
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 7, 0, RGB(3, 7, 16)
	waitforvisualfinish
	end
