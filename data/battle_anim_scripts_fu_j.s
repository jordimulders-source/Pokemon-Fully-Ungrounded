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

@ FU: animatie van Grand Finale (signature Pyrowyrm); onderdelen in src/battle_anim_fu_j.c.
@ Het slotstuk van een vuurwerkshow: het wordt nacht, Pyrowyrm gloeit op en schiet vuurpijlen af die
@ boven en naast het doelwit openbarsten (goud, rood, roze; steeds groter), dan de finale: drie grote
@ barsten tegelijk, een witte flits, het doelwit schudt en er regent een bui vonken op neer.
@ Beide battlers blijven op hun plek (docs/lessen/CODE.md); alleen het doelwit schudt kort.
gBattleAnimMove_GrandFinale::
	createvisualtask AnimTask_FuJLoadPals, 2
	fadetobg BG_COSMIC
	waitbgfadeout
	waitbgfadein
	createvisualtask AnimTask_FuITintBg, 2, 9, RGB(0, 0, 3)
	playsewithpan SE_M_EMBER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 10, 4, 1, RGB(31, 20, 6)
	delay 10
	@ voorspel: drie pijlen na elkaar, steeds groter
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuJRocket, 2, 0, -26, -20, 22, 0
	delay 14
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuJRocket, 2, 1, 26, -26, 22, 0
	delay 8
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 5, 1, 1, RGB(31, 24, 4)
	delay 6
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuJRocket, 2, 2, 0, -32, 24, 1
	delay 8
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 5, 1, 1, RGB(31, 6, 4)
	delay 16
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 7, 1, 1, RGB(31, 10, 24)
	delay 12
	@ finale: drie grote pijlen tegelijk
	playsewithpan SE_M_FLAME_WHEEL, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuJRocket, 2, 0, -28, -12, 20, 1
	createvisualtask AnimTask_FuJRocket, 2, 1, 28, -16, 23, 1
	createvisualtask AnimTask_FuJRocket, 2, 2, 0, -30, 26, 1
	delay 20
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	delay 6
	createvisualtask AnimTask_FuJRain, 2, 24, 1, 32, 30
	createvisualtask AnimTask_FuFlash, 2, (F_PAL_BG | F_PAL_TARGET), 14, 2, 2, RGB_WHITE
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 4, 0, 10, 1
	delay 4
	playsewithpan SE_M_SWIFT, SOUND_PAN_TARGET
	delay 16
	playsewithpan SE_M_SWIFT, SOUND_PAN_TARGET
	waitforvisualfinish
	stopsound
	restorebg
	waitbgfadeout
	setarg 7, -1
	waitbgfadein
	end
