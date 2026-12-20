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

@ FU: fysieke Cosmic-moves Gravity Assist, Barycenter en Liftoff (Jordi, 20 dec), thema "sterk tegen snelle Pokémon".
@ Sprites en taken in src/battle_anim_fu_f.c; inslagsterren uit src/battle_anim_fu_d.c.

@ Gravity Assist (r2, de battlers blijven staan): de baan om het doelwit licht op, een komeet (de vaart van de
@ gebruiker) schiet uit de gebruiker, slingert er twee keer steeds sneller omheen (de ruimte raast mee), zwaait
@ naar buiten en knalt er vol op.
gBattleAnimMove_GravityAssist::
	fadetobg BG_COSMIC
	waitbgfadeout
	createvisualtask AnimTask_StartSlidingBg, 5, 0x100, 0, 1, -1
	waitbgfadein
	playsewithpan SE_M_MORNING_SUN, SOUND_PAN_TARGET
	createsprite gFuOrbitRingSpriteTemplate, ANIM_TARGET, 65, 0, 0, 74
	createvisualtask AnimTask_FuFlash, 5, F_PAL_TARGET, 9, 4, 1, RGB(20, 12, 31)
	createvisualtask AnimTask_FuFlash, 5, F_PAL_ATTACKER, 12, 4, 1, RGB(31, 28, 12)
	delay 6
	@ de komeet vertrekt uit de gebruiker
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gThinRingExpandingSpriteTemplate, ANIM_ATTACKER, 3, 0, 0, 0, 0
	createvisualtask AnimTask_FuGravityAssistOrbit, 2
	delay 10
	loopsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_TARGET, 9, 3
	delay 16
	createvisualtask AnimTask_StartSlidingBg, 5, 0x500, 0, 1, -1
	createsprite gFuOrbitRingSpriteTemplate, ANIM_TARGET, 2, 0, 3, 14
	loopsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_TARGET, 5, 3
	delay 14
	createvisualtask AnimTask_StartSlidingBg, 5, 0x600, 0, 1, -1
	createsprite gFuOrbitRingSpriteTemplate, ANIM_TARGET, 2, 0, 3, 14
	createvisualtask AnimTask_FuFlash, 5, F_PAL_BG, 8, 4, 1, RGB(31, 28, 12)
	delay 10
	@ uitzwaaien
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, F_PAL_TARGET, 10, 4, 1, RGB(20, 12, 31)
	delay 9
	@ inslag: de ruimte staat stil
	createvisualtask AnimTask_StartSlidingBg, 5, -0xC00, 0, 1, -1
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, F_PAL_BG, 16, 3, 16, RGB_BLACK
	createvisualtask AnimTask_FuFlash, 5, F_PAL_TARGET, 16, 3, 16, RGB_WHITE
	create_basic_hitsplat_sprite ANIM_TARGET, 1, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 6, 0, 10, 1
	delay 4
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, (F_PAL_BG | F_PAL_BATTLERS), 12, 2, 1, RGB(28, 22, 31)
	createsprite gFuOrbitRingSpriteTemplate, ANIM_TARGET, 2, 0, 3, 20
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, 0, 4, 1, 0
	call FuF_StarBurst
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 8, 1
	delay 3
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, -16, -8, 1, 0
	delay 3
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createsprite gExplosionSpriteTemplate, ANIM_TARGET, 3, 16, -2, 1, 0
	delay 12
	restorebg
	waitbgfadeout
	setarg 7, -1
	waitbgfadein
	waitforvisualfinish
	end

@ Barycenter: een lichtend zwaartepunt verschijnt tussen de twee; gebruiker en doelwit draaien er als een
@ dubbelster omheen, de klap, en dan springt de snelheid over (goud naar de gebruiker, paars naar het doelwit).
gBattleAnimMove_Barycenter::
	fadetobg BG_COSMIC
	waitbgfadeout
	waitbgfadein
	playsewithpan SE_M_MORNING_SUN, 0
	createsprite gFuBarycenterCoreSpriteTemplate, ANIM_ATTACKER, 4, 66
	createsprite gFuBarycenterStarSpriteTemplate, ANIM_ATTACKER, 3, 72
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_FU_COSMIC_GLOW, 0, 7, 7, RGB(22, 12, 31)
	createsprite gFuOrbitRingSpriteTemplate, ANIM_ATTACKER, 4, 1, 1, 14
	createvisualtask AnimTask_FuFlash, 5, (F_PAL_ATTACKER | F_PAL_TARGET), 8, 4, 1, RGB(24, 16, 31)
	delay 10
	playsewithpan SE_M_TELEPORT, 0
	createvisualtask AnimTask_FuBarycenterSpin, 2, 46, 512
	delay 8
	loopsewithpan SE_M_RAZOR_WIND2, 0, 8, 4
	createsprite gFuOrbitRingSpriteTemplate, ANIM_ATTACKER, 4, 1, 1, 14
	delay 12
	createsprite gFuOrbitRingSpriteTemplate, ANIM_ATTACKER, 4, 1, 1, 14
	delay 12
	createsprite gFuOrbitRingSpriteTemplate, ANIM_ATTACKER, 4, 1, 1, 14
	createvisualtask AnimTask_FuFlash, 5, F_PAL_BG, 10, 4, 1, RGB(24, 16, 31)
	delay 16
	@ de klap
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFDash, 2, 7
	delay 7
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, F_PAL_BG, 16, 3, 16, RGB_BLACK
	createvisualtask AnimTask_FuFlash, 5, F_PAL_TARGET, 16, 3, 16, RGB_WHITE
	create_basic_hitsplat_sprite ANIM_TARGET, 1, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createsprite gFuOrbitRingSpriteTemplate, ANIM_TARGET, 2, 0, 3, 20
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 5, 0, 10, 1
	delay 6
	createvisualtask AnimTask_FuFReturn, 2, 12, 14, 0
	delay 12
	@ overspringen
	playsewithpan SE_M_PSYBEAM2, 0
	createvisualtask AnimTask_FuBarycenterStream, 2, 16
	delay 16
	playsewithpan SE_M_HEAL_BELL, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 5, F_PAL_ATTACKER, 14, 6, 1, RGB(31, 28, 12)
	createvisualtask AnimTask_FuFlash, 5, F_PAL_TARGET, 14, 6, 1, RGB(20, 10, 31)
	createsprite gThinRingExpandingSpriteTemplate, ANIM_ATTACKER, 3, 0, 0, 0, 0
	createsprite gFuOrbitRingSpriteTemplate, ANIM_TARGET, 2, 0, 3, 20
	delay 14
	restorebg
	waitbgfadeout
	setarg 7, -1
	waitbgfadein
	waitforvisualfinish
	end

