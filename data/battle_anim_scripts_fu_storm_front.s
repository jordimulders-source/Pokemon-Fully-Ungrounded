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

@ FU: animatie van Storm Front (signature Altaria, regional); onderdelen in src/battle_anim_fu_storm_front.c.
@ De tijden horen bij de FUSF_*-waarden daar (elke regel kost ongeveer 1 frame extra).
gBattleAnimMove_StormFront::
	createvisualtask AnimTask_FuStormFront, 2
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 9, RGB(4, 6, 11)
	playsewithpan SE_M_GUST, SOUND_PAN_ATTACKER
	delay 46
	@ frame 50: weerlicht in de wolk
	playsewithpan SE_THUNDER2, 0
	delay 26
	@ frame 78: de wolk zakt en de valwind slaat neer
	playsewithpan SE_M_GUST2, SOUND_PAN_TARGET
	delay 16
	@ frame 96: inslag
	playsewithpan SE_THUNDER, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 2, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 14, 1
	createvisualtask AnimTask_CreateRaindrops, 2, 0, 2, 50
	delay 46
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 9, 0, RGB(4, 6, 11)
	waitforvisualfinish
	stopsound
	end
