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

@ FU: animaties van de signature moves Totality (Solclipse), Crimson Moon (Lunacrim) en Hero Dive (Ledinaut).
@ Sprites en taken in src/battle_anim_fu_d.c, eigen graphic fu_eclipse.png (zon, maan, corona, diamantring).

@ Totality: boven de gebruiker staat de zon; de maan schuift ervoor, het licht dooft, in het laatste sprankje zon
@ flitst de diamantring en dan blijft alleen de stralende corona over. Daarna komt het licht terug en zet een
@ gouden schermglans (zoals Reflect) zich om de kant van de gebruiker.
gBattleAnimMove_Totality::
	playsewithpan SE_M_MORNING_SUN, SOUND_PAN_ATTACKER
	createsprite gFuTotalityEclipseSpriteTemplate, ANIM_ATTACKER, 1, 0, 0, 0, 0, 68, 0, -1
	delay 10
	playsewithpan SE_M_MOONLIGHT, SOUND_PAN_ATTACKER
	createsprite gFuTotalityEclipseSpriteTemplate, ANIM_ATTACKER, 3, 1, 44, -8, 42, 58, 0, -1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 14, RGB(1, 1, 5)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, (F_PAL_ATTACKER | F_PAL_TARGET), 4, 0, 8, RGB(1, 1, 5)
	delay 38
	playsewithpan SE_SHINY, SOUND_PAN_ATTACKER
	createsprite gFuTotalityEclipseSpriteTemplate, ANIM_ATTACKER, 4, 3, -13, -3, 0, 22, 3, -1
	delay 12
	playsewithpan SE_M_REFLECT, SOUND_PAN_ATTACKER
	createsprite gFuTotalityEclipseSpriteTemplate, ANIM_ATTACKER, 2, 2, 0, 0, 0, 64, 1, 2
	createvisualtask AnimTask_FuFlash, 5, F_PAL_ATTACKER, 10, 4, 1, RGB(26, 28, 31)
	delay 40
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 14, 0, RGB(1, 1, 5)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, (F_PAL_ATTACKER | F_PAL_TARGET), 2, 8, 0, RGB(1, 1, 5)
	waitforvisualfinish
	unloadspritegfx ANIM_TAG_FU_ECLIPSE @ 0x2000 bytes: anders passen muur en glinstering er in doubles niet bij
	unloadspritepal ANIM_TAG_FU_ECLIPSE
	setalpha 0, 16
	waitplaysewithpan SE_M_REFLECT, SOUND_PAN_ATTACKER, 4
	createsprite gMagicCoatWallSpriteTemplate, ANIM_ATTACKER, 1, 40, 0, ANIM_TAG_ORANGE_LIGHT_WALL
	delay 14
	createsprite gReflectSparkleSpriteTemplate, ANIM_ATTACKER, 2, 30, 0, ANIM_ATTACKER, TRUE
	delay 6
	createsprite gReflectSparkleSpriteTemplate, ANIM_ATTACKER, 2, 19, -12, ANIM_ATTACKER, TRUE
	delay 6
	createsprite gReflectSparkleSpriteTemplate, ANIM_ATTACKER, 2, 10, 20, ANIM_ATTACKER, TRUE
	waitforvisualfinish
	delay 1
	blendoff
	end

@ Crimson Moon: het veld wordt nacht, een grote bloedrode maan zwelt op en kleurt alles rood; rode stralen
@ schieten uit de maan op het doelwit, en rood licht stroomt van het doelwit terug naar de gebruiker (drain).
gBattleAnimMove_CrimsonMoon::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_ORBS, 0, 13, 13, RGB(31, 2, 4)
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_THIN_RING, 0, 14, 14, RGB(31, 4, 6)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 0, 13, RGB(3, 1, 8)
	waitforvisualfinish
	playsewithpan SE_M_MOONLIGHT, SOUND_PAN_MIDDLE
	createsprite gFuCrimsonMoonSpriteTemplate, ANIM_ATTACKER, 70, 96, 0, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, (F_PAL_ATTACKER | F_PAL_TARGET), 1, 0, 6, RGB(31, 0, 4)
	delay 14
	playsewithpan SE_M_DETECT, SOUND_PAN_MIDDLE
	createsprite gFuCrimsonMoonRingSpriteTemplate, ANIM_ATTACKER, 71, 16, 2, -1
	delay 8
	createsprite gFuCrimsonMoonRingSpriteTemplate, ANIM_ATTACKER, 71, 16, 2, -1
	createsoundtask SoundTask_LoopSEAdjustPanning, SE_M_HYPER_BEAM2, SOUND_PAN_ATTACKER, SOUND_PAN_TARGET, 1, 6, 0, 5
	createvisualtask AnimTask_FuCrimsonBeams, 2, 22, 10
	delay 10
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 18, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 0, 6, 11, RGB(31, 0, 4)
	createsprite gRedExplosionSpriteTemplate, ANIM_TARGET, 3, 0, 0, 1, 0
	delay 6
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createsprite gRedExplosionSpriteTemplate, ANIM_TARGET, 3, -12, -8, 1, 0
	delay 6
	createsprite gRedExplosionSpriteTemplate, ANIM_TARGET, 3, 12, 6, 1, 0
	delay 12
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 0, 11, 6, RGB(31, 0, 4)
	setalpha 12, 8
	call CrimsonMoonDrain
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 0, 6, 11, RGB(31, 4, 8)
	call CrimsonMoonDrain
	delay 10
	playsewithpan SE_M_ABSORB_2, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 1, 11, 0, RGB(31, 4, 8)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 1, 6, 0, RGB(31, 0, 4)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 13, 0, RGB(3, 1, 8)
	waitforvisualfinish
	blendoff
	end

