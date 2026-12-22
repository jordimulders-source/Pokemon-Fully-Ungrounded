// FU: eigen animatie-onderdelen voor Derail (signature Wagogogon/Hexpress) en Full Steam (Hexpress).
// Scripts staan in data/battle_anim_scripts_fu_i.s. Beide battlers blijven op hun plek (docs/lessen/CODE.md):
// de vaart zit in de achtergrond (high-speed), in sporen en in een stroom van deeltjes die over het veld raast.
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_i.h"
#include "palette.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "util.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

// Partikel vanuit C aanmaken; telt mee voor waitforvisualfinish (opruimen met DestroyAnimSprite).
// Met CreateSprite (niet ...AndAnimate): de plek en data worden pas daarna ingevuld.
static struct Sprite *FuI_CreateAnimSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 subpriority)
{
    u8 spriteId;

    if (!TryLoadSpriteAssets(template))
        return NULL;
    spriteId = CreateSpriteUnchecked(template, x, y, subpriority);
    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    return &gSprites[spriteId];
}

static s32 FuI_Rand(s32 spread)
{
    return (s32)(Random() % (2 * spread + 1)) - spread;
}

// +1 als het doelwit rechts van de gebruiker staat, anders -1 (richting van de rit)
static s32 FuI_Dir(void)
{
    return GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) >= GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) ? 1 : -1;
}

// deeltjes die lager komen verdwijnen (anders vallen ze over het tekstvak)
#define FUI_MAX_Y 104

static void SpriteCB_FuIDummy(struct Sprite *sprite)
{
}

// --- templates (soort 0 spookvlam, 1 stoom, 2 schroot) ---

static const union AnimCmd sAnim_FuIFlame[] =
{
    ANIMCMD_FRAME(0, 3),
    ANIMCMD_FRAME(8, 3),
    ANIMCMD_FRAME(16, 3),
    ANIMCMD_FRAME(24, 3),
    ANIMCMD_JUMP(0),
};
static const union AnimCmd *const sAnims_FuIFlame[] = { sAnim_FuIFlame };

// spookvlam (purple_flame; palet in het script groen gemaakt met AnimTask_FuITintPal)
static const struct SpriteTemplate sFuIFlameSpriteTemplate =
{
    .tileTag = ANIM_TAG_PURPLE_FLAME,
    .paletteTag = ANIM_TAG_PURPLE_FLAME,
    .oam = &gOamData_AffineOff_ObjNormal_16x32,
    .anims = sAnims_FuIFlame,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuIDummy,
};

static const union AnimCmd sAnim_FuISteam[] =
{
    ANIMCMD_FRAME(0, 3),
    ANIMCMD_FRAME(16, 4),
    ANIMCMD_FRAME(32, 5),
    ANIMCMD_FRAME(48, 6),
    ANIMCMD_FRAME(64, 8),
    ANIMCMD_END,
};
static const union AnimCmd *const sAnims_FuISteam[] = { sAnim_FuISteam };

// stoomwolk (gray_smoke; palet in het script wit gemaakt)
static const struct SpriteTemplate sFuISteamSpriteTemplate =
{
    .tileTag = ANIM_TAG_GRAY_SMOKE,
    .paletteTag = ANIM_TAG_GRAY_SMOKE,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuISteam,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuIDummy,
};

