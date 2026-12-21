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

@ FU: animatie van Sauna Session (signature Yetitowel); onderdelen in src/battle_anim_fu_sauna_session.c.
@ "Waar die ook plaatsneemt kan hij een omgeving creëren waar een sauna plaatsvindt": een stapel stenen valt neer
@ en gaat gloeien, een houten lepel giet er water op, de stoom vult het hele veld en iedereen kleurt warm.
@ Alle battlers blijven op hun plek (docs/lessen/CODE.md). De slaap-animaties komen daarna uit het gevechtsscript.
gBattleAnimMove_SaunaSession::
	createvisualtask AnimTask_FuSaunaLoadPal, 2
	delay 1
	createvisualtask AnimTask_FuSaunaWarm, 2, F_PAL_BG, 7, 4, 132, RGB(28, 11, 2)
	createvisualtask AnimTask_FuSaunaStones, 2, 184
	delay 15
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_ATTACKER
	delay 9
	createvisualtask AnimTask_FuSaunaHeat, 2, 1
	playsewithpan SE_M_FLAME_WHEEL, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_HazeScrollingFog, 5
	delay 14
	createvisualtask AnimTask_FuSaunaLadle, 2
	delay 20
	playsewithpan SE_M_BUBBLE3, SOUND_PAN_ATTACKER
	delay 8
	@ opgieten: de stenen sissen
	playsewithpan SE_M_HAZE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuSaunaSteam, 2, 6, 3, 40, 1
	delay 16
	playsewithpan SE_M_MIST, SOUND_PAN_MIDDLE
	createvisualtask AnimTask_FuSaunaSteam, 2, 18, 4, 88, 0
	delay 14
	createvisualtask AnimTask_FuSaunaWarm, 2, 0, 7, 3, 24, RGB(31, 14, 9)
	delay 34
	createvisualtask AnimTask_FuSaunaHeat, 2, 0
	waitforvisualfinish
	end
