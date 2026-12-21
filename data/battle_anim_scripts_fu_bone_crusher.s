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

@ FU: animatie van Bone Crusher (signature Alphyena); onderdelen in src/battle_anim_fu_bone_crusher.c.
@ Er verschijnt een bot voor het doelwit; de eerste beet laat het barsten, de tweede houdt vast en
@ breekt het doormidden (helften en splinters vliegen weg). Battlers blijven op hun plek.
gBattleAnimMove_BoneCrusher::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 0, 10, RGB_BLACK
	createvisualtask AnimTask_FuBoneAppear, 2
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	delay 18
	@ eerste beet: het bot barst
	createsprite gJawLockTeethTemplate, ANIM_TARGET, 5, -32, -32, 1, 819, 819, 10, 2
	createsprite gJawLockTeethTemplate, ANIM_TARGET, 5, 32, 32, 5, -819, -819, 10, 2
	delay 9
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuBoneState, 2, 1
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 2, 0, 5, 1
	delay 17
	@ tweede beet: vasthouden en doorbijten
	createsprite gJawLockTeethTemplate, ANIM_TARGET, 5, 32, -32, 7, -819, 819, 10, 10
	createsprite gJawLockTeethTemplate, ANIM_TARGET, 5, -32, 32, 3, 819, -819, 10, 10
	delay 9
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 1, 0, 6, 1
	delay 14
	playsewithpan SE_M_CRABHAMMER, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuBoneState, 2, 2
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 14, 2, 1, RGB(31, 12, 4)
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 4, 0, 9, 1
	delay 24
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 10, 0, RGB_BLACK
	waitforvisualfinish
	end
