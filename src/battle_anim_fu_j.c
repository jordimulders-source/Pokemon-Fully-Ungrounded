// FU: eigen animatie-onderdelen voor Grand Finale (signature Pyrowyrm): vuurpijlen, vuurwerkbarsten en
// een regen van vonken. Script in data/battle_anim_scripts_fu_j.s. Beide battlers blijven op hun plek
// (docs/lessen/CODE.md); alleen het geraakte doelwit schudt kort (in het script).
// Vuurwerk volgens Jordi's referentie (docs/concept/sprites/vuurwerk/): losse, onderbroken stralen van
// ongelijke lengte, felle pixels langs en aan het eind, leeg midden, hangende sporen. De frames staan in
// graphics/battle_anims/sprites/fu_firework_*.png (grijswaarden 1-6, de kleur komt uit het palet hieronder).
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_j.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Drie kleuren vuurwerk, elk een eigen OBJ-palet. Er zijn geen nieuwe tags: ongebruikte tags lenen alleen
// hun paletplek (de engine geeft die aan het eind van de animatie weer vrij); de kleuren schrijven we zelf.
#define FUJ_PAL_GOLD ANIM_TAG_ORANGE      // ongebruikt in de game
#define FUJ_PAL_RED  ANIM_TAG_PINK_ORB    // ongebruikt in de game
#define FUJ_PAL_PINK ANIM_TAG_GLASS       // ongebruikt in de game
#define FUJ_COLORS 3

// deeltjes die lager komen verdwijnen (anders vallen ze over het tekstvak)
#define FUJ_MAX_Y 104

static const u16 sFuJPalTags[FUJ_COLORS] = { FUJ_PAL_GOLD, FUJ_PAL_RED, FUJ_PAL_PINK };

// index 1 (donkerst) t/m 6 (wit)
static const u16 sFuJRamps[FUJ_COLORS][6] =
{
    { RGB(15, 7, 0),  RGB(25, 14, 0), RGB(31, 22, 2),  RGB(31, 28, 8),  RGB(31, 31, 19), RGB_WHITE }, // goud
    { RGB(14, 1, 2),  RGB(24, 3, 3),  RGB(31, 8, 5),   RGB(31, 16, 9),  RGB(31, 26, 19), RGB_WHITE }, // rood
    { RGB(15, 2, 11), RGB(24, 5, 18), RGB(31, 10, 23), RGB(31, 18, 28), RGB(31, 27, 31), RGB_WHITE }, // roze
};

static const u32 sFuJBigGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_firework_big.png", ".4bpp");
static const u32 sFuJSmallGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_firework_small.png", ".4bpp");
static const u32 sFuJSparkGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_firework_spark.png", ".4bpp");

// Frames worden per sprite naar VRAM gekopieerd (.images): alleen het huidige frame kost geheugen,
// zo blijft een grote barst ook in dubbelgevechten binnen het spritegeheugen.
static const struct SpriteFrameImage sFuJBigImages[] =
{
    overworld_frame(sFuJBigGfx, 8, 8, 0), overworld_frame(sFuJBigGfx, 8, 8, 1),
    overworld_frame(sFuJBigGfx, 8, 8, 2), overworld_frame(sFuJBigGfx, 8, 8, 3),
    overworld_frame(sFuJBigGfx, 8, 8, 4), overworld_frame(sFuJBigGfx, 8, 8, 5),
    overworld_frame(sFuJBigGfx, 8, 8, 6), overworld_frame(sFuJBigGfx, 8, 8, 7),
};
static const struct SpriteFrameImage sFuJSmallImages[] =
{
    overworld_frame(sFuJSmallGfx, 4, 4, 0), overworld_frame(sFuJSmallGfx, 4, 4, 1),
    overworld_frame(sFuJSmallGfx, 4, 4, 2), overworld_frame(sFuJSmallGfx, 4, 4, 3),
    overworld_frame(sFuJSmallGfx, 4, 4, 4), overworld_frame(sFuJSmallGfx, 4, 4, 5),
    overworld_frame(sFuJSmallGfx, 4, 4, 6), overworld_frame(sFuJSmallGfx, 4, 4, 7),
};
static const struct SpriteFrameImage sFuJSparkImages[] =
{
    overworld_frame(sFuJSparkGfx, 1, 1, 0), overworld_frame(sFuJSparkGfx, 1, 1, 1),
    overworld_frame(sFuJSparkGfx, 1, 1, 2), overworld_frame(sFuJSparkGfx, 1, 1, 3),
    overworld_frame(sFuJSparkGfx, 1, 1, 4), overworld_frame(sFuJSparkGfx, 1, 1, 5),
};

