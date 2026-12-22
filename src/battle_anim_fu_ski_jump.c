// FU: eigen animatie-onderdelen voor Ski Jump (signature Skinguin): een schans van sneeuw en ijs schuift in beeld, de
// gebruiker (zijn party-icoon, dat al in skihouding staat) raast eraf, springt van de lip en landt op het doelwit.
// Script in data/battle_anim_scripts_fu_ski_jump.s. De grote sprites bewegen niet (docs/lessen/CODE.md): de gebruiker
// verdwijnt in een sneeuwwolk en komt er zo ook weer uit.
// Beelden: graphics/battle_anims/sprites/fu_ski_*.png (docs/concept/moves/ski_jump/maak_gfx.py).
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_ski_jump.h"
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
#define FUSKI_PAL ANIM_TAG_PINK_ORB

#define FUSKI_RISE    12  // frames waarin de schans van de zijkant in beeld schuift
#define FUSKI_START   10  // de afdaling begint
#define FUSKI_SLIDE   26  // frames op de schans
#define FUSKI_FLY     22  // frames in de lucht
#define FUSKI_LEAP    (FUSKI_START + FUSKI_SLIDE)
#define FUSKI_IMPACT  (FUSKI_LEAP + FUSKI_FLY)
#define FUSKI_SINK    10  // frames waarin de schans weer wegschuift
#define FUSKI_LIP_X   30  // de lip ligt zoveel px voor het midden van de gebruiker
#define FUSKI_FEET    13  // midden van het icoon boven de ski's
#define FUSKI_MAX_Y   106 // lager valt over het tekstvak

// zelfde volgorde als in maak_gfx.py
static const u16 sFuSkiColors[] =
{
    RGB(4, 6, 12), RGB(8, 12, 20), RGB(13, 19, 26), RGB(19, 25, 30), RGB(25, 29, 31), RGB(31, 31, 31),
};

static const u32 sFuSkiRampGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_ski_ramp.png", ".4bpp");
static const u32 sFuSkiSnowGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_ski_snow.png", ".4bpp");

static const struct SpriteFrameImage sFuSkiRampImages[] =
{
    overworld_frame(sFuSkiRampGfx, 8, 8, 0), overworld_frame(sFuSkiRampGfx, 8, 8, 1),
};
static const struct SpriteFrameImage sFuSkiSnowImages[] =
{
    overworld_frame(sFuSkiSnowGfx, 1, 1, 0), overworld_frame(sFuSkiSnowGfx, 1, 1, 1),
    overworld_frame(sFuSkiSnowGfx, 1, 1, 2),
};
static EWRAM_DATA struct SpriteFrameImage sFuSkiIconImage[1] = {0}; // het icoon van wie de move gebruikt

