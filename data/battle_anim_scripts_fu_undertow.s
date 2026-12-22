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

@ FU: animatie van Undertow (signature Yakuray); onderdelen in src/battle_anim_fu_undertow.c.
@ Het licht gaat uit, een draaikolk uit de onderwereld opent zich onder het doelwit, zielen cirkelen erin omlaag en
@ handen van de doden trekken het doelwit mee.
gBattleAnimMove_Undertow::
	createvisualtask AnimTask_FuITintPal, 2, ANIM_TAG_PURPLE_HAND_OUTLINE, RGB(4, 4, 14), RGB(10, 18, 27), RGB(24, 31, 31)
	createvisualtask AnimTask_FuITintPal, 2, ANIM_TAG_GHOSTLY_SPIRIT, RGB(4, 5, 14), RGB(12, 20, 27), RGB(26, 31, 31)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 0, 12, RGB(1, 3, 9)
	playsewithpan SE_M_NIGHTMARE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 8, 12, 1, RGB(10, 20, 28)
	delay 22
	playsewithpan SE_M_WHIRLPOOL, SOUND_PAN_TARGET
	call UndertowWhirl
	createvisualtask AnimTask_FuUndertowSouls, 2, 8
	call UndertowWhirl
	createvisualtask AnimTask_FuUndertowHands, 2
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 9, 52, 1, RGB(3, 7, 17)
	delay 18
	playsewithpan SE_M_DIVE, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 24, 1
	call UndertowWhirl
	delay 22
	@ de ruk omlaag
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createsprite gWaterHitSplatSpriteTemplate, ANIM_TARGET, 1, 0, 10, ANIM_TARGET, 0
	shake_mon_or_platform velocity=3, shake_timer=1, shake_duration=14, type=SHAKE_BG_Y
	waitforvisualfinish
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 12, 0, RGB(1, 3, 9)
	waitforvisualfinish
	stopsound
	end
UndertowWhirl:
	createsprite gWhirlpoolSpriteTemplate, ANIM_TARGET, 2, 0, 28, 384, 50, 8, 50, ANIM_TARGET
	delay 2
	createsprite gWhirlpoolSpriteTemplate, ANIM_TARGET, 2, 0, 32, 240, 40, 11, -46, ANIM_TARGET
	delay 2
	createsprite gWhirlpoolSpriteTemplate, ANIM_TARGET, 2, 0, 33, 416, 40, 4, 42, ANIM_TARGET
	delay 2
	createsprite gWhirlpoolSpriteTemplate, ANIM_TARGET, 2, 0, 31, 288, 45, 6, -42, ANIM_TARGET
	delay 2
	createsprite gWhirlpoolSpriteTemplate, ANIM_TARGET, 2, 0, 28, 448, 45, 11, 46, ANIM_TARGET
	delay 2
	return
