// FU: eigen animatie-onderdelen voor Malambo (signature Ludicolo, gaucho): de stampdans van de gaucho's. Script in
// data/battle_anim_scripts_fu_malambo.s. Voet uit hands_and_feet.png, ring/barst/brokken van Batucada, stof uit
// docs/concept/moves/malambo/maak_sprites.py; één eigen palet. Alle battlers blijven op hun plek (docs/lessen/CODE.md).
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_malambo.h"
#include "m4a.h"
#include "palette.h"
#include "random.h"
#include "sound.h"
#include "sprite.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "constants/sound.h"

// ongebruikte tag: leent alleen een paletplek, de engine geeft hem aan het eind vrij
#define FUML_PAL ANIM_TAG_ORANGE
#define FUML_MAX_Y 94 // boven het tekstvak blijven
#define FUML_START 12
#define FUML_LAST 90 // laatste stap (frames na FUML_START)
#define FUML_END (FUML_LAST + 12)

static const u16 sFuMalamboColors[] =
{
    RGB(3, 3, 4), RGB(16, 6, 4), RGB(29, 27, 23), RGB(30, 19, 12), RGB(22, 14, 3), RGB(30, 23, 5), RGB(31, 29, 15),
    RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(17, 13, 9), RGB(24, 20, 15), RGB(14, 9, 5), RGB(24, 17, 10),
};

static const u32 sFuMalamboFeetGfx[] = INCGFX_U32("graphics/battle_anims/sprites/hands_and_feet.png", ".4bpp");
static const u32 sFuMalamboDustGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_malambo_dust.png", ".4bpp");
static const u32 sFuMalamboBitsGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_batucada_bits.png", ".4bpp");
static const u32 sFuMalamboCrackGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_batucada_crack.png", ".4bpp");

static const struct SpriteFrameImage sFuMalamboFootImages[] = { overworld_frame(sFuMalamboFeetGfx, 4, 4, 2) };
static const struct SpriteFrameImage sFuMalamboDustImages[] =
{
    overworld_frame(sFuMalamboDustGfx, 2, 2, 0), overworld_frame(sFuMalamboDustGfx, 2, 2, 1),
    overworld_frame(sFuMalamboDustGfx, 2, 2, 2), overworld_frame(sFuMalamboDustGfx, 2, 2, 3),
};
static const struct SpriteFrameImage sFuMalamboBitsImages[] =
{
    overworld_frame(sFuMalamboBitsGfx, 1, 1, 6), overworld_frame(sFuMalamboBitsGfx, 1, 1, 7),
};
static const struct SpriteFrameImage sFuMalamboCrackImages[] =
{
    overworld_frame(sFuMalamboCrackGfx, 8, 4, 0), overworld_frame(sFuMalamboCrackGfx, 8, 4, 1), overworld_frame(sFuMalamboCrackGfx, 8, 4, 2),
};

