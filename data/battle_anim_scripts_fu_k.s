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

@ FU: animatie van Hiking Trail (signature Gnometrotter): een korte stap, daarna de natuur van de vorm zelf
@ (Rock, Ice of Grass; bestaande animaties hergebruikt). Andere gebruikers: Fairy.
gBattleAnimMove_HikingTrail::
	createsprite gVerticalDipSpriteTemplate, ANIM_ATTACKER, 2, 8, 1, ANIM_ATTACKER
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	waitforvisualfinish
	jumpifmovetypeequal TYPE_ROCK, gBattleAnimMove_AncientPower
	jumpifmovetypeequal TYPE_ICE, gBattleAnimMove_MountainGale
	jumpifmovetypeequal TYPE_GRASS, gBattleAnimMove_LeafTornado
	goto gBattleAnimMove_FairyWind
