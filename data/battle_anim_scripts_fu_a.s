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

@ FU: animaties van de Cosmic-moves (Stardust, Shooting Star, Orbit, Pulsar).
@ C-code en partikels: src/battle_anim_fu_a.c (kosmisch palet fu_cosmic.pal).

@ Stardust: glinsterend sterrenstof waait in golvende stromen naar het doelwit
@ en blijft daar nog even fonkelen.
gBattleAnimMove_Stardust::
	simple_palette_blend selector=F_PAL_BG, delay=-2, initial_blend_y=0, target_blend_y=12, color=RGB(2, 1, 8)
	waitforvisualfinish
	panse SE_M_MIST, SOUND_PAN_ATTACKER, SOUND_PAN_TARGET, +2, 0
	createvisualtask AnimTask_FuStardust, 2, 30, 2, 24, 18, 3
	delay 22
	playsewithpan SE_M_HEAL_BELL, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 1, 0, 20, 1
	blend_color_cycle selector=F_PAL_TARGET, delay=1, num_blends=2, initial_blend_y=0, target_blend_y=7, color=RGB(22, 18, 31)
	createsprite gFuCosmicStarOnMonSpriteTemplate, ANIM_TARGET, 3, -12, -10, ANIM_TARGET, 0, 0
	delay 7
	createsprite gFuCosmicStarOnMonSpriteTemplate, ANIM_TARGET, 3, 14, 4, ANIM_TARGET, 0, 0
	delay 7
	playsewithpan SE_SHINY, SOUND_PAN_TARGET
	createsprite gFuCosmicStarOnMonSpriteTemplate, ANIM_TARGET, 3, -4, 14, ANIM_TARGET, 0, 0
	delay 7
	createsprite gFuCosmicStarOnMonSpriteTemplate, ANIM_TARGET, 3, 10, -16, ANIM_TARGET, 0, 0
	waitforvisualfinish
	simple_palette_blend selector=F_PAL_BG, delay=-4, initial_blend_y=12, target_blend_y=0, color=RGB(2, 1, 8)
	waitforvisualfinish
	end

@ Shooting Star: de gebruiker schiet als een lichtflits omhoog uit beeld en slaat
@ als vallende ster met een lichtstaart op het doelwit in.
gBattleAnimMove_ShootingStar::
	simple_palette_blend selector=F_PAL_BG, delay=-4, initial_blend_y=0, target_blend_y=12, color=RGB(2, 1, 8)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 0, 0, 14, RGB(29, 27, 31)
	playsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuShootingStarLaunch, 2, 8, 0, 0, 0, 0
	delay 7
	playsewithpan SE_M_SWIFT, SOUND_PAN_TARGET
	createsprite gFuCometSpriteTemplate, ANIM_TARGET, 2, 100, -60, 12
	delay 12
	playsewithpan SE_M_VITAL_THROW2, SOUND_PAN_TARGET
	createsprite gFuCosmicRingSpriteTemplate, ANIM_TARGET, 2, 0, 0, ANIM_TARGET, 1
	createsprite gFuCosmicStarOnMonSpriteTemplate, ANIM_TARGET, 2, 0, 0, ANIM_TARGET, 0, 0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 10, 1
	createvisualtask AnimTask_FuFlash, 5, F_PAL_TARGET, 14, 6, 1, RGB_WHITE
	delay 5
	createsprite gFuCosmicStarOnMonSpriteTemplate, ANIM_TARGET, 2, -16, -8, ANIM_TARGET, 0, 0
	createsprite gFuCosmicStarOnMonSpriteTemplate, ANIM_TARGET, 2, 16, 10, ANIM_TARGET, 0, 0
	delay 4
	createvisualtask AnimTask_FuShootingStarReturn, 2, 8, 0, 0, 0, 0
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 0, 14, 0, RGB(29, 27, 31)
	waitforvisualfinish
	simple_palette_blend selector=F_PAL_BG, delay=-4, initial_blend_y=12, target_blend_y=0, color=RGB(2, 1, 8)
	waitforvisualfinish
	end

@ Orbit: de gebruiker draait in een baan om het doelwit (achterlangs kleiner),
@ laat een spoor van sterretjes achter en slaat vanuit de baan toe.
gBattleAnimMove_Orbit::
	simple_palette_blend selector=F_PAL_BG, delay=-4, initial_blend_y=0, target_blend_y=12, color=RGB(2, 1, 8)
	createvisualtask AnimTask_FuOrbit, 2, 46, 16, 0, 0, 0
	playsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_ATTACKER
	delay 10
	loopsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_TARGET, 10, 4
	delay 43
	playsewithpan SE_M_VITAL_THROW2, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 1, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createsprite gFuCosmicStarOnMonSpriteTemplate, ANIM_TARGET, 1, 0, 0, ANIM_TARGET, 0, 0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 8, 1
	waitforvisualfinish
	simple_palette_blend selector=F_PAL_BG, delay=-4, initial_blend_y=12, target_blend_y=0, color=RGB(2, 1, 8)
	waitforvisualfinish
	end

@ Pulsar (per treffer): een draaiende neutronenster flitst op vóór de gebruiker,
@ twee lichtbundels zwiepen rond als een vuurtoren en de puls schiet naar het doelwit.
gBattleAnimMove_Pulsar::
	simple_palette_blend selector=F_PAL_BG, delay=-4, initial_blend_y=0, target_blend_y=12, color=RGB(2, 1, 8)
	createsprite gFuPulsarCoreSpriteTemplate, ANIM_ATTACKER, 2, 24, -4, 20, 12
	playsewithpan SE_M_LOCK_ON, SOUND_PAN_ATTACKER
	delay 3
	createsprite gFuCosmicRingSpriteTemplate, ANIM_ATTACKER, 3, 24, -4, 2, 1
	createsprite gFuPulseBoltSpriteTemplate, ANIM_TARGET, 2, 24, -4, 8, 0
	delay 2
	createsprite gFuPulseBoltSpriteTemplate, ANIM_TARGET, 2, 24, -4, 8, -8
	delay 2
	createsprite gFuPulseBoltSpriteTemplate, ANIM_TARGET, 2, 24, -4, 8, 8
	delay 4
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createsprite gFuCosmicRingSpriteTemplate, ANIM_TARGET, 2, 0, 0, ANIM_TARGET, 1
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 5, 1
	createvisualtask AnimTask_FuFlash, 5, F_PAL_TARGET, 12, 2, 2, RGB_WHITE
	waitforvisualfinish
	simple_palette_blend selector=F_PAL_BG, delay=-4, initial_blend_y=12, target_blend_y=0, color=RGB(2, 1, 8)
	waitforvisualfinish
	end
