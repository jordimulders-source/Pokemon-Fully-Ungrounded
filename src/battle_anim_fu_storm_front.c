// FU: animatie van Storm Front (signature Altaria, regional). Een shelf cloud schuift vanaf de kant van de gebruiker over
// het veld (achter de battlers), met vonkjes in de wolk en weerlicht. Boven het doelwit zakt hij door, een valwind slaat
// neer en het begint te regenen; daarna trekt de wolk omhoog weg.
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

#define FUSF_PARTS   5   // stukken van 64 breed, samen 320
#define FUSF_ROLL    48  // frames tot de wolk het hele beeld vult
#define FUSF_FLASH   50  // weerlicht in de wolk
#define FUSF_DROP    74  // de wolk zakt door
#define FUSF_WIND    80  // valwind
#define FUSF_HIT     96  // inslag (zelfde moment als in het script)
#define FUSF_LEAVE   132 // de wolk trekt omhoog weg
#define FUSF_END     156
#define FUSF_DEPTH   10  // zoveel pixels zakt de wolk

static const u16 sFuSfColors[] =
{
    RGB(1, 2, 4), RGB(2, 4, 8), RGB(3, 6, 10), RGB(5, 8, 12), RGB(6, 10, 14), RGB(8, 13, 18), RGB(10, 17, 21),
    RGB(14, 21, 24), RGB(18, 25, 27), RGB(23, 28, 29), RGB(31, 25, 5), RGB(31, 31, 22),
};
#define FUSF_CLOUD_COLORS 10 // de laatste twee zijn van de vonken en doen niet mee met het weerlicht

static const u32 sFuSfCloudGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_storm_cloud.png", ".4bpp");
static const u32 sFuSfSparkGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_storm_spark.png", ".4bpp");
static const u32 sFuSfWindGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_storm_wind.png", ".4bpp");

