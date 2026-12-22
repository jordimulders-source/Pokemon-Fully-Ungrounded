// FU: eigen animatie-onderdelen voor Batucada (signature Hitmongroove): drie trommels, muzieknoten, confetti en een
// barst in de grond. Script in data/battle_anim_scripts_fu_batucada.s; sprites uit
// docs/concept/moves/batucada/maak_sprites.py. Alle battlers blijven op hun plek (docs/lessen/CODE.md).
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_batucada.h"
#include "m4a.h"
#include "palette.h"
#include "random.h"
#include "sound.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "constants/sound.h"

// ongebruikte tag: leent alleen een paletplek, de engine geeft hem aan het eind vrij
#define FUB_PAL ANIM_TAG_ORANGE
#define FUB_MAX_Y 94 // boven het tekstvak blijven
#define FUB_DRUMS 3
#define FUB_FINAL 100 // tijdstip van de slotslag (frames na het landen)
#define FUB_LAND 24
#define FUB_END (FUB_FINAL + 26)

// zelfde kleuren als maak_sprites.py
static const u16 sFuBatucadaColors[] =
{
    RGB(3, 3, 4), RGB(2, 11, 6), RGB(5, 19, 9), RGB(14, 26, 13), RGB(22, 14, 3), RGB(30, 23, 5), RGB(31, 29, 15),
    RGB(4, 8, 19), RGB(8, 15, 27), RGB(18, 24, 31), RGB(23, 21, 19), RGB(29, 27, 24), RGB_WHITE, RGB(14, 9, 5), RGB(24, 17, 10),
};

static const u32 sFuBatucadaDrumsGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_batucada_drums.png", ".4bpp");
static const u32 sFuBatucadaMalletGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_batucada_mallet.png", ".4bpp");
static const u32 sFuBatucadaNotesGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_batucada_notes.png", ".4bpp");
static const u32 sFuBatucadaBitsGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_batucada_bits.png", ".4bpp");
static const u32 sFuBatucadaRingGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_batucada_ring.png", ".4bpp");
static const u32 sFuBatucadaCrackGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_batucada_crack.png", ".4bpp");

static const struct SpriteFrameImage sFuBatucadaDrumsImages[] =
{
    overworld_frame(sFuBatucadaDrumsGfx, 4, 4, 0), overworld_frame(sFuBatucadaDrumsGfx, 4, 4, 1), overworld_frame(sFuBatucadaDrumsGfx, 4, 4, 2),
};
static const struct SpriteFrameImage sFuBatucadaMalletImages[] = { overworld_frame(sFuBatucadaMalletGfx, 2, 2, 0) };
static const struct SpriteFrameImage sFuBatucadaNotesImages[] =
{
    overworld_frame(sFuBatucadaNotesGfx, 2, 2, 0), overworld_frame(sFuBatucadaNotesGfx, 2, 2, 1), overworld_frame(sFuBatucadaNotesGfx, 2, 2, 2),
    overworld_frame(sFuBatucadaNotesGfx, 2, 2, 3), overworld_frame(sFuBatucadaNotesGfx, 2, 2, 4), overworld_frame(sFuBatucadaNotesGfx, 2, 2, 5),
};
static const struct SpriteFrameImage sFuBatucadaBitsImages[] =
{
    overworld_frame(sFuBatucadaBitsGfx, 1, 1, 0), overworld_frame(sFuBatucadaBitsGfx, 1, 1, 1), overworld_frame(sFuBatucadaBitsGfx, 1, 1, 2),
    overworld_frame(sFuBatucadaBitsGfx, 1, 1, 3), overworld_frame(sFuBatucadaBitsGfx, 1, 1, 4), overworld_frame(sFuBatucadaBitsGfx, 1, 1, 5),
    overworld_frame(sFuBatucadaBitsGfx, 1, 1, 6), overworld_frame(sFuBatucadaBitsGfx, 1, 1, 7),
};
static const struct SpriteFrameImage sFuBatucadaRingImages[] =
{
    overworld_frame(sFuBatucadaRingGfx, 8, 4, 0), overworld_frame(sFuBatucadaRingGfx, 8, 4, 1),
    overworld_frame(sFuBatucadaRingGfx, 8, 4, 2), overworld_frame(sFuBatucadaRingGfx, 8, 4, 3),
};
static const struct SpriteFrameImage sFuBatucadaCrackImages[] =
{
    overworld_frame(sFuBatucadaCrackGfx, 8, 4, 0), overworld_frame(sFuBatucadaCrackGfx, 8, 4, 1), overworld_frame(sFuBatucadaCrackGfx, 8, 4, 2),
};

