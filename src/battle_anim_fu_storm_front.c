// FU: animatie van Storm Front (signature Altaria, regional), r5. Een paar kleine onweerswolkjes ontstaan recht boven
// het doelwit en komen samen; de samengekomen wolk wordt donker en weerlicht, stort dan zelf op het doelwit en spat uiteen.
// De wolk is dus wat raakt; niets valt eruit (strepen of regen leken een Water-aanval, Jordi).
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

#define FUSF_CLOUDS  3
#define FUSF_PUFFS   3   // laatste frame van fu_storm_cloud.png: losse pluisjes (0-2 = klein, middel, groot)
#define FUSF_DRIFT   24  // de wolkjes gaan naar elkaar toe
#define FUSF_MERGE   44  // samen: weerlicht
#define FUSF_LIFT    50  // de wolk haalt uit: een stukje omhoog
#define FUSF_FALL    60  // en stort neer
#define FUSF_HIT     68  // inslag (zelfde moment als in het script)
#define FUSF_BURST   71  // spat uiteen
#define FUSF_END     94
#define FUSF_BITS    8   // wegvliegende wolkjes

// begin- en eindplek per wolkje ten opzichte van het midden van de wolk, het frame waarop het ontstaat en de grootte.
// Ze ontstaan al boven het doelwit, niet ernaast (Jordi).
static const struct { s8 fromX, fromY, toX, toY; u8 start, size; } sFuSfClouds[FUSF_CLOUDS] =
{
    { -28,  2, -14,  4,  1, 1 },
    {  28,  3,  14,  4,  6, 1 },
    {   0, -1,   0,  0, 11, 2 },
};

static const u16 sFuSfColors[] =
{
    RGB(5, 5, 7), RGB(13, 14, 16), RGB(17, 18, 21), RGB(27, 28, 29),
    RGB(31, 25, 5), RGB(31, 31, 22),
};
#define FUSF_CLOUD_COLORS 4 // de rest is van de vonken en doet niet mee met het weerlicht

static const u32 sFuSfCloudGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_storm_cloud.png", ".4bpp");
static const u32 sFuSfSparkGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_storm_spark.png", ".4bpp");


static const struct SpriteFrameImage sFuSfCloudImages[] =
{
    overworld_frame(sFuSfCloudGfx, 4, 4, 0), overworld_frame(sFuSfCloudGfx, 4, 4, 1),
    overworld_frame(sFuSfCloudGfx, 4, 4, 2), overworld_frame(sFuSfCloudGfx, 4, 4, 3),
};
static const struct SpriteFrameImage sFuSfSparkImages[] =
{
    overworld_frame(sFuSfSparkGfx, 1, 1, 0), overworld_frame(sFuSfSparkGfx, 1, 1, 1), overworld_frame(sFuSfSparkGfx, 1, 1, 2),
};
#define FUSF_STILL(n) static const union AnimCmd sAnim_FuSf##n[] = { ANIMCMD_FRAME(n, 1), ANIMCMD_END }
FUSF_STILL(0); FUSF_STILL(1); FUSF_STILL(2); FUSF_STILL(3);
static const union AnimCmd *const sAnims_FuSf[] = { sAnim_FuSf0, sAnim_FuSf1, sAnim_FuSf2, sAnim_FuSf3 };
static const union AnimCmd sAnim_FuSfSpark[] =
{
    ANIMCMD_FRAME(2, 3), ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 3), ANIMCMD_FRAME(2, 3), ANIMCMD_END,
};
static const union AnimCmd *const sAnims_FuSfSpark[] = { sAnim_FuSfSpark };

static void SpriteCB_FuSfSpark(struct Sprite *sprite);
static void SpriteCB_FuSfBit(struct Sprite *sprite);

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

static const struct SpriteTemplate sFuSfBitTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUSF_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuSf,
    .images = sFuSfCloudImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuSfBit,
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

// data: 0 tijd, 2/3 doelwit, 4 hoogte van de wolk, 5.. wolkjes
#define tTime     data[0]
#define tDestX    data[2]
#define tDestY    data[3]
#define tCloudY   data[4]
#define tCloud(i) data[5 + (i)]

static u8 FuSf_CreateSprite(const struct SpriteTemplate *template, s32 x, s32 y, u8 sub)
{
    u8 spriteId = CreateSpriteUnchecked(template, x, y, sub);

    if (spriteId != MAX_SPRITES)
        gAnimVisualTaskCount++; // telt mee voor waitforvisualfinish; opruimen met DestroyAnimSprite
    return spriteId;
}

