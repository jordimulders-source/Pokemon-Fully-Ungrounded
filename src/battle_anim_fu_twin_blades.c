// FU: eigen animatie-onderdelen voor Twin Blades (signature Kudoro): zijn twee stalen hoorns als zwaarden.
// Script in data/battle_anim_scripts_fu_twin_blades.s; sprites uit docs/concept/moves/twin_blades/maak_sprites.py.
// Beide battlers blijven op hun plek (docs/lessen/CODE.md); alleen het geraakte doelwit schudt kort.
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_twin_blades.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// ongebruikte tag: leent alleen een paletplek, de engine geeft hem aan het eind vrij
#define FUT_PAL ANIM_TAG_ORANGE
#define FUT_MAX_Y 104
// laagste middelpunt van zwaard en snijspoor: de punt blijft boven het tekstvak
#define FUT_BLADE_MAX_Y 88
#define FUT_SLASH_MAX_Y 80

// 1 contour, 2-4 staal, 5 wit, 6-8 goud
static const u16 sFuTwinColors[] =
{
    RGB(5, 5, 8), RGB(11, 11, 14), RGB(17, 18, 21), RGB(25, 26, 28), RGB_WHITE,
    RGB(19, 12, 3), RGB(28, 21, 6), RGB(31, 29, 16),
};

static const u32 sFuTwinBladeGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_twin_blade.png", ".4bpp");
static const u32 sFuTwinSlashGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_twin_slash.png", ".4bpp");
static const u32 sFuTwinSparkGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_twin_spark.png", ".4bpp");

static const struct SpriteFrameImage sFuTwinBladeImages[] = { overworld_frame(sFuTwinBladeGfx, 4, 8, 0) };
static const struct SpriteFrameImage sFuTwinSlashImages[] =
{
    overworld_frame(sFuTwinSlashGfx, 8, 8, 0), overworld_frame(sFuTwinSlashGfx, 8, 8, 1),
    overworld_frame(sFuTwinSlashGfx, 8, 8, 2), overworld_frame(sFuTwinSlashGfx, 8, 8, 3),
};
static const struct SpriteFrameImage sFuTwinSparkImages[] =
{
    overworld_frame(sFuTwinSparkGfx, 1, 1, 0), overworld_frame(sFuTwinSparkGfx, 1, 1, 1),
    overworld_frame(sFuTwinSparkGfx, 1, 1, 2), overworld_frame(sFuTwinSparkGfx, 1, 1, 3),
};

static const union AnimCmd sAnim_FuTwinStill[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuTwinStill[] = { sAnim_FuTwinStill };
static const union AnimCmd sAnim_FuTwinSlash[] =
{
    ANIMCMD_FRAME(0, 2), ANIMCMD_FRAME(1, 9), ANIMCMD_FRAME(2, 4), ANIMCMD_FRAME(3, 4), ANIMCMD_END,
};
static const union AnimCmd sAnim_FuTwinSlashFlip[] =
{
    ANIMCMD_FRAME(0, 2, .hFlip = TRUE), ANIMCMD_FRAME(1, 9, .hFlip = TRUE),
    ANIMCMD_FRAME(2, 4, .hFlip = TRUE), ANIMCMD_FRAME(3, 4, .hFlip = TRUE), ANIMCMD_END,
};
static const union AnimCmd *const sAnims_FuTwinSlash[] = { sAnim_FuTwinSlash, sAnim_FuTwinSlashFlip };
static const union AnimCmd sAnim_FuTwinGlint[] = { ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 3), ANIMCMD_FRAME(3, 3), ANIMCMD_JUMP(1) };
static const union AnimCmd sAnim_FuTwinShard[] = { ANIMCMD_FRAME(2, 4), ANIMCMD_FRAME(3, 4), ANIMCMD_JUMP(0) };
static const union AnimCmd *const sAnims_FuTwinSpark[] = { sAnim_FuTwinGlint, sAnim_FuTwinShard };

static void SpriteCB_FuTwinDummy(struct Sprite *sprite)
{
}