// vaste frames 0-7
#define FUB_STILL(n) static const union AnimCmd sAnim_FuBatucada##n[] = { ANIMCMD_FRAME(n, 1), ANIMCMD_END }
FUB_STILL(0); FUB_STILL(1); FUB_STILL(2); FUB_STILL(3); FUB_STILL(4); FUB_STILL(5); FUB_STILL(6); FUB_STILL(7);
static const union AnimCmd *const sAnims_FuBatucadaStill[] =
{
    sAnim_FuBatucada0, sAnim_FuBatucada1, sAnim_FuBatucada2, sAnim_FuBatucada3,
    sAnim_FuBatucada4, sAnim_FuBatucada5, sAnim_FuBatucada6, sAnim_FuBatucada7,
};
static const union AnimCmd sAnim_FuBatucadaRing[] =
{
    ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 3), ANIMCMD_FRAME(2, 4), ANIMCMD_FRAME(3, 4), ANIMCMD_END,
};
static const union AnimCmd *const sAnims_FuBatucadaRing[] = { sAnim_FuBatucadaRing };
static const union AnimCmd sAnim_FuBatucadaCrack[] =
{
    ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 18), ANIMCMD_FRAME(2, 14), ANIMCMD_END,
};
static const union AnimCmd *const sAnims_FuBatucadaCrack[] = { sAnim_FuBatucadaCrack };

static void SpriteCB_FuBatucadaDummy(struct Sprite *sprite)
{
}

#define FUB_TEMPLATE(oamData, animTable, imageTable)    \
{                                                       \
    .tileTag = TAG_NONE,                                \
    .paletteTag = FUB_PAL,                              \
    .oam = &oamData,                                    \
    .anims = animTable,                                 \
    .images = imageTable,                               \
    .affineAnims = gDummySpriteAffineAnimTable,         \
    .callback = SpriteCB_FuBatucadaDummy,               \
}

static const struct SpriteTemplate sFuBatucadaDrumTemplate = FUB_TEMPLATE(gOamData_AffineOff_ObjNormal_32x32, sAnims_FuBatucadaStill, sFuBatucadaDrumsImages);
static const struct SpriteTemplate sFuBatucadaMalletTemplate = FUB_TEMPLATE(gOamData_AffineOff_ObjNormal_16x16, sAnims_FuBatucadaStill, sFuBatucadaMalletImages);
static const struct SpriteTemplate sFuBatucadaNoteTemplate = FUB_TEMPLATE(gOamData_AffineOff_ObjNormal_16x16, sAnims_FuBatucadaStill, sFuBatucadaNotesImages);
static const struct SpriteTemplate sFuBatucadaBitTemplate = FUB_TEMPLATE(gOamData_AffineOff_ObjNormal_8x8, sAnims_FuBatucadaStill, sFuBatucadaBitsImages);
static const struct SpriteTemplate sFuBatucadaRingTemplate = FUB_TEMPLATE(gOamData_AffineOff_ObjNormal_64x32, sAnims_FuBatucadaRing, sFuBatucadaRingImages);
static const struct SpriteTemplate sFuBatucadaCrackTemplate = FUB_TEMPLATE(gOamData_AffineOff_ObjNormal_64x32, sAnims_FuBatucadaCrack, sFuBatucadaCrackImages);

struct FuBatucadaDrum
{
    s8 x;         // vanaf de gebruiker, richting het veld
    s8 y;
    s8 skin;      // midden van het vel, vanaf het midden van de sprite
    u8 pitch;     // halve tonen boven de surdo
    const u8 *hits;
};

