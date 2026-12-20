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

@ FU: animaties van Jab (Palpaca-lijn) en Showstopper (signature Cholucha).
@ Sprites en taken in src/battle_anim_fu_e.c; Showstopper leent de sprong, duik, inslag en salto van Hero Dive
@ (src/battle_anim_fu_d.c).

@ Jab: een snelle stap naar voren en een korte stoot; klein inslagje, het doelwit schokt even. Daarna licht de
@ gebruiker kort goud op: klaar voor de volgende stoot.
gBattleAnimMove_Jab::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_HANDS_AND_FEET, 0, 12, 12, RGB(29, 2, 2) @ rode bokshandschoen
	monbg ANIM_TARGET
	setalpha 12, 8
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 4, 4
	delay 4
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_ATTACKER, 2, x=-4, y=-6, relative_to=ANIM_TARGET, animation=2
	create_fist_sprite ANIM_ATTACKER, 3, x=-4, y=-2, duration=6, initPosition=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 2, 0, 4, 1
	waitforvisualfinish
	clearmonbg ANIM_TARGET
	blendoff
	unloadspritegfx ANIM_TAG_HANDS_AND_FEET
	unloadspritepal ANIM_TAG_HANDS_AND_FEET
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_SPARKLE_4, 0, 10, 10, RGB(31, 26, 6)
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 5, F_PAL_ATTACKER, 10, 4, 1, RGB(31, 26, 6)
	createsprite gReflectSparkleSpriteTemplate, ANIM_ATTACKER, 2, 14, -14, ANIM_ATTACKER, TRUE
	waitforvisualfinish
	end

@ Showstopper: de lichten gaan uit, een schijnwerper valt op de gebruiker, het publiek juicht en gooit confetti
@ en de gebruiker poseert. Dan een hoge sprong uit beeld, een flits hoog in de lucht, en een duik recht op het
@ doelwit. Inslag: witte flits, schokgolven, sterren die alle kanten op spatten, het doelwit wordt platgedrukt
@ en het veld beeft. Met een salto terug naar de eigen plek, onder applaus.
gBattleAnimMove_Showstopper::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_THIN_RING, 0, 10, 10, RGB(31, 28, 12)
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_FU_COSMIC_SPARKLE, 0, 12, 12, RGB(31, 27, 8)
	@ de lichten gaan uit, schijnwerper op de gebruiker
	createvisualtask AnimTask_CreateSpotlight, 2
	createvisualtask AnimTask_HardwarePaletteFade, 2, (BLDCNT_TGT1_BG3 | BLDCNT_TGT1_OBJ | BLDCNT_TGT1_BD | BLDCNT_EFFECT_DARKEN), 0, 0, 10, FALSE
	waitforvisualfinish
	playsewithpan SE_CONTEST_ICON_CHANGE, SOUND_PAN_ATTACKER
	createsprite gFuShowSpotlightSpriteTemplate, ANIM_ATTACKER, 2, 0, -8, 12
	delay 6
	@ pose, het publiek juicht
	playsewithpan SE_M_ENCORE2, SOUND_PAN_MIDDLE
	createvisualtask AnimTask_FuFlash, 5, F_PAL_ATTACKER, 12, 6, 1, RGB(31, 28, 12)
	createsprite gVerticalDipSpriteTemplate, ANIM_ATTACKER, 2, 4, 2, ANIM_ATTACKER
	call ShowstopperConfetti
	call ShowstopperConfetti
	call ShowstopperConfetti
	call ShowstopperConfetti
	call ShowstopperConfetti
	call ShowstopperConfetti
	waitforvisualfinish
	createvisualtask AnimTask_HardwarePaletteFade, 2, (BLDCNT_TGT1_BG3 | BLDCNT_TGT1_OBJ | BLDCNT_TGT1_BD | BLDCNT_EFFECT_DARKEN), 0, 10, 0, TRUE
	waitforvisualfinish
	createvisualtask AnimTask_RemoveSpotlight, 2
	@ paletten vrijmaken: in een gevecht zijn maar een paar OBJ-paletten vrij; zitten ze vol, dan krijgen
	@ nieuwe sprites een verkeerd palet (de sterren werden cyaan)
	unloadspritegfx ANIM_TAG_SPOTLIGHT
	unloadspritepal ANIM_TAG_SPOTLIGHT
	unloadspritegfx ANIM_TAG_CONFETTI
	unloadspritepal ANIM_TAG_CONFETTI
	@ hoge sprong uit beeld
	createvisualtask AnimTask_FuHeroDiveRise, 2
	delay 8
	playsewithpan SE_M_SKY_UPPERCUT, SOUND_PAN_ATTACKER
	shake_mon_or_platform velocity=2, shake_timer=1, shake_duration=8, type=SHAKE_BG_Y
	waitforvisualfinish
	@ flits hoog in de lucht
	playsewithpan SE_SHINY, SOUND_PAN_TARGET
	createsprite gFuHeroDiveTwinkleSpriteTemplate, ANIM_ATTACKER, 2
	delay 10
	@ duik
	playsewithpan SE_M_FLY, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuHeroDiveDive, 2, 16, 1
	delay 16
	unloadspritegfx ANIM_TAG_SPARKLE_4
	unloadspritepal ANIM_TAG_SPARKLE_4
	@ inslag
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, (F_PAL_BG | F_PAL_BATTLERS), 16, 2, 2, RGB_WHITE
	createvisualtask AnimTask_FuHeroDiveSquash, 2, 26
	create_basic_hitsplat_sprite ANIM_TARGET, 1, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 3, 0, 0, 1, 0
	call ShowstopperBurst
	shake_mon_or_platform velocity=5, shake_timer=1, shake_duration=18, type=SHAKE_MON_Y, battler_selector=F_PAL_BATTLERS
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 12, 1
	delay 4
	playsewithpan SE_M_STRENGTH, SOUND_PAN_TARGET
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 3, 0, 0, 1, 0
	create_basic_hitsplat_sprite ANIM_TARGET, 1, x=-14, y=-10, relative_to=ANIM_TARGET, animation=1
	delay 4
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 3, 0, 0, 1, 0
	create_basic_hitsplat_sprite ANIM_TARGET, 1, x=14, y=6, relative_to=ANIM_TARGET, animation=1
	delay 4
	@ salto terug, applaus
	playsewithpan SE_M_FLY, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuHeroDiveReturn, 2, 18
	delay 6
	unloadspritegfx ANIM_TAG_IMPACT
	unloadspritepal ANIM_TAG_IMPACT
	delay 4
	playsewithpan SE_M_ENCORE2, SOUND_PAN_MIDDLE
	call ShowstopperConfetti
	call ShowstopperConfetti
	call ShowstopperConfetti
	waitforvisualfinish
	stopsound  @ het applaus loopt lang door; zonder dit wacht 'end' tot 90 frames op het geluid
	end

ShowstopperConfetti:
	createsprite gFlatterConfettiSpriteTemplate, ANIM_ATTACKER, 40, ANIM_ATTACKER
	createsprite gFlatterConfettiSpriteTemplate, ANIM_ATTACKER, 40, ANIM_TARGET
	return

ShowstopperBurst:
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 0, 84, 20
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 24, 100, 18
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 48, 76, 20
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 72, 96, 18
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 104, 84, 20
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 128, 100, 18
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 152, 84, 20
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 176, 100, 20
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 200, 84, 20
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 224, 100, 18
	return
