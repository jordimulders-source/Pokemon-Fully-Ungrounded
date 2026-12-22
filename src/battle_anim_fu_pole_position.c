// FU: eigen animatie-onderdelen voor Pole Position (signature Capykart): startlichten springen één voor één op rood
// en dan op groen; de gebruiker (zijn party-icoon) schiet weg, dwars door het doelwit het beeld uit, en bij het
// doelwit wappert de finishvlag. Script in data/battle_anim_scripts_fu_pole_position.s. De grote sprites bewegen
// niet (docs/lessen/CODE.md): de gebruiker verdwijnt in een stofwolk en komt er zo ook weer uit.
// Beelden: graphics/battle_anims/sprites/fu_pole_*.png (docs/concept/moves/pole_position/maak_gfx.py).
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_pole_position.h"
#include "battle_util.h"
#include "palette.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/pokemon_icon.h"
#include "constants/rgb.h"

// Geen nieuwe tag: een ongebruikte tag leent alleen zijn paletplek; de kleuren schrijven we zelf.
#define FUPOLE_PAL    ANIM_TAG_PINK_ORB
#define FUPOLE_MAX_Y  104 // lager valt over het tekstvak
#define FUPOLE_DROP   6   // frames waarin de startlichten zakken
#define FUPOLE_BEAT   9   // frames per lamp
#define FUPOLE_GREEN  (FUPOLE_DROP + 3 * FUPOLE_BEAT)
#define FUPOLE_GONE   (FUPOLE_GREEN + 18)
#define FUPOLE_HIT    13  // frames van de start tot het doelwit
#define FUPOLE_SCALE  0xC8

// zelfde volgorde als in maak_gfx.py
static const u16 sFuPoleColors[] =
{
    RGB(3, 3, 4), RGB(7, 7, 9), RGB(12, 12, 14), RGB(21, 21, 23), RGB_WHITE,
    RGB(12, 2, 3), RGB(28, 5, 5), RGB(31, 20, 17),
    RGB(2, 10, 5), RGB(7, 26, 10), RGB(23, 31, 21),
    RGB(17, 13, 9), RGB(24, 20, 15), RGB(29, 27, 23),
};

static const u32 sFuPoleLightsGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_pole_lights.png", ".4bpp");
static const u32 sFuPoleFlagGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_pole_flag.png", ".4bpp");
static const u32 sFuPoleDustGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_pole_dust.png", ".4bpp");

static const struct SpriteFrameImage sFuPoleLightsImages[] =
{
    overworld_frame(sFuPoleLightsGfx, 8, 4, 0), overworld_frame(sFuPoleLightsGfx, 8, 4, 1),
    overworld_frame(sFuPoleLightsGfx, 8, 4, 2), overworld_frame(sFuPoleLightsGfx, 8, 4, 3),
    overworld_frame(sFuPoleLightsGfx, 8, 4, 4),
};
static const struct SpriteFrameImage sFuPoleFlagImages[] =
{
    overworld_frame(sFuPoleFlagGfx, 4, 4, 0), overworld_frame(sFuPoleFlagGfx, 4, 4, 1),
    overworld_frame(sFuPoleFlagGfx, 4, 4, 2), overworld_frame(sFuPoleFlagGfx, 4, 4, 3),
};
static const struct SpriteFrameImage sFuPoleDustImages[] =
{
    overworld_frame(sFuPoleDustGfx, 2, 2, 0), overworld_frame(sFuPoleDustGfx, 2, 2, 1),
    overworld_frame(sFuPoleDustGfx, 2, 2, 2), overworld_frame(sFuPoleDustGfx, 2, 2, 3),
};
static EWRAM_DATA struct SpriteFrameImage sFuPoleIconImage[1] = {0}; // het icoon van wie de move gebruikt

