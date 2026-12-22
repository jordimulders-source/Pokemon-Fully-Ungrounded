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

@ FU: animatie van Iron Talons (signature Harpiary); onderdelen in src/battle_anim_fu_iron_talons.c.
@ Vier stalen klauwnagels hangen even stil om het doelwit, grijpen toe en laten los. Zit het doelwit op de
@ helft van zijn HP of lager (dubbele kracht), dan knijpen ze nog een keer door. Battlers blijven op hun plek.
gBattleAnimMove_IronTalons::
	playsewithpan SE_M_HARDEN, SOUND_PAN_ATTACKER
	metallic_shine permanent=0
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 0, 8, RGB_BLACK
	waitforvisualfinish
	playsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuTalons, 2
	delay 20
	@ toegrijpen
	createvisualtask AnimTask_FuTalonState, 2, 1, 6
	playsewithpan SE_M_VICEGRIP, SOUND_PAN_TARGET
	delay 4
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 12, 2, 1, RGB_WHITE
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 3, 0, 8, 1
	delay 18
	createvisualtask AnimTask_FuTalonIsWeak, 2
	delay 1
	jumpargeq ARG_RET_ID, TRUE, IronTalonsCrush
IronTalonsRelease:
	createvisualtask AnimTask_FuTalonState, 2, 3, 0
	delay 12
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 8, 0, RGB_BLACK
	waitforvisualfinish
	end
IronTalonsCrush:
	createvisualtask AnimTask_FuTalonState, 2, 2, 14
	playsewithpan SE_M_CRABHAMMER, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 14, 2, 1, RGB(31, 6, 4)
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 5, 0, 10, 1
	delay 24
	goto IronTalonsRelease
