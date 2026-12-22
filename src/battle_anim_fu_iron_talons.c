// FU: eigen animatie-onderdelen voor Iron Talons (signature Harpiary): vier stalen klauwnagels (drie van boven,
// de achterteen van onderen, zoals een harpij grijpt) sluiten zich om het doelwit en knijpen.
// Script in data/battle_anim_scripts_fu_iron_talons.s; sprite uit docs/concept/moves/iron_talons/maak_gfx.py,
// vonken van Twin Blades. Beide battlers blijven op hun plek.
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_iron_talons.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// ongebruikte tag: leent alleen een paletplek, de engine geeft hem aan het eind vrij
#define FUI_PAL ANIM_TAG_ORANGE
#define FUI_MAX_Y 104
// laagste middelpunt van een nagel: blijft boven het tekstvak
#define FUI_TALON_MAX_Y 88

enum { FUI_HOVER, FUI_GRIP, FUI_CRUSH, FUI_RELEASE };

// 1 contour, 2-4 staal, 5 wit
static const u16 sFuTalonColors[] = { RGB(5, 5, 8), RGB(11, 12, 15), RGB(17, 19, 22), RGB(25, 27, 29), RGB_WHITE };

static const u32 sFuTalonGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_iron_talon.png", ".4bpp");
static const u32 sFuTalonSparkGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_twin_spark.png", ".4bpp");

static const struct SpriteFrameImage sFuTalonImages[] =
{
    overworld_frame(sFuTalonGfx, 4, 4, 0), overworld_frame(sFuTalonGfx, 4, 4, 1),
};
static const struct SpriteFrameImage sFuTalonSparkImages[] =
{
    overworld_frame(sFuTalonSparkGfx, 1, 1, 0), overworld_frame(sFuTalonSparkGfx, 1, 1, 1),
    overworld_frame(sFuTalonSparkGfx, 1, 1, 2), overworld_frame(sFuTalonSparkGfx, 1, 1, 3),
};

static const union AnimCmd sAnim_FuTalonRight[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuTalonLeft[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuTalon[] = { sAnim_FuTalonRight, sAnim_FuTalonLeft };
static const union AnimCmd sAnim_FuTalonSpark[] = { ANIMCMD_FRAME(2, 4), ANIMCMD_FRAME(3, 4), ANIMCMD_JUMP(0) };
static const union AnimCmd *const sAnims_FuTalonSpark[] = { sAnim_FuTalonSpark };

// richting vanuit het doelwit (hoek voor Sin/Cos, 0 = rechts, 64 = onder), draaiing met de klok mee in graden, frame
static const struct { u8 dir; s16 turn; u8 frame; } sFuTalonToes[] =
{
    { 192, 14, 0 },  // middelste teen, recht van boven
    { 152, -74, 1 }, // links
    { 232, 74, 0 },  // rechts
    { 64, 166, 1 },  // achterteen, van onderen
};
// afstand tot het doelwit per toestand
static const s16 sFuTalonDist[] = { [FUI_HOVER] = 44, [FUI_GRIP] = 25, [FUI_CRUSH] = 17, [FUI_RELEASE] = 80 };

static EWRAM_DATA u8 sFuTalonState = 0;

static void SpriteCB_FuTalonDummy(struct Sprite *sprite)
{
}

static const struct SpriteTemplate sFuTalonTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUI_PAL,
    .oam = &gOamData_AffineDouble_ObjNormal_32x32,
    .anims = sAnims_FuTalon,
    .images = sFuTalonImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuTalonDummy,
};
static const struct SpriteTemplate sFuTalonSparkTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUI_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = sAnims_FuTalonSpark,
    .images = sFuTalonSparkImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuTalonDummy,
};

static struct Sprite *FuTalon_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 layer)
{
    u8 sub = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 spriteId = CreateSpriteUnchecked(template, x, y, (sub > 3 ? sub - 3 : 0) + layer);
    struct Sprite *s;

    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    s = &gSprites[spriteId];
    s->oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    return s;
}

