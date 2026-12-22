// FU: eigen animatie-onderdelen voor Concerto (signature Krickestro): de gebruiker dirigeert een orkest dat per
// deel groeit (strijkers, + koper, + slagwerk). Script in data/battle_anim_scripts_fu_concerto.s, muziek uit
// tools/grounded/fu_concerto.py, graphics uit docs/concept/moves/concerto/maak_gfx.py.
// Alles loopt op de maat: 180 bpm = 20 frames per tel. Beide battlers blijven op hun plek (docs/lessen/CODE.md).
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_concerto.h"
#include "battle_util.h"
#include "m4a.h"
#include "palette.h"
#include "random.h"
#include "sound.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// ongebruikte tag: leent alleen zijn paletplek, de engine geeft die aan het eind vrij
#define FUCON_PAL_TAG ANIM_TAG_GLASS
#define FUCON_BEAT 20
#define FUCON_MIN_FREE 6 // zoveel spriteplekken altijd vrijlaten: CreateSprite loopt vast als ze op zijn
#define FUCON_MAX_Y 104 // lager valt over het tekstvak

static EWRAM_DATA u16 sFuConFrame = 0;   // frames sinds de muziek van dit deel begon
static EWRAM_DATA bool8 sFuConPlaying = FALSE;
static EWRAM_DATA bool8 sFuConLeave = FALSE;
static EWRAM_DATA bool8 sFuConBgmStopped = FALSE;
static EWRAM_DATA u8 sFuConCrash = 0;    // resterende frames van een bekkenslag

enum { FUCON_VIOLIN, FUCON_TRUMPET, FUCON_TIMPANI, FUCON_CYMBALS };

static const u16 sFuConPal[16] =
{
    RGB(12, 18, 12), RGB(5, 3, 6), RGB(15, 6, 3), RGB(23, 11, 4), RGB(29, 18, 8), RGB(20, 13, 3), RGB(28, 21, 5), RGB(31, 29, 15),
    RGB_WHITE, RGB(24, 23, 23), RGB(11, 10, 13), RGB(17, 4, 5), RGB(28, 8, 9), RGB(31, 19, 25), RGB(31, 27, 30), RGB(31, 26, 10),
};

static const u32 sFuConViolinGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_concerto_viool.png", ".4bpp");
static const u32 sFuConTrumpetGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_concerto_trompet.png", ".4bpp");
static const u32 sFuConTimpaniGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_concerto_pauk.png", ".4bpp");
static const u32 sFuConCymbalsGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_concerto_bekkens.png", ".4bpp");
static const u32 sFuConHitGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_concerto_treffer.png", ".4bpp");
static const u32 sFuConNoteGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_concerto_noot.png", ".4bpp");
static const u32 sFuConGlintGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_concerto_glans.png", ".4bpp");
static const u32 sFuConStaffGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_concerto_balk.png", ".4bpp");

