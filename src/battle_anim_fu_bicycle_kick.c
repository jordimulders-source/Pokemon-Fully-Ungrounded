// FU: eigen animatie-onderdelen voor Bicycle Kick (signature Hitmonlee (regional)): Hitmonlee blijft stilstaan (Jordi,
// 22 dec); alleen zijn schoppende been (uit zijn frontsprite) komt in vlammen op, gaat naar het doelwit, hangt even
// achterover en haalt om. Zijn voet trekt een boog van vuur. Script in data/battle_anim_scripts_fu_bicycle_kick.s.
// Geen bal (Jordi, 27 nov: geldt voor zijn ontwerp).
// Beelden: graphics/battle_anims/sprites/fu_bicycle_{flame,leg}.png (docs/concept/moves/bicycle_kick/maak_gfx.py).
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_bicycle_kick.h"
#include "battle_util.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Geen nieuwe tag: een ongebruikte tag leent alleen zijn paletplek; de kleuren schrijven we zelf.
#define FUBIKE_PAL    ANIM_TAG_PINK_ORB
#define FUBIKE_MAX_Y  104 // lager valt over het tekstvak
#define FUBIKE_LEAP   16  // frames van Hitmonlee naar het doelwit
#define FUBIKE_HANG   7   // even stil, achterover: de uithaal is te zien
#define FUBIKE_KICK   8   // frames van de omhaal zelf
#define FUBIKE_HOLD   7   // het been blijft op het doelwit liggen
#define FUBIKE_BACK   (-55) // graden met de klok mee bij een trap naar rechts
#define FUBIKE_DOWN   72

// het palet van zijn frontsprite: het been en de vlammen gebruiken dezelfde kleuren
static const u16 sFuBicyclePal[] = INCGFX_U16("graphics/battle_anims/sprites/fu_bicycle_leg.png", ".gbapal");

static const u32 sFuBicycleFlameGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_bicycle_flame.png", ".4bpp");
static const u32 sFuBicycleLegGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_bicycle_leg.png", ".4bpp");

static const struct SpriteFrameImage sFuBicycleFlameImages[] =
{
    overworld_frame(sFuBicycleFlameGfx, 2, 2, 0), overworld_frame(sFuBicycleFlameGfx, 2, 2, 1),
    overworld_frame(sFuBicycleFlameGfx, 2, 2, 2), overworld_frame(sFuBicycleFlameGfx, 2, 2, 3),
};
static const struct SpriteFrameImage sFuBicycleLegImages[] = { overworld_frame(sFuBicycleLegGfx, 4, 4, 0) };

