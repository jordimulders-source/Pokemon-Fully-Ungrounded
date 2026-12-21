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

@ FU: animatie van Hiking Trail (signature Gnometrotter), ronde 3 (Jordi: "moetn eigenlijk een soort pad vormen
@ en de achtergrond moet veranderen"): het landschap van de vorm verschijnt (canyon, ijsgrot, groene heuvels),
@ een pad vormt zich van de gebruiker naar het doelwit, voetstappen lopen eroverheen, klap.
@ Onderdelen: src/battle_anim_fu_k.c. Andere gebruikers (Fairy) krijgen het graspad.
gBattleAnimMove_HikingTrail::
	jumpifmovetypeequal TYPE_ROCK, HikingTrailRock
	jumpifmovetypeequal TYPE_ICE, HikingTrailIce
	fadetobg BG_BLOOM_DOOM
	waitbgfadeout
	createvisualtask AnimTask_FuHikingTrail, 5, 2
	call HikingTrailWalk
	playsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuTrailBurst, 5, 2
	goto HikingTrailEnd

HikingTrailRock:
	fadetobg BG_ROCK_FIELD_DAY
	waitbgfadeout
	createvisualtask AnimTask_FuHikingTrail, 5, 0
	call HikingTrailWalk
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuTrailBurst, 5, 0
	goto HikingTrailEnd

HikingTrailIce:
	fadetobg BG_ICE
	waitbgfadeout
	createvisualtask AnimTask_FuHikingTrail, 5, 1
	call HikingTrailWalk
	playsewithpan SE_M_ICY_WIND, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuTrailBurst, 5, 1

HikingTrailEnd:
	createsprite gBasicHitSplatSpriteTemplate, ANIM_TARGET, 2, 0, 0, ANIM_TARGET, 1
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 12, 1
	waitforvisualfinish
	restorebg
	waitbgfadeout
	waitbgfadein
	end

@ zes stappen, elk 9 frames (FUK_STEP_START en FUK_STEP_TIME in de C-code)
HikingTrailWalk:
	delay 34
	call HikingTrailStepPair
	call HikingTrailStepPair
	call HikingTrailStepPair
	return

HikingTrailStepPair:
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	delay 9
	playsewithpan SE_M_SAND_TOMB, SOUND_PAN_ATTACKER
	delay 9
	return
