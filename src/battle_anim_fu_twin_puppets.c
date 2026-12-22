// FU: animatie van Twin Puppets (signature Shuppetto). Per klap zakt een van de twee mini-Shuppets aan zijn
// touwtjes naast het doelwit, danst even, zwaait als een marionet tegen het doelwit en wordt weer omhooggetrokken.
// De pixels komen 1-op-1 uit de frontsprite (docs/concept/moves/twin_puppets/maak_gfx.py).
// Script in data/battle_anim_scripts_fu_twin_puppets.s; de battlers blijven op hun plek.
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_twin_puppets.h"
#include "palette.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Geen nieuwe tag: een ongebruikte tag leent alleen zijn paletplek; de kleuren schrijven we zelf.
#define FUTP_PAL ANIM_TAG_PINK_ORB

#define FUTP_STRINGS 6   // stukken touw van 16 px boven elkaar
#define FUTP_SIDE    38  // hangt zoveel naast het midden van het doelwit
#define FUTP_DROP    16  // frames zakken
#define FUTP_DANCE   36  // tot hier dansen
#define FUTP_WINDUP  46  // tot hier uithalen
#define FUTP_HIT     54  // inslag (zelfde moment als in het script)
#define FUTP_END     76  // weer uit beeld

// het palet van Shuppetto, index 1-14 (zelfde indexen als in de frontsprite)
static const u16 sFuTpColors[] =
{
    RGB(3, 3, 4), RGB(23, 23, 22), RGB(18, 18, 17), RGB(12, 12, 12), RGB(15, 23, 27), RGB(26, 8, 8), RGB(18, 5, 6),
    RGB(9, 7, 6), RGB(30, 27, 16), RGB(21, 22, 28), RGB(16, 16, 23), RGB(10, 10, 17), RGB(22, 23, 29), RGB(8, 8, 11),
};

static const u32 sFuTpShuppetGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_puppet_shuppet.png", ".4bpp");
static const u32 sFuTpStringGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_puppet_string.png", ".4bpp");

static const struct SpriteFrameImage sFuTpShuppetImages[] =
{
    overworld_frame(sFuTpShuppetGfx, 2, 4, 0), overworld_frame(sFuTpShuppetGfx, 2, 4, 1),
};
static const struct SpriteFrameImage sFuTpStringImages[] =
{
    overworld_frame(sFuTpStringGfx, 1, 2, 0),
};

static const union AnimCmd sAnim_FuTp0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuTp1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuTpShuppet[] = { sAnim_FuTp0, sAnim_FuTp1 };
static const union AnimCmd *const sAnims_FuTpString[] = { sAnim_FuTp0 };

static const struct SpriteTemplate sFuTpShuppetTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUTP_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_16x32,
    .anims = sAnims_FuTpShuppet,
    .images = sFuTpShuppetImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static const struct SpriteTemplate sFuTpStringTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUTP_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_8x16,
    .anims = sAnims_FuTpString,
    .images = sFuTpStringImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static u8 FuTp_CreateSprite(const struct SpriteTemplate *template, u8 sub)
{
    u8 spriteId = CreateSpriteUnchecked(template, 0, -40, sub);

    if (spriteId != MAX_SPRITES)
    {
        gAnimVisualTaskCount++; // telt mee voor waitforvisualfinish; opruimen met DestroyAnimSprite
        gSprites[spriteId].oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    }
    return spriteId;
}

static void FuTp_LoadPal(void)
{
    u32 i;
    u8 slot;

    if (!TryLoadPal(FUTP_PAL))
        return;
    slot = IndexOfSpritePaletteTag(FUTP_PAL);
    for (i = 0; slot != 0xFF && i < ARRAY_COUNT(sFuTpColors); i++)
    {
        gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuTpColors[i];
        gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuTpColors[i];
    }
}

// data: 0 tijd, 1 kant (+1/-1), 2/3 midden van het doelwit, 4 Shuppet, 5.. touw
#define tTime   data[0]
#define tSide   data[1]
#define tX      data[2]
#define tY      data[3]
#define tPuppet data[4]
#define tString(i) data[5 + (i)]