static const struct SpriteTemplate sFuTwinBladeTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUT_PAL,
    .oam = &gOamData_AffineDouble_ObjNormal_32x64,
    .anims = sAnims_FuTwinStill,
    .images = sFuTwinBladeImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuTwinDummy,
};
static const struct SpriteTemplate sFuTwinSlashTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUT_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_64x64,
    .anims = sAnims_FuTwinSlash,
    .images = sFuTwinSlashImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuTwinDummy,
};
static const struct SpriteTemplate sFuTwinSparkTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUT_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = sAnims_FuTwinSpark,
    .images = sFuTwinSparkImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuTwinDummy,
};

static s32 FuTwin_Rand(s32 spread)
{
    return (s32)(Random() % (2 * spread + 1)) - spread;
}

void AnimTask_FuTwinLoadPal(u8 taskId)
{
    u32 i, slot;

    if (TryLoadPal(FUT_PAL))
    {
        slot = IndexOfSpritePaletteTag(FUT_PAL);
        if (slot != 0xFF)
        {
            for (i = 0; i < ARRAY_COUNT(sFuTwinColors); i++)
            {
                gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuTwinColors[i];
                gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuTwinColors[i];
            }
        }
    }
    DestroyAnimVisualTask(taskId);
}

// vóór gebruiker en doelwit; layer 0 (voorste) t/m 2
static struct Sprite *FuTwin_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 layer, u8 anim)
{
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 sub = sa < st ? sa : st;
    u8 spriteId = CreateSpriteUnchecked(template, x, y, (sub > 5 ? sub - 4 : 1) + layer);
    struct Sprite *s;

    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    s = &gSprites[spriteId];
    s->oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    if (anim != 0)
        StartSpriteAnim(s, anim);
    return s;
}

// data[0..1] positie (1/16 px), [2..3] snelheid, [4] resterende frames
static void SpriteCB_FuTwinSpark(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[3] += 3;
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (--sprite->data[4] < 6)
        sprite->invisible = sprite->data[4] & 1;
    if (sprite->data[4] <= 0 || sprite->y + sprite->y2 > FUT_MAX_Y)
        DestroyAnimSprite(sprite);
}

static void FuTwin_Sparks(s16 x, s16 y, u32 count, s32 speed)
{
    u32 i;

    for (i = 0; i < count; i++)
    {
        u32 angle = (i * 256 / count + Random() % 16) & 0xFF;
        s32 v = speed - Random() % (speed / 3);
        struct Sprite *s = FuTwin_CreateSprite(&sFuTwinSparkTemplate, x, y, 0, i & 1);

        if (s == NULL)
            return;
        s->data[2] = Sin(angle, v);
        s->data[3] = Cos(angle, v) - 10;
        s->data[4] = 14 + Random() % 6;
        s->callback = SpriteCB_FuTwinSpark;
    }
}

static void SpriteCB_FuTwinSlash(struct Sprite *sprite)
{
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

// ---------------------------------------------------------------------------
// Hoornzwaard: volgt sleutelstanden; zijde -1 (links) is het spiegelbeeld van zijde 1 (rechts).
// data[0] zijde, [1] stand, [2] tijd, [3..5] begin x/y/hoek, [6] extra wachttijd voor de houw
// hoek in graden, met de klok mee, 0 = punt omhoog
// ---------------------------------------------------------------------------
struct FuTwinKey
{
    u8 duration;
    bool8 onTarget;
    s8 x, y;
    s16 angle;
};

enum { FUT_RISE, FUT_SALUTE, FUT_CROSS, FUT_HOLD, FUT_FLY, FUT_AIM, FUT_CUT, FUT_KEYS };

static const struct FuTwinKey sFuTwinKeys[FUT_KEYS] =
{
    [FUT_RISE]   = { 16, FALSE, 14, -34,   12 }, // de hoorns rijzen op boven zijn kop
    [FUT_SALUTE] = { 10, FALSE, 17, -36,   20 }, // groet
    [FUT_CROSS]  = {  5, FALSE,  9, -32,  -38 }, // kruisen (gekletter op frame 31)
    [FUT_HOLD]   = {  9, FALSE, 11, -32,  -34 },
    [FUT_FLY]    = { 14, TRUE,  34, -28, -135 }, // naar weerszijden van het doelwit
    [FUT_AIM]    = {  4, TRUE,  38, -32, -135 }, // uithalen
    [FUT_CUT]    = {  5, TRUE, -30,  28, -135 }, // schuin door het doelwit, na elkaar
};

static void FuTwin_KeyPos(const struct FuTwinKey *key, s32 side, s16 *x, s16 *y)
{
    u8 battler = key->onTarget ? gBattleAnimTarget : gBattleAnimAttacker;

    *x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2) + side * key->x;
    *y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET) + key->y;
    if (*y < 26 && key->angle > -90)
        *y = 26; // de punt blijft in beeld bij een gebruiker aan de overkant
    if (*y > FUT_BLADE_MAX_Y)
    {
        // houw inkorten langs dezelfde diagonaal
        *x += side * (*y - FUT_BLADE_MAX_Y);
        *y = FUT_BLADE_MAX_Y;
    }
}

