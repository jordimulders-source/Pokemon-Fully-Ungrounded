// FU: eigen animatie-onderdelen voor Quicksilver (signature Poliwrath (regional)): kwikdruppels schieten van de
// gebruiker naar het doelwit, vloeien daar samen tot een vuist, en na de klap spat het kwik uiteen en rolt weg.
// Script in data/battle_anim_scripts_fu_quicksilver.s. De grote sprites bewegen niet (docs/lessen/CODE.md).
// Beelden: graphics/battle_anims/sprites/fu_quicksilver_*.png (docs/concept/moves/quicksilver/maak_gfx.py).
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_quicksilver.h"
#include "palette.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Geen nieuwe tag: een ongebruikte tag leent alleen zijn paletplek; de kleuren schrijven we zelf.
#define FUQUICK_PAL    ANIM_TAG_PINK_ORB
#define FUQUICK_MAX_Y  104 // lager valt over het tekstvak
#define FUQUICK_BEADS  7
#define FUQUICK_FLY    9   // frames van gebruiker naar doelwit

// zelfde volgorde als in maak_gfx.py
static const u16 sFuQuickColors[] =
{
    RGB(3, 3, 6), RGB(8, 9, 13), RGB(13, 14, 19), RGB(19, 20, 24), RGB(25, 26, 28), RGB(29, 30, 31), RGB_WHITE,
};

static const u32 sFuQuickFistGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_quicksilver_fist.png", ".4bpp");
static const u32 sFuQuickDropGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_quicksilver_drop.png", ".4bpp");

static const struct SpriteFrameImage sFuQuickFistImages[] = { overworld_frame(sFuQuickFistGfx, 4, 4, 0) };
static const struct SpriteFrameImage sFuQuickDropImages[] =
{
    overworld_frame(sFuQuickDropGfx, 2, 2, 0), overworld_frame(sFuQuickDropGfx, 2, 2, 1),
    overworld_frame(sFuQuickDropGfx, 2, 2, 2), overworld_frame(sFuQuickDropGfx, 2, 2, 3),
};