static const union AnimCmd sAnim_FuPoleLights[] =
{
    ANIMCMD_FRAME(0, FUPOLE_DROP), ANIMCMD_FRAME(1, FUPOLE_BEAT), ANIMCMD_FRAME(2, FUPOLE_BEAT),
    ANIMCMD_FRAME(3, FUPOLE_BEAT), ANIMCMD_FRAME(4, 1), ANIMCMD_END,
};
static const union AnimCmd *const sAnims_FuPoleLights[] = { sAnim_FuPoleLights };
static const union AnimCmd sAnim_FuPoleFlag[] =
{
    ANIMCMD_FRAME(0, 4), ANIMCMD_FRAME(1, 4), ANIMCMD_FRAME(2, 4), ANIMCMD_FRAME(3, 4), ANIMCMD_JUMP(0),
};
static const union AnimCmd *const sAnims_FuPoleFlag[] = { sAnim_FuPoleFlag };
static const union AnimCmd sAnim_FuPoleDust[] =
{
    ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 5), ANIMCMD_FRAME(2, 5), ANIMCMD_FRAME(3, 5), ANIMCMD_END,
};
static const union AnimCmd *const sAnims_FuPoleDust[] = { sAnim_FuPoleDust };
static const union AnimCmd sAnim_FuPoleIcon[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_FuPoleIcon[] = { sAnim_FuPoleIcon };

static const struct SpriteTemplate sFuPoleLightsTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUPOLE_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_64x32,
    .anims = sAnims_FuPoleLights,
    .images = sFuPoleLightsImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};
static const struct SpriteTemplate sFuPoleFlagTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUPOLE_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_FuPoleFlag,
    .images = sFuPoleFlagImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};
static const struct SpriteTemplate sFuPoleDustTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUPOLE_PAL,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_FuPoleDust,
    .images = sFuPoleDustImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static s32 FuPole_Dir(void)
{
    return GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2)
        >= GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) ? 1 : -1;
}

void AnimTask_FuPoleLoadPal(u8 taskId)
{
    if (TryLoadPal(FUPOLE_PAL))
    {
        u8 slot = IndexOfSpritePaletteTag(FUPOLE_PAL);
        u32 i;

        for (i = 0; slot != 0xFF && i < ARRAY_COUNT(sFuPoleColors); i++)
        {
            gPlttBufferUnfaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuPoleColors[i];
            gPlttBufferFaded[OBJ_PLTT_ID(slot) + 1 + i] = sFuPoleColors[i];
        }
    }
    DestroyAnimVisualTask(taskId);
}

// vóór gebruiker en doelwit; layer 0 (voorste) t/m 2
static struct Sprite *FuPole_CreateSprite(const struct SpriteTemplate *template, s32 x, s32 y, u8 layer)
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

// data[0..1] afgelegd (1/16 px), data[2..3] snelheid
static void SpriteCB_FuPoleDust(struct Sprite *sprite)
{
    sprite->data[0] += sprite->data[2];
    sprite->data[1] += sprite->data[3];
    sprite->x2 = sprite->data[0] >> 4;
    sprite->y2 = sprite->data[1] >> 4;
    if (sprite->animEnded || sprite->y + sprite->y2 > FUPOLE_MAX_Y)
        DestroyAnimSprite(sprite);
}

static void FuPole_Dust(s32 x, s32 y, s32 vx, s32 vy)
{
    struct Sprite *s = FuPole_CreateSprite(&sFuPoleDustTemplate, x, y, 0);

    if (s == NULL)
        return;
    s->data[2] = vx;
    s->data[3] = vy;
    s->callback = SpriteCB_FuPoleDust;
}

// Stofwolk rond een battler. arg0 battler, arg1 aantal, arg2 kracht (1/16 px per frame)
void AnimTask_FuPolePuff(u8 taskId)
{
    enum BattlerId battler = gBattleAnimArgs[0] == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;
    s32 x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    s32 y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET);
    s32 i, n = gBattleAnimArgs[1], v = gBattleAnimArgs[2];

    for (i = 0; i < n; i++)
    {
        s32 hoek = i * 256 / n;

        FuPole_Dust(x + Sin(hoek, 14), y + 4 + Cos(hoek, 12), Sin(hoek, v), Cos(hoek, v) - v / 3);
    }
    DestroyAnimVisualTask(taskId);
}

static void SpriteCB_FuPoleLights(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];

    if (t < FUPOLE_DROP)
        sprite->y2 = (t - FUPOLE_DROP) * 8;
    else if (t < FUPOLE_GONE)
        sprite->y2 = 0;
    else
        sprite->y2 = -(t - FUPOLE_GONE) * 8;
    if (sprite->y + sprite->y2 < -16)
    {
        if (t > FUPOLE_GONE)
            DestroyAnimSprite(sprite);
    }
}