// alleen het huidige frame staat per sprite in VRAM (tileTag TAG_NONE + .images)
static const struct SpriteFrameImage sFuConViolinImages[] = { overworld_frame(sFuConViolinGfx, 4, 4, 0), overworld_frame(sFuConViolinGfx, 4, 4, 1) };
static const struct SpriteFrameImage sFuConTrumpetImages[] = { overworld_frame(sFuConTrumpetGfx, 4, 4, 0), overworld_frame(sFuConTrumpetGfx, 4, 4, 1) };
static const struct SpriteFrameImage sFuConTimpaniImages[] = { overworld_frame(sFuConTimpaniGfx, 4, 4, 0), overworld_frame(sFuConTimpaniGfx, 4, 4, 1) };
static const struct SpriteFrameImage sFuConCymbalsImages[] = { overworld_frame(sFuConCymbalsGfx, 4, 4, 0), overworld_frame(sFuConCymbalsGfx, 4, 4, 1) };
static const struct SpriteFrameImage sFuConHitImages[] =
{
    overworld_frame(sFuConHitGfx, 4, 4, 0), overworld_frame(sFuConHitGfx, 4, 4, 1), overworld_frame(sFuConHitGfx, 4, 4, 2),
};
static const struct SpriteFrameImage sFuConNoteImages[] =
{
    overworld_frame(sFuConNoteGfx, 2, 2, 0), overworld_frame(sFuConNoteGfx, 2, 2, 1), overworld_frame(sFuConNoteGfx, 2, 2, 2),
    overworld_frame(sFuConNoteGfx, 2, 2, 3), overworld_frame(sFuConNoteGfx, 2, 2, 4), overworld_frame(sFuConNoteGfx, 2, 2, 5),
};
static const struct SpriteFrameImage sFuConGlintImages[] =
{
    overworld_frame(sFuConGlintGfx, 1, 1, 0), overworld_frame(sFuConGlintGfx, 1, 1, 1), overworld_frame(sFuConGlintGfx, 1, 1, 2),
    overworld_frame(sFuConGlintGfx, 1, 1, 3), overworld_frame(sFuConGlintGfx, 1, 1, 4),
};
static const struct SpriteFrameImage sFuConStaffImages[] = { overworld_frame(sFuConStaffGfx, 1, 2, 0) };

