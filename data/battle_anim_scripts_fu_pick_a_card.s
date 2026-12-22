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

@ FU: animatie van Pick a Card (signature Alakazam, regional); onderdelen in src/battle_anim_fu_pick_a_card.c.
@ De tijden horen bij de FUPC_*-waarden daar.
gBattleAnimMove_PickACard::
	simple_palette_blend selector=F_PAL_BG, delay=0, initial_blend_y=0, target_blend_y=9, color=RGB(6, 0, 8)
	createvisualtask AnimTask_FuPickACard, 2
	playsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_ATTACKER
	delay 18
	playsewithpan SE_CARD, SOUND_PAN_ATTACKER
	delay 12
	playsewithpan SE_CARD, SOUND_PAN_ATTACKER
	delay 24
	@ frame 54: de kaart draait om
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_ATTACKER
	delay 34
	@ frame 88: de kaart wordt geworpen
	playsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_ATTACKER
	delay 12
	@ frame 100: inslag
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 2, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 8, 1
	delay 10
	simple_palette_blend selector=F_PAL_BG, delay=0, initial_blend_y=9, target_blend_y=0, color=RGB(6, 0, 8)
	waitforvisualfinish
	end
