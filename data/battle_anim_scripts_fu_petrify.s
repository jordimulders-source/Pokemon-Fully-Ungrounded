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


@ FU: animatie van Petrify (signature Claydol (regional)); onderdelen in src/battle_anim_fu_petrify.c.
@ De ogen van de gebruiker lichten op. Steen kruipt vanaf de voeten over het doelwit; de korst valt weg en er
@ staat een grijs beeld. Dan volgt de klap en komt de kleur terug.
gBattleAnimMove_Petrify::
	createvisualtask AnimTask_FuPetrifyInit, 2
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 0, 9, RGB_BLACK
	delay 6
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 10, 6, 1, RGB(31, 12, 6)
	createsprite gEyeSparkleSpriteTemplate, ANIM_ATTACKER, 0, -9, -8
	createsprite gEyeSparkleSpriteTemplate, ANIM_ATTACKER, 0, 9, -8
	delay 20
	@ steen kruipt omhoog
	createvisualtask AnimTask_FuTimeGray, 2, F_PAL_TARGET, 0, 16, 1, 0
	createvisualtask AnimTask_FuPetrifyCrust, 2, 3
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_TARGET
	delay 12
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_TARGET
	delay 12
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_TARGET
	delay 14
	@ de korst valt eraf: er staat een beeld
	createvisualtask AnimTask_FuPetrifyBurst, 2
	createvisualtask AnimTask_FuTimeGray, 2, F_PAL_TARGET, 16, 16, 1, 14
	playsewithpan SE_M_HARDEN, SOUND_PAN_TARGET
	delay 34
	@ de klap: het beeld barst en de kleur komt terug
	playsewithpan SE_ICE_CRACK, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 2, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_FuTimeGray, 2, F_PAL_TARGET, 16, 0, 1, 12
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 4, 0, 8, 1
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 9, 0, RGB_BLACK
	waitforvisualfinish
	end