static const union AnimCmd sAnim_FuSki0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuSki1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuSki2[] = { ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuSki[] = { sAnim_FuSki0, sAnim_FuSki1, sAnim_FuSki2 };

static const struct SpriteTemplate sFuSkiRampTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUSKI_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_64x64,
    .anims = sAnims_FuSki,
    .images = sFuSkiRampImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static const struct SpriteTemplate sFuSkiSnowTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUSKI_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = sAnims_FuSki,
    .images = sFuSkiSnowImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static u8 FuSki_FrontSub(void)
{
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 sub = (sa < st ? sa : st);
    return sub > 5 ? sub - 3 : 2;
}

static s32 FuSki_Rand(s32 spread)
{
    return (s32)(Random() % (2 * spread + 1)) - spread;
}

// hoogte van de sneeuw op de schans (0-63) bij x 0-127; zelfde profiel als ry() in maak_gfx.py
static s32 FuSki_RampY(s32 x)
{
    if (x <= 100)
        return 50 - 46 * (100 - x) * (100 - x) / 10000;
    return 50 - 9 * (x - 100) * (x - 100) / 729;
}

void AnimTask_FuSkiLoadPal(u8 taskId)
{
    if (TryLoadPal(FUSKI_PAL))
    {
        u8 slot = IndexOfSpritePaletteTag(FUSKI_PAL);
        u32 i;

        for (i = 0; slot != 0xFF && i < ARRAY_COUNT(sFuSkiColors); i++)
        {
            gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuSkiColors[i];
            gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuSkiColors[i];
        }
    }
    DestroyAnimVisualTask(taskId);
}

// sneeuw: data[0..1] afgelegd (1/16 px), data[2..3] snelheid, data[4] resterende frames, data[5] zwaartekracht
static void SpriteCB_FuSkiSnow(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[3] += sprite->data[5];
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (sprite->data[4] == 7)
        StartSpriteAnim(sprite, 1);
    else if (sprite->data[4] == 3)
        StartSpriteAnim(sprite, 2);
    if (--sprite->data[4] <= 0 || sprite->y + sprite->y2 > FUSKI_MAX_Y)
        DestroyAnimSprite(sprite);
}

// Telt mee voor waitforvisualfinish; ruimt zichzelf op.
static void FuSki_Snow(s32 x, s32 y, s32 vx, s32 vy, s32 frames, s32 gravity)
{
    u8 spriteId;

    if (IndexOfSpritePaletteTag(FUSKI_PAL) == 0xFF)
        return;
    spriteId = CreateSpriteUnchecked(&sFuSkiSnowTemplate, x, y, FuSki_FrontSub());
    if (spriteId == MAX_SPRITES)
        return;
    gAnimVisualTaskCount++;
    gSprites[spriteId].oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    gSprites[spriteId].data[2] = vx;
    gSprites[spriteId].data[3] = vy;
    gSprites[spriteId].data[4] = frames;
    gSprites[spriteId].data[5] = gravity;
    StartSpriteAnim(&gSprites[spriteId], frames > 7 ? 0 : 1);
    gSprites[spriteId].callback = SpriteCB_FuSkiSnow;
}

// Sneeuwwolk rond een battler. arg0 battler, arg1 aantal vlokken, arg2 kracht (1/16 px per frame)
void AnimTask_FuSkiPuff(u8 taskId)
{
    enum BattlerId battler = gBattleAnimArgs[0] == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;
    s32 x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    s32 y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET);
    s32 i, n = gBattleAnimArgs[1], v = gBattleAnimArgs[2];

    for (i = 0; i < n; i++)
    {
        s32 hoek = i * 256 / n;
        s32 kracht = v / 2 + Random() % (v / 2 + 1);

        FuSki_Snow(x + FuSki_Rand(14), y + 4 + FuSki_Rand(12), Sin(hoek, kracht), Cos(hoek, kracht) - v / 3,
                   16 + Random() % 8, 1);
    }
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// De sprong zelf. data: 0 tijd, 1/2 schans-sprites, 3 icoon-sprite, 4 richting, 5 x van de lip,
// 6 bovenkant van de schans, 7 palet van het icoon door ons geladen, 8/9 tag van dat palet
// ---------------------------------------------------------------------------
static void FuSki_Free(u8 spriteId)
{
    if (spriteId == MAX_SPRITES)
        return;
    if (gSprites[spriteId].oam.affineMode & ST_OAM_AFFINE_ON_MASK)
        FreeSpriteOamMatrix(&gSprites[spriteId]);
    DestroySprite(&gSprites[spriteId]);
}

// graden met de klok mee; schaal 0x100 = normaal, kleiner = groter in beeld
static void FuSki_Pose(struct Sprite *sprite, s32 dir, s32 graden, s32 schaal)
{
    // het icoon kijkt naar links: spiegelen als er naar rechts wordt gesprongen
    TrySetSpriteRotScale(sprite, FALSE, dir > 0 ? -schaal : schaal, schaal, -graden * 65536 / 360);
}

static void AnimTask_FuSkiJump_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    s32 t = ++d[0], dir = d[4], weg = 0, i;
    struct Sprite *icoon = d[3] == MAX_SPRITES ? NULL : &gSprites[d[3]];

    // de schans schuift vanaf de zijkant binnen en na de landing weer weg (niet omhoog/omlaag: dan over het tekstvak)
    if (t < FUSKI_RISE)
        weg = (FUSKI_RISE - t) * 12;
    else if (t > FUSKI_IMPACT)
        weg = (t - FUSKI_IMPACT) * 14;
    for (i = 0; i < 2; i++)
    {
        if (d[1 + i] != MAX_SPRITES)
            gSprites[d[1 + i]].x2 = -dir * weg;
    }

    // vlokken die langs waaien, tegen de rijrichting in
    if (t < FUSKI_IMPACT && t % 3 == 0)
        FuSki_Snow(dir > 0 ? 244 : -4, 4 + Random() % 84, -dir * (90 + Random() % 40), 14, 38, 0);

    if (icoon != NULL && t >= FUSKI_START && t < FUSKI_IMPACT)
    {
        s32 u, x, y;

        icoon->invisible = FALSE;
        if (t < FUSKI_LEAP) // steeds sneller de schans af
        {
            u = t - FUSKI_START;
            x = 127 * u * (u + 8) / (FUSKI_SLIDE * (FUSKI_SLIDE + 8));
            y = FuSki_RampY(x);
            icoon->x = d[5] - dir * (127 - x);
            icoon->y = d[6] + y - FUSKI_FEET;
            FuSki_Pose(icoon, dir, dir * (x <= 100 ? (100 - x) * 32 / 100 : -(x - 100) * 18 / 27), 0x100);
            if (t & 1) // opspattende sneeuw achter de ski's
                FuSki_Snow(icoon->x - dir * 10, icoon->y + 10, -dir * (10 + Random() % 16), -14 - Random() % 16, 12, 2);
        }
        else // de sprong
        {
            s32 x0 = d[5], y0 = d[6] + FuSki_RampY(127) - FUSKI_FEET, boog;

            u = t - FUSKI_LEAP;
            boog = 4 * u * (FUSKI_FLY - u); // 0 .. FUSKI_FLY^2
            x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
            y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
            icoon->x = x0 + (x - x0) * u / FUSKI_FLY;
            icoon->y = y0 + (y - y0) * u / FUSKI_FLY - 30 * boog / (FUSKI_FLY * FUSKI_FLY);
            FuSki_Pose(icoon, dir, dir * (-18 + 48 * u / FUSKI_FLY), 0x100 - 88 * boog / (FUSKI_FLY * FUSKI_FLY));
            if (t & 1)
                FuSki_Snow(icoon->x - dir * 8, icoon->y + 8, -dir * 12, 4, 10, 1);
        }
    }
    if (t == FUSKI_IMPACT && icoon != NULL)
    {
        FuSki_Free(d[3]);
        d[3] = MAX_SPRITES;
        if (d[7])
            FreeSpritePaletteByTag((u16)d[8]);
    }
    if (t >= FUSKI_IMPACT + FUSKI_SINK)
    {
        FuSki_Free(d[1]);
        FuSki_Free(d[2]);
        DestroyAnimVisualTask(taskId);
    }
}

