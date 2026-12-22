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

@ FU: animatie van Ski Jump (signature Skinguin); onderdelen in src/battle_anim_fu_ski_jump.c.
@ Skinguin verdwijnt in een sneeuwwolk, een schans van sneeuw en ijs schuift in beeld, hij raast eraf, springt van de lip
@ en landt in een explosie van sneeuw op het doelwit. De grote sprites bewegen niet, alleen het doelwit schudt.
gBattleAnimMove_SkiJump::
	createvisualtask AnimTask_FuSkiLoadPal, 2
	delay 1
	simple_palette_blend selector=F_PAL_BG, delay=1, initial_blend_y=0, target_blend_y=8, color=RGB(3, 7, 16)
	playsewithpan SE_M_ICY_WIND, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuSkiPuff, 2, ANIM_ATTACKER, 14, 36
	delay 4
	invisible ANIM_ATTACKER
	createvisualtask AnimTask_FuSkiJump, 2
	delay 10
	@ de afdaling
	playsewithpan SE_M_SAND_ATTACK, SOUND_PAN_ATTACKER
	delay 26
	@ de sprong
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	delay 13
	@ de landing; de flits zet de achtergrond meteen weer op zijn gewone kleur
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuSkiPuff, 2, ANIM_TARGET, 20, 56
	createvisualtask AnimTask_FuFlash, 2, (F_PAL_BG | F_PAL_TARGET), 12, 2, 2, RGB_WHITE
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 4, 0, 10, 1
	delay 10
	createvisualtask AnimTask_FuSkiPuff, 2, ANIM_ATTACKER, 10, 30
	delay 3
	visible ANIM_ATTACKER
	waitforvisualfinish
	end
