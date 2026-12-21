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

@ FU: animatie van Trail Mix (signature Gnometrotter). Een korte stap en een vonk, daarna per weer
@ de natuur zelf: bestaande animaties hergebruikt (zelfde weerkeuze als Weather Ball).
gBattleAnimMove_TrailMix::
	createsprite gVerticalDipSpriteTemplate, ANIM_ATTACKER, 2, 8, 1, ANIM_ATTACKER
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	waitforvisualfinish
	createvisualtask AnimTask_GetWeather, 2
	delay 1
	jumpreteq ANIM_WEATHER_SUN, gBattleAnimMove_Incinerate
	jumpreteq ANIM_WEATHER_RAIN, gBattleAnimMove_WaterPulse
	jumpreteq ANIM_WEATHER_SANDSTORM, gBattleAnimMove_AncientPower
	jumpreteq ANIM_WEATHER_HAIL, gBattleAnimMove_Glaciate
	jumpreteq ANIM_WEATHER_SNOW, gBattleAnimMove_Glaciate
	jumpreteq ANIM_WEATHER_ACID_RAIN, gBattleAnimMove_Sludge
	jumpreteq ANIM_WEATHER_POLLEN_HAZE, gBattleAnimMove_LeafTornado
	goto gBattleAnimMove_FairyWind