static void SpriteCB_FuSfSpark(struct Sprite *sprite)
{
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

// wegvliegend wolkje; data: 0 tijd, 1/2 beginpunt, 3/4 afstand x en y
static void SpriteCB_FuSfBit(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0], u;

    if (t > 20)
    {
        DestroyAnimSprite(sprite);
        return;
    }
    if (t == 7)
        StartSpriteAnim(sprite, 0);
    else if (t == 14)
        StartSpriteAnim(sprite, FUSF_PUFFS);
    u = t * (40 - t); // 0-400, remt af
    sprite->x = sprite->data[1] + sprite->data[3] * u / 400;
    sprite->y = sprite->data[2] + sprite->data[4] * u / 400;
}

static void AnimTask_FuStormFront_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s32 t = ++task->tTime, i, dark = 0, flash = 0, cloudY = task->tCloudY;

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

    if (t >= FUSF_HIT)
        cloudY = task->tDestY;
    else if (t >= FUSF_FALL) // versnelt naar beneden
        cloudY += -6 + (task->tDestY - task->tCloudY + 6) * (t - FUSF_FALL) * (t - FUSF_FALL) / ((FUSF_HIT - FUSF_FALL) * (FUSF_HIT - FUSF_FALL));
    else if (t >= FUSF_LIFT)
        cloudY -= min(t - FUSF_LIFT, 6);

    for (i = 0; i < FUSF_CLOUDS; i++)
    {
        s32 age = t - sFuSfClouds[i].start, u = 0, size = sFuSfClouds[i].size, x, y;
        struct Sprite *sprite;

        if (task->tCloud(i) == MAX_SPRITES || age < 0)
            continue;
        sprite = &gSprites[task->tCloud(i)];
        if (age < size * 4) // ontstaat
            size = age / 4;
        if (t >= FUSF_BURST)
            size = -1;
        sprite->invisible = (size < 0);
        if (size < 0)
            continue;
        if (sprite->data[0] != size + 1)
        {
            sprite->data[0] = size + 1;
            StartSpriteAnim(sprite, size);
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
        if (t >= FUSF_HIT) // plat op het doelwit
            x += x / 3;
        sprite->x = task->tDestX + x;
        sprite->y = cloudY + y;
    }

    // pakt samen = donkerder, met weerlicht bij het samenkomen en bij de inslag
    if (t >= FUSF_DRIFT)
        dark = min((t - FUSF_DRIFT) / 3, 8);
    if (t >= FUSF_BURST)
        dark = max(8 - (t - FUSF_BURST) / 2, 0);
    if ((t >= FUSF_MERGE && t < FUSF_MERGE + 3) || (t >= FUSF_MERGE + 6 && t < FUSF_MERGE + 8))
        flash = 9;
    else if (t >= FUSF_HIT && t < FUSF_HIT + 6)
        flash = 12 - (t - FUSF_HIT) * 2;
    FuSf_SetPal(dark, flash);

    // vonkjes in en op de wolk
    if (t >= FUSF_MERGE - 8 && t < FUSF_FALL && t % 4 == 0)
    {
        u8 id = FuSf_CreateSprite(&sFuSfSparkTemplate, task->tDestX - 20 + Random2() % 40, task->tCloudY - 4 + Random2() % 14, 0);

        if (id != MAX_SPRITES)
            gSprites[id].oam.priority = 1;
    }

    // spat uiteen: wolkjes vliegen alle kanten op
    if (t == FUSF_BURST)
    {
        for (i = 0; i < FUSF_BITS; i++)
        {
            u8 id = FuSf_CreateSprite(&sFuSfBitTemplate, task->tDestX, task->tDestY, 2);

            if (id != MAX_SPRITES)
            {
                struct Sprite *sprite = &gSprites[id];

                sprite->data[1] = sprite->x + Cos(i * 32 + 16, 12);
                sprite->data[2] = sprite->y + Sin(i * 32 + 16, 8);
                sprite->data[3] = Cos(i * 32 + 16, 38 + (i & 1) * 8);
                sprite->data[4] = Sin(i * 32 + 16, 26 + (i & 1) * 6);
                sprite->oam.priority = 1;
                StartSpriteAnim(sprite, 1);
            }
        }
    }
}

void AnimTask_FuStormFront(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s32 i;

    TryLoadPal(FUSF_PAL);
    FuSf_SetPal(0, 0);
    task->tDestX = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    task->tDestY = min(GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET), 84);
    task->tCloudY = max(task->tDestY - 38, 15);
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
