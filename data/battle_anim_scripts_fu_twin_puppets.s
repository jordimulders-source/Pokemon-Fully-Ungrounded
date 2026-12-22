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

@ FU: animatie van Twin Puppets (signature Shuppetto); onderdelen in src/battle_anim_fu_twin_puppets.c.
@ Het script draait per klap: de eerste klap de ene mini-Shuppet, de tweede klap de andere van de andere kant.
gBattleAnimMove_TwinPuppets::
	simple_palette_blend selector=F_PAL_BG, delay=0, initial_blend_y=0, target_blend_y=9, color=RGB(5, 0, 9)
	createvisualtask AnimTask_FuTwinPuppet, 2
	playsewithpan SE_M_STRING_SHOT, SOUND_PAN_TARGET
	delay 18
	playsewithpan SE_M_TAIL_WHIP, SOUND_PAN_TARGET
	delay 10
	playsewithpan SE_M_TAIL_WHIP, SOUND_PAN_TARGET
	delay 17
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_TARGET
	delay 9
	@ frame 54: inslag
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 2, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 8, 1
	delay 10
	simple_palette_blend selector=F_PAL_BG, delay=0, initial_blend_y=9, target_blend_y=0, color=RGB(5, 0, 9)
	waitforvisualfinish
	end
