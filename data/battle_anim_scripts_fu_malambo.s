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

@ FU: animatie van Malambo (signature Ludicolo, gaucho); onderdelen in src/battle_anim_fu_malambo.c.
@ Twee voeten stampen om en om voor de gebruiker, steeds sneller (geluid en stappen lopen gelijk in
@ AnimTask_FuMalamboDance); daarna komt een grote voet op het doelwit neer en barst de grond.
@ Alle battlers blijven op hun plek (docs/lessen/CODE.md).
gBattleAnimMove_Malambo::
	createvisualtask AnimTask_FuMalamboLoadPal, 2
	delay 1
	createvisualtask AnimTask_FuMalamboDance, 2
	delay 106
	createvisualtask AnimTask_FuMalamboFoot, 2
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_TARGET
	delay 12
	playsewithpan SE_M_EARTHQUAKE, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_ATTACKER, 2, x=0, y=8, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_FuMalamboCrack, 2
	createvisualtask AnimTask_HorizontalShake, 5, 5, 2, 12
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 14, 1
	waitforvisualfinish
	stopsound
	end
