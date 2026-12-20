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

@ FU: fysieke Cosmic-moves Re-entry, Moonfall en Supernova (Jordi, 20 dec).
@ C-onderdelen in src/battle_anim_fu_e.c.

@ Re-entry: de gebruiker schiet omhoog, stort in close-up gloeiend door de dampkring (hitteschild, vlammen
@ razen omhoog langs), slaat recht van boven in op het doelwit en ketst verkoold terug (terugslag).
gBattleAnimMove_ReEntry::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_GRAY_SMOKE, 0, 13, 13, RGB(14, 13, 13)
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_THIN_RING, 0, 12, 12, RGB(31, 18, 4)
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuEReEntryLaunch, 2, 18
	delay 8
	playsewithpan SE_M_SKY_UPPERCUT, SOUND_PAN_ATTACKER
	waitforvisualfinish
	@ door de dampkring
	invisible ANIM_TARGET
	fadetobg BG_MAGMA_STORM
	waitbgfadeout
	createvisualtask AnimTask_StartSlidingBg, 5, 0x200, 0x1800, 0, -1
	createvisualtask AnimTask_FuEReEntryBurn, 2, 46
	waitbgfadein
	playsewithpan SE_M_SACRED_FIRE2, SOUND_PAN_MIDDLE
	shake_mon_or_platform velocity=2, shake_timer=1, shake_duration=36, type=SHAKE_BG_X
	loopsewithpan SE_M_FLAME_WHEEL, SOUND_PAN_MIDDLE, 7, 5
	delay 20
	playsewithpan SE_M_HEAT_WAVE, SOUND_PAN_MIDDLE
	delay 2
	@ de klap: recht van boven, de vlammenzee raast nog langs
	visible ANIM_TARGET
	playsewithpan SE_M_SACRED_FIRE, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuEReEntryPlunge, 2, 10
	delay 10
	@ inslag
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, (F_PAL_BG | F_PAL_BATTLERS), 16, 2, 2, RGB(31, 30, 22)
	createvisualtask AnimTask_FuESquash, 2, ANIM_TARGET, 28, 256
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 2, 0, 0, 1, 0
	createsprite gFuEThinRingSpriteTemplate, ANIM_TARGET, 3, ANIM_TARGET, 22, 0x80, 0x200, 0x50, 20
	createvisualtask AnimTask_FuEBurst, 2, ANIM_TARGET, 10, 72, 24, 5, 24, 0, 0
	createvisualtask AnimTask_FuEBurst, 2, ANIM_TARGET, 6, 36, 8, 0, 20, 0, 8
	shake_mon_or_platform velocity=5, shake_timer=1, shake_duration=22, type=SHAKE_BG_Y
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 12, 1
	delay 3
	unloadspritegfx ANIM_TAG_FU_HEAT_SHIELD  @ VRAM vrij voor dubbelgevechten
	unloadspritepal ANIM_TAG_FU_HEAT_SHIELD
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 2, -18, -10, 1, 0
	delay 3
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 2, 18, -2, 1, 0
	delay 3
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 2, -4, 14, 1, 0
	delay 3
	@ terugslag: ketst af en tuimelt verkoold terug
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuEBounceBack, 2, 22, 44, 1, 1
	restorebg
	waitbgfadeout
	setarg 7, -1
	waitbgfadein
	waitforvisualfinish
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 5, F_PAL_ATTACKER, 14, 1, 2, RGB(31, 4, 4)
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 4, 0, 8, 1
	createvisualtask AnimTask_FuEBurst, 2, ANIM_ATTACKER, 6, 24, 6, -1, 16, 1, 20
	delay 10
	createvisualtask AnimTask_FuECoolDown, 2, 30
	waitforvisualfinish
	end

@ Moonfall: in de sterrenhemel verschijnt de maan; een brok breekt los en stort steeds groter op het
@ doelwit (dat in zijn schaduw valt); inslag met witte flits, brokstukken, stofwolken en schokgolf.
gBattleAnimMove_Moonfall::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_GRAY_SMOKE, 0, 12, 12, RGB(22, 22, 25)
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_THIN_RING, 0, 13, 13, RGB(28, 28, 31)
	fadetobg BG_COSMIC
	waitbgfadeout
	waitbgfadein
	playsewithpan SE_M_MOONLIGHT, SOUND_PAN_TARGET
	createsprite gFuEMoonSpriteTemplate, ANIM_TARGET, 2
	createvisualtask AnimTask_FuFlash, 5, F_PAL_ATTACKER, 10, 10, 1, RGB(26, 26, 31)
	delay 22
	@ de brok breekt los en valt
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_TARGET
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_MOON, 0, 14, 0, RGB_WHITE
	createvisualtask AnimTask_FuEMoonfall, 2, 40
	delay 12
	playsewithpan SE_M_SKY_UPPERCUT, SOUND_PAN_TARGET
	delay 16
	playsewithpan SE_M_BLIZZARD, SOUND_PAN_TARGET
	delay 12
	@ inslag
	createvisualtask AnimTask_FuEMoonfallEnd, 2
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, (F_PAL_BG | F_PAL_BATTLERS), 16, 3, 2, RGB_WHITE
	createvisualtask AnimTask_FuESquash, 2, ANIM_TARGET, 32, 300
	createvisualtask AnimTask_FuEBurst, 2, ANIM_TARGET, 16, 88, 28, 5, 30, 2, -6
	createvisualtask AnimTask_FuEBurst, 2, ANIM_TARGET, 8, 40, 10, -1, 24, 1, 4
	createvisualtask AnimTask_FuEGroundDust, 2, 4, 80, 30
	createsprite gFuEThinRingSpriteTemplate, ANIM_TARGET, 3, ANIM_TARGET, 22, 0x60, 0x200, 0x50, 22
	shake_mon_or_platform velocity=6, shake_timer=1, shake_duration=28, type=SHAKE_BG_Y
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 5, 0, 14, 1
	delay 4
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuEBurst, 2, ANIM_TARGET, 8, 40, 16, 4, 24, 2, 4
	delay 4
	createsprite gFuEThinRingSpriteTemplate, ANIM_TARGET, 3, ANIM_TARGET, 22, 0x40, 0x1C0, 0x40, 18
	delay 10
	waitforvisualfinish
	restorebg
	waitbgfadeout
	setarg 7, -1
	waitbgfadein
	end

