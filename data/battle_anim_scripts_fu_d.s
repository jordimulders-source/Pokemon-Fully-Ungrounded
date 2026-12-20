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

@ Hero Dive: de gebruiker veert in, schiet met een lichtspoor omhoog uit beeld, twinkelt in de lucht en duikt
@ dan als superheld, kop en vuist vooruit, met een lichtspoor recht op het doelwit: zware inslag met flits,
@ schokgolf en trillend veld, waarna de gebruiker in een boog terugveert.
gBattleAnimMove_HeroDive::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_THIN_RING, 0, 10, 10, RGB(31, 28, 12)
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_HANDS_AND_FEET, 0, 13, 13, RGB(31, 25, 4)
	createvisualtask AnimTask_FuHeroDiveRise, 2
	delay 6
	playsewithpan SE_M_FLY, SOUND_PAN_ATTACKER
	waitforvisualfinish
	delay 10
	playsewithpan SE_SHINY, SOUND_PAN_TARGET
	createsprite gFuHeroDiveTwinkleSpriteTemplate, ANIM_ATTACKER, 2
	waitforvisualfinish
	delay 4
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuHeroDiveDive, 2, 14
	waitforvisualfinish
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, (F_PAL_BG | F_PAL_TARGET), 14, 2, 2, RGB_WHITE
	create_basic_hitsplat_sprite ANIM_TARGET, 1, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 3, 0, 0, 1, 0
	createvisualtask AnimTask_HorizontalShake, 5, ANIM_OPPONENT_LEFT, 3, 8
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 14, 1
	delay 3
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 3, 0, 0, 1, 0
	delay 3
	createvisualtask AnimTask_FuHeroDiveReturn, 2, 16
	waitforvisualfinish
	end
