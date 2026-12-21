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

@ FU: animaties van Derail (signature Wagogogon/Hexpress) en Full Steam (Hexpress); onderdelen in
@ src/battle_anim_fu_i.c. Beide battlers blijven op hun plek (docs/lessen/CODE.md): de vaart zit in de
@ high-speed-achtergrond, het spoor achter de gebruiker en de deeltjes die over het veld razen.
@ Alleen het geraakte doelwit (en bij Derail de gebruiker door de terugslag) schudt kort.

@ Derail: spookgroene gloed, de achtergrond raast groen voorbij, spookvlammen en losgerammeld roestig
@ schroot blijven achter, een stroom spookvuur dendert naar het doelwit, harde inslag met rondvliegend
@ schroot, en daarna de terugslag: de gebruiker schudt, licht roestrood op en verliest zelf ook wat schroot.
gBattleAnimMove_Derail::
	createvisualtask AnimTask_FuITintPal, 2, ANIM_TAG_PURPLE_FLAME, RGB(1, 9, 4), RGB(6, 27, 11), RGB(26, 31, 24)
	createvisualtask AnimTask_FuITintPal, 2, ANIM_TAG_TORN_METAL, RGB(5, 3, 2), RGB(19, 9, 4), RGB(30, 21, 12)
	createvisualtask AnimTask_FuITintPal, 2, ANIM_TAG_IMPACT, RGB(2, 12, 5), RGB(10, 30, 13), RGB(28, 31, 26)
	waitforvisualfinish
	playsewithpan SE_M_CONFUSE_RAY, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 1, 0, 9, RGB(6, 28, 10)
	createvisualtask AnimTask_FuIBurst, 2, ANIM_ATTACKER, 6, 20, 6, -2, 18, 0, 0
	waitforvisualfinish
	call FuIHighSpeedBg
	createvisualtask AnimTask_FuITintBg, 2, 7, RGB(2, 14, 5)
	loopsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_ATTACKER, 6, 5
	createvisualtask AnimTask_FuITrail, 2, 0, 34, 2, 44, -1, 18, 0, 14
	createvisualtask AnimTask_FuITrail, 2, 2, 30, 12, 30, 4, 22, 4, 10
	delay 6
	loopsewithpan SE_M_VICEGRIP, SOUND_PAN_ATTACKER, 7, 3
	delay 12
	playsewithpan SE_M_NIGHTMARE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuIRush, 2, 0, 14, 1, 8, 16, 0
	delay 20
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 14, 2, 3, RGB_WHITE
	createsprite gBasicHitSplatSpriteTemplate, ANIM_TARGET, 2, 0, 0, ANIM_TARGET, 3
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 5, 0, 12, 1
	createvisualtask AnimTask_FuIBurst, 2, ANIM_TARGET, 5, 52, 16, 4, 30, 2, 1
	createvisualtask AnimTask_FuIBurst, 2, ANIM_TARGET, 8, 40, 10, -1, 16, 0, 0
	delay 4
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_TARGET
	createsprite gBasicHitSplatSpriteTemplate, ANIM_TARGET, 2, -12, 10, ANIM_TARGET, 2
	delay 4
	createsprite gBasicHitSplatSpriteTemplate, ANIM_TARGET, 2, 12, -10, ANIM_TARGET, 2
	createvisualtask AnimTask_FuIBurst, 2, ANIM_TARGET, 3, 40, 12, 4, 26, 2, 0
	delay 14
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 2, F_PAL_ATTACKER, 11, 2, 2, RGB(27, 9, 3)
	createvisualtask AnimTask_ShakeMon, 5, ANIM_ATTACKER, 3, 0, 6, 1
	createvisualtask AnimTask_FuIBurst, 2, ANIM_ATTACKER, 3, 30, 8, 4, 22, 2, 2
	waitforvisualfinish
	stopsound
	call FuIUnsetBg
	waitforvisualfinish
	end

@ Full Steam: drie stoomstoten die steeds sneller komen (tsjoek... tsjoek.. tsjoek), dan volle stoom:
@ de achtergrond raast roetgrijs voorbij, een stoomspoor blijft achter, een stoomwolk dendert naar het doelwit
@ en het staal slaat in: witte flits, metalen klap, rondvliegende staalsplinters en een stoomexplosie.
gBattleAnimMove_FullSteam::
	createvisualtask AnimTask_FuITintPal, 2, ANIM_TAG_GRAY_SMOKE, RGB(15, 16, 18), RGB(25, 26, 28), RGB(31, 31, 31)
	createvisualtask AnimTask_FuITintPal, 2, ANIM_TAG_TORN_METAL, RGB(4, 4, 6), RGB(16, 17, 19), RGB(30, 30, 31)
	createvisualtask AnimTask_FuITintPal, 2, ANIM_TAG_IMPACT, RGB(9, 9, 11), RGB(22, 23, 25), RGB(31, 31, 31)
	waitforvisualfinish
	playsewithpan SE_M_HAZE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuIBurst, 2, ANIM_ATTACKER, 5, 22, 6, -2, 24, 1, 0
	delay 14
	playsewithpan SE_M_HAZE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuIBurst, 2, ANIM_ATTACKER, 5, 26, 6, -2, 22, 1, 0
	delay 9
	playsewithpan SE_M_HAZE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuIBurst, 2, ANIM_ATTACKER, 6, 30, 6, -2, 20, 1, 0
	waitforvisualfinish
	call FuIHighSpeedBg
	createvisualtask AnimTask_FuITintBg, 2, 9, RGB(5, 4, 4)
	loopsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_ATTACKER, 6, 5
	createvisualtask AnimTask_FuITrail, 2, 1, 34, 2, 52, -2, 20, 0, 12
	delay 16
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuIRush, 2, 1, 10, 2, 9, 12, 0
	delay 24
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 2, F_PAL_BG, 14, 2, 3, RGB_WHITE
	createsprite gBasicHitSplatSpriteTemplate, ANIM_TARGET, 2, 0, 0, ANIM_TARGET, 3
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 5, 0, 12, 1
	createvisualtask AnimTask_FuIBurst, 2, ANIM_TARGET, 5, 50, 14, 4, 28, 2, 1
	createvisualtask AnimTask_FuIBurst, 2, ANIM_TARGET, 7, 34, 8, -2, 24, 1, 0
	delay 5
	playsewithpan SE_M_HARDEN, SOUND_PAN_TARGET
	createsprite gBasicHitSplatSpriteTemplate, ANIM_TARGET, 2, 10, -8, ANIM_TARGET, 2
	waitforvisualfinish
	stopsound
	call FuIUnsetBg
	waitforvisualfinish
	end

@ kopie van SetHighSpeedBg/UnsetBackground (lokale labels in battle_anim_scripts.s)
FuIHighSpeedBg:
	createvisualtask AnimTask_GetAttackerSide, 2
	jumprettrue FuIHighSpeedBgPlayer
	fadetobg BG_HIGHSPEED_OPPONENT
	goto FuIHighSpeedBgFade
FuIHighSpeedBgPlayer:
	fadetobg BG_HIGHSPEED_PLAYER
FuIHighSpeedBgFade:
	waitbgfadeout
	createvisualtask AnimTask_StartSlidingBg, 5, -2304, 0, 1, -1
	waitbgfadein
	return

FuIUnsetBg:
	restorebg
	waitbgfadeout
	setarg 7, -1
	waitbgfadein
	return
