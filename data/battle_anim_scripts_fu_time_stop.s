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

@ FU: animatie van Time Stop (signature van de Grainglass-lijn); onderdelen in src/battle_anim_fu_time_stop.c.
@ Er valt zand en een klok tikt steeds trager. Op twaalf uur staat de tijd stil: alles behalve de gebruiker
@ wordt grijs en het zand hangt in de lucht. In die stilte krijgt het doelwit drie klappen die blijven
@ hangen; dan barst de klok, komt de kleur terug en komen de klappen in één keer aan.
#define FUTIME_WORLD (F_PAL_BG | F_PAL_DEF_SIDE | F_PAL_ATK_PARTNER)
gBattleAnimMove_TimeStop::
	createvisualtask AnimTask_FuTimeInit, 2
	delay 1
	createvisualtask AnimTask_FuTimeSand, 2, 30
	playsewithpan SE_M_SAND_ATTACK, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 8, 4, 1, RGB(31, 27, 13)
	createvisualtask AnimTask_FuTimeClock, 2
	delay 6
	@ de tikken lopen gelijk met de wijzers en worden trager
	playsewithpan SE_CLICK, 0
	delay 6
	playsewithpan SE_CLICK, 0
	delay 6
	playsewithpan SE_CLICK, 0
	delay 8
	playsewithpan SE_CLICK, 0
	delay 11
	playsewithpan SE_CLICK, 0
	delay 16
	@ stil
	createvisualtask AnimTask_FuTimeSetState, 2, 1
	createvisualtask AnimTask_FuTimeGray, 2, FUTIME_WORLD, 16, 16, 1, 12
	playsewithpan SE_M_DETECT, 0
	delay 16
	createvisualtask AnimTask_FuTimeHit, 2, -14, -8
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_TARGET
	delay 7
	createvisualtask AnimTask_FuTimeHit, 2, 13, 0
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_TARGET
	delay 7
	createvisualtask AnimTask_FuTimeHit, 2, -2, 13
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_TARGET
	delay 10
	createvisualtask AnimTask_FuTimeSetState, 2, 2
	playsewithpan SE_ICE_CRACK, 0
	delay 12
	@ de tijd loopt weer
	createvisualtask AnimTask_FuTimeSetState, 2, 3
	createvisualtask AnimTask_FuTimeGray, 2, FUTIME_WORLD, 16, 0, 2, 8
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 4, 0, 8, 1
	playsewithpan SE_ICE_BREAK, 0
	delay 3
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	waitforvisualfinish
	end
