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

@ FU: animatie van Siren Song (signature Jynx (regional), sirene); onderdelen in src/battle_anim_fu_siren_song.c.
@ Het wordt nacht op zee, twee slierten noten zweven naar het doelwit, cirkelen eromheen en sluiten zich.
@ Alle battlers blijven op hun plek (docs/lessen/CODE.md).
gBattleAnimMove_SirenSong::
	createvisualtask AnimTask_FuSirenSongLoadPal, 2
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 0, 11, RGB(2, 4, 13)
	delay 14
	panse SE_M_SING, SOUND_PAN_ATTACKER, SOUND_PAN_TARGET, +2, 0
	createvisualtask AnimTask_FuSirenSongNotes, 2
	delay 52
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 3, 0, 8, RGB(24, 9, 22)
	delay 86
	playsewithpan SE_M_PSYBEAM2, SOUND_PAN_TARGET
	delay 12
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 7, 1, 1, RGB(31, 20, 29)
	create_basic_hitsplat_sprite ANIM_ATTACKER, 2, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 12, 1
	waitforvisualfinish
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 1, 8, 0, RGB(24, 9, 22)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 11, 0, RGB(2, 4, 13)
	waitforvisualfinish
	stopsound
	end
