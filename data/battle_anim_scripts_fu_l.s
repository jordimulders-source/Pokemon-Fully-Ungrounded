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

@ FU: animatie van Calamity (signature Blasphlamous, Fire, special), ronde 3: inhoud van ronde 1, alleen sneller (Jordi: "iets aan de lange kant", "hij moest alleen sneller").
@ Het wordt donker en rood, Blasphlamous gloeit op, helse dwaallichten zweven bij hem en
@ vliegen (sneller dan bij Will-O-Wisp) naar het doelwit, onder het doelwit barsten paarse helvlammen op, en dan het ongeluk:
@ drie flitsen op het doelwit in rood, geel en lichtblauw (brand, verlamming, bevriezing).
@ Beide battlers blijven op hun plek (docs/lessen/CODE.md); alleen het doelwit schudt.
gBattleAnimMove_Calamity::
	monbg ANIM_DEF_PARTNER
	splitbgprio_foes ANIM_TARGET
	playsewithpan SE_M_SACRED_FIRE2, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 0, 13, RGB(5, 0, 0)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 1, 0, 9, RGB(31, 6, 0)
	delay 4
	playsewithpan SE_M_EMBER, SOUND_PAN_ATTACKER
	createvisualtask SoundTask_AdjustPanningVar, 2, SOUND_PAN_ATTACKER, SOUND_PAN_ATTACKER, 1, 0
	createsprite gFuLFastWispOrbSpriteTemplate, ANIM_ATTACKER, 2, 0, 0, 0
	delay 2
	createsprite gFuLFastWispOrbSpriteTemplate, ANIM_ATTACKER, 3, 0, 0, 1
	delay 2
	createsprite gFuLFastWispOrbSpriteTemplate, ANIM_ATTACKER, 4, 0, 0, 2
	delay 2
	createsprite gFuLFastWispOrbSpriteTemplate, ANIM_ATTACKER, 4, 0, 0, 3
	delay 12
	createvisualtask SoundTask_AdjustPanningVar, 2, SOUND_PAN_ATTACKER, SOUND_PAN_TARGET, 6, 0
	waitforvisualfinish
	splitbgprio_all
	playsewithpan SE_M_SACRED_FIRE2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 32, 1
	call CalamityGeyser
	call CalamityGeyser
	call CalamityGeyser
	createsprite gLargeFlameScatterSpriteTemplate, ANIM_TARGET, 2, 0, 0, 30, 30, -1, 0
	createsprite gLargeFlameScatterSpriteTemplate, ANIM_TARGET, 2, 0, 0, 30, 30, 0, 1
	createsprite gLargeFlameScatterSpriteTemplate, ANIM_TARGET, 2, 0, 0, 30, 30, 2, 1
	createsprite gLargeFlameScatterSpriteTemplate, ANIM_TARGET, 2, 0, 0, 30, 30, -1, -1
	waitforvisualfinish
	playsewithpan SE_M_TRI_ATTACK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 14, 1, 3, RGB(31, 6, 0)
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 6, 1
	delay 7
	playsewithpan SE_M_TRI_ATTACK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 14, 1, 3, RGB(31, 28, 2)
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 6, 1
	delay 7
	playsewithpan SE_M_TRI_ATTACK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 2, F_PAL_TARGET, 14, 1, 3, RGB(12, 26, 31)
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 6, 1
	waitforvisualfinish
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 0, 9, 0, RGB(31, 6, 0)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 13, 0, RGB(5, 0, 0)
	waitforvisualfinish
	clearmonbg ANIM_DEF_PARTNER
	end

CalamityGeyser:
	createsprite gFuLCalamityGeyserSpriteTemplate, ANIM_TARGET, 4, ANIM_TARGET, -4, 16
	delay 0
	createsprite gFuLCalamityGeyserSpriteTemplate, ANIM_TARGET, 4, ANIM_TARGET, 4109, 16
	delay 0
	createsprite gFuLCalamityGeyserSpriteTemplate, ANIM_TARGET, 4, ANIM_TARGET, 4, 16
	delay 0
	createsprite gFuLCalamityGeyserSpriteTemplate, ANIM_TARGET, 4, ANIM_TARGET, -16, 16
	delay 2
	return
