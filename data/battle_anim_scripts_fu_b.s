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

@ FU: animaties van de Cosmic-moves Wormhole, Solar Flare, Gamma Burst en Space Junk.
@ Sprite templates en callbacks: src/battle_anim_fu_b.c.

@ Wormhole: een wormgat (paarse spiraal met een vortex) opent bij het doelwit, de ruimte rond het
@ doelwit vervormt, en energie slaat erdoorheen. Het wisselen daarna doet het battlescript (zoals Volt Switch).
gBattleAnimMove_Wormhole::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_SPIRAL, 0, 9, 9, RGB(18, 6, 31)
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_ORBS, 0, 12, 12, RGB(26, 18, 31)
	monbg ANIM_TARGET
	setalpha 12, 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 0, 12, RGB(3, 0, 9)
	waitforvisualfinish
	playsewithpan SE_M_TELEPORT, SOUND_PAN_TARGET
	@ spiraal en kern: x, y, battler, open, open blijven, dicht, schaal, draaisnelheid
	createsprite gFuWormholeSpiralSpriteTemplate, ANIM_TARGET, 3, 0, 0, ANIM_TARGET, 16, 62, 12, 0x140, 0x700
	createsprite gFuWormholeCoreSpriteTemplate, ANIM_TARGET, 2, 0, 0, ANIM_TARGET, 12, 64, 14, 0xC0, -0xA00
	delay 14
	createvisualtask AnimTask_ExtrasensoryDistortion, 5, 0
	playsewithpan SE_M_BIND, SOUND_PAN_TARGET
	delay 10
	createvisualtask AnimTask_ExtrasensoryDistortion, 5, 1
	playsewithpan SE_M_BIND, SOUND_PAN_TARGET
	delay 10
	createvisualtask AnimTask_ExtrasensoryDistortion, 5, 2
	playsewithpan SE_M_PSYBEAM2, SOUND_PAN_TARGET
	delay 4
	@ energie slaat door het wormgat
	createvisualtask AnimTask_BlendMonInAndOut, 5, ANIM_TARGET, RGB(28, 22, 31), 14, 0, 2
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 18, 1
	call WormholeBurst
	createsprite gHyperspaceHoleImpactTemplate, ANIM_TARGET, 4, -12, -8, 0
	delay 4
	call WormholeBurst
	createsprite gHyperspaceHoleImpactTemplate, ANIM_TARGET, 4, 12, 10, 0
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_TARGET
	delay 4
	call WormholeBurst
	createsprite gHyperspaceHoleImpactTemplate, ANIM_TARGET, 4, 4, -14, 0
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_TARGET
	waitforvisualfinish
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 12, 0, RGB(3, 0, 9)
	waitforvisualfinish
	blendoff
	clearmonbg ANIM_TARGET
	end
WormholeBurst:
	playsewithpan SE_M_HYPER_BEAM2, SOUND_PAN_TARGET
	createsprite gFuWormholeBurstSpriteTemplate, ANIM_TARGET, 4, 40, 0, 10
	createsprite gFuWormholeBurstSpriteTemplate, ANIM_TARGET, 4, -40, 0, 10
	createsprite gFuWormholeBurstSpriteTemplate, ANIM_TARGET, 4, 0, 36, 10
	createsprite gFuWormholeBurstSpriteTemplate, ANIM_TARGET, 4, 0, -36, 10
	createsprite gFuWormholeBurstSpriteTemplate, ANIM_TARGET, 4, 28, 26, 10
	createsprite gFuWormholeBurstSpriteTemplate, ANIM_TARGET, 4, -28, 26, 10
	createsprite gFuWormholeBurstSpriteTemplate, ANIM_TARGET, 4, 28, -26, 10
	createsprite gFuWormholeBurstSpriteTemplate, ANIM_TARGET, 4, -28, -26, 10
	return

