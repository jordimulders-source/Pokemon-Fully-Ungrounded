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


@ FU: animatie van Quicksilver (signature Poliwrath (regional)); onderdelen in src/battle_anim_fu_quicksilver.c.
@ Kwikdruppels schieten naar het doelwit, vloeien samen tot een vuist, en na de klap spat het kwik uiteen.
@ De grote sprites bewegen niet, alleen het doelwit schudt.
gBattleAnimMove_Quicksilver::
	createvisualtask AnimTask_FuQuickLoadPal, 2
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 0, 6, RGB_BLACK
	delay 1
	playsewithpan SE_M_BUBBLE3, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuQuickStream, 2
	delay 9
	createvisualtask AnimTask_FuQuickFist, 2
	delay 5
	playsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_TARGET
	delay 5
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 2, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 12, 2, 4, RGB(26, 27, 31)
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 4, 0, 8, 1
	delay 3
	createvisualtask AnimTask_FuQuickSplash, 2
	playsewithpan SE_M_DIVE, SOUND_PAN_TARGET
	delay 20
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 6, 0, RGB_BLACK
	waitforvisualfinish
	end
