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

@ FU: fysieke Cosmic-moves Gravity Assist, Barycenter en Liftoff (Jordi, 20 dec).
@ Voorlopig hergebruik van bestaande animaties; eigen animaties volgen.

gBattleAnimMove_GravityAssist::
	goto gBattleAnimMove_GyroBall

gBattleAnimMove_Barycenter::
	goto gBattleAnimMove_SpeedSwap

gBattleAnimMove_Liftoff::
	goto gBattleAnimMove_Telekinesis