@ Solar Flare: de gebruiker gloeit op als een zon en een felle boog van gloeiend plasma
@ (wit-geel-oranje) slaat over naar het doelwit.
gBattleAnimMove_SolarFlare::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_SMALL_EMBER, 0, 7, 7, RGB(31, 31, 22)
	monbg ANIM_DEF_PARTNER
	setalpha 12, 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 0, 12, RGB(9, 2, 0)
	playsewithpan SE_M_MORNING_SUN, SOUND_PAN_ATTACKER
	createsprite gFuSolarFlareSunSpriteTemplate, ANIM_ATTACKER, 3, 0, 0, ANIM_ATTACKER
	createvisualtask AnimTask_BlendMonInAndOut, 5, ANIM_ATTACKER, RGB(31, 29, 12), 12, 0, 1
	delay 16
	playsewithpan SE_M_SACRED_FIRE2, SOUND_PAN_ATTACKER
	panse SE_M_FLAMETHROWER, SOUND_PAN_ATTACKER, SOUND_PAN_TARGET, +3, 0
	call SolarFlareArc
	call SolarFlareArc
	call SolarFlareArc
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 24, 1
	createvisualtask AnimTask_BlendMonInAndOut, 5, ANIM_TARGET, RGB(31, 22, 6), 13, 0, 2
	call SolarFlareArc
	playsewithpan SE_M_FLAME_WHEEL2, SOUND_PAN_TARGET
	createsprite gFireSpreadSpriteTemplate, ANIM_TARGET, 1, 0, 10, 192, 176, 40
	createsprite gFireSpreadSpriteTemplate, ANIM_TARGET, 1, 0, 10, -192, 240, 40
	createsprite gFireSpreadSpriteTemplate, ANIM_TARGET, 1, 0, 10, 192, -160, 40
	createsprite gFireSpreadSpriteTemplate, ANIM_TARGET, 1, 0, 10, -192, -112, 40
	call SolarFlareArc
	createsprite gFireSpreadSpriteTemplate, ANIM_TARGET, 1, 0, 10, 160, 48, 40
	createsprite gFireSpreadSpriteTemplate, ANIM_TARGET, 1, 0, 10, -224, -32, 40
	createsprite gFireSpreadSpriteTemplate, ANIM_TARGET, 1, 0, 10, 112, -128, 40
	waitforvisualfinish
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 12, 0, RGB(9, 2, 0)
	waitforvisualfinish
	blendoff
	clearmonbg ANIM_DEF_PARTNER
	end
@ vier plasmadeeltjes achter elkaar in een hoge boog (startx, starty, eindx, eindy, duur, booghoogte)
SolarFlareArc:
	createsprite gFuSolarFlarePlasmaSpriteTemplate, ANIM_ATTACKER, 3, 4, -12, 0, -4, 24, -40
	delay 1
	createsprite gFuSolarFlarePlasmaSpriteTemplate, ANIM_ATTACKER, 3, 0, -10, -4, 0, 24, -36
	delay 1
	createsprite gFuSolarFlarePlasmaSpriteTemplate, ANIM_ATTACKER, 3, 8, -12, 4, -6, 24, -44
	delay 1
	createsprite gFuSolarFlarePlasmaSpriteTemplate, ANIM_ATTACKER, 3, 2, -14, 0, 2, 24, -38
	delay 1
	return

@ Gamma Burst: alles wordt zwart en sterrenhemel, de gebruiker zuigt licht op, een verblindende
@ witte flits over het hele scherm en een zware wit-violette straal, met een witte lichtbol bij de inslag.
gBattleAnimMove_GammaBurst::
	createvisualtask AnimTask_BlendParticle, 5, ANIM_TAG_ORBS, 0, 12, 12, RGB(22, 14, 31)
	fadetobg BG_COSMIC
	waitbgfadeout
	createvisualtask AnimTask_StartSlidingBg, 5, -384, 0, FALSE, -1
	waitbgfadein
	monbg ANIM_DEF_PARTNER
	setalpha 12, 8
	@ opladen
	playsewithpan SE_M_CHARGE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendColorCycle, 2, F_PAL_ATTACKER, 0, 2, 0, 13, RGB_WHITE
	call GammaBurstAbsorb
	call GammaBurstAbsorb
	call GammaBurstAbsorb
	waitforvisualfinish
	@ flits over het hele scherm
	playsewithpan SE_M_HYPER_BEAM, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, (F_PAL_BG | F_PAL_BATTLERS), 0, 16, 16, RGB_WHITE
	delay 4
	createvisualtask AnimTask_BlendBattleAnimPal, 10, (F_PAL_BG | F_PAL_BATTLERS), 0, 16, 0, RGB_WHITE
	@ straal
	createsoundtask SoundTask_LoopSEAdjustPanning, SE_M_HYPER_BEAM2, SOUND_PAN_ATTACKER, SOUND_PAN_TARGET, 1, 8, 0, 5
	createvisualtask AnimTask_ShakeMon, 2, ANIM_ATTACKER, 0, 3, 20, 1
	createvisualtask AnimTask_HorizontalShake, 5, (MAX_BATTLERS_COUNT + 1), 3, 36
	call GammaBurstBeam
	call GammaBurstBeam
	call GammaBurstBeam
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 6, 0, 20, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 0, 14, 14, RGB_WHITE
	createsprite gFuGammaBlastSpriteTemplate, ANIM_TARGET, 4, 0, 0, ANIM_TARGET
	call GammaBurstBeam
	call GammaBurstBeam
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	complex_palette_blend selector=F_PAL_BG, delay=1, num_blends=2, color1=RGB_WHITE, blend_y1=14, color2=RGB_WHITE, blend_y2=0
	call GammaBurstBeam
	call GammaBurstBeam
	call GammaBurstBeam
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 1, 14, 0, RGB_WHITE
	waitforvisualfinish
	blendoff
	clearmonbg ANIM_DEF_PARTNER
	restorebg
	waitbgfadeout
	setarg 7, -1
	waitbgfadein
	end