static const union AnimCmd sAnim_FuQuick0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuQuick1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuQuick2[] = { ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuQuick3[] = { ANIMCMD_FRAME(3, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuQuickFist[] = { sAnim_FuQuick0 };
static const union AnimCmd *const sAnims_FuQuickDrop[] = { sAnim_FuQuick0, sAnim_FuQuick1, sAnim_FuQuick2, sAnim_FuQuick3 };

// zwelt op uit de druppels, houdt even in en slaat toe
static const union AffineAnimCmd sAffineAnim_FuQuickFist[] =
{
    AFFINEANIMCMD_FRAME(0x50, 0x50, 0, 0),
    AFFINEANIMCMD_FRAME(0x24, 0x24, 0, 5),
    AFFINEANIMCMD_FRAME(0, 0, 0, 2),
    AFFINEANIMCMD_FRAME(0x24, 0x24, 0, 3),
    AFFINEANIMCMD_FRAME(-0xC, -0xC, 0, 4),
    AFFINEANIMCMD_END,
};
static const union AffineAnimCmd *const sAffineAnims_FuQuickFist[] = { sAffineAnim_FuQuickFist };

static const struct SpriteTemplate sFuQuickFistTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUQUICK_PAL,
    .oam = &gOamData_AffineDouble_ObjNormal_32x32,
    .anims = sAnims_FuQuickFist,
    .images = sFuQuickFistImages,
    .affineAnims = sAffineAnims_FuQuickFist,
    .callback = SpriteCallbackDummy,
};
static const struct SpriteTemplate sFuQuickDropTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUQUICK_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuQuickDrop,
    .images = sFuQuickDropImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

void AnimTask_FuQuickLoadPal(u8 taskId)
{
    if (TryLoadPal(FUQUICK_PAL))
    {
        u8 slot = IndexOfSpritePaletteTag(FUQUICK_PAL);
        u32 i;

        for (i = 0; slot != 0xFF && i < ARRAY_COUNT(sFuQuickColors); i++)
        {
            gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuQuickColors[i];
            gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuQuickColors[i];
        }
    }
    DestroyAnimVisualTask(taskId);
}

// vóór gebruiker en doelwit; layer 0 is de voorste
static struct Sprite *FuQuick_CreateSprite(const struct SpriteTemplate *template, s32 x, s32 y, u8 layer)
{
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 sub = sa < st ? sa : st;
    u8 spriteId;

    if (IndexOfSpritePaletteTag(template->paletteTag) == 0xFF)
        return NULL;
    spriteId = CreateSpriteUnchecked(template, x, y, (sub > 5 ? sub - 4 : 1) + layer);
    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    gSprites[spriteId].oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    return &gSprites[spriteId];
}

// ---------------------------------------------------------------------------
// De straal. sprite: 0 tijd, 1/2 begin, 3/4 doelwit, 5 boog
// ---------------------------------------------------------------------------
static void SpriteCB_FuQuickBead(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];

    sprite->x = sprite->data[1] + (sprite->data[3] - sprite->data[1]) * t / FUQUICK_FLY;
    sprite->y = sprite->data[2] + (sprite->data[4] - sprite->data[2]) * t / FUQUICK_FLY;
    sprite->y2 = Sin(t * 128 / FUQUICK_FLY, sprite->data[5]);
    if (t >= FUQUICK_FLY)
        DestroyAnimSprite(sprite);
}

// data: 0 tijd, 1 gemaakt
static void AnimTask_FuQuickStream_Step(u8 taskId)
{
    static const s8 sBoog[FUQUICK_BEADS] = {-6, 7, -12, 3, 11, -3, 0};
    s16 *d = gTasks[taskId].data;

    if (d[0]++ & 1)
        return;
    if (d[1] >= FUQUICK_BEADS)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    {
        s32 x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
        s32 y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
        struct Sprite *s = FuQuick_CreateSprite(&sFuQuickDropTemplate, x, y, 1);

        if (s != NULL)
        {
            s->data[1] = x;
            s->data[2] = y;
            s->data[3] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
            s->data[4] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
            s->data[5] = sBoog[d[1]];
            StartSpriteAnim(s, d[1] % 3 == 2 ? 2 : 1);
            s->callback = SpriteCB_FuQuickBead;
        }
    }
    d[1]++;
}

void AnimTask_FuQuickStream(u8 taskId)
{
    gTasks[taskId].func = AnimTask_FuQuickStream_Step;
}

// ---------------------------------------------------------------------------
// De vuist: weg zodra hij uiteenspat
// ---------------------------------------------------------------------------
static void SpriteCB_FuQuickFist(struct Sprite *sprite)
{
    if (sprite->affineAnimEnded)
    {
        // DestroyAnimSprite geeft de matrix vrij
        DestroyAnimSprite(sprite);
    }
}

void AnimTask_FuQuickFist(u8 taskId)
{
    struct Sprite *s = FuQuick_CreateSprite(&sFuQuickFistTemplate,
        GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2),
        GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET), 0);

    if (s != NULL)
        s->callback = SpriteCB_FuQuickFist;
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Uiteenspatten: sprite 0 tijd, 1/2 afgelegd (1/16 px), 3/4 snelheid, 5 grond (y2), 6 op de grond sinds
// ---------------------------------------------------------------------------
static void SpriteCB_FuQuickSplash(struct Sprite *sprite)
{
    s16 *d = sprite->data;

    d[1] += d[3];
    if (d[6] == 0)
    {
        d[2] += d[4];
        d[4] += 7;
        if (d[4] > 0 && (d[2] >> 4) >= d[5])
        {
            // landt als plasje en rolt nog even door
            d[2] = d[5] << 4;
            d[3] /= 2;
            d[6] = 1;
            StartSpriteAnim(sprite, 3);
        }
    }
    else
    {
        if (++d[6] == 7)
            StartSpriteAnim(sprite, 2);
        if (d[6] > 14)
            sprite->invisible = d[6] & 1;
        if (d[6] % 4 == 0)
            d[3] = d[3] * 3 / 4;
    }
    sprite->x2 = d[1] >> 4;
    sprite->y2 = d[2] >> 4;
    if (d[6] > 22)
        DestroyAnimSprite(sprite);
}

void AnimTask_FuQuickSplash(u8 taskId)
{
    static const s8 sSpat[][3] = // snelheid x, snelheid y, grootte
    {
        {-46, -44, 2}, {-34, -66, 0}, {-20, -52, 2}, {-9, -78, 2}, {6, -60, 0}, {17, -74, 2}, {30, -50, 2}, {42, -62, 0}, {52, -38, 2},
    };
    s32 x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s32 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s32 grond = GetBattlerSpriteCoordAttr(gBattleAnimTarget, BATTLER_COORD_ATTR_BOTTOM) - 4;
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sSpat); i++)
    {
        struct Sprite *s = FuQuick_CreateSprite(&sFuQuickDropTemplate, x, y, 0);
        s32 bodem = grond + (i % 3) * 3;

        if (s == NULL)
            break;
        s->data[3] = sSpat[i][0];
        s->data[4] = sSpat[i][1];
        s->data[5] = (bodem > FUQUICK_MAX_Y ? FUQUICK_MAX_Y : bodem) - y;
        StartSpriteAnim(s, sSpat[i][2]);
        s->callback = SpriteCB_FuQuickSplash;
    }
    DestroyAnimVisualTask(taskId);
}
