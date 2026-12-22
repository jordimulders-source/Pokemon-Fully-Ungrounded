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

@ FU: animatie van Zenith (signature van Sunova); onderdelen in src/battle_anim_fu_zenith.c.
@ De zon komt op bij de gebruiker, klimt naar het hoogste punt recht boven het doelwit (de hemel gaat van nacht
@ via oranje naar fel wit) en laat daar zijn licht loodrecht neervallen.
gBattleAnimMove_Zenith::
	createvisualtask AnimTask_FuZenithInit, 2
	delay 1
	createvisualtask AnimTask_FuZenithSky, 2
	createvisualtask AnimTask_FuZenithSun, 2
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 9, 6, 1, RGB(31, 26, 9)
	playsewithpan SE_M_MORNING_SUN, SOUND_PAN_ATTACKER
	delay 46
	@ zenit
	createvisualtask AnimTask_FuZenithSetState, 2, 1
	playsewithpan SE_M_DETECT, SOUND_PAN_TARGET
	delay 10
	playsewithpan SE_M_HYPER_BEAM2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuZenithBeam, 2
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 8, 18, 1, RGB(31, 14, 2)
	createvisualtask AnimTask_FuZenithSparks, 2, 14
	delay 4
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 3, 0, 12, 1
	delay 28
	createvisualtask AnimTask_FuZenithSetState, 2, 2
	waitforvisualfinish
	end
