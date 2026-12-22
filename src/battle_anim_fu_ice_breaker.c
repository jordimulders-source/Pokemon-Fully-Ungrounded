// FU: eigen animatie-onderdelen voor Ice Breaker (signature Hitmonchan (regional)): zijn vuist, een gehakt blok ijs,
// haalt uit, slaat in op het doelwit, barst en spat in scherven uiteen (zijn eigen Defense daalt).
// Script in data/battle_anim_scripts_fu_ice_breaker.s. De grote sprites bewegen niet (docs/lessen/CODE.md).
// Beelden: graphics/battle_anims/sprites/fu_ice_breaker_*.png (docs/concept/moves/ice_breaker/maak_gfx.py).
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_ice_breaker.h"
#include "palette.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Geen nieuwe tag: een ongebruikte tag leent alleen zijn paletplek; de kleuren schrijven we zelf.
#define FUICEB_PAL      ANIM_TAG_PINK_ORB
#define FUICEB_MAX_Y    104 // lager valt over het tekstvak
#define FUICEB_CUBE_Y   84  // laagste middelpunt van het blok

// frames per fase; het script telt mee
#define FUICEB_GROW     10
#define FUICEB_COCK     10
#define FUICEB_PUNCH    7
#define FUICEB_STOP     9
#define FUICEB_HIT      (FUICEB_GROW + FUICEB_COCK + FUICEB_PUNCH)

// zelfde volgorde als in maak_gfx.py
static const u16 sFuIceBreakerColors[] =
{
    RGB(2, 3, 5), RGB(3, 10, 16), RGB(6, 14, 20), RGB(10, 19, 23), RGB(16, 25, 26), RGB(24, 29, 29), RGB(29, 30, 31), RGB_WHITE,
};

static const u32 sFuIceBreakerCubeGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_ice_breaker_cube.png", ".4bpp");
static const u32 sFuIceBreakerShardGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_ice_breaker_shard.png", ".4bpp");

static const struct SpriteFrameImage sFuIceBreakerCubeImages[] =
{
    overworld_frame(sFuIceBreakerCubeGfx, 8, 8, 0), overworld_frame(sFuIceBreakerCubeGfx, 8, 8, 1),
};
static const struct SpriteFrameImage sFuIceBreakerShardImages[] =
{
    overworld_frame(sFuIceBreakerShardGfx, 2, 2, 0), overworld_frame(sFuIceBreakerShardGfx, 2, 2, 1),
    overworld_frame(sFuIceBreakerShardGfx, 2, 2, 2), overworld_frame(sFuIceBreakerShardGfx, 2, 2, 3),
};

