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

@ FU: animaties van de Cosmic-signature moves Orbital Strike, Docking (Sputnot-lijn) en Event Horizon (Singulord-lijn).
@ Sprites en taken in src/battle_anim_fu_c.c.

@ Orbital Strike: de lucht wordt ruimte-donker, een vizier zoomt draaiend in op het doelwit en vergrendelt (knippert),
@ dan slaat een straal van een satelliet recht van boven in: eerst een dunne laser, dan wijd open, met witte flits en inslag.
gBattleAnimMove_OrbitalStrike::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_THIN_RING, 0, 10, 10, RGB(26, 22, 31)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 0, 11, RGB(1, 1, 7)
	waitforvisualfinish
	playsewithpan SE_M_LOCK_ON, SOUND_PAN_TARGET
	createsprite gFuOrbitalStrikeReticleSpriteTemplate, ANIM_TARGET, 1, -36, -28, 16, 44
	delay 18
	playsewithpan SE_M_LOCK_ON, SOUND_PAN_TARGET
	delay 8
	playsewithpan SE_M_LOCK_ON, SOUND_PAN_TARGET
	delay 12
	playsewithpan SE_M_HYPER_BEAM, SOUND_PAN_TARGET
	createsprite gFuOrbitalStrikeBeamSpriteTemplate, ANIM_TARGET, 3, 6, 0, 52
	createsprite gFuOrbitalStrikeBeamSpriteTemplate, ANIM_TARGET, 3, 5, 0, 51
	delay 1
	createsprite gFuOrbitalStrikeBeamSpriteTemplate, ANIM_TARGET, 3, 4, 0, 50
	createsprite gFuOrbitalStrikeBeamSpriteTemplate, ANIM_TARGET, 3, 3, 0, 49
	delay 1
	createsprite gFuOrbitalStrikeBeamSpriteTemplate, ANIM_TARGET, 3, 2, 0, 48
	createsprite gFuOrbitalStrikeBeamSpriteTemplate, ANIM_TARGET, 3, 1, 1, 47
	delay 1
	createsprite gFuOrbitalStrikeBeamSpriteTemplate, ANIM_TARGET, 3, 0, 1, 46
	delay 6
	playsewithpan SE_M_SOLAR_BEAM, SOUND_PAN_TARGET
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 11, 16, RGB_WHITE
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 0, 12, RGB(28, 26, 31)
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 32, 1
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 3, 0, 0, 1, 0
	delay 7
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 16, 0, RGB_WHITE
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, 0, 8, 1, 0
	delay 6
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 3, 0, 0, 1, 0
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, -14, 2, 1, 0
	delay 6
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, 14, 4, 1, 0
	delay 12
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 12, 0, RGB(28, 26, 31)
	waitforvisualfinish
	end

@ Docking: een satellietmodule vliegt uit de ruimte aan en koppelt bovenop de gebruiker (klik, metaal),
@ dan een herstel-glans met sterretjes en een metaalglans voor de Defense.
gBattleAnimMove_Docking::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 0, 8, RGB(1, 1, 7)
	playsewithpan SE_M_TELEPORT, SOUND_PAN_ATTACKER
	createsprite gFuDockingModuleSpriteTemplate, ANIM_ATTACKER, 1, 30, 34
	delay 30
	playsewithpan SE_M_VICEGRIP, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 8, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 0, 10, 0, RGB_WHITE
	delay 4
	playsewithpan SE_M_HARDEN, SOUND_PAN_ATTACKER
	delay 14
	playsewithpan SE_M_ABSORB_2, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 1, 0, 10, RGB(20, 31, 28)
	createsprite gHealingBlueStarSpriteTemplate, ANIM_ATTACKER, 2, 0, -5, 0, 0
	delay 5
	createsprite gHealingBlueStarSpriteTemplate, ANIM_ATTACKER, 2, -15, 10, 0, 0
	delay 5
	createsprite gHealingBlueStarSpriteTemplate, ANIM_ATTACKER, 2, -15, -15, 0, 0
	delay 5
	createsprite gHealingBlueStarSpriteTemplate, ANIM_ATTACKER, 2, 10, -5, 0, 0
	delay 5
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 1, 10, 0, RGB(20, 31, 28)
	waitforvisualfinish
	loopsewithpan SE_SHINY, SOUND_PAN_ATTACKER, 28, 2
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(1, 1, 7)
	metallic_shine permanent=0
	waitforvisualfinish
	end