void AnimTask_FuSkiJump(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    s32 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s32 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    enum Species species = GetBattlerVisualSpecies(gBattleAnimAttacker);
    u8 prio = GetBattlerSpriteBGPriority(gBattleAnimTarget), sub = FuSki_FrontSub(), palIndex;
    struct SpriteTemplate template;
    s32 i;

    d[4] = tx >= ax ? 1 : -1;
    d[5] = ax + d[4] * FUSKI_LIP_X;
    d[6] = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 30;
    if (d[6] > 50)
        d[6] = 50;

    for (i = 0; i < 2; i++)
    {
        u8 id = MAX_SPRITES;

        if (IndexOfSpritePaletteTag(FUSKI_PAL) != 0xFF)
            id = CreateSpriteUnchecked(&sFuSkiRampTemplate, d[5] - d[4] * (i == 0 ? 96 : 32), d[6] + 32, sub + 1);
        d[1 + i] = id;
        if (id != MAX_SPRITES)
        {
            gSprites[id].oam.priority = prio;
            gSprites[id].hFlip = (d[4] < 0);
            gSprites[id].x2 = -d[4] * FUSKI_RISE * 12;
            StartSpriteAnim(&gSprites[id], i);
        }
    }

    // de skier: het party-icoon van de gebruiker
    d[3] = MAX_SPRITES;
    palIndex = GetValidMonIconPalIndex(species);
    d[8] = POKE_ICON_BASE_PAL_TAG + palIndex;
    d[7] = (IndexOfSpritePaletteTag((u16)d[8]) == 0xFF);
    LoadMonIconPalette(species);
    if (IndexOfSpritePaletteTag((u16)d[8]) != 0xFF)
    {
        u8 id;

        sFuSkiIconImage[0].data = GetMonIconPtr(species, 0);
        sFuSkiIconImage[0].size = TILE_SIZE_4BPP * 16;
        template = sFuSkiRampTemplate;
        template.paletteTag = (u16)d[8];
        template.oam = &gOamData_AffineDouble_ObjNormal_32x32;
        template.images = sFuSkiIconImage;
        id = CreateSpriteUnchecked(&template, d[5], d[6], sub);
        if (id != MAX_SPRITES)
        {
            d[3] = id;
            gSprites[id].oam.priority = prio;
            gSprites[id].invisible = TRUE;
        }
    }
    gTasks[taskId].func = AnimTask_FuSkiJump_Step;
}
