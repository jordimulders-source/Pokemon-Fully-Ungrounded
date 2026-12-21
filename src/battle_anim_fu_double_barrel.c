// FU: eigen animatie-onderdelen voor Double Barrel (signature Krassault): de twee tentakelkanonnen vuren om de
// beurt een granaat af (eerste treffer = achterste kanon, tweede = voorste, via gAnimMoveTurn).
// Script in data/battle_anim_scripts_fu_double_barrel.s; sprites uit docs/concept/moves/double_barrel/maak_sprites.py.
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_double_barrel.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// ongebruikte tag: leent alleen een paletplek, de engine geeft hem aan het eind vrij
#define FUB_PAL   ANIM_TAG_ORANGE
#define FUB_MAX_Y 102 // lager valt over het tekstvak
#define FUB_FLY   13  // frames vlucht

// 1 contour, 2-4 staal, 5 wit, 6-8 vuur, 9-11 rook
static const u16 sFuBarrelColors[] =
{
    RGB(5, 5, 8), RGB(11, 11, 14), RGB(17, 18, 21), RGB(25, 26, 28), RGB_WHITE,
    RGB(26, 9, 3), RGB(31, 19, 5), RGB(31, 29, 16),
    RGB(9, 8, 9), RGB(15, 14, 15), RGB(22, 21, 22),
};

static const u32 sFuBarrelShellGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_barrel_shell.png", ".4bpp");
static const u32 sFuBarrelFlashGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_barrel_flash.png", ".4bpp");
static const u32 sFuBarrelSmokeGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_barrel_smoke.png", ".4bpp");
// vonken en staalsplinters van Twin Blades (zelfde kleurnummers)
static const u32 sFuBarrelSparkGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_twin_spark.png", ".4bpp");

static const struct SpriteFrameImage sFuBarrelShellImages[] = { overworld_frame(sFuBarrelShellGfx, 4, 4, 0) };
static const struct SpriteFrameImage sFuBarrelFlashImages[] =
{
    overworld_frame(sFuBarrelFlashGfx, 4, 4, 0), overworld_frame(sFuBarrelFlashGfx, 4, 4, 1),
    overworld_frame(sFuBarrelFlashGfx, 4, 4, 2),
};
static const struct SpriteFrameImage sFuBarrelSmokeImages[] =
{
    overworld_frame(sFuBarrelSmokeGfx, 2, 2, 0), overworld_frame(sFuBarrelSmokeGfx, 2, 2, 1),
    overworld_frame(sFuBarrelSmokeGfx, 2, 2, 2), overworld_frame(sFuBarrelSmokeGfx, 2, 2, 3),
};
static const struct SpriteFrameImage sFuBarrelSparkImages[] =
{
    overworld_frame(sFuBarrelSparkGfx, 1, 1, 0), overworld_frame(sFuBarrelSparkGfx, 1, 1, 1),
    overworld_frame(sFuBarrelSparkGfx, 1, 1, 2), overworld_frame(sFuBarrelSparkGfx, 1, 1, 3),
};

