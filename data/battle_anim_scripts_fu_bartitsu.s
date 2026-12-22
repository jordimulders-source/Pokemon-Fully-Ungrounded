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

@ FU: animatie van Bartitsu (signature Mr. Prime); onderdelen in src/battle_anim_fu_bartitsu.c.
@ De wandelstok groet kaarsrecht en maakt een draai, haakt het doelwit en trekt hem uit balans (zijn eigen kracht),
@ keert om voor een stoot met de punt en een zwaai, en staat daarna weer netjes naast de gebruiker.
@ Beide battlers blijven op hun plek (docs/lessen/CODE.md); alleen het doelwit schudt kort.
gBattleAnimMove_Bartitsu::
	createvisualtask AnimTask_FuBartitsuLoadPal, 2
	delay 1
	createvisualtask AnimTask_FuBartitsuCane, 2
	delay 9
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	delay 23
	playsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_ATTACKER
	delay 12
	@ de haak grijpt en trekt
	playsewithpan SE_M_VICEGRIP, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 4, 0, 4, 1
	delay 8
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_TARGET
	delay 4
	@ stoot
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 2, x=-8, y=0, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 2, 0, 4, 1
	delay 12
	@ de zwaai
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 2, x=4, y=-4, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_FuBartitsuSparks, 2, 10, 46
	createvisualtask AnimTask_FuFlash, 2, (F_PAL_BG | F_PAL_TARGET), 12, 2, 2, RGB_WHITE
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 5, 0, 8, 1
	delay 25
	@ de stok tikt weer op de grond
	playsewithpan SE_M_HORN_ATTACK, SOUND_PAN_ATTACKER
	waitforvisualfinish
	end