@ Event Horizon: het scherm wordt donker, vóór het doelwit, midden op de Pokémon, opent een groot draaiend zwart gat
@ met een platte, lichtende schijf; ringen en licht worden in spiralen het gat in gezogen, het doelwit krimpt draaiend
@ weg achter het gat, waarna het gat opzwelt en dichtklapt met een flits, een schokgolf en een trillend veld.
gBattleAnimMove_EventHorizon::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_SHADOW_BALL, 0, 13, 13, RGB_BLACK
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_ORBS, 0, 10, 10, RGB(24, 22, 31)
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_THIN_RING, 0, 10, 10, RGB(26, 22, 31)
	setalpha 12, 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 0, 14, RGB(4, 1, 10)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 1, 0, 7, RGB_BLACK
	waitforvisualfinish
	playsewithpan SE_M_NIGHTMARE, SOUND_PAN_TARGET
	createsprite gFuEventHorizonHoleSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 100, 0
	delay 4
	createsprite gFuEventHorizonDiskSpriteTemplate, ANIM_TARGET, 3, ANIM_TARGET, 96, 0
	createsprite gThinRingShrinkingSpriteTemplate, ANIM_TARGET, 4, 0, 0, 1, 0
	delay 10
	loopsewithpan SE_M_SUPERSONIC, SOUND_PAN_TARGET, 12, 6
	call EventHorizonSpiralWave
	createvisualtask AnimTask_FuEventHorizonPull, 5, ANIM_TARGET, 40, 26, 100
	createsprite gThinRingShrinkingSpriteTemplate, ANIM_TARGET, 4, 0, 0, 1, 0
	call EventHorizonSpiralWave
	call EventHorizonSpiralWave
	createsprite gThinRingShrinkingSpriteTemplate, ANIM_TARGET, 4, 0, 0, 1, 0
	playsewithpan SE_M_PSYBEAM2, SOUND_PAN_TARGET
	call EventHorizonSpiralWave
	call EventHorizonSpiralWave
	delay 6
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 12, 0, RGB(26, 22, 31)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 1, 7, 0, RGB_BLACK
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 0, 14, 0, RGB(24, 20, 31)
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 4, 0, 0, 1, 0
	createvisualtask AnimTask_HorizontalShake, 5, ANIM_OPPONENT_LEFT, 2, 8   @ ANIM_OPPONENT_LEFT = de velden schudden
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 16, 1
	waitforvisualfinish
	blendoff
	end

EventHorizonSpiralWave:
	createsprite gFuEventHorizonSpiralSpriteTemplate, ANIM_TARGET, 5, ANIM_TARGET, 0, 88, 24, 0, 1
	createsprite gFuEventHorizonSpiralSpriteTemplate, ANIM_TARGET, 5, ANIM_TARGET, 128, 88, 24, 1, 1
	delay 3
	createsprite gFuEventHorizonSpiralSpriteTemplate, ANIM_TARGET, 5, ANIM_TARGET, 64, 104, 26, 1, 1
	createsprite gFuEventHorizonSpiralSpriteTemplate, ANIM_TARGET, 5, ANIM_TARGET, 192, 80, 22, 0, 1
	delay 3
	createsprite gFuEventHorizonSpiralSpriteTemplate, ANIM_TARGET, 5, ANIM_TARGET, 32, 96, 24, 1, 1
	createsprite gFuEventHorizonSpiralSpriteTemplate, ANIM_TARGET, 5, ANIM_TARGET, 160, 96, 24, 0, 1
	delay 3
	return

@ Event Horizon, einde van de beurt ("... is pulled toward the event horizon!"): kort zwart gat vóór het gebonden
@ Pokémon, midden op de Pokémon, een golf deeltjes en een ring die het gat in valt; het Pokémon krimpt draaiend
@ en schiet terug met een schokgolf. Aanvaller = doelwit = het gebonden Pokémon.
gBattleAnimStatus_FuEventHorizon::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_SHADOW_BALL, 0, 13, 13, RGB_BLACK
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_ORBS, 0, 10, 10, RGB(24, 22, 31)
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_THIN_RING, 0, 10, 10, RGB(26, 22, 31)
	setalpha 12, 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 0, 12, RGB(4, 1, 10)
	playsewithpan SE_M_NIGHTMARE, SOUND_PAN_TARGET
	createsprite gFuEventHorizonHoleSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 56, 1
	createsprite gFuEventHorizonDiskSpriteTemplate, ANIM_TARGET, 3, ANIM_TARGET, 54, 1
	createsprite gThinRingShrinkingSpriteTemplate, ANIM_TARGET, 4, 0, 0, 1, 0
	delay 8
	playsewithpan SE_M_SUPERSONIC, SOUND_PAN_TARGET
	call EventHorizonSpiralWave
	createvisualtask AnimTask_FuEventHorizonPull, 5, ANIM_TARGET, 18, 10, 55
	call EventHorizonSpiralWave
	delay 18
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 4, 0, 0, 1, 0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 8, 1
	waitforvisualfinish
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 12, 0, RGB(4, 1, 10)
	waitforvisualfinish
	blendoff
	end
