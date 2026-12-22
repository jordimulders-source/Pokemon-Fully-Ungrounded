// FU: animatie van Storm Front (signature Altaria, regional), r2. Een paar kleine onweerswolkjes ontstaan boven het
// doelwit en komen samen; bij het samenkomen wordt de wolk donker en weerlicht hij, een valwind slaat neer op het doelwit
// en het begint te regenen. Daarna lossen de wolkjes op.
// Tekeningen: docs/concept/moves/storm_front/maak_gfx.py. Script: data/battle_anim_scripts_fu_storm_front.s.
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_storm_front.h"
#include "util.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "task.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Geen nieuwe tag: een ongebruikte tag leent alleen zijn paletplek; de kleuren schrijven we zelf.
#define FUSF_PAL ANIM_TAG_PINK_ORB

#define FUSF_CLOUDS  5
#define FUSF_SHAPES  3   // vormen, elk met vier maten in fu_storm_cloud.png
#define FUSF_DRIFT   30  // de wolkjes gaan naar elkaar toe
#define FUSF_MERGE   54  // samen: weerlicht
#define FUSF_WIND    64  // valwind
#define FUSF_HIT     78  // inslag (zelfde moment als in het script)
#define FUSF_LEAVE   112 // de wolkjes lossen op
#define FUSF_END     130

// begin- en eindplek per wolkje ten opzichte van het midden van de wolk, en het frame waarop het ontstaat
static const struct { s8 fromX, fromY, toX, toY; u8 start, shape; } sFuSfClouds[FUSF_CLOUDS] =
{
    { -50,  4, -17,  3,  1, 0 },
    {  48,  8,  17,  3,  6, 1 },
    { -20, -8,  -7, -6, 11, 2 },
    {  26, -6,   9, -5, 15, 0 },
    {   4, -13,   0,  5, 20, 1 },
};

static const u16 sFuSfColors[] =
{
    RGB(1, 2, 4), RGB(2, 4, 8), RGB(3, 6, 10), RGB(5, 8, 12), RGB(6, 10, 14), RGB(8, 13, 18), RGB(10, 17, 21),
    RGB(14, 21, 24), RGB(18, 25, 27), RGB(23, 28, 29), RGB(31, 25, 5), RGB(31, 31, 22), RGB(16, 24, 28), RGB(28, 31, 31),
};
#define FUSF_CLOUD_COLORS 10 // de rest is van de vonken en de wind en doet niet mee met het weerlicht

static const u32 sFuSfCloudGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_storm_cloud.png", ".4bpp");
static const u32 sFuSfSparkGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_storm_spark.png", ".4bpp");
static const u32 sFuSfWindGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_storm_wind.png", ".4bpp");

static const struct SpriteFrameImage sFuSfCloudImages[] =
{
    overworld_frame(sFuSfCloudGfx, 4, 4, 0), overworld_frame(sFuSfCloudGfx, 4, 4, 1),
    overworld_frame(sFuSfCloudGfx, 4, 4, 2), overworld_frame(sFuSfCloudGfx, 4, 4, 3),
    overworld_frame(sFuSfCloudGfx, 4, 4, 4), overworld_frame(sFuSfCloudGfx, 4, 4, 5),
    overworld_frame(sFuSfCloudGfx, 4, 4, 6), overworld_frame(sFuSfCloudGfx, 4, 4, 7),
    overworld_frame(sFuSfCloudGfx, 4, 4, 8), overworld_frame(sFuSfCloudGfx, 4, 4, 9),
    overworld_frame(sFuSfCloudGfx, 4, 4, 10), overworld_frame(sFuSfCloudGfx, 4, 4, 11),
};
static const struct SpriteFrameImage sFuSfSparkImages[] =
{
    overworld_frame(sFuSfSparkGfx, 1, 1, 0), overworld_frame(sFuSfSparkGfx, 1, 1, 1), overworld_frame(sFuSfSparkGfx, 1, 1, 2),
};
static const struct SpriteFrameImage sFuSfWindImages[] =
{
    overworld_frame(sFuSfWindGfx, 2, 4, 0),
};