CrimsonMoonDrain:
	playsewithpan SE_M_GIGA_DRAIN, SOUND_PAN_TARGET
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=0, y=5, wave_amplitude=8, wave_period=26
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=5, y=-18, wave_amplitude=-40, wave_period=35
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=-10, y=20, wave_amplitude=20, wave_period=39
	delay 4
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=0, y=5, wave_amplitude=28, wave_period=26
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=10, y=-5, wave_amplitude=-8, wave_period=26
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=-10, y=20, wave_amplitude=40, wave_period=39
	delay 4
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=10, y=-5, wave_amplitude=-8, wave_period=26
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=-5, y=15, wave_amplitude=16, wave_period=33
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=0, y=-15, wave_amplitude=-16, wave_period=36
	delay 4
	return

@ Hero Dive: de gebruiker laadt op in een gouden gloed en schiet met een lichtspoor omhoog uit beeld; het veld
@ wordt ruimte die voorbijraast. Hoog in de lucht fonkelt een ster, een gouden ring zet zich vast op het doelwit
@ (lock-on), en dan duikt de gebruiker als brandende komeet, kop vooruit, schuin op het doelwit. Inslag: een
@ impactframe (zwart veld, wit silhouet), witte flits, explosies, schokgolven, sterren die alle kanten op spatten,
@ het doelwit wordt platgedrukt en het veld beeft; de ruimte staat stil. Daarna een salto terug.
gBattleAnimMove_HeroDive::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_THIN_RING, 0, 10, 10, RGB(31, 28, 12)
	@ opladen
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 5, F_PAL_ATTACKER, 13, 8, 1, RGB(31, 28, 12)
	createsprite gThinRingExpandingSpriteTemplate, ANIM_ATTACKER, 3, 0, 0, 0, 0
	delay 4
	createsprite gThinRingExpandingSpriteTemplate, ANIM_ATTACKER, 3, 0, 0, 0, 0
	@ lanceren
	createvisualtask AnimTask_FuHeroDiveRise, 2
	delay 8
	playsewithpan SE_M_SKY_UPPERCUT, SOUND_PAN_ATTACKER
	shake_mon_or_platform velocity=2, shake_timer=1, shake_duration=8, type=SHAKE_BG_Y
	waitforvisualfinish
	@ de ruimte in: sterren razen naar beneden
	fadetobg BG_COSMIC
	waitbgfadeout
	createvisualtask AnimTask_FuHeroSpaceSlide, 2, 0, -0x600
	waitbgfadein
	@ ster in de lucht, lock-on
	playsewithpan SE_SHINY, SOUND_PAN_TARGET
	createsprite gFuHeroDiveTwinkleSpriteTemplate, ANIM_ATTACKER, 2
	delay 8
	playsewithpan SE_M_LOCK_ON, SOUND_PAN_TARGET
	createsprite gFuHeroLockOnSpriteTemplate, ANIM_TARGET, 3
	delay 14
	@ duik: de ruimte raast tegen de duikrichting in
	createvisualtask AnimTask_FuHeroSpaceSlide, 2, 0x800, 0x600 + 0x800
	playsewithpan SE_M_SACRED_FIRE2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, F_PAL_ATTACKER, 11, 22, 3, RGB(31, 26, 8)
	createvisualtask AnimTask_FuHeroDiveDive, 2, 24, 0
	delay 24  @ niet op het spoor wachten: inslag precies bij aankomst
	@ inslag: de ruimte staat stil, impactframe
	createvisualtask AnimTask_FuHeroSpaceSlide, 2, -0x800, -0x800
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, F_PAL_BG, 16, 3, 16, RGB_BLACK
	createvisualtask AnimTask_FuFlash, 5, F_PAL_TARGET, 16, 3, 16, RGB_WHITE
	createvisualtask AnimTask_FuHeroDiveSquash, 2, 28
	create_basic_hitsplat_sprite ANIM_TARGET, 1, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	delay 5
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, (F_PAL_BG | F_PAL_BATTLERS), 14, 3, 1, RGB(31, 31, 26)
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, 0, 4, 1, 0
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 3, 0, 0, 1, 0
	call HeroDiveBurst
	shake_mon_or_platform velocity=5, shake_timer=1, shake_duration=24, type=SHAKE_MON_Y, battler_selector=F_PAL_BATTLERS
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 16, 1
	delay 3
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, -18, -10, 1, 0
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 3, 0, 0, 1, 0
	delay 3
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, 18, -4, 1, 0
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 3, 0, 0, 1, 0
	delay 3
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, -6, 14, 1, 0
	delay 4
	@ salto terug
	playsewithpan SE_M_FLY, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuHeroDiveReturn, 2, 20
	delay 8
	restorebg
	waitbgfadeout
	setarg 7, -1
	waitbgfadein
	waitforvisualfinish
	end

HeroDiveBurst:
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 0, 72, 22
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 32, 64, 20
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 64, 56, 18
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 96, 64, 20
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 128, 72, 22
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 160, 80, 22
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 192, 88, 24
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 224, 80, 22
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 16, 100, 18
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 80, 90, 16
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 144, 100, 18
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 176, 110, 20
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 208, 110, 20
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 240, 100, 18
	return
