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

@ FU: animatie van Crush Depth (signature Regiaqua); onderdelen in src/battle_anim_fu_crush_depth.c.
@ Alles zinkt: het water glijdt omhoog, bellen stijgen op en het wordt in drie stappen donkerder. Bij elke stap knijpt
@ de druk het doelwit verder samen (ringen die krimpen), tot de klap op de bodem.
gBattleAnimMove_CrushDepth::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_THIN_RING, 0, 14, 14, RGB(10, 28, 28)
	fadetobg BG_WATER_2
	waitbgfadeout
	createvisualtask AnimTask_StartSlidingBg, 5, 0, 0x300, 0, -1
	waitbgfadein
	playsewithpan SE_M_DIVE, SOUND_PAN_MIDDLE
	createvisualtask AnimTask_FuCrushBubbles, 2, 84
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 6, RGB(0, 2, 8)
	delay 14
	createvisualtask AnimTask_FuCrushSqueeze, 2
	call CrushDepthPressure
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 6, 10, RGB(0, 2, 8)
	delay 30
	call CrushDepthPressure
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 10, 14, RGB(0, 2, 8)
	delay 30
	call CrushDepthPressure
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 14, 1
	delay 18
	@ de klap op de bodem
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createsprite gWaterHitSplatSpriteTemplate, ANIM_TARGET, 1, 0, 0, ANIM_TARGET, 0
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 14, 3, 1, RGB(12, 31, 28)
	createsprite gThinRingExpandingSpriteTemplate, ANIM_TARGET, 4, 0, 0, 1, 0
	shake_mon_or_platform velocity=3, shake_timer=1, shake_duration=14, type=SHAKE_BG_Y
	waitforvisualfinish
	restorebg
	waitbgfadeout
	setarg 7, -1
	waitbgfadein
	end
CrushDepthPressure:
	playsewithpan SE_M_STRENGTH, SOUND_PAN_TARGET
	createsprite gThinRingShrinkingSpriteTemplate, ANIM_TARGET, 4, 0, 0, 1, 0
	return
