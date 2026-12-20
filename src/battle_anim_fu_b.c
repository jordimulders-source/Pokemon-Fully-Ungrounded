// FU: sprite templates en callbacks voor de Cosmic-moves Wormhole, Solar Flare, Gamma Burst en Space Junk
// (scripts in data/battle_anim_scripts_fu_b.s).
#include "global.h"
#include "battle_anim.h"
#include "sprite.h"
#include "trig.h"
#include "random.h"
#include "constants/rgb.h"

// Zichtbare schaal (0x100 = 1x) naar de omgekeerde waarde die ObjAffineSet verwacht.
static s16 FuB_InvScale(s32 visible)
{
    if (visible < 0x10)
        visible = 0x10;
    return 0x10000 / visible;
}

// ---------------------------------------------------------------------------
// Wormhole: een draaiende spiraal/vortex die opengaat op een battler, blijft draaien en weer dichtgaat.
// arg0: x-offset, arg1: y-offset, arg2: battler (ANIM_ATTACKER/ANIM_TARGET)
// arg3: frames om open te gaan, arg4: frames open, arg5: frames om dicht te gaan
// arg6: eindschaal (0x100 = 1x), arg7: draaisnelheid (rotatie per frame, negatief = andersom)
#define sPhase  data[0]
#define sTimer  data[1]
#define sOpen   data[2]
#define sHold   data[3]
#define sClose  data[4]
#define sScale  data[5]
#define sSpin   data[6]
#define sRot    data[7]

static void SpriteCB_FuWormhole_Step(struct Sprite *sprite)
{
    s32 scale;

    sprite->sRot += sprite->sSpin;
    sprite->sTimer++;
    switch (sprite->sPhase)
    {
    case 0:
        scale = (sprite->sScale * sprite->sTimer) / sprite->sOpen;
        if (sprite->sTimer >= sprite->sOpen)
        {
            sprite->sPhase++;
            sprite->sTimer = 0;
        }
        break;
    case 1:
        scale = sprite->sScale + (Sin((sprite->sTimer * 16) & 0xFF, sprite->sScale / 16));
        if (sprite->sTimer >= sprite->sHold)
        {
            sprite->sPhase++;
            sprite->sTimer = 0;
        }
        break;
    default:
        scale = sprite->sScale - (sprite->sScale * sprite->sTimer) / sprite->sClose;
        if (sprite->sTimer >= sprite->sClose)
        {
            DestroyAnimSprite(sprite);
            return;
        }
        break;
    }
    TrySetSpriteRotScale(sprite, FALSE, FuB_InvScale(scale), FuB_InvScale(scale), sprite->sRot);
}

static void SpriteCB_FuWormhole(struct Sprite *sprite)
{
    u8 battler = (gBattleAnimArgs[2] == ANIM_ATTACKER) ? gBattleAnimAttacker : gBattleAnimTarget;

    sprite->x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2) + gBattleAnimArgs[0];
    sprite->y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[1];
    sprite->sPhase = 0;
    sprite->sTimer = 0;
    sprite->sOpen = gBattleAnimArgs[3] > 0 ? gBattleAnimArgs[3] : 1;
    sprite->sHold = gBattleAnimArgs[4];
    sprite->sClose = gBattleAnimArgs[5] > 0 ? gBattleAnimArgs[5] : 1;
    sprite->sScale = gBattleAnimArgs[6];
    sprite->sSpin = gBattleAnimArgs[7];
    sprite->sRot = Random();
    TrySetSpriteRotScale(sprite, FALSE, FuB_InvScale(0x10), FuB_InvScale(0x10), sprite->sRot);
    sprite->callback = SpriteCB_FuWormhole_Step;
}

#undef sPhase
#undef sTimer
#undef sOpen
#undef sHold
#undef sClose
#undef sScale
#undef sSpin
#undef sRot

// Spiraal van het wormgat (Hypnosis-spiraal, halfdoorzichtig, paars gekleurd in het script).
const struct SpriteTemplate gFuWormholeSpiralSpriteTemplate =
{
    .tileTag = ANIM_TAG_SPIRAL,
    .paletteTag = ANIM_TAG_SPIRAL,
    .oam = &gOamData_AffineDouble_ObjBlend_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuWormhole,
};