static const union AnimCmd sAnim_FuConFrame0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuConFrame1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuConFrame2[] = { ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuConFrame3[] = { ANIMCMD_FRAME(3, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuConFrame4[] = { ANIMCMD_FRAME(4, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuConFrame5[] = { ANIMCMD_FRAME(5, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuConStill[] =
{
    sAnim_FuConFrame0, sAnim_FuConFrame1, sAnim_FuConFrame2, sAnim_FuConFrame3, sAnim_FuConFrame4, sAnim_FuConFrame5,
};
static const union AnimCmd sAnim_FuConHit[] = { ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 6), ANIMCMD_FRAME(2, 6), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuConHit[] = { sAnim_FuConHit };
static const union AnimCmd sAnim_FuConGlint[] = { ANIMCMD_FRAME(0, 4), ANIMCMD_FRAME(1, 5), ANIMCMD_FRAME(2, 7), ANIMCMD_END };
static const union AnimCmd sAnim_FuConPetal[] = { ANIMCMD_FRAME(3, 9), ANIMCMD_FRAME(4, 9), ANIMCMD_JUMP(0) };
static const union AnimCmd *const sAnims_FuConGlint[] = { sAnim_FuConGlint, sAnim_FuConPetal };

static void SpriteCB_FuConDummy(struct Sprite *sprite)
{
}

#define FUCON_TEMPLATE(oamData, animTable, imageTable)  \
{                                                       \
    .tileTag = TAG_NONE,                                \
    .paletteTag = FUCON_PAL_TAG,                        \
    .oam = &oamData,                                    \
    .anims = animTable,                                 \
    .images = imageTable,                               \
    .affineAnims = gDummySpriteAffineAnimTable,         \
    .callback = SpriteCB_FuConDummy,                    \
}

static const struct SpriteTemplate sFuConPlayerTemplates[] =
{
    [FUCON_VIOLIN]  = FUCON_TEMPLATE(gOamData_AffineOff_ObjNormal_32x32, sAnims_FuConStill, sFuConViolinImages),
    [FUCON_TRUMPET] = FUCON_TEMPLATE(gOamData_AffineOff_ObjNormal_32x32, sAnims_FuConStill, sFuConTrumpetImages),
    [FUCON_TIMPANI] = FUCON_TEMPLATE(gOamData_AffineOff_ObjNormal_32x32, sAnims_FuConStill, sFuConTimpaniImages),
    [FUCON_CYMBALS] = FUCON_TEMPLATE(gOamData_AffineOff_ObjNormal_32x32, sAnims_FuConStill, sFuConCymbalsImages),
};
static const struct SpriteTemplate sFuConHitTemplate = FUCON_TEMPLATE(gOamData_AffineOff_ObjNormal_32x32, sAnims_FuConHit, sFuConHitImages);
static const struct SpriteTemplate sFuConNoteTemplate = FUCON_TEMPLATE(gOamData_AffineOff_ObjNormal_16x16, sAnims_FuConStill, sFuConNoteImages);
static const struct SpriteTemplate sFuConGlintTemplate = FUCON_TEMPLATE(gOamData_AffineOff_ObjNormal_8x8, sAnims_FuConGlint, sFuConGlintImages);
static const struct SpriteTemplate sFuConStaffTemplate = FUCON_TEMPLATE(gOamData_AffineOff_ObjNormal_8x16, sAnims_FuConStill, sFuConStaffImages);

// Plaatsen van het orkest, in volgorde van opkomst: 3 violen, 2 trompetten, pauk, bekkens
static const struct { u8 kind; u8 x; u8 y; } sFuConSeats[2][7] =
{
    [B_SIDE_PLAYER] =
    {
        {FUCON_VIOLIN, 24, 84}, {FUCON_VIOLIN, 26, 50}, {FUCON_VIOLIN, 56, 30},
        {FUCON_TRUMPET, 88, 27}, {FUCON_TRUMPET, 108, 54}, {FUCON_TIMPANI, 124, 88}, {FUCON_CYMBALS, 126, 26},
    },
    [B_SIDE_OPPONENT] =
    {
        {FUCON_VIOLIN, 220, 48}, {FUCON_VIOLIN, 218, 80}, {FUCON_VIOLIN, 190, 90},
        {FUCON_TRUMPET, 132, 28}, {FUCON_TRUMPET, 128, 58}, {FUCON_TIMPANI, 156, 88}, {FUCON_CYMBALS, 104, 26},
    },
};

static u32 FuCon_Side(void)
{
    return IsOnPlayerSide(gBattleAnimAttacker) ? B_SIDE_PLAYER : B_SIDE_OPPONENT;
}

// Partikel aanmaken; telt mee voor waitforvisualfinish (opruimen met DestroyAnimSprite). layer 0 = voorste
static struct Sprite *FuCon_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u32 layer, u8 anim)
{
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 sub = min(sa, st);
    u8 spriteId;
    struct Sprite *s;
    s32 i, free = 0;

    for (i = 0; i < MAX_SPRITES && free < FUCON_MIN_FREE; i++)
        free += !gSprites[i].inUse;
    if (free < FUCON_MIN_FREE)
        return NULL;
    spriteId = CreateSpriteUnchecked(template, x, y, (sub > 6 ? sub - 5 : 1) + layer);
    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    s = &gSprites[spriteId];
    s->oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    for (i = 0; i < 8; i++)
        s->data[i] = 0;
    StartSpriteAnim(s, anim);
    return s;
}

static void FuCon_TargetPos(s16 *x, s16 *y)
{
    *x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    *y = min(GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET), 84);
}

// Als eerste aanroepen: palet laden en het deel (0-2) in gAnimMoveTurn zetten, voor jumpifmoveturn
void AnimTask_FuConcertoInit(u8 taskId)
{
    u8 slot;

    sFuConFrame = 0;
    sFuConPlaying = FALSE;
    sFuConLeave = FALSE;
    sFuConCrash = 0;
    gAnimMoveTurn = gAnimDisableStructPtr != NULL ? min(gAnimDisableStructPtr->rolloutTimer, CONCERTO_MOVEMENTS - 1) : 0;
    if (TryLoadPal(FUCON_PAL_TAG) && (slot = IndexOfSpritePaletteTag(FUCON_PAL_TAG)) != 0xFF)
        LoadPalette(sFuConPal, OBJ_PLTT_ID(slot), sizeof(sFuConPal));
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Muziek: de gevechtsmuziek pauzeert, het orkest speelt (arg0: song) en de maat gaat lopen tot het orkest afgaat
// ---------------------------------------------------------------------------
static void AnimTask_FuConcertoMusic_Step(u8 taskId)
{
    sFuConFrame++;
    if (sFuConCrash > 0)
        sFuConCrash--;
    if (sFuConLeave)
    {
        sFuConPlaying = FALSE;
        DestroyAnimVisualTask(taskId);
    }
}

void AnimTask_FuConcertoMusic(u8 taskId)
{
    if (!sFuConBgmStopped && IsBGMPlaying())
    {
        m4aMPlayStop(&gMPlayInfo_BGM);
        sFuConBgmStopped = TRUE;
    }
    PlaySE12WithPanning(gBattleAnimArgs[0], 0);
    sFuConFrame = 0;
    sFuConPlaying = TRUE;
    gTasks[taskId].func = AnimTask_FuConcertoMusic_Step;
}

void AnimTask_FuConcertoMusicEnd(u8 taskId)
{
    if (sFuConBgmStopped)
    {
        m4aMPlayContinue(&gMPlayInfo_BGM);
        sFuConBgmStopped = FALSE;
    }
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Muzikant: komt op zijn plaats en speelt op de maat. arg0: plaats (0-6)
// data[0] opkomst/afgang, [1] soort, [2] huidig frame, [3] plaats, [4] afgang bezig
// ---------------------------------------------------------------------------
#define FUCON_ENTER 10
static void SpriteCB_FuConPlayer(struct Sprite *sprite)
{
    s16 *d = sprite->data;
    s32 frame = 0, inBeat = sFuConFrame % FUCON_BEAT;

    if (d[4] == 0 && d[0] < FUCON_ENTER)
    {
        s32 rest = FUCON_ENTER - ++d[0];
        sprite->y2 = rest * rest / 3;
        sprite->invisible = d[0] < 6 && (d[0] & 1);
        return;
    }
    if (sFuConLeave)
    {
        d[4]++;
        sprite->invisible = d[4] & 1;
        if (d[4] > 10 + d[3])
            DestroyAnimSprite(sprite);
        return;
    }
    sprite->invisible = FALSE;
    if (!sFuConPlaying)
        return;
    // op elke tel een klein sprongetje, om en om
    if (inBeat < 8 && ((sFuConFrame / FUCON_BEAT + d[3]) & 1))
        sprite->y2 = -gSineTable[inBeat * 16] / 85;
    else
        sprite->y2 = 0;
    switch (d[1])
    {
    case FUCON_VIOLIN:
        frame = ((sFuConFrame + d[3] * 2) / (gAnimMoveTurn == 0 ? 10 : 5)) & 1; // vanaf deel 2 tremolo
        break;
    case FUCON_TRUMPET:
        frame = inBeat < 13;
        if (frame)
            sprite->y2 -= 1;
        break;
    case FUCON_TIMPANI:
        frame = (sFuConFrame / (sFuConFrame < FUCON_BEAT * 15 / 2 ? FUCON_BEAT / 2 : 3)) & 1; // roffel aan het slot
        break;
    case FUCON_CYMBALS:
        frame = sFuConCrash > 0;
        break;
    }
    if (frame != d[2])
    {
        d[2] = frame;
        StartSpriteAnim(sprite, frame);
    }
}

void AnimTask_FuConcertoPlayer(u8 taskId)
{
    u32 seat = gBattleAnimArgs[0], side = FuCon_Side();
    struct Sprite *s = FuCon_CreateSprite(&sFuConPlayerTemplates[sFuConSeats[side][seat].kind], sFuConSeats[side][seat].x, sFuConSeats[side][seat].y, 4, 0);

    if (s != NULL)
    {
        s->hFlip = side == B_SIDE_OPPONENT;
        s->data[1] = sFuConSeats[side][seat].kind;
        s->data[3] = seat;
        s->invisible = TRUE;
        s->callback = SpriteCB_FuConPlayer;
    }
    DestroyAnimVisualTask(taskId);
}

void AnimTask_FuConcertoLeave(u8 taskId)
{
    sFuConLeave = TRUE;
    DestroyAnimVisualTask(taskId);
}

void AnimTask_FuConcertoCrash(u8 taskId)
{
    sFuConCrash = 14;
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Slag van de dirigent: een lichtpunt tekent boven de gebruiker de vierkwartsmaat (neer, naar binnen, naar buiten, op).
// Loopt tot het orkest afgaat. arg0: grootte in 1/8
// ---------------------------------------------------------------------------
static const s8 sFuConBeatPath[4][2] = { {0, 14}, {-15, 6}, {16, 4}, {0, -14} };

static void SpriteCB_FuConGlint(struct Sprite *sprite)
{
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

static void AnimTask_FuConcertoBaton_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    u32 beat = (sFuConFrame / FUCON_BEAT) & 3, prev = (beat + 3) & 3;
    s32 t, side = FuCon_Side() == B_SIDE_PLAYER ? 1 : -1;
    s16 x, y;
    struct Sprite *s;

    if (sFuConLeave)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    // snel naar de slag, daar even vasthouden
    t = min((sFuConFrame % FUCON_BEAT) * 4, 64);
    t = gSineTable[t]; // 0..256, remt af op de slag
    x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) + side * 26;
    y = max(GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 22, 24);
    x += side * (sFuConBeatPath[prev][0] * (256 - t) + sFuConBeatPath[beat][0] * t) / 256 * d[1] / 8;
    y += (sFuConBeatPath[prev][1] * (256 - t) + sFuConBeatPath[beat][1] * t) / 256 * d[1] / 8;
    if (x == d[2] && y == d[3] && (sFuConFrame & 3))
        return;
    d[2] = x;
    d[3] = y;
    s = FuCon_CreateSprite(&sFuConGlintTemplate, x, y, 0, 0);
    if (s != NULL)
        s->callback = SpriteCB_FuConGlint;
}

void AnimTask_FuConcertoBaton(u8 taskId)
{
    gTasks[taskId].data[1] = gBattleAnimArgs[0];
    gTasks[taskId].func = AnimTask_FuConcertoBaton_Step;
}

// ---------------------------------------------------------------------------
// Golvende notenbalk van de gebruiker naar het doelwit. arg0: hoelang hij blijft, arg1: golfhoogte, arg2: verschuiving in y
// data[0] tijd, [1] verschijnt op, [2] verdwijnt op, [3] fase, [4] golfhoogte
// ---------------------------------------------------------------------------
static void SpriteCB_FuConStaff(struct Sprite *sprite)
{
    s16 *d = sprite->data;

    d[0]++;
    sprite->invisible = d[0] < d[1] || (d[0] > d[2] - 6 && (d[0] & 1));
    sprite->y2 = Sin((d[3] - d[0] * 5) & 0xFF, d[4]);
    if (d[0] >= d[2])
        DestroyAnimSprite(sprite);
}

void AnimTask_FuConcertoStaff(u8 taskId)
{
    s16 x0, y0, x1, y1;
    s32 i, n, dir;
    struct Sprite *s;

    FuCon_TargetPos(&x1, &y1);
    x0 = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    y0 = min(GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET), 84);
    dir = x1 >= x0 ? 1 : -1;
    x0 += dir * 24;
    n = min(abs(x1 - x0) / 8 + 1, 14);
    for (i = 0; i < n; i++)
    {
        s = FuCon_CreateSprite(&sFuConStaffTemplate, x0 + dir * i * 8, y0 + (y1 - y0) * i / n + gBattleAnimArgs[2], 3, 0);
        if (s == NULL)
            break;
        s->data[1] = 1 + i;
        s->data[2] = gBattleAnimArgs[0] + i;
        s->data[3] = i * 22;
        s->data[4] = gBattleAnimArgs[1];
        s->invisible = TRUE;
        s->callback = SpriteCB_FuConStaff;
    }
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Noten: elke muzikant op het podium stuurt om de beurt een noot naar het doelwit.
// arg0 aantal noten, arg1 frames ertussen, arg2 aantal plaatsen dat meespeelt, arg3 vluchtduur
// noot: data[0] tijd, [1] duur, [2..3] afstand, [4] fase, [5] kant van de boog
// ---------------------------------------------------------------------------
static void SpriteCB_FuConNote(struct Sprite *sprite)
{
    s16 *d = sprite->data;
    s32 t = ++d[0];

    if (t >= d[1])
    {
        DestroyAnimSprite(sprite);
        return;
    }
    // eerst langzaam, dan steeds sneller
    t = t * t * 16 / d[1];
    sprite->x2 = (s32)d[2] * t / (d[1] * 16);
    sprite->y2 = (s32)d[3] * t / (d[1] * 16) + Sin((d[4] + d[0] * 9) & 0xFF, 4) + d[5] * gSineTable[d[0] * 128 / d[1]] / 22;
}

static void AnimTask_FuConcertoNotes_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    u32 seat, side = FuCon_Side();
    s16 x, y;
    struct Sprite *s;

    if (d[1]-- > 0)
        return;
    d[1] = d[2];
    seat = (d[5] * 2 + d[5] / d[3]) % d[3];
    FuCon_TargetPos(&x, &y);
    s = FuCon_CreateSprite(&sFuConNoteTemplate, sFuConSeats[side][seat].x, sFuConSeats[side][seat].y - 8, 1, (d[5] % 3) + (d[5] & 1 ? 3 : 0));
    if (s != NULL)
    {
        s->data[1] = d[4];
        s->data[2] = x - s->x + (s32)(Random() % 25) - 12;
        s->data[3] = y - s->y + (s32)(Random() % 21) - 10;
        s->data[4] = Random() & 0xFF;
        s->data[5] = (d[5] & 1) ? 1 : -1;
        s->callback = SpriteCB_FuConNote;
    }
    if (++d[5] >= d[0])
        DestroyAnimVisualTask(taskId);
}

void AnimTask_FuConcertoNotes(u8 taskId)
{
    s16 *d = gTasks[taskId].data;

    d[0] = gBattleAnimArgs[0];
    d[1] = 0;
    d[2] = gBattleAnimArgs[1] - 1;
    d[3] = gBattleAnimArgs[2];
    d[4] = gBattleAnimArgs[3];
    gTasks[taskId].func = AnimTask_FuConcertoNotes_Step;
}

// Gouden treffer op het doelwit. arg0/arg1: plek t.o.v. het doelwit
void AnimTask_FuConcertoHit(u8 taskId)
{
    s16 x, y;
    struct Sprite *s;

    FuCon_TargetPos(&x, &y);
    s = FuCon_CreateSprite(&sFuConHitTemplate, x + gBattleAnimArgs[0], min(y + gBattleAnimArgs[1], FUCON_MAX_Y - 10), 0, 0);
    if (s != NULL)
        s->callback = SpriteCB_FuConGlint;
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Rozenblaadjes die het publiek op het podium gooit. arg0: aantal (1 per frame)
// data[0] y (1/16 px), [1] snelheid, [2] fase
// ---------------------------------------------------------------------------
static void SpriteCB_FuConPetal(struct Sprite *sprite)
{
    s16 *d = sprite->data;

    d[0] += d[1];
    d[2] += 5;
    sprite->y2 = d[0] >> 4;
    sprite->x2 = Sin(d[2] & 0xFF, 7);
    if (sprite->y + sprite->y2 > FUCON_MAX_Y)
        DestroyAnimSprite(sprite);
}

static void AnimTask_FuConcertoPetals_Step(u8 taskId)
{
    struct Sprite *s;

    if (gTasks[taskId].data[0]-- <= 0)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    s = FuCon_CreateSprite(&sFuConGlintTemplate, 20 + Random() % 200, 16 + Random() % 12, 1, 1);
    if (s != NULL)
    {
        s->data[1] = 38 + Random() % 20;
        s->data[2] = Random() & 0xFF;
        s->callback = SpriteCB_FuConPetal;
    }
}

void AnimTask_FuConcertoPetals(u8 taskId)
{
    gTasks[taskId].data[0] = gBattleAnimArgs[0];
    gTasks[taskId].func = AnimTask_FuConcertoPetals_Step;
}
