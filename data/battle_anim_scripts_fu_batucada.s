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

@ FU: animatie van Batucada (signature Hitmongroove); onderdelen in src/battle_anim_fu_batucada.c.
@ Drie trommels vallen voor de gebruiker neer en spelen een sambaritme (geluid en slagen lopen gelijk in
@ AnimTask_FuBatucadaBand); muzieknoten vliegen naar de tegenstanders. Bij de slotslag barst de grond onder hen open.
@ Alle battlers blijven op hun plek (docs/lessen/CODE.md).
gBattleAnimMove_Batucada::
	createvisualtask AnimTask_FuBatucadaLoadPal, 2
	delay 1
	createvisualtask AnimTask_FuBatucadaBand, 2
	delay 24
	createvisualtask AnimTask_FuBatucadaConfetti, 2, 17, 5
	delay 100
	@ slotslag
	playsewithpan SE_M_EARTHQUAKE, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuBatucadaCrack, 2
	createvisualtask AnimTask_HorizontalShake, 5, 5, 2, 12
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 14, 1
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_DEF_PARTNER, 3, 0, 14, 1
	waitforvisualfinish
	stopsound
	end