// Kern van het wormgat: de vortex van Shadow Ball.
const struct SpriteTemplate gFuWormholeCoreSpriteTemplate =
{
    .tileTag = ANIM_TAG_SHADOW_BALL,
    .paletteTag = ANIM_TAG_SHADOW_BALL,
    .oam = &gOamData_AffineDouble_ObjNormal_32x32,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuWormhole,
};

// Energie die uit het wormgat slaat: een bol schiet vanuit het midden naar buiten.
// arg0: x-offset eindpunt, arg1: y-offset eindpunt, arg2: duur
static void SpriteCB_FuBurstOut(struct Sprite *sprite)
{
    sprite->x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    sprite->y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    sprite->data[0] = gBattleAnimArgs[2];
    sprite->data[2] = sprite->x + gBattleAnimArgs[0];
    sprite->data[4] = sprite->y + gBattleAnimArgs[1];
    sprite->callback = StartAnimLinearTranslation;
    StoreSpriteCallbackInData6(sprite, DestroyAnimSprite);
}

const struct SpriteTemplate gFuWormholeBurstSpriteTemplate =
{
    .tileTag = ANIM_TAG_ORBS,
    .paletteTag = ANIM_TAG_ORBS,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = gSolarBeamBigOrbAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuBurstOut,
};

// Wormhole (ronde 2): rand van het wormgat (dunne ring), opent/blijft/sluit zoals de spiraal.
const struct SpriteTemplate gFuWormholeRingSpriteTemplate =
{
    .tileTag = ANIM_TAG_THIN_RING,
    .paletteTag = ANIM_TAG_THIN_RING,
    .oam = &gOamData_AffineDouble_ObjBlend_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuWormhole,
};

// Zelfde ring met het palet van de ijsbrokken (blauw), voor afwisselende kleuren in de tunnel.
const struct SpriteTemplate gFuWormholeRingBlueSpriteTemplate =
{
    .tileTag = ANIM_TAG_THIN_RING,
    .paletteTag = ANIM_TAG_ICE_CHUNK,
    .oam = &gOamData_AffineDouble_ObjBlend_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuWormhole,
};

// Sterretje dat in een spiraal het wormgat in wordt gezogen.
// arg0: beginstraal, arg1: beginhoek (0-255), arg2: duur, arg3: hoekverandering per frame, arg4: battler
#define sTimer  data[0]
#define sDur    data[1]
#define sRad    data[2]
#define sAng    data[3]
#define sSpin   data[4]
#define sCx     data[5]
#define sCy     data[6]
static void SpriteCB_FuSpiralIn_Step(struct Sprite *sprite)
{
    s32 r;

    sprite->sTimer++;
    if (sprite->sTimer >= sprite->sDur)
    {
        DestroyAnimSprite(sprite);
        return;
    }
    sprite->sAng = (sprite->sAng + sprite->sSpin) & 0xFF;
    r = (sprite->sRad * (sprite->sDur - sprite->sTimer)) / sprite->sDur;
    sprite->x = sprite->sCx + Cos(sprite->sAng, r);
    sprite->y = sprite->sCy + Sin(sprite->sAng, r) * 3 / 4;
}

static void SpriteCB_FuSpiralIn(struct Sprite *sprite)
{
    u8 battler = (gBattleAnimArgs[4] == ANIM_ATTACKER) ? gBattleAnimAttacker : gBattleAnimTarget;

    sprite->sCx = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    sprite->sCy = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET);
    sprite->sTimer = 0;
    sprite->sRad = gBattleAnimArgs[0];
    sprite->sAng = gBattleAnimArgs[1];
    sprite->sDur = gBattleAnimArgs[2] > 0 ? gBattleAnimArgs[2] : 1;
    sprite->sSpin = gBattleAnimArgs[3];
    sprite->x = sprite->sCx + Cos(sprite->sAng, sprite->sRad);
    sprite->y = sprite->sCy + Sin(sprite->sAng, sprite->sRad) * 3 / 4;
    sprite->callback = SpriteCB_FuSpiralIn_Step;
}
#undef sTimer
#undef sDur
#undef sRad
#undef sAng
#undef sSpin
#undef sCx
#undef sCy