static const union AnimCmd sAnim_FuMalambo0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuMalambo1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuMalamboStill[] = { sAnim_FuMalambo0, sAnim_FuMalambo1 };
static const union AnimCmd sAnim_FuMalamboDust[] =
{
    ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 4), ANIMCMD_FRAME(2, 4), ANIMCMD_FRAME(3, 4), ANIMCMD_END,
};
static const union AnimCmd *const sAnims_FuMalamboDust[] = { sAnim_FuMalamboDust };
static const union AnimCmd sAnim_FuMalamboCrack[] =
{
    ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 18), ANIMCMD_FRAME(2, 14), ANIMCMD_END,
};
static const union AnimCmd sAnim_FuMalamboSmallCrack[] = { ANIMCMD_FRAME(0, 5), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuMalamboCrack[] = { sAnim_FuMalamboCrack, sAnim_FuMalamboSmallCrack };

static const union AffineAnimCmd sAffineAnim_FuMalamboBig[] = { AFFINEANIMCMD_FRAME(0x1C0, 0x1C0, 0, 0), AFFINEANIMCMD_END };
static const union AffineAnimCmd *const sAffineAnims_FuMalamboBig[] = { sAffineAnim_FuMalamboBig };

static void SpriteCB_FuMalamboDummy(struct Sprite *sprite)
{
}

#define FUML_TEMPLATE(oamData, animTable, imageTable, affineTable) \
{                                                       \
    .tileTag = TAG_NONE,                                \
    .paletteTag = FUML_PAL,                             \
    .oam = &oamData,                                    \
    .anims = animTable,                                 \
    .images = imageTable,                               \
    .affineAnims = affineTable,                         \
    .callback = SpriteCB_FuMalamboDummy,                \
}

static const struct SpriteTemplate sFuMalamboFootTemplate = FUML_TEMPLATE(gOamData_AffineOff_ObjNormal_32x32, sAnims_FuMalamboStill, sFuMalamboFootImages, gDummySpriteAffineAnimTable);
static const struct SpriteTemplate sFuMalamboBigFootTemplate = FUML_TEMPLATE(gOamData_AffineDouble_ObjNormal_32x32, sAnims_FuMalamboStill, sFuMalamboFootImages, sAffineAnims_FuMalamboBig);
static const struct SpriteTemplate sFuMalamboDustTemplate = FUML_TEMPLATE(gOamData_AffineOff_ObjNormal_16x16, sAnims_FuMalamboDust, sFuMalamboDustImages, gDummySpriteAffineAnimTable);
static const struct SpriteTemplate sFuMalamboBitTemplate = FUML_TEMPLATE(gOamData_AffineOff_ObjNormal_8x8, sAnims_FuMalamboStill, sFuMalamboBitsImages, gDummySpriteAffineAnimTable);
static const struct SpriteTemplate sFuMalamboCrackTemplate = FUML_TEMPLATE(gOamData_AffineOff_ObjNormal_64x32, sAnims_FuMalamboCrack, sFuMalamboCrackImages, gDummySpriteAffineAnimTable);

// stappen in frames, links en rechts om en om, steeds sneller
static const u8 sFuMalamboSteps[] = { 0, 15, 28, 39, 48, 55, 61, 67, 73, 79, 84, FUML_LAST };
static const s8 sFuMalamboFootX[] = { 26, 54 }; // vanaf de gebruiker, richting het veld

void AnimTask_FuMalamboLoadPal(u8 taskId)
{
    if (TryLoadPal(FUML_PAL))
    {
        u32 slot = IndexOfSpritePaletteTag(FUML_PAL);
        if (slot != 0xFF)
        {
            for (u32 i = 0; i < ARRAY_COUNT(sFuMalamboColors); i++)
            {
                gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuMalamboColors[i];
                gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuMalamboColors[i];
            }
        }
    }
    DestroyAnimVisualTask(taskId);
}

static void FuMalambo_GroundPos(enum BattlerId battler, s16 *x, s16 *y)
{
    *x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    *y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y) + 20;
    if (*y > FUML_MAX_Y)
        *y = FUML_MAX_Y;
}

// layer 0 (voorste) t/m 3, altijd vóór de battlers
static struct Sprite *FuMalambo_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 layer, u8 anim)
{
    u8 spriteId = CreateSpriteUnchecked(template, x, y, 1 + layer);
    struct Sprite *s;

    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    s = &gSprites[spriteId];
    s->oam.priority = 2;
    if (anim != 0)
        StartSpriteAnim(s, anim);
    return s;
}

