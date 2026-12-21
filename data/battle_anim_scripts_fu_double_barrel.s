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

@ FU: animatie van Double Barrel (signature Krassault); onderdelen in src/battle_anim_fu_double_barrel.c.
@ De move raakt twee keer en speelt dit script per treffer: eerst vuurt het ene tentakelkanon, dan het andere
@ (gAnimMoveTurn). Het tweede schot slaat harder in. Battlers blijven op hun plek; de gebruiker trilt van de terugslag.
gBattleAnimMove_DoubleBarrel::
	createvisualtask AnimTask_FuBarrelLoadPal, 2
	delay 1
	playsewithpan SE_M_HARDEN, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuBarrelCharge, 2
	delay 11
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuBarrelFire, 2
	createvisualtask AnimTask_ShakeMon, 5, ANIM_ATTACKER, 2, 1, 5, 1
	delay 13
	jumpifmoveturn 1, DoubleBarrelSecondHit
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, 0, 8, 1, 1
	createvisualtask AnimTask_FuBarrelImpact, 2
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 3, 0, 8, 1
	waitforvisualfinish
	end

DoubleBarrelSecondHit:
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 2, (F_PAL_BG | F_PAL_TARGET), 12, 2, 2, RGB_WHITE
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, 0, 8, 1, 1
	createvisualtask AnimTask_FuBarrelImpact, 2
	createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 5, 0, 12, 1
	delay 5
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, 16, 16, 1, 1
	delay 5
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, -16, -2, 1, 1
	waitforvisualfinish
	end
