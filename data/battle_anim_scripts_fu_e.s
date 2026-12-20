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

@ FU: fysieke Cosmic-moves Re-entry, Moonfall en Supernova (Jordi, 20 dec).
@ Voorlopig hergebruik van bestaande animaties; eigen animaties volgen.

gBattleAnimMove_ReEntry::
	goto gBattleAnimMove_FlareBlitz

gBattleAnimMove_Moonfall::
	goto gBattleAnimMove_StoneEdge

gBattleAnimMove_Supernova::
	goto gBattleAnimMove_CloseCombat