const struct SpriteTemplate gFuWormholeStarInSpriteTemplate =
{
    .tileTag = ANIM_TAG_SPARKLE_6,
    .paletteTag = ANIM_TAG_SPARKLE_6,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuSpiralIn,
};

// Sterretje dat uit het wormgat naar buiten schiet (arg0/1: eindpunt-offset, arg2: duur).
const struct SpriteTemplate gFuWormholeStarOutSpriteTemplate =
{
    .tileTag = ANIM_TAG_SPARKLE_6,
    .paletteTag = ANIM_TAG_SPARKLE_6,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuBurstOut,
};

// ---------------------------------------------------------------------------
// Solar Flare: plasmadeeltjes in een hoge boog van de gebruiker naar het doelwit.
static const union AnimCmd sAnim_FuPlasma[] =
{
    ANIMCMD_FRAME(16, 3),
    ANIMCMD_FRAME(32, 3),
    ANIMCMD_FRAME(48, 3),
    ANIMCMD_JUMP(0),
};

static const union AnimCmd *const sAnims_FuPlasma[] =
{
    sAnim_FuPlasma,
};

// arg0-5 zoals AnimThrowProjectile (startx, starty, eindx, eindy, duur, booghoogte)
const struct SpriteTemplate gFuSolarFlarePlasmaSpriteTemplate =
{
    .tileTag = ANIM_TAG_SMALL_EMBER,
    .paletteTag = ANIM_TAG_SMALL_EMBER,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuPlasma,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = AnimThrowProjectile,
};

// Witte gloed van de zon bij de gebruiker (witte lichtbol met gele rand, pulseert en dooft).
static const union AffineAnimCmd sAffineAnim_FuSunGlow[] =
{
    AFFINEANIMCMD_FRAME(0x20, 0x20, 0, 0),
    AFFINEANIMCMD_FRAME(0x08, 0x08, 0, 12),
    AFFINEANIMCMD_FRAME(-0x04, -0x04, 0, 8),
    AFFINEANIMCMD_FRAME(0x04, 0x04, 0, 8),
    AFFINEANIMCMD_FRAME(-0x0B, -0x0B, 0, 10),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuSunGlow[] =
{
    sAffineAnim_FuSunGlow,
};

static void SpriteCB_FuOnBattlerUntilAffineEnd(struct Sprite *sprite)
{
    if (sprite->affineAnimEnded)
        DestroyAnimSprite(sprite);
}

// arg0: x-offset, arg1: y-offset, arg2: battler
static void SpriteCB_FuOnBattlerAffine(struct Sprite *sprite)
{
    u8 battler = (gBattleAnimArgs[2] == ANIM_ATTACKER) ? gBattleAnimAttacker : gBattleAnimTarget;

    sprite->x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2) + gBattleAnimArgs[0];
    sprite->y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[1];
    sprite->callback = SpriteCB_FuOnBattlerUntilAffineEnd;
}

const struct SpriteTemplate gFuSolarFlareSunSpriteTemplate =
{
    .tileTag = ANIM_TAG_CIRCLE_OF_LIGHT,
    .paletteTag = ANIM_TAG_WHITE_CIRCLE_OF_LIGHT,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuSunGlow,
    .callback = SpriteCB_FuOnBattlerAffine,
};