// barst: kernflits, stralen schieten uit, leeg midden, zakken en hangende sporen, uitdoven
static const union AnimCmd sAnim_FuJBurst[] =
{
    ANIMCMD_FRAME(0, 2),
    ANIMCMD_FRAME(1, 2),
    ANIMCMD_FRAME(2, 2),
    ANIMCMD_FRAME(3, 3),
    ANIMCMD_FRAME(4, 6),
    ANIMCMD_FRAME(5, 7),
    ANIMCMD_FRAME(6, 7),
    ANIMCMD_FRAME(7, 7),
    ANIMCMD_END,
};
static const union AnimCmd *const sAnims_FuJBurst[] = { sAnim_FuJBurst };

// vonken: 0 kop van de vuurpijl (flikkert), 1 plusje, 2 punt, 3 vallend streepje, 4 zwak punt
static const union AnimCmd sAnim_FuJHead[] = { ANIMCMD_FRAME(0, 2), ANIMCMD_FRAME(1, 2), ANIMCMD_JUMP(0) };
static const union AnimCmd sAnim_FuJPlus[] = { ANIMCMD_FRAME(2, 3), ANIMCMD_FRAME(3, 3), ANIMCMD_JUMP(0) };
static const union AnimCmd sAnim_FuJDot[] = { ANIMCMD_FRAME(3, 4), ANIMCMD_FRAME(5, 4), ANIMCMD_END };
static const union AnimCmd sAnim_FuJStreak[] = { ANIMCMD_FRAME(4, 5), ANIMCMD_FRAME(3, 5), ANIMCMD_JUMP(0) };
static const union AnimCmd sAnim_FuJFaint[] = { ANIMCMD_FRAME(5, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuJSpark[] = { sAnim_FuJHead, sAnim_FuJPlus, sAnim_FuJDot, sAnim_FuJStreak, sAnim_FuJFaint };
enum { FUJ_SPARK_HEAD, FUJ_SPARK_PLUS, FUJ_SPARK_DOT, FUJ_SPARK_STREAK, FUJ_SPARK_FAINT };

static void SpriteCB_FuJDummy(struct Sprite *sprite)
{
}

static const struct SpriteTemplate sFuJBigTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUJ_PAL_GOLD,
    .oam = &gOamData_AffineOff_ObjNormal_64x64,
    .anims = sAnims_FuJBurst,
    .images = sFuJBigImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuJDummy,
};

static const struct SpriteTemplate sFuJSmallTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUJ_PAL_GOLD,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuJBurst,
    .images = sFuJSmallImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuJDummy,
};

static const struct SpriteTemplate sFuJSparkTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUJ_PAL_GOLD,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = sAnims_FuJSpark,
    .images = sFuJSparkImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuJDummy,
};

static s32 FuJ_Rand(s32 spread)
{
    return spread <= 0 ? 0 : (s32)(Random() % (2 * spread + 1)) - spread;
}

static s32 FuJ_Color(s32 color)
{
    if (color < 0 || color >= FUJ_COLORS)
        color = Random() % FUJ_COLORS;
    return color;
}

// Partikel aanmaken in de kleur color (telt mee voor waitforvisualfinish; opruimen met DestroyAnimSprite).
// Met CreateSprite (niet ...AndAnimate): plek en data worden pas daarna ingevuld.
static struct Sprite *FuJ_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 sub, s32 color, u8 anim)
{
    struct Sprite *s;
    u8 spriteId, pal;