static void SpriteCB_FuMalamboAnimOnce(struct Sprite *sprite)
{
    sprite->x2 += sprite->data[0];
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

// data[0] tijd, [1] voet (0/1)
static void SpriteCB_FuMalamboFoot(struct Sprite *sprite)
{
    s16 *d = sprite->data;
    s32 t = d[0]++ - FUML_START, since = 100, until = 100, lift = 14;

    for (u32 i = d[1]; i < ARRAY_COUNT(sFuMalamboSteps); i += 2)
    {
        if (sFuMalamboSteps[i] <= t)
        {
            since = t - sFuMalamboSteps[i];
        }
        else
        {
            until = sFuMalamboSteps[i] - t;
            break;
        }
    }
    if (since < 2)
        lift = 0;
    else if (since < 9)
        lift = (since - 1) * 2;
    if (until < 5 && until * 3 < lift)
        lift = until * 3;
    if (until == 100 && since != 100) // laatste stap: de voet blijft staan
        lift = 0;
    sprite->y2 = -lift;
    if (t > FUML_END - 8)
        sprite->invisible = t & 1;
    if (t >= FUML_END)
        DestroyAnimSprite(sprite);
}

// De dans zelf: voeten, trom, stof, kleine barstjes en het licht op de achtergrond.
// data[0] tijd, [1] lichtsterkte, [2] volgende stap
void AnimTask_FuMalamboDance(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    s16 x, y;
    s32 t, side = IsOnPlayerSide(gBattleAnimAttacker) ? 1 : -1;
    struct Sprite *s;

    FuMalambo_GroundPos(gBattleAnimAttacker, &x, &y);
    if (d[0] == 0)
    {
        for (u32 i = 0; i < ARRAY_COUNT(sFuMalamboFootX); i++)
        {
            s = FuMalambo_CreateSprite(&sFuMalamboFootTemplate, x + side * sFuMalamboFootX[i], y - 8, 2, 0);
            if (s != NULL)
            {
                s->data[1] = i;
                s->y2 = -14;
                s->callback = SpriteCB_FuMalamboFoot;
            }
        }
    }

    t = d[0]++ - FUML_START;
    if (d[2] < (s32)ARRAY_COUNT(sFuMalamboSteps) && t == sFuMalamboSteps[d[2]])
    {
        s32 foot = d[2] & 1, stepX = x + side * sFuMalamboFootX[foot];

        // de trom wordt hoger naarmate de dans sneller gaat
        PlaySE1WithPanning(SE_M_BELLY_DRUM, BattleAnimAdjustPanning(SOUND_PAN_ATTACKER));
        m4aMPlayPitchControl(&gMPlayInfo_SE1, TRACKS_ALL, (foot * 4 + d[2] / 3) * 256);
        d[1] = 5 + d[2] / 3;
        for (s32 i = -1; i <= 1; i += 2)
        {
            s = FuMalambo_CreateSprite(&sFuMalamboDustTemplate, stepX + i * 12, y + 2, 1, 0);
            if (s != NULL)
            {
                s->hFlip = i > 0;
                s->data[0] = i;
                s->callback = SpriteCB_FuMalamboAnimOnce;
            }
        }
        s = FuMalambo_CreateSprite(&sFuMalamboCrackTemplate, stepX, y + 6, 3, 1);
        if (s != NULL)
            s->callback = SpriteCB_FuMalamboAnimOnce;
        d[2]++;
    }

    BlendPalettes(UnpackSelectedBattlePalettes(F_PAL_BG), d[1], RGB(30, 15, 4));
    if (t >= FUML_END && d[1] == 0)
        DestroyAnimVisualTask(taskId);
    else if (d[1] > 0 && (d[0] % 3) == 0)
        d[1]--;
}

#define FUML_FALL 12

// data[0] tijd
static void SpriteCB_FuMalamboBigFoot(struct Sprite *sprite)
{
    s32 t = sprite->data[0]++;

    sprite->y2 = (t < FUML_FALL) ? -48 + 48 * t * t / (FUML_FALL * FUML_FALL) : 0;
    if (t > FUML_FALL + 10)
        sprite->invisible = t & 1;
    if (t > FUML_FALL + 18)
    {
        FreeSpriteOamMatrix(sprite);
        DestroyAnimSprite(sprite);
    }
}

void AnimTask_FuMalamboFoot(u8 taskId)
{
    s16 x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s16 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    struct Sprite *s = FuMalambo_CreateSprite(&sFuMalamboBigFootTemplate, x, y, 1, 0);

    if (s != NULL)
    {
        s->y2 = -48;
        s->callback = SpriteCB_FuMalamboBigFoot;
    }
    DestroyAnimVisualTask(taskId);
}

// data[0..1] positie (1/16 px), [2..3] snelheid, [4] resterende frames
static void SpriteCB_FuMalamboChunk(struct Sprite *sprite)
{
    s16 *d = sprite->data;

    d[0] += d[2];
    d[1] += d[3];
    d[3] += 5;
    sprite->x2 = d[0] >> 4;
    sprite->y2 = d[1] >> 4;
    if (--d[4] < 6)
        sprite->invisible = d[4] & 1;
    if (d[4] <= 0)
        DestroyAnimSprite(sprite);
}

// De grond barst onder het doelwit
void AnimTask_FuMalamboCrack(u8 taskId)
{
    enum BattlerId target = gBattleAnimTarget;
    s16 x, y;
    struct Sprite *s;

    FuMalambo_GroundPos(target, &x, &y);
    s = FuMalambo_CreateSprite(&sFuMalamboCrackTemplate, x, y + (IsOnPlayerSide(target) ? 6 : 10), 3, 0);
    if (s != NULL)
    {
        // achter het doelwit, aan zijn voeten
        s->oam.priority = gSprites[gBattlerSpriteIds[target]].oam.priority;
        s->subpriority = gSprites[gBattlerSpriteIds[target]].subpriority + 1;
        s->callback = SpriteCB_FuMalamboAnimOnce;
    }
    for (u32 j = 0; j < 8; j++)
    {
        s = FuMalambo_CreateSprite(&sFuMalamboBitTemplate, x + (s32)(j * 8) - 28, y + 6, 0, j & 1);
        if (s != NULL)
        {
            s->data[2] = ((s32)j * 2 - 7) * 3;
            s->data[3] = -40 - (s32)(Random() % 24);
            s->data[4] = 22 + Random() % 8;
            s->callback = SpriteCB_FuMalamboChunk;
        }
    }
    DestroyAnimVisualTask(taskId);
}