static const union AnimCmd sAnim_FuBicycleFlame[] =
{
    ANIMCMD_FRAME(0, 7), ANIMCMD_FRAME(1, 6), ANIMCMD_FRAME(2, 6), ANIMCMD_END,
};
static const union AnimCmd sAnim_FuBicycleSmall[] = { ANIMCMD_FRAME(1, 6), ANIMCMD_FRAME(2, 6), ANIMCMD_END };
static const union AnimCmd sAnim_FuBicycleDrop[] = { ANIMCMD_FRAME(3, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuBicycleFlame[] = { sAnim_FuBicycleFlame, sAnim_FuBicycleSmall, sAnim_FuBicycleDrop };
static const union AnimCmd sAnim_FuBicycleLeg[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuBicycleLeg[] = { sAnim_FuBicycleLeg };

static const struct SpriteTemplate sFuBicycleFlameTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUBIKE_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuBicycleFlame,
    .images = sFuBicycleFlameImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static const struct SpriteTemplate sFuBicycleLegTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUBIKE_PAL,
    .oam = &gOamData_AffineDouble_ObjNormal_32x32,
    .anims = sAnims_FuBicycleLeg,
    .images = sFuBicycleLegImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static u8 FuBicycle_FrontSub(void)
{
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 sub = (sa < st ? sa : st);
    return sub > 5 ? sub - 3 : 2;
}

static s32 FuBicycle_Rand(s32 spread)
{
    return (s32)(Random() % (2 * spread + 1)) - spread;
}

void AnimTask_FuBicycleLoadPal(u8 taskId)
{
    if (TryLoadPal(FUBIKE_PAL))
    {
        u8 slot = IndexOfSpritePaletteTag(FUBIKE_PAL);
        u32 i;

        for (i = 0; slot != 0xFF && i < 15; i++)
        {
            gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuBicyclePal[i + 1];
            gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuBicyclePal[i + 1];
        }
    }
    DestroyAnimVisualTask(taskId);
}

// vlam: data[0..1] afgelegd (1/16 px), data[2..3] snelheid, data[4] resterende frames, data[5] zwaartekracht
static void SpriteCB_FuBicycleFlame(struct Sprite *sprite)
{
    s16 *d = sprite->data;

    d[0] += d[2];
    d[1] += d[3];
    d[3] += d[5];
    sprite->x2 = d[0] >> 4;
    sprite->y2 = d[1] >> 4;
    if (--d[4] <= 0 || sprite->y + sprite->y2 > FUBIKE_MAX_Y)
        DestroyAnimSprite(sprite);
}

// Telt mee voor waitforvisualfinish; ruimt zichzelf op.
static void FuBicycle_Flame(s32 x, s32 y, s32 vx, s32 vy, s32 frames, s32 gravity, u8 anim)
{
    u8 id;

    if (IndexOfSpritePaletteTag(FUBIKE_PAL) == 0xFF)
        return;
    id = CreateSpriteUnchecked(&sFuBicycleFlameTemplate, x, y, FuBicycle_FrontSub() + 1);
    if (id == MAX_SPRITES)
        return;
    gAnimVisualTaskCount++;
    gSprites[id].oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    gSprites[id].data[2] = vx;
    gSprites[id].data[3] = vy;
    gSprites[id].data[4] = frames;
    gSprites[id].data[5] = gravity;
    StartSpriteAnim(&gSprites[id], anim);
    gSprites[id].callback = SpriteCB_FuBicycleFlame;
}

// Vlammen rond een battler. arg0 battler, arg1 aantal, arg2 kracht (1/16 px per frame), arg3 ook glasdruppels
void AnimTask_FuBicycleBurst(u8 taskId)
{
    enum BattlerId battler = gBattleAnimArgs[0] == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;
    s32 x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    s32 y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET);
    s32 i, n = gBattleAnimArgs[1], v = gBattleAnimArgs[2];

    for (i = 0; i < n; i++)
    {
        s32 hoek = i * 256 / n;
        s32 kracht = v * 2 / 3 + Random() % (v / 3 + 1);
        bool32 druppel = gBattleAnimArgs[3] && i % 3 == 2;

        FuBicycle_Flame(x + FuBicycle_Rand(10), y + FuBicycle_Rand(10), Sin(hoek, kracht),
                        Cos(hoek, kracht) - (druppel ? v : v / 3), 18, druppel ? 5 : -1, druppel ? 2 : i & 1);
    }
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// De omhaal. data: 0 tijd, 3 been-sprite, 4 richting
// Het been draait om zijn onderkant (de heup), 16 px onder het midden van de sprite; de voet zit bovenaan.
// ---------------------------------------------------------------------------
static void AnimTask_FuBicycleKick_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    s32 t = ++d[0], dir = d[4], graden, schaal, x, y, hoek, straal;
    struct Sprite *been = &gSprites[d[3]];
    s32 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s32 ay = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) + 12;
    s32 px = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) - dir * 32;
    s32 py = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + 2;

    if (py < 46) // de voet en de vuurboog blijven in beeld
        py = 46;
    if (py > 84)
        py = 84;
    if (t >= FUBIKE_LEAP + FUBIKE_HANG + FUBIKE_KICK + FUBIKE_HOLD)
    {
        s32 i;

        // het been gaat op in vlammen, van heup tot voet
        for (i = 0; i < 4; i++)
            FuBicycle_Flame(px + dir * i * 11, py - i * 4, 0, -8, 16, 0, i & 1);
        if (been->oam.affineMode & ST_OAM_AFFINE_ON_MASK)
            FreeSpriteOamMatrix(been);
        DestroySprite(been);
        DestroyAnimVisualTask(taskId);
        return;
    }
    x = px;
    y = py;
    graden = FUBIKE_BACK;
    schaal = 0xC8; // kleiner = groter in beeld
    if (t <= FUBIKE_LEAP) // in een boog naar het doelwit
    {
        s32 u = FUBIKE_LEAP - t;

        x += (ax - px) * u / FUBIKE_LEAP;
        y += (ay - py) * u * u / (FUBIKE_LEAP * FUBIKE_LEAP);
        graden = FUBIKE_BACK * t / FUBIKE_LEAP;
        schaal = 0xC8 + 0xA0 * u / FUBIKE_LEAP;
    }
    else if (t > FUBIKE_LEAP + FUBIKE_HANG)
    {
        s32 u = t - FUBIKE_LEAP - FUBIKE_HANG;

        if (u > FUBIKE_KICK)
            u = FUBIKE_KICK;
        graden += (FUBIKE_DOWN - FUBIKE_BACK) * u / FUBIKE_KICK;
    }
    straal = 0x1000 / schaal;
    hoek = dir * graden * 256 / 360;
    been->invisible = FALSE;
    been->x = x + Sin(hoek & 0xFF, straal);
    been->y = y - Cos(hoek & 0xFF, straal);
    // de voet wijst in de frontsprite naar links; bij een trap naar rechts dus gespiegeld
    TrySetSpriteRotScale(been, FALSE, dir > 0 ? -schaal : schaal, schaal, -dir * graden * 65536 / 360);

    // vlammen aan de heup, zodat het been niet afgesneden lijkt
    if (t % 3 == 0)
        FuBicycle_Flame(x + FuBicycle_Rand(3), y - 1, 0, -6, 9, 0, 1);
    // vuur aan de voet; bij de omhaal een dichte boog
    if (t % 4 == 1 || (t > FUBIKE_LEAP + FUBIKE_HANG && t <= FUBIKE_LEAP + FUBIKE_HANG + FUBIKE_KICK))
    {
        bool32 omhaal = t > FUBIKE_LEAP + FUBIKE_HANG;

        FuBicycle_Flame(x + Sin(hoek & 0xFF, straal * 2 - 4), y - Cos(hoek & 0xFF, straal * 2 - 4), 0, -3,
                        omhaal ? 18 : 11, 0, omhaal ? 0 : 1);
    }
}

void AnimTask_FuBicycleKick(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    s32 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    u8 id = MAX_SPRITES;

    if (IndexOfSpritePaletteTag(FUBIKE_PAL) != 0xFF)
        id = CreateSpriteUnchecked(&sFuBicycleLegTemplate, ax, 80, FuBicycle_FrontSub());
    if (id == MAX_SPRITES)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    d[3] = id;
    d[4] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) >= ax ? 1 : -1;
    gSprites[id].oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    gSprites[id].invisible = TRUE;
    gTasks[taskId].func = AnimTask_FuBicycleKick_Step;
}