#define FUSF_STILL(n) static const union AnimCmd sAnim_FuSf##n[] = { ANIMCMD_FRAME(n, 1), ANIMCMD_END }
FUSF_STILL(0); FUSF_STILL(1); FUSF_STILL(2); FUSF_STILL(3); FUSF_STILL(4); FUSF_STILL(5); FUSF_STILL(6); FUSF_STILL(7); FUSF_STILL(8); FUSF_STILL(9); FUSF_STILL(10); FUSF_STILL(11);
static const union AnimCmd *const sAnims_FuSf[] =
{
    sAnim_FuSf0, sAnim_FuSf1, sAnim_FuSf2, sAnim_FuSf3, sAnim_FuSf4, sAnim_FuSf5,
    sAnim_FuSf6, sAnim_FuSf7, sAnim_FuSf8, sAnim_FuSf9, sAnim_FuSf10, sAnim_FuSf11,
};
static const union AnimCmd sAnim_FuSfWindFlip[] = { ANIMCMD_FRAME(0, 1, .hFlip = TRUE), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuSfWind[] = { sAnim_FuSf0, sAnim_FuSfWindFlip };
static const union AnimCmd sAnim_FuSfSpark[] =
{
    ANIMCMD_FRAME(2, 3), ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 3), ANIMCMD_FRAME(2, 3), ANIMCMD_END,
};
static const union AnimCmd *const sAnims_FuSfSpark[] = { sAnim_FuSfSpark };

static void SpriteCB_FuSfSpark(struct Sprite *sprite);
static void SpriteCB_FuSfWind(struct Sprite *sprite);

static const struct SpriteTemplate sFuSfCloudTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUSF_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuSf,
    .images = sFuSfCloudImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static const struct SpriteTemplate sFuSfSparkTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUSF_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = sAnims_FuSfSpark,
    .images = sFuSfSparkImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuSfSpark,
};

static const struct SpriteTemplate sFuSfWindTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUSF_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_16x32,
    .anims = sAnims_FuSfWind,
    .images = sFuSfWindImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuSfWind,
};

// dark: hoe ver de wolk al samengepakt en dus donker is (0-16); flash: weerlicht (0-16)
static void FuSf_SetPal(u32 dark, u32 flash)
{
    u32 slot = IndexOfSpritePaletteTag(FUSF_PAL);

    if (slot == 0xFF)
        return;
    for (u32 i = 0; i < ARRAY_COUNT(sFuSfColors); i++)
    {
        gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuSfColors[i];
        gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuSfColors[i];
    }
    if (flash != 0)
        BlendPalette(OBJ_PLTT_ID(slot) + 1, FUSF_CLOUD_COLORS, flash, RGB(29, 31, 31));
    else if (dark != 0)
        BlendPalette(OBJ_PLTT_ID(slot) + 1, FUSF_CLOUD_COLORS, dark, RGB(3, 5, 10));
}

// data: 0 tijd, 1 kant (1 = van links, -1 = van rechts), 2/3 doelwit, 4 hoogte van de wolk, 5.. wolkjes
#define tTime     data[0]
#define tSide     data[1]
#define tDestX    data[2]
#define tDestY    data[3]
#define tCloudY   data[4]
#define tCloud(i) data[5 + (i)]

static u8 FuSf_CreateSprite(const struct SpriteTemplate *template, s32 x, s32 y, u8 sub)
{
    u8 spriteId = CreateSprite(template, x, y, sub);

    if (spriteId != MAX_SPRITES)
        gAnimVisualTaskCount++; // telt mee voor waitforvisualfinish; opruimen met DestroyAnimSprite
    return spriteId;
}

static void SpriteCB_FuSfSpark(struct Sprite *sprite)
{
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

// data: 0 tijd, 1 beginpunt x, 2 beginpunt y, 3 dx, 4 dy (over 12 frames)
static void SpriteCB_FuSfWind(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];

    if (t > 12)
    {
        DestroyAnimSprite(sprite);
        return;
    }
    sprite->x = sprite->data[1] + sprite->data[3] * t / 12;
    sprite->y = sprite->data[2] + sprite->data[4] * t / 12;
}

