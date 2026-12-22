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

@ FU: animatie van Reclaim (signature Pumakay). Het veld wordt bos, wortels breken rond het doelwit door de grond en
@ knijpen het vast, het leven stroomt terug naar de gebruiker en er kiemen zaadjes (Leech Seed).
gBattleAnimMove_Reclaim::
	playsewithpan SE_M_PETAL_DANCE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 9, 14, 1, RGB(14, 31, 10)
	createvisualtask AnimTask_FuITintPal, 2, ANIM_TAG_ORBS, RGB(3, 12, 3), RGB(12, 28, 8), RGB(28, 31, 20)
	fadetobg BG_SNUGGLE_FOREVER
	waitbgfadeout
	waitbgfadein
	create_frenzy_plant_root_sprite ANIM_ATTACKER, 2, interpolate_percent=78, offset_x=-6, offset_y=8, subpriority=0, animation=0, duration=92
	playsewithpan SE_M_SCRATCH, SOUND_PAN_TARGET
	delay 6
	create_frenzy_plant_root_sprite ANIM_ATTACKER, 2, interpolate_percent=100, offset_x=22, offset_y=14, subpriority=0, animation=1, duration=86
	playsewithpan SE_M_SCRATCH, SOUND_PAN_TARGET
	delay 6
	create_frenzy_plant_root_sprite ANIM_ATTACKER, 2, interpolate_percent=100, offset_x=-22, offset_y=16, subpriority=0, animation=3, duration=80
	playsewithpan SE_M_SCRATCH, SOUND_PAN_TARGET
	delay 6
	create_frenzy_plant_root_sprite ANIM_ATTACKER, 2, interpolate_percent=100, offset_x=2, offset_y=18, subpriority=0, animation=2, duration=74
	playsewithpan SE_M_SCRATCH, SOUND_PAN_TARGET
	delay 10
	@ de wortels knijpen
	playsewithpan SE_M_VITAL_THROW2, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_ATTACKER, 2, x=0, y=4, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 12, 20, 1, RGB(8, 26, 6)
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 20, 1
	delay 12
	@ wat van de natuur is gaat terug
	call ReclaimLife
	call ReclaimLife
	call ReclaimLife
	call ReclaimLife
	call ReclaimLife
	delay 14
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 10, 10, 1, RGB(14, 31, 10)
	playsewithpan SE_M_POISON_POWDER, SOUND_PAN_ATTACKER
	create_leech_seed_sprite ANIM_TARGET, 2, initial_x=15, initial_y=0, target_x=-16, target_y=24, duration=28, wave_amplitude=-36
	delay 6
	create_leech_seed_sprite ANIM_TARGET, 2, initial_x=15, initial_y=0, target_x=0, target_y=24, duration=28, wave_amplitude=-32
	delay 6
	create_leech_seed_sprite ANIM_TARGET, 2, initial_x=15, initial_y=0, target_x=16, target_y=24, duration=28, wave_amplitude=-37
	delay 10
	loopsewithpan SE_M_TAIL_WHIP, SOUND_PAN_TARGET, 10, 4
	waitforvisualfinish
	restorebg
	waitbgfadeout
	waitbgfadein
	stopsound
	end
ReclaimLife:
	playsewithpan SE_M_GIGA_DRAIN, SOUND_PAN_TARGET
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=0, y=5, wave_amplitude=18, wave_period=26
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=-10, y=16, wave_amplitude=-28, wave_period=32
	delay 4
	create_absorption_orb_sprite ANIM_ATTACKER, 3, x=10, y=-6, wave_amplitude=30, wave_period=30
	delay 4
	return