static const struct SpriteFrameImage sFuSfCloudImages[] =
{
    overworld_frame(sFuSfCloudGfx, 8, 8, 0), overworld_frame(sFuSfCloudGfx, 8, 8, 1), overworld_frame(sFuSfCloudGfx, 8, 8, 2),
    overworld_frame(sFuSfCloudGfx, 8, 8, 3), overworld_frame(sFuSfCloudGfx, 8, 8, 4),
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
FUSF_STILL(0); FUSF_STILL(1); FUSF_STILL(2); FUSF_STILL(3); FUSF_STILL(4);
static const union AnimCmd *const sAnims_FuSf[] = { sAnim_FuSf0, sAnim_FuSf1, sAnim_FuSf2, sAnim_FuSf3, sAnim_FuSf4 };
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
    .oam = &gOamData_AffineOff_ObjNormal_64x64,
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

static void FuSf_SetPal(u32 coeff) // coeff 0 = gewoon, hoger = weerlicht
{
    u32 slot = IndexOfSpritePaletteTag(FUSF_PAL);

    if (slot == 0xFF)
        return;
    for (u32 i = 0; i < ARRAY_COUNT(sFuSfColors); i++)
    {
        gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuSfColors[i];
        gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuSfColors[i];
    }
    if (coeff != 0)
        BlendPalette(OBJ_PLTT_ID(slot) + 1, FUSF_CLOUD_COLORS, coeff, RGB(28, 30, 31));
}

// data: 0 tijd, 1 kant (1 = van links, -1 = van rechts), 2/3 doelwit, 4.. wolkdelen
#define tTime    data[0]
#define tSide    data[1]
#define tDestX   data[2]
#define tDestY   data[3]
#define tPart(i) data[4 + (i)]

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
    s32 t = ++task->tTime, i, shift = 0, y = 26;

    if (t >= FUSF_END)
    {
        for (i = 0; i < FUSF_PARTS; i++)
        {
            if (task->tPart(i) != MAX_SPRITES)
                DestroyAnimSprite(&gSprites[task->tPart(i)]);
        }
        DestroyAnimVisualTask(taskId);
        return;
    }

    if (t < FUSF_ROLL) // schuift het beeld in en remt af
        shift = -task->tSide * 290 * (FUSF_ROLL - t) * (FUSF_ROLL - t) / (FUSF_ROLL * FUSF_ROLL);
    if (t >= FUSF_DROP)
        y += min(t - FUSF_DROP, FUSF_DEPTH);
    if (t >= FUSF_LEAVE)
        y -= 90 * (t - FUSF_LEAVE) / (FUSF_END - FUSF_LEAVE);
    for (i = 0; i < FUSF_PARTS; i++)
    {
        s32 x = DISPLAY_WIDTH / 2 + (i - FUSF_PARTS / 2) * 64 + shift;

        if (task->tPart(i) == MAX_SPRITES)
            continue;
        gSprites[task->tPart(i)].x = x;
        gSprites[task->tPart(i)].y = y;
        gSprites[task->tPart(i)].invisible = (x <= -32 || x >= DISPLAY_WIDTH + 32 || y <= -32);
    }

    // weerlicht: twee korte flitsen, en een felle bij de inslag
    switch (t)
    {
    case FUSF_FLASH:
    case FUSF_FLASH + 7:
        FuSf_SetPal(8);
        break;
    case FUSF_HIT:
        FuSf_SetPal(12);
        break;
    case FUSF_FLASH + 3:
    case FUSF_FLASH + 11:
    case FUSF_HIT + 8:
        FuSf_SetPal(0);
        break;
    case FUSF_HIT + 4:
        FuSf_SetPal(6);
        break;
    }

    // vonkjes in en op de wolk
    if (t > 20 && t < FUSF_LEAVE - 8 && t % 6 == 0)
    {
        s32 x = 24 + Random2() % (DISPLAY_WIDTH - 48);

        if (t >= FUSF_ROLL || (task->tSide > 0 ? x < DISPLAY_WIDTH + shift : x > shift))
        {
            u8 id = FuSf_CreateSprite(&sFuSfSparkTemplate, x, y - 12 + Random2() % 24, 0);

            if (id != MAX_SPRITES && task->tPart(0) != MAX_SPRITES)
            {
                gSprites[id].oam.priority = gSprites[task->tPart(0)].oam.priority;
                gSprites[id].subpriority = gSprites[task->tPart(0)].subpriority - 1;
            }
        }
    }

    // valwind: strepen uit de wolk schuin naar het doelwit
    if (t >= FUSF_WIND && t < FUSF_WIND + 24 && t % 2 == 0)
    {
        s32 x = task->tDestX - 28 + Random2() % 56;
        u8 id = FuSf_CreateSprite(&sFuSfWindTemplate, x - task->tSide * 18, y + 16, 2);

        if (id != MAX_SPRITES)
        {
            struct Sprite *sprite = &gSprites[id];

            sprite->data[1] = sprite->x;
            sprite->data[2] = sprite->y;
            sprite->data[3] = task->tSide * 18;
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
    u32 sub = 0, priority = 0;

    TryLoadPal(FUSF_PAL);
    FuSf_SetPal(0);
    task->tSide = IsOnPlayerSide(gBattleAnimAttacker) ? 1 : -1;
    task->tDestX = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    task->tDestY = min(GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET), 84);
    for (enum BattlerId battler = 0; battler < gBattlersCount; battler++) // achter elke battler
    {
        if (gBattlerSpriteIds[battler] < MAX_SPRITES && gSprites[gBattlerSpriteIds[battler]].inUse)
        {
            sub = max(sub, gSprites[gBattlerSpriteIds[battler]].subpriority);
            priority = max(priority, gSprites[gBattlerSpriteIds[battler]].oam.priority);
        }
    }
    for (i = 0; i < FUSF_PARTS; i++)
    {
        task->tPart(i) = FuSf_CreateSprite(&sFuSfCloudTemplate, -64, 26, min(sub + 2, 0xFE));
        if (task->tPart(i) != MAX_SPRITES)
        {
            gSprites[task->tPart(i)].oam.priority = priority;
            gSprites[task->tPart(i)].invisible = TRUE;
            StartSpriteAnim(&gSprites[task->tPart(i)], i);
        }
    }
    task->func = AnimTask_FuStormFront_Step;
}