// data[0] teen, [1] afstand (1/16 px), [2] vorige toestand, [3] resterende trilling
static void SpriteCB_FuTalon(struct Sprite *sprite)
{
    u8 dir = sFuTalonToes[sprite->data[0]].dir;
    s32 goal = sFuTalonDist[sFuTalonState] * 16;
    s32 step = (goal - sprite->data[1]) / 3;
    s32 y;

    if (sFuTalonState != sprite->data[2])
    {
        sprite->data[2] = sFuTalonState;
        sprite->data[3] = 14;
    }
    sprite->data[1] += step;
    sprite->x2 = Cos(dir, sprite->data[1] >> 4);
    sprite->y2 = Sin(dir, sprite->data[1] >> 4);
    if (sprite->data[3] > 0)
    {
        sprite->data[3]--;
        if (sFuTalonState == FUI_GRIP || sFuTalonState == FUI_CRUSH)
            sprite->x2 += (sprite->data[3] & 2) ? 1 : -1;
    }
    y = sprite->y + sprite->y2;
    if (y > FUI_TALON_MAX_Y)
        sprite->y2 = FUI_TALON_MAX_Y - sprite->y;
    if (sFuTalonState == FUI_RELEASE)
        sprite->invisible = sprite->data[3] & 1;
    if (!gAnimScriptActive || (sFuTalonState == FUI_RELEASE && sprite->data[3] == 4))
    {
        FreeSpriteOamMatrix(sprite);
        DestroyAnimSprite(sprite);
    }
}

// data[0..1] positie (1/16 px), [2..3] snelheid, [4] resterende frames
static void SpriteCB_FuTalonSpark(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[3] += 3;
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (--sprite->data[4] < 6)
        sprite->invisible = sprite->data[4] & 1;
    if (sprite->data[4] <= 0 || sprite->y + sprite->y2 > FUI_MAX_Y)
        DestroyAnimSprite(sprite);
}

void AnimTask_FuTalons(u8 taskId)
{
    u32 i, slot;

    sFuTalonState = FUI_HOVER;
    if (TryLoadPal(FUI_PAL))
    {
        slot = IndexOfSpritePaletteTag(FUI_PAL);
        if (slot != 0xFF)
        {
            for (i = 0; i < ARRAY_COUNT(sFuTalonColors); i++)
            {
                gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuTalonColors[i];
                gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuTalonColors[i];
            }
        }
    }
    for (i = 0; i < ARRAY_COUNT(sFuTalonToes); i++)
    {
        struct Sprite *s = FuTalon_CreateSprite(&sFuTalonTemplate, GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2),
                                                GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET), i ? 1 : 0);

        if (s == NULL)
            continue;
        StartSpriteAnim(s, sFuTalonToes[i].frame);
        TrySetSpriteRotScale(s, FALSE, 0x100, 0x100, -sFuTalonToes[i].turn * 65536 / 360);
        s->data[0] = i;
        s->data[1] = 90 * 16;
        s->callback = SpriteCB_FuTalon;
        SpriteCB_FuTalon(s);
    }
    DestroyAnimVisualTask(taskId);
}

// arg0: nieuwe toestand (1 = grijpen, 2 = knijpen, 3 = loslaten), arg1: aantal vonken
void AnimTask_FuTalonState(u8 taskId)
{
    u32 i;

    sFuTalonState = gBattleAnimArgs[0];
    for (i = 0; i < gBattleAnimArgs[1]; i++)
    {
        u32 angle = (i * 256 / gBattleAnimArgs[1] + Random() % 16) & 0xFF;
        s32 v = 28 + Random() % 24;
        struct Sprite *s = FuTalon_CreateSprite(&sFuTalonSparkTemplate,
                                                GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + Cos(angle, 12),
                                                GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + Sin(angle, 12), 0);

        if (s == NULL)
            break;
        s->data[2] = Cos(angle, v);
        s->data[3] = Sin(angle, v) - 16;
        s->data[4] = 16 + Random() % 10;
        s->callback = SpriteCB_FuTalonSpark;
    }
    DestroyAnimVisualTask(taskId);
}

// zelfde voorwaarde als EFFECT_BRINE: doelwit op de helft van zijn HP of lager
void AnimTask_FuTalonIsWeak(u8 taskId)
{
    gBattleAnimArgs[ARG_RET_ID] = gBattleMons[gBattleAnimTarget].hp <= gBattleMons[gBattleAnimTarget].maxHP / 2;
    DestroyAnimVisualTask(taskId);
}
