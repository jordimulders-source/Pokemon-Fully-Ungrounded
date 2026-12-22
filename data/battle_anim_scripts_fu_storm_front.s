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
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 4, 0, 6, RGB(4, 6, 11)
	playsewithpan SE_M_GUST, SOUND_PAN_TARGET
	delay 39
	@ frame 44: de wolkjes zijn samen, weerlicht
	playsewithpan SE_THUNDER2, SOUND_PAN_TARGET
	delay 15
	@ frame 60: de wolk stort neer
	playsewithpan SE_M_GUST2, SOUND_PAN_TARGET
	delay 6
	@ frame 68: inslag
	playsewithpan SE_THUNDER, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 2, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 5, 0, 14, 1
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 6, 0, RGB(4, 6, 11)
	waitforvisualfinish
	end