@ Supernova: achter de gebruiker zwelt een rode reus op (de gebruiker gloeit rood mee), die stort in tot een
@ wit-heet kerntje (licht wordt naar binnen gezogen), het kerntje schiet op het doelwit af en ontploft: wit
@ scherm, ringen en een schokgolf van sterren over het hele scherm, een paarse nevel; de gebruiker blijft grauw
@ en uitgeput achter. De Pokémon-sprites bewegen niet (Jordi, 20 dec); alleen het doelwit schudt bij de inslag.
gBattleAnimMove_Supernova::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_CIRCLE_OF_LIGHT, 0, 14, 14, RGB(31, 6, 2)
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_THIN_RING, 0, 12, 12, RGB(31, 12, 4)
	fadetobg BG_COSMIC
	waitbgfadeout
	createvisualtask AnimTask_FuEBgDim, 2, 11, 30, RGB(1, 0, 3)
	waitbgfadein
	@ rode reus
	playsewithpan SE_M_COSMIC_POWER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuEStarSwell, 2, 40
	delay 10
	createsprite gFuEThinRingSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 4, 0x80, 0x1C0, 0x100, 16
	delay 6
	playsewithpan SE_M_HEAT_WAVE, SOUND_PAN_ATTACKER
	delay 6
	createsprite gFuEThinRingSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 4, 0xC0, 0x220, 0x100, 16
	delay 12
	createsprite gFuEThinRingSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 4, 0x100, 0x280, 0x100, 14
	waitforvisualfinish
	@ instorting
	playsewithpan SE_M_MINIMIZE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 5, F_PAL_BG, 10, 6, 1, RGB_WHITE
	createvisualtask AnimTask_FuEStarCollapse, 2, 32
	createsprite gFuECosmicRingSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 0x200, 0x20, 0x100, 12
	delay 8
	playsewithpan SE_M_CHARGE, SOUND_PAN_ATTACKER
	createsprite gFuECosmicRingSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 0x200, 0x20, 0x100, 12
	delay 8
	createsprite gFuECosmicRingSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 0x200, 0x20, 0x100, 12
	waitforvisualfinish
	@ uitval van het kerntje
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuEStarDash, 2, 8
	delay 8
	@ ontploffing; de gebruiker blijft grauw (niet mee in de flits)
	createvisualtask AnimTask_FuEStarSpent, 2, 84
	createvisualtask AnimTask_FuEBgDimEnd, 2
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, (F_PAL_BG | F_PAL_TARGET), 16, 8, 1, RGB_WHITE
	createsprite gFuECosmicGlowSpriteTemplate, ANIM_TARGET, 1, ANIM_TARGET, 0, 0x30, 0x1F0, 0x100, 26
	createsprite gFuECosmicRingSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0x40, 0x200, 0x100, 22
	createvisualtask AnimTask_FuEBurst, 2, ANIM_TARGET, 16, 112, 16, 0, 26, 3, 0
	createvisualtask AnimTask_FuEBurst, 2, ANIM_TARGET, 8, 64, 16, 0, 22, 4, 0
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 2, 0, 0, 1, 0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 14, 1
	delay 4
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createsprite gFuEThinRingSpriteTemplate, ANIM_TARGET, 3, ANIM_TARGET, 20, 0x60, 0x200, 0x50, 22
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 2, -20, -12, 1, 0
	delay 3
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 2, 20, -4, 1, 0
	delay 3
	createsprite gFuECosmicRingSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0x40, 0x1C0, 0x100, 20
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 2, -6, 14, 1, 0
	delay 14
	@ nevel
	createvisualtask AnimTask_FuFlash, 5, F_PAL_BG, 12, 16, 1, RGB(20, 6, 28)
	waitforvisualfinish
	restorebg
	waitbgfadeout
	setarg 7, -1
	waitbgfadein
	end