void AnimTask_FuPoleLights(u8 taskId)
{
    s32 y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 44;
    struct Sprite *s = FuPole_CreateSprite(&sFuPoleLightsTemplate,
        GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2), y < 14 ? 14 : y, 1);

    if (s != NULL)
    {
        s->y2 = -FUPOLE_DROP * 8;
        s->callback = SpriteCB_FuPoleLights;
    }
    DestroyAnimVisualTask(taskId);
}

static void SpriteCB_FuPoleFlag(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];

    if (t > 38)
        sprite->invisible = t & 1;
    if (t > 46)
        DestroyAnimSprite(sprite);
}

// de finishvlag achter het doelwit, aan de kant waar de kart het beeld uit rijdt
void AnimTask_FuPoleFlag(u8 taskId)
{
    s32 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) - 16;
    struct Sprite *s = FuPole_CreateSprite(&sFuPoleFlagTemplate,
        GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + FuPole_Dir() * 34, y < 18 ? 18 : y, 0);

    if (s != NULL)
        s->callback = SpriteCB_FuPoleFlag;
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// De race. data: 0 tijd, 1 icoon-sprite, 2 richting, 3/4 begin, 5/6 doelwit, 7 palet door ons geladen, 8 tag
// ---------------------------------------------------------------------------
static void AnimTask_FuPoleRace_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    struct Sprite *kart = &gSprites[d[1]];
    s32 t = ++d[0], dir = d[2], u = t * (t + 6), n = FUPOLE_HIT * (FUPOLE_HIT + 6);

    // steeds sneller, in een rechte lijn door het doelwit heen het beeld uit
    kart->x = d[3] + (d[5] - d[3]) * u / n;
    kart->y = d[4] + (d[6] - d[4]) * u / n;
    kart->y2 = -(t & 1); // hobbelt over het veld
    if (t < 26)
        FuPole_Dust(kart->x - dir * 16, kart->y + 10, -dir * (16 + Random() % 16), -4 - Random() % 10);
    if (kart->x < -32 || kart->x > DISPLAY_WIDTH + 32)
    {
        FreeSpriteOamMatrix(kart);
        DestroySprite(kart);
        if (d[7])
            FreeSpritePaletteByTag((u16)d[8]);
        DestroyAnimVisualTask(taskId);
    }
}

void AnimTask_FuPoleRace(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    enum Species species = GetBattlerVisualSpecies(gBattleAnimAttacker);
    u8 sa = GetBattlerSpriteSubpriority(gBattleAnimAttacker), st = GetBattlerSpriteSubpriority(gBattleAnimTarget);
    u8 sub = sa < st ? sa : st, id = MAX_SPRITES;
    struct SpriteTemplate template = sFuPoleDustTemplate;

    d[2] = FuPole_Dir();
    d[3] = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    d[4] = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    d[5] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    d[6] = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    d[8] = POKE_ICON_BASE_PAL_TAG + GetValidMonIconPalIndex(species);
    d[7] = (IndexOfSpritePaletteTag((u16)d[8]) == 0xFF);
    LoadMonIconPalette(species);
    if (IndexOfSpritePaletteTag((u16)d[8]) != 0xFF)
    {
        sFuPoleIconImage[0].data = GetMonIconPtr(species, 0);
        sFuPoleIconImage[0].size = TILE_SIZE_4BPP * 16;
        template.paletteTag = (u16)d[8];
        template.oam = &gOamData_AffineDouble_ObjNormal_32x32;
        template.anims = sAnims_FuPoleIcon;
        template.images = sFuPoleIconImage;
        id = CreateSpriteUnchecked(&template, d[3], d[4], sub > 5 ? sub - 3 : 2);
        if (id == MAX_SPRITES && d[7])
            FreeSpritePaletteByTag((u16)d[8]);
    }
    if (id == MAX_SPRITES)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    d[1] = id;
    gSprites[id].oam.priority = GetBattlerSpriteBGPriority(gBattleAnimTarget);
    // het icoon kijkt naar links: spiegelen als er naar rechts wordt gereden
    TrySetSpriteRotScale(&gSprites[id], FALSE, d[2] > 0 ? -FUPOLE_SCALE : FUPOLE_SCALE, FUPOLE_SCALE, 0);
    gTasks[taskId].func = AnimTask_FuPoleRace_Step;
}
