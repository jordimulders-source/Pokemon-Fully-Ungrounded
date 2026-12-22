// FU: eigen animatie-onderdelen voor Siren Song (signature Jynx (regional), sirene). Script in
// data/battle_anim_scripts_fu_siren_song.s. Twee verstrengelde slierten noten zweven naar het doelwit, cirkelen eromheen
// en sluiten zich: wie haar hoort, komt niet meer weg. Noten van Batucada in een eigen palet; battlers blijven op hun plek.
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_siren_song.h"
#include "palette.h"
#include "sprite.h"
#include "task.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// ongebruikte tag: leent alleen een paletplek, de engine geeft hem aan het eind vrij
#define FUSS_PAL ANIM_TAG_ORANGE
#define FUSS_NOTES 18
#define FUSS_INTERVAL 4  // frames tussen twee noten
#define FUSS_FLY 40      // frames van de sirene naar het doelwit
#define FUSS_GROW 12     // frames tot de kring op volle grootte is
#define FUSS_CLOSE 136   // frame waarop de kring zich sluit (vanaf de eerste noot)
#define FUSS_SHRINK 14
#define FUSS_RADIUS 36
#define FUSS_WAVE 16

static const u16 sFuSirenSongColors[] =
{
    RGB(5, 2, 8), RGB(14, 4, 15), RGB(24, 9, 22), RGB(31, 20, 29), RGB(20, 12, 2), RGB(29, 21, 5), RGB(31, 29, 17),
    RGB(3, 12, 17), RGB(7, 22, 24), RGB(20, 31, 30),
};

static const u32 sFuSirenSongNotesGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_batucada_notes.png", ".4bpp");

static const struct SpriteFrameImage sFuSirenSongNotesImages[] =
{
    overworld_frame(sFuSirenSongNotesGfx, 2, 2, 0), overworld_frame(sFuSirenSongNotesGfx, 2, 2, 1), overworld_frame(sFuSirenSongNotesGfx, 2, 2, 2),
    overworld_frame(sFuSirenSongNotesGfx, 2, 2, 3), overworld_frame(sFuSirenSongNotesGfx, 2, 2, 4), overworld_frame(sFuSirenSongNotesGfx, 2, 2, 5),
};

#define FUSS_STILL(n) static const union AnimCmd sAnim_FuSirenSong##n[] = { ANIMCMD_FRAME(n, 1), ANIMCMD_END }
FUSS_STILL(0); FUSS_STILL(1); FUSS_STILL(2); FUSS_STILL(3); FUSS_STILL(4); FUSS_STILL(5);
static const union AnimCmd *const sAnims_FuSirenSong[] =
{
    sAnim_FuSirenSong0, sAnim_FuSirenSong1, sAnim_FuSirenSong2, sAnim_FuSirenSong3, sAnim_FuSirenSong4, sAnim_FuSirenSong5,
};

static void SpriteCB_FuSirenSongNote(struct Sprite *sprite);

static const struct SpriteTemplate sFuSirenSongNoteTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUSS_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuSirenSong,
    .images = sFuSirenSongNotesImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuSirenSongNote,
};

void AnimTask_FuSirenSongLoadPal(u8 taskId)
{
    if (TryLoadPal(FUSS_PAL))
    {
        u32 slot = IndexOfSpritePaletteTag(FUSS_PAL);
        if (slot != 0xFF)
        {
            for (u32 i = 0; i < ARRAY_COUNT(sFuSirenSongColors); i++)
            {
                gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuSirenSongColors[i];
                gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuSirenSongColors[i];
            }
        }
    }
    DestroyAnimVisualTask(taskId);
}

#define sTimer data[0]
#define sFromX data[1]
#define sFromY data[2]
#define sToX   data[3]
#define sToY   data[4]
#define sPhase data[5]
#define sClose data[6] // frame waarop deze noot naar binnen gaat

static void SpriteCB_FuSirenSongNote(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;

    if (t < FUSS_FLY)
    {
        // de twee slierten staan een halve golf uit elkaar en komen bij het doelwit samen
        s32 wave = FUSS_WAVE;

        if (t < 8)
            wave = FUSS_WAVE * t / 8;
        else if (t > FUSS_FLY - 12)
            wave = FUSS_WAVE * (FUSS_FLY - t) / 12;
        sprite->x = sprite->sFromX + (sprite->sToX - sprite->sFromX) * t / FUSS_FLY;
        sprite->y = sprite->sFromY + (sprite->sToY - sprite->sFromY) * t / FUSS_FLY + Sin((t * 7 + sprite->sPhase) & 0xFF, wave);
    }
    else
    {
        struct Sprite *target = &gSprites[gBattlerSpriteIds[gBattleAnimTarget]];
        s32 orbit = t - FUSS_FLY;
        s32 radius = FUSS_RADIUS;
        s32 angle = (orbit * 5 + sprite->sPhase) & 0xFF;

        if (t >= sprite->sClose + FUSS_SHRINK)
        {
            DestroyAnimSprite(sprite);
            return;
        }
        if (t >= sprite->sClose)
            radius = FUSS_RADIUS * (sprite->sClose + FUSS_SHRINK - t) / FUSS_SHRINK;
        else if (orbit < FUSS_GROW)
            radius = FUSS_RADIUS * orbit / FUSS_GROW;
        sprite->x = sprite->sToX + Cos(angle, radius);
        sprite->y = sprite->sToY + Sin(angle, radius / 3);
        if (angle >= 128) // achterste helft van de kring: achter het doelwit langs
        {
            sprite->oam.priority = target->oam.priority;
            sprite->subpriority = target->subpriority + 1;
        }
        else
        {
            sprite->oam.priority = 2;
            sprite->subpriority = 3;
        }
    }
}

#define tTimer data[0]
#define tCount data[1]

void AnimTask_FuSirenSongNotes(u8 taskId)
{
    struct Task *task = &gTasks[taskId];

    if (task->tTimer++ % FUSS_INTERVAL != 0)
        return;

    s32 i = task->tCount++;
    s16 x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s16 y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 10;
    u8 spriteId = CreateSpriteUnchecked(&sFuSirenSongNoteTemplate, x, y, 3);

    if (spriteId != MAX_SPRITES)
    {
        struct Sprite *sprite = &gSprites[spriteId];

        gAnimVisualTaskCount++;
        sprite->oam.priority = 2;
        sprite->sFromX = x;
        sprite->sFromY = y;
        sprite->sToX = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
        sprite->sToY = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
        sprite->sPhase = (i % 2) * 128;
        sprite->sClose = FUSS_CLOSE - i * FUSS_INTERVAL;
        StartSpriteAnim(sprite, i % 6);
    }
    if (task->tCount == FUSS_NOTES)
        DestroyAnimVisualTask(taskId);
}
