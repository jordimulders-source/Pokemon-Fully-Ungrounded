// FU: animatie van Pick a Card (signature Alakazam, regional). Vier dichte kaarten waaieren uit voor de gebruiker en
// worden geschud, een ervan draait om (de kaart die echt getrokken is, gBattleStruct->pickedCard) en vliegt draaiend
// naar het doelwit. Bij de inslag spatten de symbolen weg; bij harten vliegen ze terug naar de gebruiker (die heelt).
// Kaarten: docs/concept/moves/pick_a_card/maak_gfx.py. Script: data/battle_anim_scripts_fu_pick_a_card.s.
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_pick_a_card.h"
#include "palette.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Geen nieuwe tag: een ongebruikte tag leent alleen zijn paletplek; de kleuren schrijven we zelf.
#define FUPC_PAL ANIM_TAG_PINK_ORB

#define FUPC_CARDS   4
#define FUPC_SUITS   6
#define FUPC_CHOSEN  1   // deze plek wordt gekozen
#define FUPC_GAP     22  // afstand tussen de kaarten
#define FUPC_FAN     14  // frames uitwaaieren
#define FUPC_SWAP    12  // frames per wissel (twee wissels)
#define FUPC_PICK    40  // de gekozen kaart gaat omhoog, de rest schuift weg
#define FUPC_FLIP    54  // omdraaien
#define FUPC_SHOW    66  // open, de kaart is goed te zien
#define FUPC_THROW   88  // werpen
#define FUPC_HIT     100 // inslag (zelfde moment als in het script)
#define FUPC_END     128

static const u16 sFuPcColors[] =
{
    RGB(3, 3, 4), RGB(31, 31, 31), RGB(26, 26, 28), RGB(20, 20, 23), RGB(28, 5, 6),
    RGB(19, 2, 4), RGB(6, 6, 8), RGB(12, 10, 16), RGB(31, 18, 18), RGB(13, 13, 16),
};

static const u32 sFuPcCardGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_card.png", ".4bpp");
static const u32 sFuPcSuitGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_card_suit.png", ".4bpp");

// frame 0 = de rug, daarna enum PickedCard
static const struct SpriteFrameImage sFuPcCardImages[] =
{
    overworld_frame(sFuPcCardGfx, 4, 4, 0), overworld_frame(sFuPcCardGfx, 4, 4, 1), overworld_frame(sFuPcCardGfx, 4, 4, 2),
    overworld_frame(sFuPcCardGfx, 4, 4, 3), overworld_frame(sFuPcCardGfx, 4, 4, 4),
};
static const struct SpriteFrameImage sFuPcSuitImages[] =
{
    overworld_frame(sFuPcSuitGfx, 1, 1, 0), overworld_frame(sFuPcSuitGfx, 1, 1, 1),
    overworld_frame(sFuPcSuitGfx, 1, 1, 2), overworld_frame(sFuPcSuitGfx, 1, 1, 3),
};

