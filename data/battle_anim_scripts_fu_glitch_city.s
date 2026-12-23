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


@ FU: animatie van Glitch City (signature Malhydra); onderdelen in src/battle_anim_fu_glitch_city.c.
@ 1 pixelblokken springen van de gebruiker en de achtergrond raakt van hem af kolom voor kolom kapot
@ 2 het beeldgeheugen wordt overschreven: de kapotte stad
@ 3 de typetabel verschijnt en klapt samen met de stad op zijn kop (kleuren in negatief)
@ 4 harde knip terug; zolang Glitch City duurt blijven er kapotte blokken in de achtergrond staan
gBattleAnimMove_GlitchCity::
	createvisualtask AnimTask_FuGCScan, 2
	playsewithpan SE_PC_ON, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 12, 3, 1, RGB(5, 28, 30)
	delay 8
	playsewithpan SE_M_TRI_ATTACK2, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuGCBlocks, 2, 18, 2
	createvisualtask AnimTask_FuGCTear, 2, 8, 4
	createvisualtask AnimTask_FuGCInfect, 2, 2
	createvisualtask AnimTask_ShakeMon, 5, ANIM_ATTACKER, 2, 0, 16, 1
	delay 12
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 10, 2, 1, RGB(30, 6, 23)
	delay 12
	playsewithpan SE_RG_HELP_ERROR, 0
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 10, 2, 1, RGB(31, 28, 5)
	delay 12
	playsewithpan SE_M_SCREECH, 0
	createvisualtask AnimTask_FuGCTear, 2, 16, 0
	createvisualtask AnimTask_FuGCCity, 2
	createvisualtask AnimTask_FuGCBgFlash, 2, 14, RGB_WHITE
	delay 14
	stopsound
	createvisualtask AnimTask_FuGCTear, 2, 2, 1
	delay 6
	createvisualtask AnimTask_FuGCTypeTable, 2, 1, 14, 36, 34
	delay 79
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 3, 0, 8, 1
	createvisualtask AnimTask_ShakeMon, 5, ANIM_ATTACKER, 3, 0, 8, 1
	delay 40
	playsewithpan SE_PC_OFF, 0
	createvisualtask AnimTask_FuGCRestore, 2
	createvisualtask AnimTask_FuGCBgFlash, 2, 16, RGB_WHITE
	waitforvisualfinish
	stopsound
	end