static const union AnimCmd sAnim_FuIScrap0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuIScrap1[] = { ANIMCMD_FRAME(16, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuIScrap2[] = { ANIMCMD_FRAME(32, 1), ANIMCMD_END };
static const union AnimCmd sAnim_FuIScrap3[] = { ANIMCMD_FRAME(48, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuIScrap[] = { sAnim_FuIScrap0, sAnim_FuIScrap1, sAnim_FuIScrap2, sAnim_FuIScrap3 };

// schrootdeel (torn_metal, 4 vormen; palet in het script roestbruin of staalgrijs gemaakt)
static const struct SpriteTemplate sFuIScrapSpriteTemplate =
{
    .tileTag = ANIM_TAG_TORN_METAL,
    .paletteTag = ANIM_TAG_TORN_METAL,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuIScrap,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuIDummy,
};

static const struct SpriteTemplate *const sFuITemplates[] =
{
    &sFuIFlameSpriteTemplate,
    &sFuISteamSpriteTemplate,
    &sFuIScrapSpriteTemplate,
};

static const struct SpriteTemplate *FuI_Template(s32 kind)
{
    if (kind < 0 || kind >= (s32)ARRAY_COUNT(sFuITemplates))
        kind = 0;
    return sFuITemplates[kind];
}

// ---------------------------------------------------------------------------
// Palet van een geladen tag hertinten: elke kleur krijgt op grond van zijn helderheid een kleur
// op de lijn donker -> midden -> licht. Zo wordt purple_flame spookgroen en torn_metal roest.
// Laadt de tag zelf (createsprite laadt anders pas bij het eerste deeltje en zet het palet terug).
// arg0: tag, arg1: donker, arg2: midden, arg3: licht (RGB)
// ---------------------------------------------------------------------------
static u16 FuI_Lerp(u16 a, u16 b, s32 t, s32 n)
{
    s32 r = (a & 31) + (((s32)(b & 31) - (a & 31)) * t) / n;
    s32 g = ((a >> 5) & 31) + (((s32)((b >> 5) & 31) - ((a >> 5) & 31)) * t) / n;
    s32 bl = ((a >> 10) & 31) + (((s32)((b >> 10) & 31) - ((a >> 10) & 31)) * t) / n;
    return RGB(r, g, bl);
}

void AnimTask_FuITintPal(u8 taskId)
{
    struct SpriteTemplate load = {0};
    u8 slot;
    u16 dark = gBattleAnimArgs[1], mid = gBattleAnimArgs[2], light = gBattleAnimArgs[3];
    s32 i;

    // tag laden zoals createsprite dat doet (wordt aan het eind van de animatie weer vrijgegeven)
    load.tileTag = gBattleAnimArgs[0];
    load.paletteTag = gBattleAnimArgs[0];
    TryLoadSpriteAssets(&load);
    slot = IndexOfSpritePaletteTag(gBattleAnimArgs[0]);
    if (slot != 0xFF)
    {
        u32 base = OBJ_PLTT_ID(slot);
        for (i = 1; i < 16; i++)
        {
            u16 c = gPlttBufferUnfaded[base + i];
            s32 l = ((c & 31) * 5 + ((c >> 5) & 31) * 9 + ((c >> 10) & 31) * 2) / 16;
            u16 n = (l < 16) ? FuI_Lerp(dark, mid, l, 16) : FuI_Lerp(mid, light, l - 16, 15);
            gPlttBufferUnfaded[base + i] = n;
            gPlttBufferFaded[base + i] = n;
        }
    }
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Achtergrond (palet van de animatie-achtergrond) blijvend tinten: ook in de ongefade buffer, zodat een
// flits (AnimTask_FuFlash) naar de getinte kleur terugkeert. restorebg laadt de gewone achtergrond weer.
// Pas na waitbgfadein aanroepen. arg0: sterkte (0-16), arg1: kleur
// ---------------------------------------------------------------------------
void AnimTask_FuITintBg(u8 taskId)
{
    u32 base = BG_PLTT_ID(GetBattleBgPaletteNum());
    s32 i;

    BlendPalette(base, 16, gBattleAnimArgs[0], gBattleAnimArgs[1]);
    for (i = 0; i < 16; i++)
        gPlttBufferUnfaded[base + i] = gPlttBufferFaded[base + i];
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// Vrij deeltje: data[0..1] positie (1/16 px), data[2..3] snelheid, data[4] zwaartekracht,
// data[5] resterende frames, data[6] remming (0 = geen), data[7] begin van het knipperen
// ---------------------------------------------------------------------------
static void SpriteCB_FuIParticle(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->data[3] += sprite->data[4];
    if (sprite->data[6] != 0)
    {
        sprite->data[2] -= sprite->data[2] >> sprite->data[6];
        sprite->data[3] -= sprite->data[3] >> sprite->data[6];
    }
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (--sprite->data[5] < sprite->data[7])
        sprite->invisible = sprite->data[5] & 1;
    if (sprite->data[5] <= 0 || sprite->y + sprite->y2 > FUI_MAX_Y)
        DestroyAnimSprite(sprite);
}

static void FuI_SpawnParticle(s32 kind, s16 x, s16 y, u8 sub, u8 angle, s16 speed, s16 gravity, s16 duration, s16 drag)
{
    struct Sprite *s = FuI_CreateAnimSprite(FuI_Template(kind), x, y, sub);

    if (s == NULL)
        return;
    s->data[0] = 0;
    s->data[1] = 0;
    s->data[2] = Cos(angle, speed);
    s->data[3] = Sin(angle, speed);
    s->data[4] = gravity;
    s->data[5] = duration > 0 ? duration : 1;
    s->data[6] = drag;
    s->data[7] = duration / 3;
    s->oam.priority = GetBattlerSpriteBGPriority(gBattleAnimAttacker);
    if (kind == 2)
        StartSpriteAnim(s, Random() % 4);
    s->callback = SpriteCB_FuIParticle;
}

// ---------------------------------------------------------------------------
// Spoor achter de gebruiker (uitlaat/spookvuur dat achterblijft terwijl hij vaart maakt).
// arg0 soort, arg1 duur (frames), arg2 interval, arg3 snelheid, arg4 zwaartekracht, arg5 levensduur deeltje,
// arg6 y-offset, arg7 y-spreiding
// ---------------------------------------------------------------------------
static void AnimTask_FuITrail_Step(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s16 *d = task->data;

    if (d[8]-- <= 0)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    if (++d[9] >= d[1])
    {
        s32 dir = d[10];
        s16 x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) - dir * (6 + FuI_Rand(4));
        s16 y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) + d[5] + FuI_Rand(d[6]);
        u8 angle = (dir > 0 ? 128 : 0) + FuI_Rand(6);
        d[9] = 0;
        FuI_SpawnParticle(d[0], x, y, GetBattlerSpriteSubpriority(gBattleAnimAttacker) - 2, angle,
                          d[2] + FuI_Rand(d[2] / 4), d[3], d[4] + FuI_Rand(d[4] / 5), 0);
    }
}

void AnimTask_FuITrail(u8 taskId)
{
    s16 *d = gTasks[taskId].data;

    d[0] = gBattleAnimArgs[0];
    d[8] = gBattleAnimArgs[1];
    d[1] = gBattleAnimArgs[2] > 0 ? gBattleAnimArgs[2] : 1;
    d[2] = gBattleAnimArgs[3];
    d[3] = gBattleAnimArgs[4];
    d[4] = gBattleAnimArgs[5];
    d[5] = gBattleAnimArgs[6];
    d[6] = gBattleAnimArgs[7];
    d[9] = d[1];
    d[10] = FuI_Dir();
    gTasks[taskId].func = AnimTask_FuITrail_Step;
}

// ---------------------------------------------------------------------------
// Rit: deeltjes razen in een rechte lijn van de gebruiker naar het doelwit (de "trein" zelf, zonder
// dat de battler beweegt). data: 0/1 begin x/y, 2/3 eind x/y, 4 tijd, 5 duur
// arg0 soort, arg1 aantal, arg2 interval, arg3 reisduur, arg4 y-spreiding, arg5 y-offset
// ---------------------------------------------------------------------------
static void SpriteCB_FuIRush(struct Sprite *sprite)
{
    s32 t = ++sprite->data[4], n = sprite->data[5];

    sprite->x = sprite->data[0] + ((sprite->data[2] - sprite->data[0]) * t) / n;
    sprite->y = sprite->data[1] + ((sprite->data[3] - sprite->data[1]) * t) / n;
    if (t >= n)
        DestroyAnimSprite(sprite);
}

static void AnimTask_FuIRush_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;

    if (d[1] <= 0)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    if (++d[9] >= d[2])
    {
        s16 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
        s16 ay = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) + d[5];
        s16 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
        s16 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + d[5];
        s16 off = FuI_Rand(d[4]);
        u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
        struct Sprite *s = FuI_CreateAnimSprite(FuI_Template(d[0]), ax, ay + off, (sa < st ? sa : st) - 2);

        d[9] = 0;
        d[1]--;
        if (s != NULL)
        {
            s->data[0] = ax;
            s->data[1] = ay + off;
            s->data[2] = tx;
            s->data[3] = ty + off / 2;
            s->data[4] = 0;
            s->data[5] = d[3] + FuI_Rand(1);
            s->oam.priority = GetBattlerSpriteBGPriority(gBattleAnimAttacker);
            if (d[0] == 2)
                StartSpriteAnim(s, Random() % 4);
            s->callback = SpriteCB_FuIRush;
        }
    }
}

void AnimTask_FuIRush(u8 taskId)
{
    s16 *d = gTasks[taskId].data;

    d[0] = gBattleAnimArgs[0];
    d[1] = gBattleAnimArgs[1];
    d[2] = gBattleAnimArgs[2] > 0 ? gBattleAnimArgs[2] : 1;
    d[3] = gBattleAnimArgs[3] > 0 ? gBattleAnimArgs[3] : 1;
    d[4] = gBattleAnimArgs[4];
    d[5] = gBattleAnimArgs[5];
    d[9] = d[2];
    gTasks[taskId].func = AnimTask_FuIRush_Step;
}

// ---------------------------------------------------------------------------
// Uitbarsting rond een battler. arg0 battler, arg1 aantal, arg2 snelheid, arg3 spreiding snelheid,
// arg4 zwaartekracht, arg5 levensduur, arg6 soort, arg7 richting (0 rondom, 1 kegel vooruit en omhoog
// in de rijrichting, 2 kegel achteruit en omhoog)
// ---------------------------------------------------------------------------
void AnimTask_FuIBurst(u8 taskId)
{
    u8 battler = gBattleAnimArgs[0] == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;
    s16 x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    s16 y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET);
    s32 count = gBattleAnimArgs[1], i;
    s32 dir = FuI_Dir();
    u8 sub = GetBattlerSpriteSubpriority(battler) - 2;

    if (gBattleAnimArgs[7] == 2)
        dir = -dir;
    for (i = 0; i < count; i++)
    {
        u8 angle;

        if (gBattleAnimArgs[7] == 0)
            angle = (i * 256) / count + FuI_Rand(6);
        else // kegel van ±56 rond schuin omhoog in de richting dir
            angle = (dir > 0 ? 232 : 152) + ((i * 112) / (count > 1 ? count - 1 : 1)) - 56 + FuI_Rand(4);
        FuI_SpawnParticle(gBattleAnimArgs[6], x + FuI_Rand(6), y + FuI_Rand(6), sub, angle,
                          gBattleAnimArgs[2] + FuI_Rand(gBattleAnimArgs[3]), gBattleAnimArgs[4],
                          gBattleAnimArgs[5] + FuI_Rand(gBattleAnimArgs[5] / 5), 0);
    }
    DestroyAnimVisualTask(taskId);
}
