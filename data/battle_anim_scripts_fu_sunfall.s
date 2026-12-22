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

@ FU: animatie van Sunfall (signature Kunturay); onderdelen in src/battle_anim_fu_sunfall.c.
@ Rook verduistert de lucht, de zon staat hoog boven het veld en stort dan brandend neer op het doelwit. Na de klap
@ slaan de vlammen uit de grond en dwarrelen er gloeiende veren omlaag.
gBattleAnimMove_Sunfall::
	createvisualtask AnimTask_FuSunfallSky, 2
	createvisualtask AnimTask_FuSunfallSun, 2
	playsewithpan SE_M_GUST, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 9, 10, 1, RGB(31, 18, 4)
	delay 30
	playsewithpan SE_M_MORNING_SUN, SOUND_PAN_MIDDLE
	delay 22
	playsewithpan SE_M_SACRED_FIRE2, SOUND_PAN_MIDDLE
	delay 20
	@ inslag (zelfde frame als FUSUN_HIT)
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 15, 3, 1, RGB(31, 28, 16)
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 13, 22, 1, RGB(31, 12, 2)
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 18, 1
	shake_mon_or_platform velocity=4, shake_timer=1, shake_duration=16, type=SHAKE_BG_Y
	createvisualtask AnimTask_FuSunfallFlames, 2, 14
	delay 14
	playsewithpan SE_M_FLAME_WHEEL2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuITintPal, 2, ANIM_TAG_WHITE_FEATHER, RGB(12, 3, 1), RGB(31, 13, 3), RGB(31, 27, 12)
	delay 8
	createsprite gFallingFeatherSpriteTemplate, ANIM_TARGET, 0, 0, -16, 64, 2, 256, 11304, 32, 1
	delay 6
	createsprite gFallingFeatherSpriteTemplate, ANIM_TARGET, 0, 0, -16, 0, 2, 256, 11304, 32, 1
	createsprite gFallingFeatherSpriteTemplate, ANIM_TARGET, 0, 0, -16, 192, 2, 256, 11304, 32, 1
	waitforvisualfinish
	stopsound
	end
