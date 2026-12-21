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

@ FU: animatie van Twin Blades (signature Kudoro); onderdelen in src/battle_anim_fu_twin_blades.c.
@ Zijn twee stalen hoorns als zwaarden: ze rijzen boven hem op, kruisen elkaar in een groet (gekletter,
@ vonken), vliegen naar weerszijden van het doelwit en houwen na elkaar schuin door hem heen (een X).
@ Beide battlers blijven op hun plek (docs/lessen/CODE.md); alleen het doelwit schudt kort.
gBattleAnimMove_TwinBlades::
	createvisualtask AnimTask_FuTwinLoadPal, 2
	delay 1
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 10, 4, 1, RGB(31, 27, 12)
	createvisualtask AnimTask_FuTwinBlades, 2, 9
	delay 31
	@ groet: de klingen kruisen
	playsewithpan SE_M_VICEGRIP, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuTwinClang, 2, 0, 8, 34
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 6, 1, 1, RGB_WHITE
	delay 9
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	delay 20
	@ eerste houw
	playsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuTwinClang, 2, 1, 6, 36
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 3, 0, 4, 1
	delay 9
	@ tweede houw: de X
	playsewithpan SE_M_CRABHAMMER, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuTwinClang, 2, 1, 12, 48
	createvisualtask AnimTask_FuFlash, 2, (F_PAL_BG | F_PAL_TARGET), 12, 2, 2, RGB_WHITE
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 4, 0, 8, 1
	waitforvisualfinish
	end