static void SpriteCB_FuTwinBlade(struct Sprite *sprite)
{
    s16 *d = sprite->data;
    const struct FuTwinKey *key;
    s16 ex, ey, angle;
    s32 t, n;

    if (d[1] >= FUT_KEYS)
    {
        // na de houw kort uitknipperen
        sprite->invisible = ++d[2] & 1;
        if (d[2] > 8)
            DestroyAnimSprite(sprite);
        return;
    }
    if (d[1] == FUT_CUT && d[6] > 0)
    {
        d[6]--;
        return;
    }
    key = &sFuTwinKeys[d[1]];
    FuTwin_KeyPos(key, d[0], &ex, &ey);
    n = key->duration;
    t = ++d[2];
    sprite->x = d[3] + (ex - d[3]) * t / n;
    sprite->y = d[4] + (ey - d[4]) * t / n;
    angle = d[5] + (d[0] * key->angle - d[5]) * t / n;
    if (d[1] == FUT_FLY)
        sprite->y -= Sin(t * 128 / n, 14);
    TrySetSpriteRotScale(sprite, FALSE, 0x100, 0x100, (u16)(-angle * 65536 / 360));
    sprite->invisible = (d[1] == FUT_RISE && t < 8 && (t & 1));

    if (d[1] == FUT_CUT && t == 2)
    {
        s16 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
        struct Sprite *slash = FuTwin_CreateSprite(&sFuTwinSlashTemplate,
            GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2),
            y > FUT_SLASH_MAX_Y ? FUT_SLASH_MAX_Y : y, 1, d[0] < 0 ? 1 : 0);
        if (slash != NULL)
            slash->callback = SpriteCB_FuTwinSlash;
    }
    if (t >= n)
    {
        d[1]++;
        d[2] = 0;
        d[3] = ex;
        d[4] = ey;
        d[5] = angle;
    }
}

// arg0: frames tussen de eerste (rechts) en de tweede houw (links)
void AnimTask_FuTwinBlades(u8 taskId)
{
    s32 side;

    for (side = -1; side <= 1; side += 2)
    {
        s16 x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) + side * 8;
        s16 y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 14;
        struct Sprite *s = FuTwin_CreateSprite(&sFuTwinBladeTemplate, x, y, 2, 0);

        if (s == NULL)
            continue;
        s->data[0] = side;
        s->data[3] = x;
        s->data[4] = y;
        s->data[6] = side < 0 ? gBattleAnimArgs[0] : 0;
        s->callback = SpriteCB_FuTwinBlade;
        SpriteCB_FuTwinBlade(s);
    }
    DestroyAnimVisualTask(taskId);
}

// Vonkenregen: arg0 0 = kruispunt boven de gebruiker, 1 = midden van het doelwit; arg1 aantal, arg2 snelheid
void AnimTask_FuTwinClang(u8 taskId)
{
    s16 x, y;

    if (gBattleAnimArgs[0] == 0)
    {
        FuTwin_KeyPos(&sFuTwinKeys[FUT_CROSS], 0, &x, &y);
        y -= 8;
    }
    else
    {
        x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + FuTwin_Rand(2);
        y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + FuTwin_Rand(2);
    }
    FuTwin_Sparks(x, y, gBattleAnimArgs[1], gBattleAnimArgs[2]);
    DestroyAnimVisualTask(taskId);
}
