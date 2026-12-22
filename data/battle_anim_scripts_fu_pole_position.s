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

@ FU: animatie van Pole Position (signature Capykart); onderdelen in src/battle_anim_fu_pole_position.c.
@ De startlichten springen een voor een op rood en dan op groen; Capykart schiet weg, dwars door het doelwit het
@ beeld uit, en de finishvlag wappert. De grote sprites bewegen niet, alleen het doelwit schudt.
gBattleAnimMove_PolePosition::
	createvisualtask AnimTask_FuPoleLoadPal, 2
	delay 1
	createvisualtask AnimTask_FuPoleLights, 2
	delay 6
	playsewithpan SE_NOTE_C, SOUND_PAN_ATTACKER
	delay 9
	playsewithpan SE_NOTE_C, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_ShakeMon, 5, ANIM_ATTACKER, 1, 0, 16, 1
	delay 9
	playsewithpan SE_NOTE_C, SOUND_PAN_ATTACKER
	delay 9
	@ groen
	playsewithpan SE_NOTE_C_HIGH, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuPolePuff, 2, ANIM_ATTACKER, 8, 26
	delay 3
	invisible ANIM_ATTACKER
	playsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuPoleRace, 2
	delay 13
	@ dwars door het doelwit
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 2, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_FuFlash, 2, (F_PAL_BG | F_PAL_TARGET), 10, 2, 2, RGB_WHITE
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 5, 0, 10, 1
	createvisualtask AnimTask_FuPoleFlag, 2
	delay 26
	createvisualtask AnimTask_FuPolePuff, 2, ANIM_ATTACKER, 8, 22
	delay 3
	visible ANIM_ATTACKER
	waitforvisualfinish
	end