static void AnimTask_FuStormFront_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s32 t = ++task->tTime, i, dark = 0, flash = 0;

    if (t >= FUSF_END)
    {
        for (i = 0; i < FUSF_CLOUDS; i++)
        {
            if (task->tCloud(i) != MAX_SPRITES)
                DestroyAnimSprite(&gSprites[task->tCloud(i)]);
        }
        DestroyAnimVisualTask(taskId);
        return;
    }

    for (i = 0; i < FUSF_CLOUDS; i++)
    {
        s32 age = t - sFuSfClouds[i].start, u = 0, size = 3, x, y;
        struct Sprite *sprite;

        if (task->tCloud(i) == MAX_SPRITES || age < 0)
            continue;
        sprite = &gSprites[task->tCloud(i)];
        if (age < 9) // ontstaat
            size = age / 3;
        if (t >= FUSF_LEAVE + i * 2) // lost op
            size = 2 - (t - FUSF_LEAVE - i * 2) / 3;
        sprite->invisible = (size < 0);
        if (size < 0)
            continue;
        if (sprite->data[0] != size + 1)
        {
            sprite->data[0] = size + 1;
            StartSpriteAnim(sprite, sFuSfClouds[i].shape * 4 + size);
        }
        if (t >= FUSF_DRIFT) // steeds sneller naar elkaar toe
            u = min(t - FUSF_DRIFT, FUSF_MERGE - FUSF_DRIFT);
        u = u * u * 256 / ((FUSF_MERGE - FUSF_DRIFT) * (FUSF_MERGE - FUSF_DRIFT));
        x = sFuSfClouds[i].fromX + (sFuSfClouds[i].toX - sFuSfClouds[i].fromX) * u / 256;
        y = sFuSfClouds[i].fromY + (sFuSfClouds[i].toY - sFuSfClouds[i].fromY) * u / 256;
        if (t < FUSF_DRIFT)
            y += Sin((t * 6 + i * 50) & 0xFF, 2); // zweeft
        if (t >= FUSF_MERGE && t < FUSF_MERGE + 8) // botst zacht en veert terug
            x += (sFuSfClouds[i].toX > 0 ? 1 : sFuSfClouds[i].toX < 0 ? -1 : 0) * Sin((t - FUSF_MERGE) * 16, 4);
        sprite->x = task->tDestX + x;
        sprite->y = task->tCloudY + y;
    }

    // pakt samen = donkerder, met weerlicht bij het samenkomen en bij de inslag
    if (t >= FUSF_DRIFT)
        dark = min((t - FUSF_DRIFT) / 3, 8);
    if (t >= FUSF_LEAVE)
        dark = max(8 - (t - FUSF_LEAVE) / 2, 0);
    if ((t >= FUSF_MERGE && t < FUSF_MERGE + 3) || (t >= FUSF_MERGE + 6 && t < FUSF_MERGE + 8))
        flash = 9;
    else if (t >= FUSF_HIT && t < FUSF_HIT + 6)
        flash = 12 - (t - FUSF_HIT) * 2;
    FuSf_SetPal(dark, flash);

    // vonkjes in en op de wolk
    if (t >= FUSF_MERGE - 8 && t < FUSF_LEAVE - 6 && t % 5 == 0)
    {
        u8 id = FuSf_CreateSprite(&sFuSfSparkTemplate, task->tDestX - 24 + Random2() % 48, task->tCloudY - 6 + Random2() % 14, 0);

        if (id != MAX_SPRITES)
            gSprites[id].oam.priority = 1;
    }

    // valwind: strepen uit de wolk op het doelwit
    if (t >= FUSF_WIND && t < FUSF_WIND + 26 && t % 2 == 0)
    {
        u8 id = FuSf_CreateSprite(&sFuSfWindTemplate, task->tDestX - 20 + Random2() % 40 - task->tSide * 6, task->tCloudY + 18, 2);

        if (id != MAX_SPRITES)
        {
            struct Sprite *sprite = &gSprites[id];

            sprite->data[1] = sprite->x;
            sprite->data[2] = sprite->y;
            sprite->data[3] = task->tSide * 14;
            sprite->data[4] = max(task->tDestY + 14 - sprite->y, 24);
            sprite->oam.priority = 1;
            StartSpriteAnim(sprite, task->tSide > 0 ? 1 : 0); // de streep zelf loopt naar linksonder
        }
    }
}

void AnimTask_FuStormFront(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s32 i;

    TryLoadPal(FUSF_PAL);
    FuSf_SetPal(0, 0);
    task->tSide = IsOnPlayerSide(gBattleAnimAttacker) ? 1 : -1;
    task->tDestX = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    task->tDestY = min(GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET), 84);
    task->tCloudY = max(task->tDestY - 38, 12);
    for (i = 0; i < FUSF_CLOUDS; i++)
    {
        task->tCloud(i) = FuSf_CreateSprite(&sFuSfCloudTemplate, -64, 0, 6 - i); // de onderste rij ligt voorop
        if (task->tCloud(i) != MAX_SPRITES)
        {
            gSprites[task->tCloud(i)].oam.priority = 1;
            gSprites[task->tCloud(i)].invisible = TRUE;
        }
    }
    task->func = AnimTask_FuStormFront_Step;
}