static void AnimTask_FuTwinPuppet_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s32 t = ++task->tTime, side = task->tSide;
    s32 hangX = side * FUTP_SIDE, x = hangX, y = 0, top = hangX, i, u;

    if (t < FUTP_DROP) // zakt, steeds langzamer
    {
        u = FUTP_DROP - t;
        y = -(task->tY + 24) * u * u / (FUTP_DROP * FUTP_DROP);
    }
    else if (t < FUTP_DANCE) // twee rukjes aan de touwtjes, het lijf wiebelt mee
    {
        u = (t - FUTP_DROP) * 256 / (FUTP_DANCE - FUTP_DROP); // 0..256 = twee halve golven
        y = -abs(Sin(u & 0xFF, 9));
        x += Sin((u * 2) & 0xFF, 3);
    }
    else if (t < FUTP_WINDUP) // uithalen: het touw loopt voor, de pop hangt schuin naar achteren
    {
        u = t - FUTP_DANCE;
        x += side * 12 * u / (FUTP_WINDUP - FUTP_DANCE);
        y = -8 * u / (FUTP_WINDUP - FUTP_DANCE);
        top = hangX - side * 20 * u / (FUTP_WINDUP - FUTP_DANCE);
    }
    else if (t < FUTP_HIT) // zwaai naar het doelwit
    {
        u = t - FUTP_WINDUP;
        x = side * (50 - 42 * u * u / ((FUTP_HIT - FUTP_WINDUP) * (FUTP_HIT - FUTP_WINDUP)));
        y = -8 + 10 * u / (FUTP_HIT - FUTP_WINDUP);
        top = side * 18;
    }
    else // stuit terug en wordt omhooggetrokken
    {
        u = t - FUTP_HIT;
        x = side * (8 + min(u, 10));
        y = 2 - (task->tY + 30) * u * u / ((FUTP_END - FUTP_HIT) * (FUTP_END - FUTP_HIT));
        top = side * 18;
    }

    if (t >= FUTP_END)
    {
        if (task->tPuppet != MAX_SPRITES)
            DestroyAnimSprite(&gSprites[task->tPuppet]);
        for (i = 0; i < FUTP_STRINGS; i++)
        {
            if (task->tString(i) != MAX_SPRITES)
                DestroyAnimSprite(&gSprites[task->tString(i)]);
        }
        DestroyAnimVisualTask(taskId);
        return;
    }

    if (task->tPuppet != MAX_SPRITES)
    {
        gSprites[task->tPuppet].x = task->tX + x;
        gSprites[task->tPuppet].y = task->tY + y;
        gSprites[task->tPuppet].invisible = (task->tY + y < -16);
    }
    for (i = 0; i < FUTP_STRINGS; i++) // van de kop recht naar het ophangpunt boven het beeld
    {
        struct Sprite *s = &gSprites[task->tString(i)];

        if (task->tString(i) == MAX_SPRITES)
            continue;
        s->x = task->tX + x + (top - x) * (i + 1) / FUTP_STRINGS;
        s->y = task->tY + y - 6 - 16 * i;
        s->invisible = (s->y < -8);
    }
}

void AnimTask_FuTwinPuppet(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u32 second = (gMultiHitCounter == 1), i; // de teller loopt af: 2 = eerste klap, 1 = tweede (gAnimMoveTurn telt niet per klap)
    u8 sub = GetBattlerSpriteSubpriority(gBattleAnimTarget);

    sub = sub > 5 ? sub - 2 : 3;
    FuTp_LoadPal();
    task->tSide = second ? 1 : -1;
    task->tX = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    task->tY = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    if (task->tY > 84) // lager valt over het tekstvak
        task->tY = 84;
    task->tPuppet = FuTp_CreateSprite(&sFuTpShuppetTemplate, sub);
    if (task->tPuppet != MAX_SPRITES)
        StartSpriteAnim(&gSprites[task->tPuppet], second);
    for (i = 0; i < FUTP_STRINGS; i++)
        task->tString(i) = FuTp_CreateSprite(&sFuTpStringTemplate, sub + 1);
    task->func = AnimTask_FuTwinPuppet_Step;
}