static const union AnimCmd sAnim_FuIceBreaker0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuIceBreaker1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuIceBreaker2[] = { ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuIceBreaker3[] = { ANIMCMD_FRAME(3, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuIceBreaker[] =
{
    sAnim_FuIceBreaker0, sAnim_FuIceBreaker1, sAnim_FuIceBreaker2, sAnim_FuIceBreaker3,
};

static const struct SpriteTemplate sFuIceBreakerCubeTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUICEB_PAL,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = sAnims_FuIceBreaker,
    .images = sFuIceBreakerCubeImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};
static const struct SpriteTemplate sFuIceBreakerShardTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUICEB_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuIceBreaker,
    .images = sFuIceBreakerShardImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

void AnimTask_FuIceBreakerLoadPal(u8 taskId)
{
    if (TryLoadPal(FUICEB_PAL))
    {
        u8 slot = IndexOfSpritePaletteTag(FUICEB_PAL);
        u32 i;

        for (i = 0; slot != 0xFF && i < ARRAY_COUNT(sFuIceBreakerColors); i++)
        {
            gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuIceBreakerColors[i];
            gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuIceBreakerColors[i];
        }
    }
    DestroyAnimVisualTask(taskId);
}

// vóór gebruiker en doelwit; layer 0 is de voorste
static struct Sprite *FuIceBreaker_CreateSprite(const struct SpriteTemplate *template, s32 x, s32 y, u8 layer)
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
// Scherven: sprite 0/1 afgelegd (1/16 px), 2/3 snelheid, 4 resterende frames
// ---------------------------------------------------------------------------
static void SpriteCB_FuIceBreakerShard(struct Sprite *sprite)
{
    s16 *d = sprite->data;

    d[0] += d[2];
    d[1] += d[3];
    d[3] += 5;
    sprite->x2 = d[0] >> 4;
    sprite->y2 = d[1] >> 4;
    if (--d[4] < 7)
        sprite->invisible = d[4] & 1;
    if (d[4] % 4 == 0)
        sprite->hFlip ^= 1; // tuimelt
    if (d[4] <= 0 || sprite->y + sprite->y2 > FUICEB_MAX_Y)
        DestroyAnimSprite(sprite);
}

// het blok roept dit zelf aan als het uiteenspat: zo valt er geen leeg beeld tussen
static void FuIceBreaker_Shatter(void)
{
    static const s8 sScherf[][5] = // begin x/y, snelheid x/y, soort
    {
        {-14, -10, -44, -52, 0}, {14, -10, 46, -48, 1}, {-14, 10, -50, -20, 1}, {14, 10, 52, -24, 0}, {0, -16, -10, -70, 1},
        {4, 6, 16, -58, 2}, {-6, 4, -26, -62, 2}, {8, -4, 30, -66, 2}, {-10, 0, -62, -40, 2}, {12, 2, 64, -40, 2},
        {-4, -8, -36, -78, 3}, {6, -12, 22, -84, 3}, {-12, 8, -70, -56, 3}, {14, 8, 74, -58, 3}, {0, 0, 2, -92, 3},
    };
    s32 x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s32 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    u32 i;

    if (y > FUICEB_CUBE_Y)
        y = FUICEB_CUBE_Y;
    for (i = 0; i < ARRAY_COUNT(sScherf); i++)
    {
        struct Sprite *s = FuIceBreaker_CreateSprite(&sFuIceBreakerShardTemplate, x + sScherf[i][0], y + sScherf[i][1], 0);

        if (s == NULL)
            break;
        s->data[2] = sScherf[i][2];
        s->data[3] = sScherf[i][3] * 3 / 4;
        s->data[4] = 24 + i % 4 * 3;
        StartSpriteAnim(s, sScherf[i][4]);
        s->callback = SpriteCB_FuIceBreakerShard;
    }
}

// ---------------------------------------------------------------------------
// Het blok. sprite: 0 tijd, 1 richting, 2/3 beginpunt, 4/5 raakpunt
// ---------------------------------------------------------------------------
// schaal in 1/256 van de ware grootte, graden met de klok mee
static void FuIceBreaker_Pose(struct Sprite *sprite, s32 schaal, s32 graden)
{
    s32 inv = 0x10000 / schaal;

    TrySetSpriteRotScale(sprite, FALSE, inv, inv, (u16)(-graden * 65536 / 360));
}

static void SpriteCB_FuIceBreakerCube(struct Sprite *sprite)
{
    s16 *d = sprite->data;
    s32 t = ++d[0], dir = d[1];
    s32 cx = d[2] - dir * 14, cy = d[3] + 6; // uitgehaalde stand

    if (t <= FUICEB_GROW) // vriest aan tot een vuist
    {
        FuIceBreaker_Pose(sprite, 0x40 + 0x70 * t / FUICEB_GROW, 0);
        sprite->invisible = FALSE;
    }
    else if (t <= FUICEB_GROW + FUICEB_COCK) // naar achteren halen
    {
        s32 u = t - FUICEB_GROW;

        sprite->x = d[2] + (cx - d[2]) * u / FUICEB_COCK;
        sprite->y = d[3] + (cy - d[3]) * u / FUICEB_COCK;
        FuIceBreaker_Pose(sprite, 0xB0, -dir * 24 * u / FUICEB_COCK);
    }
    else if (t <= FUICEB_HIT) // de stoot: steeds sneller, komt recht op het doelwit uit
    {
        s32 u = t - FUICEB_GROW - FUICEB_COCK, v = u * u, n = FUICEB_PUNCH * FUICEB_PUNCH;

        sprite->x = cx + (d[4] - cx) * v / n;
        sprite->y = cy + (d[5] - cy) * v / n;
        FuIceBreaker_Pose(sprite, 0xB0 + 0x60 * v / n, dir * (-24 + 36 * v / n));
        if (t == FUICEB_HIT)
            StartSpriteAnim(sprite, 1); // gebarsten
    }
    else if (t <= FUICEB_HIT + FUICEB_STOP) // even ingedrukt en natrillend
    {
        s32 u = t - FUICEB_HIT;

        FuIceBreaker_Pose(sprite, u < 3 ? 0xF0 : 0x100, dir * 12);
        sprite->x2 = (u & 2) ? 1 : -1;
    }
    else
    {
        FuIceBreaker_Shatter();
        DestroyAnimSprite(sprite);
    }
}

void AnimTask_FuIceBreakerCube(u8 taskId)
{
    s32 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s32 ay = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    s32 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s32 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s32 dir = tx >= ax ? 1 : -1;
    struct Sprite *s;

    ax += dir * 20;
    ay -= 6;
    if (ay > FUICEB_CUBE_Y - 6)
        ay = FUICEB_CUBE_Y - 6;
    if (ty > FUICEB_CUBE_Y)
        ty = FUICEB_CUBE_Y;
    s = FuIceBreaker_CreateSprite(&sFuIceBreakerCubeTemplate, ax, ay, 1);
    if (s != NULL)
    {
        s->data[1] = dir;
        s->data[2] = ax;
        s->data[3] = ay;
        s->data[4] = tx;
        s->data[5] = ty;
        s->invisible = TRUE;
        s->callback = SpriteCB_FuIceBreakerCube;
    }
    DestroyAnimVisualTask(taskId);
}