static const union AnimCmd sAnim_FuBarrelShell[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuBarrelShellBack[] = { ANIMCMD_FRAME(0, 1, .hFlip = TRUE, .vFlip = TRUE), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuBarrelShell[] = { sAnim_FuBarrelShell, sAnim_FuBarrelShellBack };
static const union AnimCmd sAnim_FuBarrelFlash[] = { ANIMCMD_FRAME(0, 2), ANIMCMD_FRAME(1, 4), ANIMCMD_FRAME(2, 3), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuBarrelFlash[] = { sAnim_FuBarrelFlash };
static const union AnimCmd sAnim_FuBarrelSmoke[] = { ANIMCMD_FRAME(0, 4), ANIMCMD_FRAME(1, 7), ANIMCMD_FRAME(2, 7), ANIMCMD_FRAME(3, 6), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuBarrelSmoke[] = { sAnim_FuBarrelSmoke };
static const union AnimCmd sAnim_FuBarrelGlint[] = { ANIMCMD_FRAME(1, 3), ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 3), ANIMCMD_FRAME(3, 2), ANIMCMD_END };
static const union AnimCmd sAnim_FuBarrelShard[] = { ANIMCMD_FRAME(2, 4), ANIMCMD_FRAME(3, 4), ANIMCMD_JUMP(0) };
static const union AnimCmd *const sAnims_FuBarrelSpark[] = { sAnim_FuBarrelGlint, sAnim_FuBarrelShard };

static void SpriteCB_FuBarrelOnce(struct Sprite *sprite)
{
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

#define FUB_TEMPLATE(size, name) \
{ \
    .tileTag = TAG_NONE, \
    .paletteTag = FUB_PAL, \
    .oam = &gOamData_AffineOff_ObjNormal_##size, \
    .anims = sAnims_FuBarrel##name, \
    .images = sFuBarrel##name##Images, \
    .affineAnims = gDummySpriteAffineAnimTable, \
    .callback = SpriteCB_FuBarrelOnce, \
}
static const struct SpriteTemplate sFuBarrelShellTemplate = FUB_TEMPLATE(32x32, Shell);
static const struct SpriteTemplate sFuBarrelFlashTemplate = FUB_TEMPLATE(32x32, Flash);
static const struct SpriteTemplate sFuBarrelSmokeTemplate = FUB_TEMPLATE(16x16, Smoke);
static const struct SpriteTemplate sFuBarrelSparkTemplate = FUB_TEMPLATE(8x8, Spark);

static s32 FuBarrel_Rand(s32 spread)
{
    return (s32)(Random() % (2 * spread + 1)) - spread;
}

void AnimTask_FuBarrelLoadPal(u8 taskId)
{
    u32 i, slot;

    // animTurn telt bij meervoudige treffers niet door; de teller staat op 1 bij het laatste schot
    if (!IsContest())
        gAnimMoveTurn = (gMultiHitCounter == 1);
    if (TryLoadPal(FUB_PAL))
    {
        slot = IndexOfSpritePaletteTag(FUB_PAL);
        if (slot != 0xFF)
        {
            for (i = 0; i < ARRAY_COUNT(sFuBarrelColors); i++)
            {
                gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuBarrelColors[i];
                gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuBarrelColors[i];
            }
        }
    }
    DestroyAnimVisualTask(taskId);
}

// vóór gebruiker en doelwit; layer 0 = voorste. Telt mee voor waitforvisualfinish; opruimen met DestroyAnimSprite.
static struct Sprite *FuBarrel_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 layer)
{
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 sub = sa < st ? sa : st;
    u8 spriteId;

    if (IndexOfSpritePaletteTag(FUB_PAL) == 0xFF)
        return NULL;
    spriteId = CreateSprite(template, x, y, (sub > 5 ? sub - 4 : 1) + layer);
    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    gSprites[spriteId].oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    return &gSprites[spriteId];
}

// monding van het kanon dat nu vuurt, gemeten op front en rug van Krassault t.o.v. het midden van zijn sprite
static void FuBarrel_Muzzle(s16 *x, s16 *y)
{
    static const s8 sFront[2][2] = { { 16, -4 }, { -26, -4 } };
    static const s8 sBack[2][2] = { { -21, -5 }, { 23, -13 } };
    const struct Sprite *mon = &gSprites[gBattlerSpriteIds[gBattleAnimAttacker]];
    const s8 *pos = IsOnPlayerSide(gBattleAnimAttacker) ? sBack[gAnimMoveTurn & 1] : sFront[gAnimMoveTurn & 1];

    *x = mon->x + pos[0];
    *y = mon->y + mon->y2 + pos[1];
}

// data[0..1] positie (1/16 px), [2..3] snelheid, [4] zwaartekracht, [5] resterende frames (0 = tot de animatie klaar is)
static void SpriteCB_FuBarrelParticle(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[3] += sprite->data[4];
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (sprite->animEnded || sprite->y + sprite->y2 > FUB_MAX_Y || (sprite->data[5] != 0 && --sprite->data[5] == 0))
        DestroyAnimSprite(sprite);
}

static void FuBarrel_Smoke(s16 x, s16 y, s16 dx, s16 dy)
{
    struct Sprite *s = FuBarrel_CreateSprite(&sFuBarrelSmokeTemplate, x, y, 2);

    if (s == NULL)
        return;
    s->data[2] = dx;
    s->data[3] = dy;
    s->callback = SpriteCB_FuBarrelParticle;
}

// het kanon dat aan de beurt is licht op
void AnimTask_FuBarrelCharge(u8 taskId)
{
    s16 x, y;

    FuBarrel_Muzzle(&x, &y);
    FuBarrel_CreateSprite(&sFuBarrelSparkTemplate, x, y, 0);
    DestroyAnimVisualTask(taskId);
}

// granaat: data[0] tijd, [1..2] begin, [3..4] afstand
static void SpriteCB_FuBarrelShell(struct Sprite *sprite)
{
    s16 *d = sprite->data;

    if (++d[0] >= FUB_FLY)
    {
        DestroyAnimSprite(sprite);
        return;
    }
    if (d[0] % 3 == 0)
        FuBarrel_Smoke(sprite->x, sprite->y, 0, -4);
    sprite->x = d[1] + d[3] * d[0] / FUB_FLY;
    sprite->y = d[2] + d[4] * d[0] / FUB_FLY - 4 * 8 * d[0] * (FUB_FLY - d[0]) / (FUB_FLY * FUB_FLY);
}

void AnimTask_FuBarrelFire(u8 taskId)
{
    s16 x, y, tx, ty;
    s32 dir;
    struct Sprite *s;

    FuBarrel_Muzzle(&x, &y);
    tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    dir = tx >= x ? 1 : -1;
    FuBarrel_CreateSprite(&sFuBarrelFlashTemplate, x, y, 0);
    s = FuBarrel_CreateSprite(&sFuBarrelShellTemplate, x, y, 1);
    if (s != NULL)
    {
        s->data[1] = x;
        s->data[2] = y;
        s->data[3] = tx - x;
        s->data[4] = ty - y;
        if (dir < 0)
            StartSpriteAnim(s, 1);
        s->callback = SpriteCB_FuBarrelShell;
    }
    // kruitdamp uit de loop
    FuBarrel_Smoke(x, y, dir * 10, -8);
    FuBarrel_Smoke(x, y - 3, dir * 3, -14);
    FuBarrel_Smoke(x, y, -dir * 7, -9);
    DestroyAnimVisualTask(taskId);
}

// splinters en rook uit de inslag; het tweede schot is zwaarder
void AnimTask_FuBarrelImpact(u8 taskId)
{
    s16 x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s16 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    u32 i, count = (gAnimMoveTurn & 1) ? 12 : 8;
    s32 speed = (gAnimMoveTurn & 1) ? 58 : 44;

    for (i = 0; i < count; i++)
    {
        u32 angle = (i * 256 / count + Random() % 16) & 0xFF;
        s32 v = speed - Random() % (speed / 3);
        struct Sprite *s = FuBarrel_CreateSprite(&sFuBarrelSparkTemplate, x, y, 0);

        if (s == NULL)
            break;
        StartSpriteAnim(s, 1);
        s->data[2] = Sin(angle, v);
        s->data[3] = Cos(angle, v) - 14;
        s->data[4] = 3;
        s->data[5] = 16 + Random() % 8;
        s->callback = SpriteCB_FuBarrelParticle;
    }
    for (i = 0; i < 5; i++)
        FuBarrel_Smoke(x + ((s32)i - 2) * 10, y + 8 + FuBarrel_Rand(6), ((s32)i - 2) * 6, -9 - FuBarrel_Rand(4));
    DestroyAnimVisualTask(taskId);
}
