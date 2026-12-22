// FU: eigen animatie-onderdelen voor Bone Crusher (signature Alphyena): een bot boven het doelwit dat tussen
// haar kaken barst en doormidden breekt. Script in data/battle_anim_scripts_fu_bone_crusher.s;
// sprites uit docs/concept/moves/bone_crusher/maak_gfx.py. Beide battlers blijven op hun plek.
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_bone_crusher.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"

#define FUB_PAL ANIM_TAG_BONE
#define FUB_MAX_Y 104

enum { FUB_WHOLE, FUB_CRACKED, FUB_BROKEN };

static const u32 sFuBoneGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_bone_crusher.png", ".4bpp");
static const u32 sFuBoneShardGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_bone_shard.png", ".4bpp");

static const struct SpriteFrameImage sFuBoneImages[] =
{
    overworld_frame(sFuBoneGfx, 4, 4, 0), overworld_frame(sFuBoneGfx, 4, 4, 1),
    overworld_frame(sFuBoneGfx, 4, 4, 2), overworld_frame(sFuBoneGfx, 4, 4, 3),
};
static const struct SpriteFrameImage sFuBoneShardImages[] =
{
    overworld_frame(sFuBoneShardGfx, 1, 1, 0), overworld_frame(sFuBoneShardGfx, 1, 1, 1),
};

static const union AnimCmd sAnim_FuBone0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuBone1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuBone2[] = { ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuBone3[] = { ANIMCMD_FRAME(3, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuBone[] = { sAnim_FuBone0, sAnim_FuBone1, sAnim_FuBone2, sAnim_FuBone3 };

static EWRAM_DATA u8 sFuBoneState = 0;

static void SpriteCB_FuBoneDummy(struct Sprite *sprite)
{
}

static const struct SpriteTemplate sFuBoneTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUB_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuBone,
    .images = sFuBoneImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuBoneDummy,
};
static const struct SpriteTemplate sFuBoneShardTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUB_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = sAnims_FuBone,
    .images = sFuBoneShardImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuBoneDummy,
};

// net vóór het doelwit, achter de tanden (die in het script hoger liggen)
static struct Sprite *FuBone_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 anim)
{
    u8 sub = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 spriteId = CreateSpriteUnchecked(template, x, y, sub > 1 ? sub - 1 : 0);
    struct Sprite *s;

    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    s = &gSprites[spriteId];
    s->oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    StartSpriteAnim(s, anim);
    return s;
}

// data[0..1] positie (1/16 px), [2..3] snelheid, [4] resterende frames
static void SpriteCB_FuBoneFall(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[3] += 4;
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (--sprite->data[4] < 8)
        sprite->invisible = sprite->data[4] & 1;
    if (sprite->data[4] <= 0 || sprite->y + sprite->y2 > FUB_MAX_Y)
        DestroyAnimSprite(sprite);
}

static void FuBone_Launch(struct Sprite *s, s32 vx, s32 vy, s32 frames)
{
    if (s == NULL)
        return;
    s->data[2] = vx;
    s->data[3] = vy;
    s->data[4] = frames;
    s->callback = SpriteCB_FuBoneFall;
}

// data[0] leeftijd, [1] laatst getoonde toestand, [2] resterende trilling
static void SpriteCB_FuBone(struct Sprite *sprite)
{
    u32 i;

    sprite->data[0]++;
    sprite->invisible = sprite->data[0] < 10 && (sprite->data[0] & 1);
    if (sFuBoneState != sprite->data[1])
    {
        sprite->data[1] = sFuBoneState;
        sprite->data[2] = 16;
        StartSpriteAnim(sprite, sFuBoneState == FUB_CRACKED ? 1 : 0);
    }
    if (sFuBoneState == FUB_BROKEN || !gAnimScriptActive)
    {
        FuBone_Launch(FuBone_CreateSprite(&sFuBoneTemplate, sprite->x, sprite->y, 2), 26, -34, 34);
        FuBone_Launch(FuBone_CreateSprite(&sFuBoneTemplate, sprite->x, sprite->y, 3), -26, -26, 34);
        for (i = 0; i < 8; i++)
        {
            u32 angle = (i * 32 + Random() % 16) & 0xFF;
            s32 v = 30 + Random() % 18;

            FuBone_Launch(FuBone_CreateSprite(&sFuBoneShardTemplate, sprite->x, sprite->y, i & 1),
                          Sin(angle, v), Cos(angle, v) - 18, 20 + Random() % 8);
        }
        DestroyAnimSprite(sprite);
        return;
    }
    if (sprite->data[2] > 0)
    {
        sprite->data[2]--;
        sprite->x2 = (sprite->data[2] & 2) ? 1 : -1;
    }
    else
    {
        sprite->x2 = 0;
    }
}

void AnimTask_FuBoneAppear(u8 taskId)
{
    struct Sprite *s;

    sFuBoneState = FUB_WHOLE;
    TryLoadPal(FUB_PAL);
    s = FuBone_CreateSprite(&sFuBoneTemplate, GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2),
                            GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET), 0);
    if (s != NULL)
        s->callback = SpriteCB_FuBone;
    DestroyAnimVisualTask(taskId);
}

// arg0: 1 = barst, 2 = doormidden
void AnimTask_FuBoneState(u8 taskId)
{
    sFuBoneState = gBattleAnimArgs[0];
    DestroyAnimVisualTask(taskId);
}