GammaBurstAbsorb:
	create_power_absorption_orb_sprite ANIM_ATTACKER, 2, x=48, y=-36, duration=14
	create_power_absorption_orb_sprite ANIM_ATTACKER, 2, x=-48, y=30, duration=14
	delay 2
	create_power_absorption_orb_sprite ANIM_ATTACKER, 2, x=-8, y=-52, duration=14
	create_power_absorption_orb_sprite ANIM_ATTACKER, 2, x=12, y=50, duration=14
	delay 2
	create_power_absorption_orb_sprite ANIM_ATTACKER, 2, x=-50, y=-20, duration=14
	create_power_absorption_orb_sprite ANIM_ATTACKER, 2, x=50, y=20, duration=14
	delay 2
	return
@ witte lichtbollen (spreiding, duur, schaal) met een violette kern van Hyper Beam-bolletjes
GammaBurstBeam:
	createsprite gFuGammaBeamSpriteTemplate, ANIM_TARGET, 2, 5, 12, 0x60
	createsprite gFuGammaBeamSpriteTemplate, ANIM_TARGET, 2, 3, 11, 0x40
	create_hyper_beam_orb_sprite ANIM_TARGET, 3
	create_hyper_beam_orb_sprite ANIM_TARGET, 3
	delay 1
	createsprite gFuGammaBeamSpriteTemplate, ANIM_TARGET, 2, 5, 12, 0x50
	create_hyper_beam_orb_sprite ANIM_TARGET, 3
	create_hyper_beam_orb_sprite ANIM_TARGET, 3
	delay 1
	createsprite gFuGammaBeamSpriteTemplate, ANIM_TARGET, 2, 5, 12, 0x68
	create_hyper_beam_orb_sprite ANIM_TARGET, 3
	delay 1
	return

@ Space Junk: brokken ruimteafval (zonnepaneel, bout, verbogen plaat, goudfolie) zweven in bogen
@ naar de kant van de tegenstander en blijven daar even rondzweven.
@ gFuSpaceJunkArcSpriteTemplate: frame, eind x, eind y (t.o.v. doelwit), duur, booghoogte
gBattleAnimMove_SpaceJunk::
	monbg ANIM_DEF_PARTNER
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gFuSpaceJunkArcSpriteTemplate, ANIM_TARGET, 2, 0, -30, -2, 30, -28
	delay 3
	createsprite gFuSpaceJunkArcSpriteTemplate, ANIM_TARGET, 2, 1, 26, -18, 28, -24
	delay 3
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gFuSpaceJunkArcSpriteTemplate, ANIM_TARGET, 2, 2, 4, 14, 30, -20
	delay 3
	createsprite gFuSpaceJunkArcSpriteTemplate, ANIM_TARGET, 2, 3, -12, -30, 30, -32
	delay 3
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gFuSpaceJunkArcSpriteTemplate, ANIM_TARGET, 2, 1, -40, 18, 28, -18
	delay 3
	createsprite gFuSpaceJunkArcSpriteTemplate, ANIM_TARGET, 2, 0, 38, 8, 30, -26
	delay 3
	createsprite gFuSpaceJunkArcSpriteTemplate, ANIM_TARGET, 2, 2, 18, -36, 28, -34
	delay 10
	playsewithpan SE_M_HARDEN, SOUND_PAN_TARGET
	delay 8
	playsewithpan SE_M_HARDEN, SOUND_PAN_TARGET
	waitforvisualfinish
	clearmonbg ANIM_DEF_PARTNER
	end

@ Space Junk raakt wie inwisselt (algemene animatie, aanvaller = doelwit = de inwisselaar):
@ brokken afval vliegen van buiten het scherm op de Pokémon af.
@ gFuSpaceJunkHitSpriteTemplate: frame, start x (positief = van de buitenkant), start y, duur, draaisnelheid
gBattleAnimGeneral_SpaceJunk::
	createsprite gFuSpaceJunkHitSpriteTemplate, ANIM_TARGET, 3, 1, 110, -50, 12, 0x1400
	createsprite gFuSpaceJunkHitSpriteTemplate, ANIM_TARGET, 3, 2, -100, -60, 16, -0x1000
	waitforvisualfinish
	call SpaceJunkHit
	createsprite gFuSpaceJunkHitSpriteTemplate, ANIM_TARGET, 3, 3, 120, 20, 10, 0x1200
	createsprite gFuSpaceJunkHitSpriteTemplate, ANIM_TARGET, 3, 0, 40, -100, 14, -0x1600
	waitforvisualfinish
	call SpaceJunkHit
	waitforvisualfinish
	end
SpaceJunkHit:
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 4, x=-6, y=-4, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 6, 1
	return
