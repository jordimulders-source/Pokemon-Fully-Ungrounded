// FU: animatie van Alignment (signature Regicosmo). Opzet: zijn zes hemellichamen draaien rond de gebruiker en
// spiralen de ruimte in. Inslag, twee beurten later: ze komen één voor één terug en gaan op één lijn staan, van de
// gebruiker naar het doelwit; daarna schiet het licht door de hele rij.
// De hemellichamen komen uit het model van Regicosmo (docs/concept/moves/alignment/maak_gfx.py).
// Script in data/battle_anim_scripts_fu_alignment.s; de battlers blijven op hun plek.
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_alignment.h"
#include "palette.h"
#include "sprite.h"
#include "trig.h"
#include "util.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Geen nieuwe tag: een ongebruikte tag leent alleen zijn paletplek; de kleuren schrijven we zelf.
#define FUAL_PAL    ANIM_TAG_PINK_ORB
#define FUAL_BODIES 6
#define FUAL_BEAT   9    // frames tussen twee hemellichamen
#define FUAL_FLY    16   // frames van buiten beeld naar de plek in de rij
#define FUAL_LIGHT  72   // het licht gaat door de rij (zelfde moment als in het script)
#define FUAL_LEAVE  112

static const u16 sFuAlColors[] =
{
    RGB(1, 1, 1), RGB(5, 4, 4), RGB(8, 7, 6), RGB(8, 9, 9), RGB(14, 11, 9), RGB(11, 13, 15), RGB(22, 13, 8), RGB(17, 15, 12), RGB(16, 17, 17), RGB(29, 18, 11), RGB(24, 20, 16), RGB(19, 22, 23), RGB(31, 24, 18), RGB(24, 25, 25), RGB(26, 29, 30),
};

static const u32 sFuAlBodiesGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_align_bodies.png", ".4bpp");

static const struct SpriteFrameImage sFuAlImages[] =
{
    overworld_frame(sFuAlBodiesGfx, 4, 4, 0), overworld_frame(sFuAlBodiesGfx, 4, 4, 1),
    overworld_frame(sFuAlBodiesGfx, 4, 4, 2), overworld_frame(sFuAlBodiesGfx, 4, 4, 3),
    overworld_frame(sFuAlBodiesGfx, 4, 4, 4), overworld_frame(sFuAlBodiesGfx, 4, 4, 5),
};

