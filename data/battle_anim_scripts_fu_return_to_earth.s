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

@ FU: animatie van Return to Earth (signature Mamallpa). De aarde beeft en splijt onder het doelwit, zijn leven zakt
@ weg en stroomt terug naar haar, en op dezelfde plek bloeit alles weer op.
gBattleAnimMove_ReturnToEarth::
	playsewithpan SE_M_EARTHQUAKE, SOUND_PAN_MIDDLE
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 10, 18, 1, RGB(31, 24, 10)
	createvisualtask AnimTask_FuITintPal, 2, ANIM_TAG_ORBS, RGB(8, 16, 3), RGB(24, 28, 8), RGB(31, 31, 22)
	createvisualtask AnimTask_HorizontalShake, 5, MAX_BATTLERS_COUNT, 6, 30
	delay 6
	call ReturnDirt
	@ de grond splijt open
	fadetobg BG_FISSURE
	waitbgfadeout
	createvisualtask AnimTask_PositionFissureBgOnBattler, 5, ANIM_TARGET, 5, -1
	waitbgfadein
	playsewithpan SE_M_EARTHQUAKE, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 26, 1
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 12, 26, 1, RGB(18, 11, 4)
	call ReturnDirt
	create_basic_hitsplat_sprite ANIM_ATTACKER, 2, x=0, y=6, relative_to=ANIM_TARGET, animation=0
	delay 8
	@ het leven keert naar haar terug
	call ReturnLife
	call ReturnLife
	call ReturnLife
	call ReturnLife
	delay 10
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 11, 14, 1, RGB(20, 31, 10)
	waitforvisualfinish
	@ en alles bloeit weer op
	fadetobg BG_BLOOM_DOOM
	waitbgfadeout
	setarg 7, -1
	waitbgfadein
	playsewithpan SE_M_PETAL_DANCE, SOUND_PAN_MIDDLE
	createsprite gFloralHealingFlowerTemplate, ANIM_TARGET, 2, 0, -20, 85, 60, 0
	createsprite gFloralHealingFlowerTemplate, ANIM_TARGET, 2, 0, -10, 170, 60, 0
	createsprite gFloralHealingFlowerTemplate, ANIM_TARGET, 2, 0, -15, 0, 60, 0
	call ReturnBloom
	call ReturnBloom
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 9, 16, 1, RGB(31, 28, 18)
	waitforvisualfinish
	restorebg
	waitbgfadeout
	waitbgfadein
	stopsound
	end
ReturnDirt:
	createsprite gDirtPlumeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 12, -48, -16, 24
	createsprite gDirtPlumeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 16, -16, -10, 24
	createsprite gDirtPlumeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 1, 14, -52, -18, 24
	createsprite gDirtPlumeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 1, 12, -32, -16, 24
	playsewithpan SE_M_DIG, SOUND_PAN_TARGET
	return
ReturnLife:
	playsewithpan SE_M_GIGA_DRAIN, SOUND_PAN_TARGET
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=0, y=14, wave_amplitude=18, wave_period=30
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=-14, y=18, wave_amplitude=-26, wave_period=34
	delay 4
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=14, y=10, wave_amplitude=30, wave_period=32
	delay 4
	return
ReturnBloom:
	createsprite gSweetScentPetalSpriteTemplate, ANIM_ATTACKER, 2, 70, 1, 64
	delay 3
	createsprite gFloralHealingWindLeavesTemplate, ANIM_ATTACKER, 2, 60, 0, 64
	delay 3
	createsprite gSweetScentPetalSpriteTemplate, ANIM_ATTACKER, 2, 100, 0, 90
	delay 3
	createsprite gFloralHealingWindLeavesTemplate, ANIM_ATTACKER, 2, 90, 1, 64
	delay 3
	createsprite gSweetScentPetalSpriteTemplate, ANIM_ATTACKER, 2, 48, 0, 64
	delay 3
	return