// sambaritme in frames na het landen (20 frames = een tel); 255 = einde
static const u8 sFuBatucadaSurdo[] = { 0, 20, 30, 40, 60, 70, 80, FUB_FINAL, 255 };
static const u8 sFuBatucadaRepinique[] = { 10, 15, 25, 35, 50, 55, 65, 75, 85, 90, FUB_FINAL, 255 };
static const u8 sFuBatucadaTimba[] = { 5, 13, 18, 33, 45, 53, 58, 73, 88, 94, FUB_FINAL, 255 };

static const struct FuBatucadaDrum sFuBatucadaDrums[FUB_DRUMS] =
{
    { .x = 36, .y = 2, .skin = -10, .pitch = 0, .hits = sFuBatucadaSurdo },
    { .x = 10, .y = 0, .skin = -4, .pitch = 7, .hits = sFuBatucadaRepinique },
    { .x = 59, .y = -2, .skin = -11, .pitch = 12, .hits = sFuBatucadaTimba },
};

static const u16 sFuBatucadaLights[] = { RGB(6, 26, 10), RGB(31, 25, 6), RGB(8, 15, 31) };

void AnimTask_FuBatucadaLoadPal(u8 taskId)
{
    u32 i, slot;

    if (TryLoadPal(FUB_PAL))
    {
        slot = IndexOfSpritePaletteTag(FUB_PAL);
        if (slot != 0xFF)
        {
            for (i = 0; i < ARRAY_COUNT(sFuBatucadaColors); i++)
            {
                gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuBatucadaColors[i];
                gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuBatucadaColors[i];
            }
        }
    }
    DestroyAnimVisualTask(taskId);
}

static s32 FuBatucada_Side(void)
{
    return IsOnPlayerSide(gBattleAnimAttacker) ? 1 : -1;
}

static void FuBatucada_GroundPos(enum BattlerId battler, s16 *x, s16 *y)
{
    *x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    *y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y) + 20;
    if (*y > FUB_MAX_Y)
        *y = FUB_MAX_Y;
}

// layer 0 (voorste) t/m 3, altijd vóór de battlers
static struct Sprite *FuBatucada_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 layer, u8 anim)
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

// frames sinds de laatste slag op of vóór t (100 = nog niet geslagen), en tot de volgende slag
static void FuBatucada_HitTimes(const u8 *hits, s32 t, s32 *since, s32 *until)
{
    *since = 100;
    *until = 100;
    for (; *hits != 255; hits++)
    {
        if (*hits <= t)
        {
            *since = t - *hits;
        }
        else
        {
            *until = *hits - t;
            return;
        }
    }
}

// data[0] tijd, [1] trommel, [2] valhoogte
static void SpriteCB_FuBatucadaDrum(struct Sprite *sprite)
{
    s16 *d = sprite->data;
    s32 t = d[0]++ - FUB_LAND, since, until;

    if (t < 0)
    {
        // valt in 14 frames, de trommels na elkaar, daarna een kleine stuiter
        s32 f = d[0] - d[1] * 3;
        if (f < 0)
            f = 0;
        if (f < 14)
            sprite->y2 = -d[2] + d[2] * f * f / (14 * 14);
        else
            sprite->y2 = (f < 18) ? -2 : 0;
        return;
    }
    FuBatucada_HitTimes(sFuBatucadaDrums[d[1]].hits, t, &since, &until);
    if (since < 2)
        sprite->y2 = 2;
    else if (since < 5)
        sprite->y2 = -2;
    else
        sprite->y2 = 0;
    if (t > FUB_END - 10)
        sprite->invisible = t & 1;
    if (t >= FUB_END)
        DestroyAnimSprite(sprite);
}

// data[0] tijd, [1] trommel
static void SpriteCB_FuBatucadaMallet(struct Sprite *sprite)
{
    s16 *d = sprite->data;
    s32 t = d[0]++ - FUB_LAND, since, until, lift = 12;

    if (t < -8)
    {
        sprite->invisible = TRUE;
        return;
    }
    sprite->invisible = FALSE;
    FuBatucada_HitTimes(sFuBatucadaDrums[d[1]].hits, t, &since, &until);
    if (since < 6)
        lift = since * 2;
    if (until < 4 && until * 3 < lift)
        lift = until * 3;
    sprite->y2 = -lift;
    sprite->x2 = lift / 3;
    if (t > FUB_END - 10)
        sprite->invisible = t & 1;
    if (t >= FUB_END)
        DestroyAnimSprite(sprite);
}

