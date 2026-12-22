// FU: eigen animatie-onderdelen voor Bicycle Kick (signature Hitmonlee (regional)): hij gaat op in vlammen, springt als
// party-icoon (dat al in omhaalhouding staat) op, draait achterover en haalt zijn gloeiende been over zich heen op het
// doelwit; zijn voet trekt een boog van vuur. Script in data/battle_anim_scripts_fu_bicycle_kick.s.
// De grote sprites bewegen niet (docs/lessen/CODE.md). Geen bal (Jordi, 27 nov: geldt voor zijn ontwerp).
// Beelden: graphics/battle_anims/sprites/fu_bicycle_flame.png (docs/concept/moves/bicycle_kick/maak_gfx.py).
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_bicycle_kick.h"
#include "battle_util.h"
#include "palette.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/pokemon_icon.h"
#include "constants/rgb.h"

// Geen nieuwe tag: een ongebruikte tag leent alleen zijn paletplek; de kleuren schrijven we zelf.
#define FUBIKE_PAL    ANIM_TAG_PINK_ORB
#define FUBIKE_MAX_Y  104 // lager valt over het tekstvak
#define FUBIKE_LEAP   20  // frames omhoog, naar een punt schuin boven het doelwit
#define FUBIKE_HANG   6   // even stil in de lucht: de omhaalhouding is te zien
#define FUBIKE_KICK   9   // frames van de omhaal zelf
#define FUBIKE_HIT    (FUBIKE_LEAP + FUBIKE_HANG + FUBIKE_KICK)

// zelfde volgorde als in maak_gfx.py
static const u16 sFuBicycleColors[] =
{
    RGB(12, 4, 3), RGB(20, 6, 5), RGB(27, 9, 6), RGB(31, 18, 10), RGB(31, 23, 13), RGB(31, 28, 18), RGB_WHITE,
};

static const u32 sFuBicycleFlameGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_bicycle_flame.png", ".4bpp");

static const struct SpriteFrameImage sFuBicycleFlameImages[] =
{
    overworld_frame(sFuBicycleFlameGfx, 2, 2, 0), overworld_frame(sFuBicycleFlameGfx, 2, 2, 1),
    overworld_frame(sFuBicycleFlameGfx, 2, 2, 2), overworld_frame(sFuBicycleFlameGfx, 2, 2, 3),
};
static EWRAM_DATA struct SpriteFrameImage sFuBicycleIconImage[1] = {0}; // het icoon van wie de move gebruikt

