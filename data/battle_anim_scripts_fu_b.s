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

@ FU: animaties van de Cosmic-moves (Wormhole, Solar Flare, Gamma Burst, Space Junk).
@ Voorlopig placeholders die een bestaande animatie hergebruiken; later komen hier echte animaties.

@ Placeholder: HyperspaceHole
gBattleAnimMove_Wormhole::
	goto gBattleAnimMove_HyperspaceHole

@ Placeholder: Flamethrower
gBattleAnimMove_SolarFlare::
	goto gBattleAnimMove_Flamethrower

@ Placeholder: HyperBeam
gBattleAnimMove_GammaBurst::
	goto gBattleAnimMove_HyperBeam

@ Placeholder: StealthRock
gBattleAnimMove_SpaceJunk::
	goto gBattleAnimMove_StealthRock

@ Placeholder: Space Junk raakt wie inwisselt (algemene animatie, aanvaller = doelwit = de inwisselaar).
gBattleAnimGeneral_SpaceJunk::
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 10, 1
	waitforvisualfinish
	end