static void SpriteCB_FuBatucadaAnimOnce(struct Sprite *sprite)
{
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

#define FUB_NOTE_TIME 30

// data[0] tijd, [1] afstand x, [2] afstand y, [3] booghoogte
static void SpriteCB_FuBatucadaNote(struct Sprite *sprite)
{
    s16 *d = sprite->data;
    s32 t = ++d[0];

    sprite->x2 = d[1] * t / FUB_NOTE_TIME;
    sprite->y2 = d[2] * t / FUB_NOTE_TIME - Sin(t * 128 / FUB_NOTE_TIME, d[3]) + Sin((t * 16) & 0xFF, 2);
    if (t > FUB_NOTE_TIME - 5)
        sprite->invisible = t & 1;
    if (t >= FUB_NOTE_TIME)
        DestroyAnimSprite(sprite);
}

// noten gaan om en om naar beide tegenstanders
static void FuBatucada_Note(s16 x, s16 y, u32 count)
{
    enum BattlerId target = gBattleAnimTarget;
    struct Sprite *s;

    if ((count & 1) && IsBattlerSpriteVisible(GetPartnerBattler(target)))
        target = GetPartnerBattler(target);
    s = FuBatucada_CreateSprite(&sFuBatucadaNoteTemplate, x, y, 0, count % 6);
    if (s != NULL)
    {
        s->data[1] = GetBattlerSpriteCoord(target, BATTLER_COORD_X_2) - x;
        s->data[2] = GetBattlerSpriteCoord(target, BATTLER_COORD_Y_PIC_OFFSET) - y;
        s->data[3] = 14 + (count % 3) * 8;
        s->callback = SpriteCB_FuBatucadaNote;
    }
}

// Zet de trommels neer en speelt het ritme: geluid, geluidsringen, noten en het licht op de achtergrond.
// data[0] tijd, [1] lichtsterkte, [2] kleur van het licht, [3] aantal noten
void AnimTask_FuBatucadaBand(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    s16 x, y;
    s32 t, i, since, until, side = FuBatucada_Side(), sound = -1;
    struct Sprite *s;

    FuBatucada_GroundPos(gBattleAnimAttacker, &x, &y);
    if (d[0] == 0)
    {
        for (i = 0; i < FUB_DRUMS; i++)
        {
            const struct FuBatucadaDrum *drum = &sFuBatucadaDrums[i];
            s = FuBatucada_CreateSprite(&sFuBatucadaDrumTemplate, x + side * drum->x, y + drum->y - 4, 2, i);
            if (s != NULL)
            {
                s->data[1] = i;
                s->data[2] = y + 20;
                s->y2 = -s->data[2];
                s->callback = SpriteCB_FuBatucadaDrum;
            }
            s = FuBatucada_CreateSprite(&sFuBatucadaMalletTemplate, x + side * drum->x + 4, y + drum->y - 4 + drum->skin - 3, 1, 0);
            if (s != NULL)
            {
                s->data[1] = i;
                s->invisible = TRUE;
                s->callback = SpriteCB_FuBatucadaMallet;
            }
        }
    }

    t = d[0]++ - FUB_LAND;
    if (t >= 0)
    {
        for (i = FUB_DRUMS - 1; i >= 0; i--)
        {
            const struct FuBatucadaDrum *drum = &sFuBatucadaDrums[i];
            FuBatucada_HitTimes(drum->hits, t, &since, &until);
            if (since != 0)
                continue;
            sound = i; // de surdo wint als er meer tegelijk slaan
            if (i == 0)
            {
                d[1] = (t == FUB_FINAL) ? 8 : 5;
                d[2] = (d[2] + 1) % ARRAY_COUNT(sFuBatucadaLights);
                s = FuBatucada_CreateSprite(&sFuBatucadaRingTemplate, x + side * drum->x, y + 8, 3, 0);
                if (s != NULL)
                    s->callback = SpriteCB_FuBatucadaAnimOnce;
            }
            else if (t < FUB_FINAL - FUB_NOTE_TIME + 10)
            {
                FuBatucada_Note(x + side * drum->x, y + drum->y - 24, d[3]++);
            }
        }
        if (sound >= 0)
        {
            PlaySE1WithPanning(SE_M_BELLY_DRUM, BattleAnimAdjustPanning(SOUND_PAN_ATTACKER));
            m4aMPlayPitchControl(&gMPlayInfo_SE1, TRACKS_ALL, sFuBatucadaDrums[sound].pitch * 256);
        }
    }

    BlendPalettes(UnpackSelectedBattlePalettes(F_PAL_BG), d[1], sFuBatucadaLights[d[2]]);
    if (t >= FUB_END && d[1] == 0)
        DestroyAnimVisualTask(taskId);
    else if (d[1] > 0 && (d[0] & 1))
        d[1]--;
}

// data[0] tijd, [1] valsnelheid (1/16 px), [2] fase, [3] kleur, [4] hoogte (1/16 px)
static void SpriteCB_FuBatucadaConfetti(struct Sprite *sprite)
{
    s16 *d = sprite->data;

    d[0]++;
    d[4] += d[1];
    sprite->y2 = d[4] >> 4;
    sprite->x2 = Sin((d[2] + d[0] * 5) & 0xFF, 7);
    StartSpriteAnimIfDifferent(sprite, d[3] + (((d[2] + d[0]) / 6) & 1) * 3);
    if (sprite->y + sprite->y2 > 108)
        DestroyAnimSprite(sprite);
}

// arg0 aantal, arg1 frames ertussen
void AnimTask_FuBatucadaConfetti(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    struct Sprite *s;

    if (d[0] == 0)
    {
        d[0] = 1;
        d[1] = gBattleAnimArgs[0];
        d[2] = gBattleAnimArgs[1];
        d[3] = d[2];
    }
    if (++d[3] < d[2])
        return;
    d[3] = 0;
    s = FuBatucada_CreateSprite(&sFuBatucadaBitTemplate, 12 + (d[4] * 89 + Random() % 16) % 216, -4, 0, d[4] % 3);
    if (s != NULL)
    {
        s->data[1] = 24 + Random() % 12;
        s->data[2] = Random() & 0xFF;
        s->data[3] = d[4] % 3;
        s->callback = SpriteCB_FuBatucadaConfetti;
    }
    if (++d[4] >= d[1])
        DestroyAnimVisualTask(taskId);
}

// data[0..1] positie (1/16 px), [2..3] snelheid, [4] resterende frames
static void SpriteCB_FuBatucadaChunk(struct Sprite *sprite)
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

// De grond barst open onder alle geraakte tegenstanders
void AnimTask_FuBatucadaCrack(u8 taskId)
{
    enum BattlerId battlers[] = { gBattleAnimTarget, GetPartnerBattler(gBattleAnimTarget) };
    s16 x, y;
    struct Sprite *s;

    for (u32 i = 0; i < ARRAY_COUNT(battlers); i++)
    {
        if (!IsBattlerSpriteVisible(battlers[i]))
            continue;
        FuBatucada_GroundPos(battlers[i], &x, &y);
        s = FuBatucada_CreateSprite(&sFuBatucadaCrackTemplate, x, y + (IsOnPlayerSide(battlers[i]) ? 6 : 10), 3, 0);
        if (s != NULL)
        {
            // achter het doelwit, aan zijn voeten
            s->oam.priority = gSprites[gBattlerSpriteIds[battlers[i]]].oam.priority;
            s->subpriority = gSprites[gBattlerSpriteIds[battlers[i]]].subpriority + 1;
            s->callback = SpriteCB_FuBatucadaAnimOnce;
        }
        for (u32 j = 0; j < 8; j++)
        {
            s = FuBatucada_CreateSprite(&sFuBatucadaBitTemplate, x + (s32)(j * 8) - 28, y + 6, j & 1, 6 + (j & 1));
            if (s != NULL)
            {
                s->data[2] = ((s32)j * 2 - 7) * 3;
                s->data[3] = -40 - (s32)(Random() % 24);
                s->data[4] = 22 + Random() % 8;
                s->callback = SpriteCB_FuBatucadaChunk;
            }
        }
    }
    DestroyAnimVisualTask(taskId);
}