// ---------------------------------------------------------------------------
// Gamma Burst: een groeiende witte lichtbol bij de inslag.
static const union AffineAnimCmd sAffineAnim_FuGammaBlast[] =
{
    AFFINEANIMCMD_FRAME(0x20, 0x20, 0, 0),
    AFFINEANIMCMD_FRAME(0x20, 0x20, 0, 8),
    AFFINEANIMCMD_FRAME(0x02, 0x02, 0, 20),
    AFFINEANIMCMD_FRAME(-0x24, -0x24, 0, 7),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd *const sAffineAnims_FuGammaBlast[] =
{
    sAffineAnim_FuGammaBlast,
};

const struct SpriteTemplate gFuGammaBlastSpriteTemplate =
{
    .tileTag = ANIM_TAG_CIRCLE_OF_LIGHT,
    .paletteTag = ANIM_TAG_WHITE_CIRCLE_OF_LIGHT,
    .oam = &gOamData_AffineDouble_ObjBlend_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffineAnims_FuGammaBlast,
    .callback = SpriteCB_FuOnBattlerAffine,
};

// Gamma Burst: de straal zelf. Grote witte lichtbollen (Circle of Light, verkleind) die van de gebruiker
// naar het doelwit schieten; één per frame met wat spreiding geeft een dikke, verblindende straal.
// arg0: spreiding (pixels, loodrecht op de straal), arg1: duur, arg2: schaal (0x100 = 1x)
static void SpriteCB_FuGammaBeam_Step(struct Sprite *sprite)
{
    if (AnimTranslateLinear(sprite))
        DestroyAnimSprite(sprite);
}

static void SpriteCB_FuGammaBeam(struct Sprite *sprite)
{
    s16 spread = gBattleAnimArgs[0];
    s16 jx = spread ? (Random() % (2 * spread + 1)) - spread : 0;
    s16 jy = spread ? (Random() % (2 * spread + 1)) - spread : 0;

    sprite->x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    sprite->y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    sprite->data[0] = gBattleAnimArgs[1];
    sprite->data[1] = sprite->x;
    sprite->data[2] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + jx;
    sprite->data[3] = sprite->y;
    sprite->data[4] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + jy;
    InitAnimLinearTranslation(sprite);
    TrySetSpriteRotScale(sprite, FALSE, FuB_InvScale(gBattleAnimArgs[2]), FuB_InvScale(gBattleAnimArgs[2]), 0);
    sprite->callback = SpriteCB_FuGammaBeam_Step;
}

const struct SpriteTemplate gFuGammaBeamSpriteTemplate =
{
    .tileTag = ANIM_TAG_CIRCLE_OF_LIGHT,
    .paletteTag = ANIM_TAG_WHITE_CIRCLE_OF_LIGHT,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuGammaBeam,
};

// ---------------------------------------------------------------------------
// Space Junk: brokken ruimteafval (zonnepaneel, bout, plaat, goudfolie) die draaiend rondvliegen.
static const union AnimCmd sAnim_FuJunk0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuJunk1[] = { ANIMCMD_FRAME(4, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuJunk2[] = { ANIMCMD_FRAME(8, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuJunk3[] = { ANIMCMD_FRAME(12, 1), ANIMCMD_END };

static const union AnimCmd *const sAnims_FuJunk[] =
{
    sAnim_FuJunk0,
    sAnim_FuJunk1,
    sAnim_FuJunk2,
    sAnim_FuJunk3,
};

// Draaiing tijdens de vlucht volgt de x-positie (de boog gebruikt alle data-velden);
// oneven frames draaien andersom.
static void FuJunk_RotateByX(struct Sprite *sprite)
{
    s32 rot = (sprite->x + sprite->x2) * 0x500;

    if (sprite->animNum & 1)
        rot = -rot;
    TrySetSpriteRotScale(sprite, FALSE, 0x100, 0x100, rot);
}

// Leggen: na de boog blijft het brok even zweven (op en neer, langzaam draaiend) en knippert dan weg.
// data[1]: zweefframes, data[3]: teller, data[6]: draaisnelheid, data[7]: rotatie
static void SpriteCB_FuJunkFloat(struct Sprite *sprite)
{
    sprite->data[7] += sprite->data[6];
    TrySetSpriteRotScale(sprite, FALSE, 0x100, 0x100, sprite->data[7]);
    sprite->data[3]++;
    sprite->y2 = Sin((sprite->data[3] * 8 + sprite->animNum * 64) & 0xFF, 3);
    if (sprite->data[3] > sprite->data[1])
        sprite->invisible = (sprite->data[3] & 2) ? TRUE : FALSE;
    if (sprite->data[3] > sprite->data[1] + 12)
        DestroyAnimSprite(sprite);
}

#define FU_JUNK_HOVER 34

static void SpriteCB_FuJunkArc_Step(struct Sprite *sprite)
{
    if (TranslateAnimHorizontalArc(sprite))
    {
        s32 rot = (sprite->x + sprite->x2) * 0x500;

        if (sprite->animNum & 1)
            rot = -rot;
        sprite->x += sprite->x2;
        sprite->y += sprite->y2;
        sprite->x2 = 0;
        sprite->y2 = 0;
        sprite->data[1] = FU_JUNK_HOVER - sprite->animNum * 3;
        sprite->data[3] = 0;
        sprite->data[6] = (sprite->animNum & 1) ? -0x180 : 0x180;
        sprite->data[7] = rot;
        sprite->callback = SpriteCB_FuJunkFloat;
        return;
    }
    FuJunk_RotateByX(sprite);
}

// Leggen: brok vliegt in een boog van de gebruiker naar de kant van het doelwit en blijft daar even zweven.
// arg0: frame (0-3), arg1: eind x-offset t.o.v. doelwit, arg2: eind y-offset, arg3: duur, arg4: booghoogte (negatief = omhoog)
static void SpriteCB_FuJunkArc(struct Sprite *sprite)
{
    StartSpriteAnim(sprite, gBattleAnimArgs[0]);
    sprite->x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    sprite->y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    if (!IsOnPlayerSide(gBattleAnimAttacker))
        gBattleAnimArgs[1] = -gBattleAnimArgs[1];
    sprite->data[0] = gBattleAnimArgs[3];
    sprite->data[2] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + gBattleAnimArgs[1];
    sprite->data[4] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[2];
    sprite->data[5] = gBattleAnimArgs[4];
    InitAnimArcTranslation(sprite);
    FuJunk_RotateByX(sprite);
    sprite->callback = SpriteCB_FuJunkArc_Step;
}

// Inwisselen: een brok vliegt van buiten het scherm recht op de battler af.
// arg0: frame (0-3), arg1: start x-offset t.o.v. battler (positief = van de buitenkant), arg2: start y-offset, arg3: duur,
// arg4: draaisnelheid
static void SpriteCB_FuJunkHit_Step(struct Sprite *sprite)
{
    sprite->data[7] += sprite->data[6];
    TrySetSpriteRotScale(sprite, FALSE, 0x100, 0x100, sprite->data[7]);
    if (AnimTranslateLinear(sprite))
        DestroyAnimSprite(sprite);
}

static void SpriteCB_FuJunkHit(struct Sprite *sprite)
{
    s16 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s16 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);

    StartSpriteAnim(sprite, gBattleAnimArgs[0]);
    if (IsOnPlayerSide(gBattleAnimTarget))
        gBattleAnimArgs[1] = -gBattleAnimArgs[1];
    sprite->x = tx + gBattleAnimArgs[1];
    sprite->y = ty + gBattleAnimArgs[2];
    sprite->data[0] = gBattleAnimArgs[3];
    sprite->data[1] = sprite->x;
    sprite->data[2] = tx;
    sprite->data[3] = sprite->y;
    sprite->data[4] = ty;
    InitAnimLinearTranslation(sprite);
    sprite->data[6] = gBattleAnimArgs[4];
    sprite->data[7] = Random();
    TrySetSpriteRotScale(sprite, FALSE, 0x100, 0x100, sprite->data[7]);
    sprite->callback = SpriteCB_FuJunkHit_Step;
}

const struct SpriteTemplate gFuSpaceJunkArcSpriteTemplate =
{
    .tileTag = ANIM_TAG_SPACE_JUNK,
    .paletteTag = ANIM_TAG_SPACE_JUNK,
    .oam = &gOamData_AffineNormal_ObjNormal_16x16,
    .anims = sAnims_FuJunk,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuJunkArc,
};

const struct SpriteTemplate gFuSpaceJunkHitSpriteTemplate =
{
    .tileTag = ANIM_TAG_SPACE_JUNK,
    .paletteTag = ANIM_TAG_SPACE_JUNK,
    .oam = &gOamData_AffineNormal_ObjNormal_16x16,
    .anims = sAnims_FuJunk,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuJunkHit,
};