    color = FuJ_Color(color);
    if (!TryLoadPal(sFuJPalTags[color]))
        return NULL;
    pal = IndexOfSpritePaletteTag(sFuJPalTags[color]);
    spriteId = CreateSpriteUnchecked(template, x, y, sub);
    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    s = &gSprites[spriteId];
    if (pal != 0xFF)
        s->oam.paletteNum = pal;
    s->oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    if (anim != 0)
        StartSpriteAnim(s, anim);
    return s;
}

// subpriority vóór gebruiker en doelwit
static u8 FuJ_FrontSub(void)
{
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 sub = (sa < st ? sa : st);
    return sub > 5 ? sub - 2 : 3;
}

// ---------------------------------------------------------------------------
// De drie paletten laden en kleuren (vóór de eerste vuurpijl; createsprite zou ze anders pas later laden).
// ---------------------------------------------------------------------------
void AnimTask_FuJLoadPals(u8 taskId)
{
    s32 c, i;

    for (c = 0; c < FUJ_COLORS; c++)
    {
        u8 slot;

        if (!TryLoadPal(sFuJPalTags[c]))
            continue;
        slot = IndexOfSpritePaletteTag(sFuJPalTags[c]);
        if (slot == 0xFF)
            continue;
        for (i = 0; i < 6; i++)
        {
            gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuJRamps[c][i];
            gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuJRamps[c][i];
        }
    }
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Vrije vonk: data[0..1] positie (1/16 px), data[2..3] snelheid, data[4] zwaartekracht,
// data[5] resterende frames, data[6] begin van het knipperen
// ---------------------------------------------------------------------------
static void SpriteCB_FuJSpark(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[3] += sprite->data[4];
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (--sprite->data[5] < sprite->data[6])
        sprite->invisible = sprite->data[5] & 1;
    if (sprite->data[5] <= 0 || sprite->y + sprite->y2 > FUJ_MAX_Y)
        DestroyAnimSprite(sprite);
}

static void FuJ_SpawnSpark(s16 x, s16 y, s32 color, u8 anim, s16 vx, s16 vy, s16 gravity, s16 life)
{
    struct Sprite *s = FuJ_CreateSprite(&sFuJSparkTemplate, x, y, FuJ_FrontSub(), color, anim);

    if (s == NULL)
        return;
    s->data[0] = 0;
    s->data[1] = 0;
    s->data[2] = vx;
    s->data[3] = vy;
    s->data[4] = gravity;
    s->data[5] = life > 0 ? life : 1;
    s->data[6] = life / 3;
    s->callback = SpriteCB_FuJSpark;
}

static void SpriteCB_FuJBurst(struct Sprite *sprite)
{
    if (sprite->animEnded)
        DestroyAnimSprite(sprite);
}

static void FuJ_SpawnBurst(s16 x, s16 y, s32 color, bool32 big)
{
    struct Sprite *s = FuJ_CreateSprite(big ? &sFuJBigTemplate : &sFuJSmallTemplate, x, y, FuJ_FrontSub(), color, 0);

    if (s != NULL)
        s->callback = SpriteCB_FuJBurst;
}

// ---------------------------------------------------------------------------
// Vuurpijl: schiet van de gebruiker omhoog en remt af naar een punt boven/naast het doelwit, laat een
// spoor van vonken achter en barst daar open.
// arg0 kleur (0 goud, 1 rood, 2 roze, -1 willekeurig), arg1/arg2 barstpunt t.o.v. het doelwit (x wordt
// gespiegeld als het doelwit links staat), arg3 vliegduur, arg4 grootte (0 klein, 1 groot)
// task data: 0 kleur, 1/2 begin, 3/4 controlepunt, 5/6 eind, 7 tijd, 8 duur, 9 grootte, 10 kop-sprite
// ---------------------------------------------------------------------------
static void AnimTask_FuJRocket_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    struct Sprite *head = d[10] < MAX_SPRITES ? &gSprites[d[10]] : NULL;
    s32 t, n = d[8], u, x, y;

    t = ++d[7];
    if (t >= n)
    {
        if (head != NULL)
            DestroyAnimSprite(head);
        FuJ_SpawnBurst(d[5], d[6], d[0], d[9]);
        DestroyAnimVisualTask(taskId);
        return;
    }
    // afremmen: s = 1 - (1 - t)^2, in 1/256
    u = 256 - ((n - t) * 256) / n;
    u = 256 - ((256 - u) * (256 - u)) / 256;
    // kwadratische Bézier begin -> controlepunt -> eind
    x = ((256 - u) * (256 - u) * d[1] + 2 * u * (256 - u) * d[3] + u * u * d[5]) / 65536;
    y = ((256 - u) * (256 - u) * d[2] + 2 * u * (256 - u) * d[4] + u * u * d[6]) / 65536;
    if (head != NULL)
    {
        head->x = x;
        head->y = y;
    }
    // spoor: vonken die blijven hangen en langzaam zakken
    if ((t & 1) == 0)
        FuJ_SpawnSpark(x + FuJ_Rand(1), y + FuJ_Rand(1), (t & 6) == 0 ? 0 : d[0],
                       (t & 2) ? FUJ_SPARK_DOT : FUJ_SPARK_FAINT, FuJ_Rand(3), 0, 1, 8 + FuJ_Rand(2));
}

