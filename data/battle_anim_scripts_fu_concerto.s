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

@ FU: animatie van Concerto (signature Krickestro); onderdelen in src/battle_anim_fu_concerto.c.
@ Elke beurt een deel van hetzelfde concert, met eigen muziek (tools/grounded/fu_concerto.py). Eén tel = 20 frames (180 bpm).
@ I Allegro: drie violen. II Crescendo: het koper valt in. III Finale: het hele orkest, met pauken en bekkens.
gBattleAnimMove_Concerto::
	createvisualtask AnimTask_FuConcertoInit, 2
	delay 1
	fadetobg BG_FU_CONCERT_HALL
	waitbgfadeout @ het orkest komt op in het donker
	jumpifmoveturn 1, FuConcerto_Crescendo
	jumpifmoveturn 2, FuConcerto_Finale

@ ---- I. Allegro: 6 tellen
	createvisualtask AnimTask_FuConcertoPlayer, 2, 0
	delay 3
	createvisualtask AnimTask_FuConcertoPlayer, 2, 1
	delay 3
	createvisualtask AnimTask_FuConcertoPlayer, 2, 2
	waitbgfadein
	createvisualtask AnimTask_FuConcertoMusic, 2, SE_FU_CONCERTO_1
	createvisualtask AnimTask_FuConcertoBaton, 2, 7
	delay 35
	createvisualtask AnimTask_FuConcertoStaff, 2, 66, 4, 0
	delay 5 @ tel 3
	createvisualtask AnimTask_FuConcertoNotes, 2, 9, 5, 3, 34
	delay 36
	createvisualtask AnimTask_FuConcertoHit, 2, -10, -6
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 1, 0, 6, 1
	delay 12
	createvisualtask AnimTask_FuConcertoHit, 2, 10, 4
	delay 12 @ tel 6
	createvisualtask AnimTask_FuConcertoHit, 2, 0, -2
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 3, 0, 8, 1
	delay 18
	goto FuConcerto_Doek

@ ---- II. Crescendo: 8 tellen
FuConcerto_Crescendo:
	createvisualtask AnimTask_FuConcertoPlayer, 2, 0
	createvisualtask AnimTask_FuConcertoPlayer, 2, 1
	createvisualtask AnimTask_FuConcertoPlayer, 2, 2
	delay 3
	createvisualtask AnimTask_FuConcertoPlayer, 2, 3
	delay 3
	createvisualtask AnimTask_FuConcertoPlayer, 2, 4
	waitbgfadein
	createvisualtask AnimTask_FuConcertoMusic, 2, SE_FU_CONCERTO_2
	createvisualtask AnimTask_FuConcertoBaton, 2, 9
	delay 40 @ tel 3
	createvisualtask AnimTask_FuConcertoStaff, 2, 108, 6, 0
	createvisualtask AnimTask_FuConcertoNotes, 2, 8, 6, 5, 38
	delay 40 @ tel 5
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 5, 1, 1, RGB(31, 26, 10)
	createvisualtask AnimTask_FuConcertoNotes, 2, 20, 3, 5, 32
	createvisualtask AnimTask_FuConcertoHit, 2, -12, -8
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 2, 0, 7, 1
	delay 20
	createvisualtask AnimTask_FuConcertoHit, 2, 12, 2
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 2, 0, 7, 1
	delay 20 @ tel 7: de roffel zwelt aan
	createvisualtask AnimTask_FuConcertoHit, 2, -4, 10
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 3, 0, 17, 1
	delay 10
	createvisualtask AnimTask_FuConcertoHit, 2, 10, -10
	delay 10
	createvisualtask AnimTask_FuConcertoHit, 2, -12, 0
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 8, 2, 1, RGB(31, 26, 10)
	delay 10
	createvisualtask AnimTask_FuConcertoHit, 2, 0, 0
	delay 12
	goto FuConcerto_Doek

@ ---- III. Finale: 8 tellen en de naklank
FuConcerto_Finale:
	createvisualtask AnimTask_FuConcertoPlayer, 2, 0
	createvisualtask AnimTask_FuConcertoPlayer, 2, 1
	createvisualtask AnimTask_FuConcertoPlayer, 2, 2
	delay 3
	createvisualtask AnimTask_FuConcertoPlayer, 2, 3
	createvisualtask AnimTask_FuConcertoPlayer, 2, 4
	delay 3
	createvisualtask AnimTask_FuConcertoPlayer, 2, 5
	createvisualtask AnimTask_FuConcertoPlayer, 2, 6
	waitbgfadein
	createvisualtask AnimTask_FuConcertoMusic, 2, SE_FU_CONCERTO_3
	createvisualtask AnimTask_FuConcertoBaton, 2, 11
	createvisualtask AnimTask_FuConcertoCrash, 2
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 10, 1, 1, RGB_WHITE
	delay 16
	createvisualtask AnimTask_FuConcertoStaff, 2, 118, 7, 0
	delay 4 @ tel 2
	createvisualtask AnimTask_FuConcertoNotes, 2, 36, 3, 7, 32
	delay 34
	createvisualtask AnimTask_FuConcertoHit, 2, -14, -8
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 2, 0, 30, 1
	delay 20
	createvisualtask AnimTask_FuConcertoHit, 2, 14, 4
	delay 20
	createvisualtask AnimTask_FuConcertoHit, 2, -8, 10
	delay 20
	createvisualtask AnimTask_FuConcertoHit, 2, 8, -12
	delay 6 @ tel 7: twee slagen
	createvisualtask AnimTask_FuConcertoHit, 2, -14, 0
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG | F_PAL_TARGET, 8, 1, 1, RGB(31, 26, 10)
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 4, 0, 4, 1
	delay 10
	createvisualtask AnimTask_FuConcertoHit, 2, 14, 0
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG | F_PAL_TARGET, 10, 1, 1, RGB(31, 26, 10)
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 5, 0, 4, 1
	delay 20 @ slotakkoord
	createvisualtask AnimTask_FuConcertoCrash, 2
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG | F_PAL_BATTLERS, 16, 3, 1, RGB_WHITE
	createvisualtask AnimTask_FuConcertoHit, 2, 0, 0
	createvisualtask AnimTask_FuConcertoHit, 2, -22, -12
	createvisualtask AnimTask_FuConcertoHit, 2, 22, -12
	createvisualtask AnimTask_FuConcertoHit, 2, -20, 14
	createvisualtask AnimTask_FuConcertoHit, 2, 20, 14
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 6, 0, 14, 1
	createvisualtask AnimTask_HorizontalShake, 5, ANIM_PLAYER_RIGHT, 5, 10
	delay 6
	createvisualtask AnimTask_FuConcertoPetals, 2, 14
	delay 30

FuConcerto_Doek:
	createvisualtask AnimTask_FuConcertoLeave, 2
	waitforvisualfinish
	createvisualtask AnimTask_FuConcertoMusicEnd, 2
	restorebg
	waitbgfadein
	end
