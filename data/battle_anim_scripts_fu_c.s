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

@ FU: animaties van de Cosmic-moves (Orbital Strike, Docking, Event Horizon).
@ Voorlopig placeholders die een bestaande animatie hergebruiken; later komen hier echte animaties.

@ Placeholder: DracoMeteor
gBattleAnimMove_OrbitalStrike::
	goto gBattleAnimMove_DracoMeteor

@ Placeholder: ShiftGear
gBattleAnimMove_Docking::
	goto gBattleAnimMove_ShiftGear

@ Placeholder: DarkVoid
gBattleAnimMove_EventHorizon::
	goto gBattleAnimMove_DarkVoid

