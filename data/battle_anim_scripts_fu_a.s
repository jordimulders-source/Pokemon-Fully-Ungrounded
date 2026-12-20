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

@ FU: animaties van de Cosmic-moves (Stardust, Shooting Star, Orbit, Pulsar).
@ Voorlopig placeholders die een bestaande animatie hergebruiken; later komen hier echte animaties.

@ Placeholder: Swift
gBattleAnimMove_Stardust::
	goto gBattleAnimMove_Swift

@ Placeholder: MeteorMash
gBattleAnimMove_ShootingStar::
	goto gBattleAnimMove_MeteorMash

@ Placeholder: RapidSpin
gBattleAnimMove_Orbit::
	goto gBattleAnimMove_RapidSpin

@ Placeholder: SignalBeam
gBattleAnimMove_Pulsar::
	goto gBattleAnimMove_SignalBeam