static const union AnimCmd sAnim_FuBicycleFlame[] =
{
    ANIMCMD_FRAME(0, 7), ANIMCMD_FRAME(1, 6), ANIMCMD_FRAME(2, 6), ANIMCMD_END,
};
static const union AnimCmd sAnim_FuBicycleSmall[] = { ANIMCMD_FRAME(1, 6), ANIMCMD_FRAME(2, 6), ANIMCMD_END };
static const union AnimCmd sAnim_FuBicycleDrop[] = { ANIMCMD_FRAME(3, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuBicycleFlame[] = { sAnim_FuBicycleFlame, sAnim_FuBicycleSmall, sAnim_FuBicycleDrop };
static const union AnimCmd sAnim_FuBicycleIcon[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuBicycleIcon[] = { sAnim_FuBicycleIcon };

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

        for (i = 0; slot != 0xFF && i < ARRAY_COUNT(sFuBicycleColors); i++)
        {
            gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuBicycleColors[i];
            gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuBicycleColors[i];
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
    id = CreateSprite(&sFuBicycleFlameTemplate, x, y, FuBicycle_FrontSub() + 1);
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
// De omhaal. data: 0 tijd, 3 icoon-sprite, 4 richting, 7 palet van het icoon door ons geladen, 8 tag van dat palet
// ---------------------------------------------------------------------------
// graden met de klok mee; schaal 0x100 = normaal, kleiner = groter in beeld
static void FuBicycle_Pose(struct Sprite *sprite, s32 dir, s32 graden, s32 schaal)
{
    // het icoon kijkt naar links met het schoppende been rechtsboven: bij een trap naar rechts ligt hij dus met zijn
    // rug naar het doelwit, zoals een echte omhaal; bij een trap naar links gespiegeld
    TrySetSpriteRotScale(sprite, FALSE, dir > 0 ? schaal : -schaal, schaal, -graden * 65536 / 360);
}

static void AnimTask_FuBicycleKick_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    s32 t = ++d[0], dir = d[4], graden, schaal, x, y;
    struct Sprite *icoon = d[3] == MAX_SPRITES ? NULL : &gSprites[d[3]];
    s32 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s32 ay = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    s32 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s32 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s32 px = tx - dir * 34, py = ty - 22; // hoogste punt, schuin boven het doelwit

    if (py < 34) // de vuurboog van de voet blijft in beeld
        py = 34;
    if (t >= FUBIKE_HIT)
    {
        if (icoon != NULL)
        {
            if (icoon->oam.affineMode & ST_OAM_AFFINE_ON_MASK)
                FreeSpriteOamMatrix(icoon);
            DestroySprite(icoon);
            if (d[7])
                FreeSpritePaletteByTag((u16)d[8]);
        }
        DestroyAnimVisualTask(taskId);
        return;
    }
    if (t <= FUBIKE_LEAP) // opspringen, achterover draaiend
    {
        s32 u = FUBIKE_LEAP - t, n = FUBIKE_LEAP * FUBIKE_LEAP;

        x = px + (ax - px) * u / FUBIKE_LEAP;
        y = py + (ay - py) * u * u / n;
        graden = -70 - 290 * u / FUBIKE_LEAP;
        schaal = 0xA0 + 0x60 * u / FUBIKE_LEAP;
    }
    else if (t <= FUBIKE_LEAP + FUBIKE_HANG)
    {
        x = px;
        y = py;
        graden = -70;
        schaal = 0xA0;
    }
    else // het been zwaait over hem heen omlaag, op het doelwit
    {
        s32 u = t - FUBIKE_LEAP - FUBIKE_HANG;

        x = px + dir * 16 * u / FUBIKE_KICK;
        y = py + (ty - 14 - py) * u / FUBIKE_KICK;
        graden = -70 + 130 * u / FUBIKE_KICK;
        schaal = 0xA0 - 0x18 * u / FUBIKE_KICK;
    }
    if (icoon != NULL)
    {
        icoon->invisible = FALSE;
        icoon->x = x;
        icoon->y = y;
        FuBicycle_Pose(icoon, dir, dir * graden, schaal);
    }
    // vuur aan de voet: in de rusthouding 42 graden rechtsboven, 17 px van het midden
    if (t > FUBIKE_LEAP + FUBIKE_HANG || t % 3 == 0)
    {
        s32 hoek = (dir * (graden + 42)) * 256 / 360, straal = 17 * 0x100 / schaal;

        FuBicycle_Flame(x + Sin(hoek & 0xFF, straal), y - Cos(hoek & 0xFF, straal), 0, -4, t > FUBIKE_LEAP ? 17 : 11, 0,
                        t > FUBIKE_LEAP ? 0 : 1);
    }
}

void AnimTask_FuBicycleKick(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    s32 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    enum Species species = GetBattlerVisualSpecies(gBattleAnimAttacker);
    struct SpriteTemplate template;

    d[4] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) >= ax ? 1 : -1;
    d[3] = MAX_SPRITES;
    d[8] = POKE_ICON_BASE_PAL_TAG + GetValidMonIconPalIndex(species);
    d[7] = (IndexOfSpritePaletteTag((u16)d[8]) == 0xFF);
    LoadMonIconPalette(species);
    if (IndexOfSpritePaletteTag((u16)d[8]) != 0xFF)
    {
        u8 id;

        sFuBicycleIconImage[0].data = GetMonIconPtr(species, 0);
        sFuBicycleIconImage[0].size = TILE_SIZE_4BPP * 16;
        template = sFuBicycleFlameTemplate;
        template.paletteTag = (u16)d[8];
        template.oam = &gOamData_AffineDouble_ObjNormal_32x32;
        template.anims = sAnims_FuBicycleIcon;
        template.images = sFuBicycleIconImage;
        id = CreateSprite(&template, ax, GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET),
                          FuBicycle_FrontSub());
        if (id != MAX_SPRITES)
        {
            d[3] = id;
            gSprites[id].oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
            gSprites[id].invisible = TRUE;
        }
    }
    gTasks[taskId].func = AnimTask_FuBicycleKick_Step;
}