static const union AnimCmd sAnim_FuAl0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuAl1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuAl2[] = { ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuAl3[] = { ANIMCMD_FRAME(3, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuAl4[] = { ANIMCMD_FRAME(4, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuAl5[] = { ANIMCMD_FRAME(5, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuAl[] =
{
    sAnim_FuAl0, sAnim_FuAl1, sAnim_FuAl2, sAnim_FuAl3, sAnim_FuAl4, sAnim_FuAl5,
};

static const struct SpriteTemplate sFuAlBodyTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUAL_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuAl,
    .images = sFuAlImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

// Eén sprite per hemellichaam; data: 0 tijd, 1 volgnummer, 2/3 plek in de rij (of midden van de gebruiker), 4 kant
#define sTime  data[0]
#define sIndex data[1]
#define sX     data[2]
#define sY     data[3]
#define sSide  data[4]

static s32 FuAl_Side(void)
{
    return GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2)
        >= GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) ? 1 : -1;
}

static struct Sprite *FuAl_CreateBody(u32 i, void (*callback)(struct Sprite *))
{
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 sub = min(sa, st);
    u8 spriteId = CreateSpriteUnchecked(&sFuAlBodyTemplate, -32, -32, sub > 9 ? sub - 9 + i : i);
    struct Sprite *sprite;

    if (spriteId == MAX_SPRITES)
        return NULL;
    sprite = &gSprites[spriteId];
    gAnimVisualTaskCount++; // telt mee voor waitforvisualfinish; opruimen met DestroyAnimSprite
    StartSpriteAnim(sprite, i);
    sprite->oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    sprite->sIndex = i;
    sprite->sSide = FuAl_Side();
    sprite->callback = callback;
    return sprite;
}

static bool32 FuAl_LoadPal(void)
{
    u32 i;
    u8 slot;

    if (!TryLoadPal(FUAL_PAL))
        return FALSE;
    slot = IndexOfSpritePaletteTag(FUAL_PAL);
    if (slot == 0xFF)
        return FALSE;
    for (i = 0; i < ARRAY_COUNT(sFuAlColors); i++)
    {
        gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuAlColors[i];
        gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuAlColors[i];
    }
    return TRUE;
}

// Baan om de gebruiker die steeds wijder wordt; na 44 frames vliegen ze een voor een omhoog het beeld uit.
static void SpriteCB_FuAlRise(struct Sprite *sprite)
{
    s32 t = sprite->sTime++, i = sprite->sIndex;
    s32 hoek = (i * 256 / FUAL_BODIES + t * 5) & 0xFF;
    s32 straal = min(12 + t, 40), weg = t - 40 - i * 4;
    s32 y = sprite->sY + Cos(hoek, straal / 2);

    if (weg > 0)
        y -= weg * weg / 3;
    sprite->x = sprite->sX + Sin(hoek, straal);
    sprite->y = min(y, 104); // niet over het tekstvak
    if (y < -20)
        DestroyAnimSprite(sprite);
}

void AnimTask_FuAlignRise(u8 taskId)
{
    u32 i;

    if (FuAl_LoadPal())
    {
        for (i = 0; i < FUAL_BODIES; i++)
        {
            struct Sprite *sprite = FuAl_CreateBody(i, SpriteCB_FuAlRise);

            if (sprite == NULL)
                break;
            sprite->sX = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
            sprite->sY = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
        }
    }
    DestroyAnimVisualTask(taskId);
}

static void SpriteCB_FuAlLine(struct Sprite *sprite)
{
    s32 t = sprite->sTime++ - sprite->sIndex * FUAL_BEAT, u;
    s32 klok = sprite->sTime, licht = klok - FUAL_LIGHT - sprite->sIndex * 2;

    if (sprite->sIndex == 0 && klok >= FUAL_LIGHT && klok < FUAL_LIGHT + 32) // de hele rij licht op en dooft weer
        BlendPalette(OBJ_PLTT_ID(sprite->oam.paletteNum), 16, 15 - (klok - FUAL_LIGHT) / 2, RGB(24, 31, 31));
    if (t < 0)
        return;
    if (t < FUAL_FLY) // in een boog van boven, steeds langzamer
    {
        u = FUAL_FLY - t;
        sprite->x = sprite->sX - sprite->sSide * 56 * u * u / (FUAL_FLY * FUAL_FLY);
        sprite->y = sprite->sY - (sprite->sY + 20) * u / FUAL_FLY;
        return;
    }
    sprite->x = sprite->sX;
    sprite->y = sprite->sY;
    if (licht >= 0 && licht < 24) // trilt zolang het licht erdoorheen gaat
        sprite->x2 = (licht & 2) ? 1 : -1;
    else
        sprite->x2 = 0;
    if (klok >= FUAL_LEAVE + sprite->sIndex * 2) // terug de ruimte in
    {
        u = klok - FUAL_LEAVE - sprite->sIndex * 2;
        sprite->y -= u * u / 2;
        if (sprite->y < -20)
            DestroyAnimSprite(sprite);
    }
}

void AnimTask_FuAlignLine(u8 taskId)
{
    u32 i;
    s32 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s32 ay = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    s32 dx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) - ax;
    s32 dy = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) - ay;

    if (FuAl_LoadPal())
    {
        for (i = 0; i < FUAL_BODIES; i++)
        {
            struct Sprite *sprite = FuAl_CreateBody(i, SpriteCB_FuAlLine);

            if (sprite == NULL)
                break;
            sprite->sX = ax + dx * (s32)i / FUAL_BODIES;
            sprite->sY = ay + dy * (s32)i / FUAL_BODIES;
        }
    }
    DestroyAnimVisualTask(taskId);
}