void AnimTask_FuJRocket(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    s16 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s16 ay = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 12;
    s16 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s16 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s16 dir = tx >= ax ? 1 : -1;
    s16 ex = tx + dir * gBattleAnimArgs[1], ey = ty + gBattleAnimArgs[2];
    struct Sprite *head;

    if (ey < (gBattleAnimArgs[4] ? 22 : 12))
        ey = gBattleAnimArgs[4] ? 22 : 12;
    d[0] = FuJ_Color(gBattleAnimArgs[0]);
    d[1] = ax;
    d[2] = ay;
    d[3] = ax + (ex - ax) / 4;
    d[4] = (ay < ey ? ay : ey) - 34;
    if (d[4] < 0)
        d[4] = 0;
    d[5] = ex;
    d[6] = ey;
    d[7] = 0;
    d[8] = gBattleAnimArgs[3] > 1 ? gBattleAnimArgs[3] : 2;
    d[9] = gBattleAnimArgs[4];
    head = FuJ_CreateSprite(&sFuJSparkTemplate, ax, ay, FuJ_FrontSub(), d[0], FUJ_SPARK_HEAD);
    d[10] = head != NULL ? head - gSprites : MAX_SPRITES;
    gTasks[taskId].func = AnimTask_FuJRocket_Step;
}

// ---------------------------------------------------------------------------
// Vonkenregen: vonken in alle kleuren vallen vanuit de lucht boven het doelwit op het doelwit.
// arg0 aantal, arg1 interval, arg2 x-spreiding, arg3 hoogte boven het doelwit
// ---------------------------------------------------------------------------
static void AnimTask_FuJRain_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;

    if (d[0] <= 0)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    if (++d[9] >= d[1])
    {
        s16 x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + FuJ_Rand(d[2]);
        s16 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) - d[3] + FuJ_Rand(8);
        u8 anim = (Random() & 1) ? FUJ_SPARK_STREAK : FUJ_SPARK_PLUS;

        d[9] = 0;
        d[0]--;
        if (y < 0)
            y = 0;
        FuJ_SpawnSpark(x, y, -1, anim, FuJ_Rand(4), 8 + FuJ_Rand(6), 2, 22 + FuJ_Rand(4));
    }
}

void AnimTask_FuJRain(u8 taskId)
{
    s16 *d = gTasks[taskId].data;

    d[0] = gBattleAnimArgs[0];
    d[1] = gBattleAnimArgs[1] > 0 ? gBattleAnimArgs[1] : 1;
    d[2] = gBattleAnimArgs[2];
    d[3] = gBattleAnimArgs[3];
    d[9] = d[1];
    gTasks[taskId].func = AnimTask_FuJRain_Step;
}