static const union AnimCmd sAnim_FuPc0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuPc1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuPc2[] = { ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuPc3[] = { ANIMCMD_FRAME(3, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuPc4[] = { ANIMCMD_FRAME(4, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuPc[] = { sAnim_FuPc0, sAnim_FuPc1, sAnim_FuPc2, sAnim_FuPc3, sAnim_FuPc4 };

static const struct SpriteTemplate sFuPcCardTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUPC_PAL,
    .oam = &gOamData_AffineNormal_ObjNormal_32x32,
    .anims = sAnims_FuPc,
    .images = sFuPcCardImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static const struct SpriteTemplate sFuPcSuitTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUPC_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = sAnims_FuPc,
    .images = sFuPcSuitImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static u8 FuPc_CreateSprite(const struct SpriteTemplate *template, u8 sub)
{
    u8 spriteId = CreateSpriteUnchecked(template, 0, -40, sub);

    if (spriteId != MAX_SPRITES)
    {
        gAnimVisualTaskCount++; // telt mee voor waitforvisualfinish; opruimen met DestroyAnimSprite
        gSprites[spriteId].oam.priority = 1;
        gSprites[spriteId].invisible = TRUE;
    }
    return spriteId;
}

static void FuPc_LoadPal(void)
{
    u32 i;
    u8 slot;

    if (!TryLoadPal(FUPC_PAL))
        return;
    slot = IndexOfSpritePaletteTag(FUPC_PAL);
    for (i = 0; slot != 0xFF && i < ARRAY_COUNT(sFuPcColors); i++)
    {
        gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuPcColors[i];
        gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuPcColors[i];
    }
}

// Plaats van een kaart tijdens het waaieren en schudden; twee keer wisselen de kaarten om en om van plek
static void FuPc_GetFanPos(s32 card, s32 t, s32 *x, s32 *y)
{
    s32 slot = card, from, to, u, n;

    for (n = 0; n < 2; n++)
    {
        s32 start = FUPC_FAN + 2 + n * FUPC_SWAP;

        from = slot;
        to = (n == 0) ? (slot ^ 1) : (slot + 2) % FUPC_CARDS;
        if (t < start)
            break;
        if (t < start + FUPC_SWAP)
        {
            u = t - start;
            *x = (from * 2 - (FUPC_CARDS - 1)) * FUPC_GAP / 2 + (to - from) * FUPC_GAP * u / FUPC_SWAP;
            *y = Sin(u * 128 / FUPC_SWAP, to > from ? 9 : -9);
            return;
        }
        slot = to;
    }
    *x = (slot * 2 - (FUPC_CARDS - 1)) * FUPC_GAP / 2;
    *y = 0;
    if (t < FUPC_FAN)
    {
        u = FUPC_FAN - t;
        *x -= *x * u * u / (FUPC_FAN * FUPC_FAN);
        *y = 12 * u / FUPC_FAN;
    }
}

// data: 0 tijd, 1/2 midden van de waaier, 3/4 doelwit, 5.. kaarten, 9.. symbolen
#define tTime    data[0]
#define tX       data[1]
#define tY       data[2]
#define tDestX   data[3]
#define tDestY   data[4]
#define tCard(i) data[5 + (i)]
#define tSuit(i) data[9 + (i)]

static void FuPc_UpdateCards(struct Task *task, s32 t)
{
    s32 i, u;

    for (i = 0; i < FUPC_CARDS; i++)
    {
        s32 x, y, width = 0x100, rot = 0;
        struct Sprite *sprite;

        if (task->tCard(i) == MAX_SPRITES)
            continue;
        sprite = &gSprites[task->tCard(i)];
        FuPc_GetFanPos(i, t, &x, &y);
        sprite->invisible = FALSE;
        if (i != FUPC_CHOSEN)
        {
            if (t >= FUPC_FLIP)
            {
                sprite->invisible = TRUE;
                continue;
            }
            if (t >= FUPC_PICK) // schuift dicht: steeds smaller
                width = 0x100 - 0xF0 * (t - FUPC_PICK) / (FUPC_FLIP - FUPC_PICK);
        }
        else if (t >= FUPC_PICK)
        {
            u = min(t - FUPC_PICK, FUPC_FLIP - FUPC_PICK);
            x -= x * u / (FUPC_FLIP - FUPC_PICK);
            y = -10 * u / (FUPC_FLIP - FUPC_PICK);
            if (t >= FUPC_FLIP && t < FUPC_SHOW)
            {
                width = abs(Cos((t - FUPC_FLIP) * 128 / (FUPC_SHOW - FUPC_FLIP), 0x100));
                if (width < 0x10)
                    width = 0x10;
            }
            if (t == (FUPC_FLIP + FUPC_SHOW) / 2)
                StartSpriteAnim(sprite, 1 + gBattleStruct->pickedCard);
            if (t >= FUPC_THROW)
            {
                u = t - FUPC_THROW;
                x += (task->tDestX - task->tX) * u / (FUPC_HIT - FUPC_THROW);
                y += (task->tDestY - task->tY - y) * u / (FUPC_HIT - FUPC_THROW) - Sin(u * 128 / (FUPC_HIT - FUPC_THROW), 10);
                rot = u * 0x3000;
            }
            if (t >= FUPC_HIT)
            {
                sprite->invisible = TRUE;
                continue;
            }
        }
        sprite->x = task->tX + x;
        sprite->y = task->tY + y;
        TrySetSpriteRotScale(sprite, FALSE, 0x10000 / width, 0x100, rot);
    }
}

static void FuPc_UpdateSuits(struct Task *task, s32 t)
{
    s32 i, u = t - FUPC_HIT, len = FUPC_END - FUPC_HIT;

    if (u < 0)
        return;
    for (i = 0; i < FUPC_SUITS; i++)
    {
        s32 angle = i * 256 / FUPC_SUITS + 20, r = min(u, 12) * 5 / 2, x, y;
        struct Sprite *sprite;

        if (task->tSuit(i) == MAX_SPRITES)
            continue;
        sprite = &gSprites[task->tSuit(i)];
        x = task->tDestX + Cos(angle & 0xFF, r);
        y = task->tDestY + Sin(angle & 0xFF, r);
        sprite->invisible = FALSE;
        if (gBattleStruct->pickedCard == PICKED_CARD_HEARTS && u > 12) // terug naar de gebruiker
        {
            x += (task->tX - x) * (u - 12) / (len - 12);
            y += (task->tY + 10 - y) * (u - 12) / (len - 12);
        }
        else if (u > 12)
        {
            y += (u - 12) * (u - 12) / 12;
            sprite->invisible = (u > 20) && (u & 1);
        }
        sprite->x = x;
        sprite->y = y;
    }
}

static void AnimTask_FuPickACard_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s32 t = ++task->tTime, i;

    if (t >= FUPC_END)
    {
        for (i = 0; i < FUPC_CARDS; i++)
        {
            if (task->tCard(i) != MAX_SPRITES)
            {
                FreeSpriteOamMatrix(&gSprites[task->tCard(i)]);
                DestroyAnimSprite(&gSprites[task->tCard(i)]);
            }
        }
        for (i = 0; i < FUPC_SUITS; i++)
        {
            if (task->tSuit(i) != MAX_SPRITES)
                DestroyAnimSprite(&gSprites[task->tSuit(i)]);
        }
        DestroyAnimVisualTask(taskId);
        return;
    }
    FuPc_UpdateCards(task, t);
    FuPc_UpdateSuits(task, t);
}

void AnimTask_FuPickACard(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s32 i;

    FuPc_LoadPal();
    if (gBattleStruct->pickedCard >= PICKED_CARD_COUNT)
        gBattleStruct->pickedCard = PICKED_CARD_HEARTS;
    task->tX = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    task->tY = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    if (task->tX < 56)
        task->tX = 56;
    if (task->tX > DISPLAY_WIDTH - 56)
        task->tX = DISPLAY_WIDTH - 56;
    if (task->tY > 84) // lager valt over het tekstvak
        task->tY = 84;
    task->tDestX = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    task->tDestY = min(GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET), 84);
    for (i = 0; i < FUPC_CARDS; i++)
        task->tCard(i) = FuPc_CreateSprite(&sFuPcCardTemplate, i == FUPC_CHOSEN ? 1 : 2);
    for (i = 0; i < FUPC_SUITS; i++)
    {
        task->tSuit(i) = FuPc_CreateSprite(&sFuPcSuitTemplate, 1);
        if (task->tSuit(i) != MAX_SPRITES)
            StartSpriteAnim(&gSprites[task->tSuit(i)], gBattleStruct->pickedCard);
    }
    task->func = AnimTask_FuPickACard_Step;
}