@ Liftoff (r2, de battlers blijven staan): de grond onder het doelwit gromt en rookt, ontsteking: een lichtstraal
@ spuit van onderen door het doelwit omhoog met lanceerrook opzij; dan valt de ruimte weg onder een uitlaatvlam
@ en langsrazende sterren (het doelwit stijgt op), tot het zwevend in de ruimte hangt.
gBattleAnimMove_Liftoff::
	@ aftellen
	playsewithpan SE_M_CHARGE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_FuFlash, 5, F_PAL_ATTACKER, 12, 4, 1, RGB(31, 28, 12)
	createsprite gFuHoverRingSpriteTemplate, ANIM_TARGET, 2, 2, 2, 22
	createvisualtask AnimTask_FuLiftoffRumble, 2, 20
	shake_mon_or_platform velocity=1, shake_timer=1, shake_duration=20, type=SHAKE_BG_Y
	delay 4
	loopsewithpan SE_M_ROCK_THROW, SOUND_PAN_TARGET, 5, 3
	createvisualtask AnimTask_FuFlash, 5, F_PAL_BG, 8, 4, 2, RGB(31, 24, 12)
	delay 16
	@ ontsteking: klap van onderen
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, F_PAL_BG, 16, 3, 16, RGB_BLACK
	createvisualtask AnimTask_FuFlash, 5, F_PAL_TARGET, 16, 3, 16, RGB_WHITE
	create_basic_hitsplat_sprite ANIM_TARGET, 1, x=0, y=20, relative_to=ANIM_TARGET, animation=0
	createsprite gFuOrbitRingSpriteTemplate, ANIM_TARGET, 2, 2, 3, 14
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 10, 1
	createvisualtask AnimTask_FuLiftoffIgnite, 2, 44
	delay 5
	@ lancering
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_FuFlash, 5, (F_PAL_BG | F_PAL_ATTACKER), 10, 3, 1, RGB(31, 28, 20)
	shake_mon_or_platform velocity=3, shake_timer=1, shake_duration=20, type=SHAKE_BG_Y
	delay 4
	playsewithpan SE_M_SACRED_FIRE2, SOUND_PAN_TARGET
	delay 20
	@ de ruimte in: alles valt weg onder het doelwit
	fadetobg BG_COSMIC
	waitbgfadeout
	createvisualtask AnimTask_StartSlidingBg, 5, 0, -0x600, 0, -1
	createvisualtask AnimTask_FuLiftoffThrust, 2, 48
	waitbgfadein
	loopsewithpan SE_M_RAZOR_WIND, SOUND_PAN_TARGET, 8, 4
	createvisualtask AnimTask_FuFlash, 5, F_PAL_TARGET, 10, 4, 2, RGB(24, 16, 31)
	delay 22
	createvisualtask AnimTask_StartSlidingBg, 5, 0, 0x300, 0, -1
	delay 8
	createvisualtask AnimTask_StartSlidingBg, 5, 0, 0x200, 0, -1
	delay 8
	createvisualtask AnimTask_StartSlidingBg, 5, 0, 0x100, 0, -1
	@ zwevend in de ruimte
	playsewithpan SE_SHINY, SOUND_PAN_TARGET
	createsprite gFuHoverRingSpriteTemplate, ANIM_TARGET, 2, 2, 2, 40
	createvisualtask AnimTask_FuLiftoffSparkles, 2, 34
	createvisualtask AnimTask_FuFlash, 5, F_PAL_TARGET, 10, 4, 1, RGB(24, 16, 31)
	delay 34
	restorebg
	waitbgfadeout
	setarg 7, -1
	waitbgfadein
	waitforvisualfinish
	end

FuF_StarBurst:
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 0, 72, 22
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 40, 64, 20
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 88, 60, 20
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 128, 72, 22
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 168, 64, 20
	createsprite gFuHeroBurstStarSpriteTemplate, ANIM_TARGET, 2, 216, 60, 20
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 20, 100, 18
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 108, 96, 18
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 148, 100, 18
	createsprite gFuHeroBurstSparkleSpriteTemplate, ANIM_TARGET, 2, 236, 96, 18
	return
