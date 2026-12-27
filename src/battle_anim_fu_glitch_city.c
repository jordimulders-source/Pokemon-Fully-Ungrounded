// FU: eigen animatie-onderdelen voor Glitch City (signature Malhydra). Script in data/battle_anim_scripts_fu_glitch_city.s.
// Opbouw: de echte gevechtsachtergrond raakt vanaf Malhydra kolom voor kolom besmet (verkeerde tegels, verkeerd
// palet, scheuren per tegelrij), het videogeheugen wordt overschreven met een kapotte stad (echte kaarttegels in
// verticale stroken, zoals de Glitch City uit Red/Blue), daarboven verschijnt de typetabel, en dan klapt alles
// (stad en typetabel) samen op zijn kop. Beide battlers blijven op hun plek (docs/lessen/CODE.md).
// Beeld: graphics/battle_anims/backgrounds/fu_glitch_city/ en sprites/fu_glitch_*.png.
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "fu_battle_bg.h"
#include "battle_anim_fu_glitch_city.h"
#include "battle_bg.h"
#include "bg.h"
#include "contest.h"
#include "decompress.h"
#include "gpu_regs.h"
#include "malloc.h"
#include "menu.h"
#include "palette.h"
#include "random.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// ongebruikte tags lenen alleen hun paletplek; de kleuren schrijven we zelf (zie Grand Finale)
#define FUGC_PAL_TYPES_A ANIM_TAG_ORANGE
#define FUGC_PAL_TYPES_B ANIM_TAG_PINK_ORB
#define FUGC_PAL_TYPES_C ANIM_TAG_PURPLE_FLAME
#define FUGC_PAL_BLOCKS  ANIM_TAG_GLASS

#define FUGC_MAP        ((u16 *)BG_SCREEN_ADDR(26)) // tilemap van BG3 (64x32: tweede helft op scherm 27)
#define FUGC_ROWS       14                          // zichtbare tegelrijen boven het tekstvak
#define FUGC_BG_PALS    0x1C                        // BG-paletten 2, 3 en 4
#define FUGC_CENTER_Y   56                          // hierom klapt het beeld
#define FUGC_TYPES      19                          // alle types; beeld en paletten: tools/grounded/glitch_types.py
#define FUGC_COLUMNS    5
#define FUGC_MAX_Y      104

struct FuGCState
{
    u8 angle;      // 0 = rechtop, 128 = op zijn kop
    u8 tear;       // grootte van de scheuren in pixels
    u8 stop;
    u8 timer;
    s8 bands[20];  // verschuiving per tegelrij
};

EWRAM_DATA static struct FuGCState sFuGC = {0};
EWRAM_DATA static u8 sFuGCTypeSprites[FUGC_TYPES] = {0};

static const u32 sFuGCCityTiles[] = INCGFX_U32("graphics/battle_anims/backgrounds/fu_glitch_city/tiles.png", ".4bpp.smol");
static const u32 sFuGCCityMap[] = INCGFX_U32("graphics/battle_anims/backgrounds/fu_glitch_city/tilemap.bin", ".smolTM");
static const u16 sFuGCCityPals[] = INCGFX_U16("graphics/battle_anims/backgrounds/fu_glitch_city/palettes.pal", ".gbapal");
static const u32 sFuGCTypesGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_glitch_types.png", ".4bpp");
static const u16 sFuGCTypesPals[] = INCGFX_U16("graphics/battle_anims/sprites/fu_glitch_types.pal", ".gbapal");
static const u32 sFuGCBlocksGfx[] = INCGFX_U32("graphics/battle_anims/sprites/fu_glitch_blocks.png", ".4bpp");
static const u16 sFuGCBlocksPal[] = INCGFX_U16("graphics/battle_anims/sprites/fu_glitch_blocks.png", ".gbapal");

// welk palet elk typeblokje gebruikt (normal fire water grass electric / ice fight poison ground flying /
// psychic bug rock ghost dragon / dark steel fairy cosmic)
static const u8 sFuGCTypePal[FUGC_TYPES] = { 0, 0, 1, 2, 0, 1, 0, 1, 0, 1, 1, 2, 0, 1, 2, 0, 0, 1, 2 };

static const struct SpriteFrameImage sFuGCTypeImages[FUGC_TYPES] =
{
    overworld_frame(sFuGCTypesGfx, 4, 2, 0), overworld_frame(sFuGCTypesGfx, 4, 2, 1),
    overworld_frame(sFuGCTypesGfx, 4, 2, 2), overworld_frame(sFuGCTypesGfx, 4, 2, 3),
    overworld_frame(sFuGCTypesGfx, 4, 2, 4), overworld_frame(sFuGCTypesGfx, 4, 2, 5),
    overworld_frame(sFuGCTypesGfx, 4, 2, 6), overworld_frame(sFuGCTypesGfx, 4, 2, 7),
    overworld_frame(sFuGCTypesGfx, 4, 2, 8), overworld_frame(sFuGCTypesGfx, 4, 2, 9),
    overworld_frame(sFuGCTypesGfx, 4, 2, 10), overworld_frame(sFuGCTypesGfx, 4, 2, 11),
    overworld_frame(sFuGCTypesGfx, 4, 2, 12), overworld_frame(sFuGCTypesGfx, 4, 2, 13),
    overworld_frame(sFuGCTypesGfx, 4, 2, 14), overworld_frame(sFuGCTypesGfx, 4, 2, 15),
    overworld_frame(sFuGCTypesGfx, 4, 2, 16), overworld_frame(sFuGCTypesGfx, 4, 2, 17),
    overworld_frame(sFuGCTypesGfx, 4, 2, 18),
};
static const struct SpriteFrameImage sFuGCBlockImages[] =
{
    overworld_frame(sFuGCBlocksGfx, 1, 1, 0), overworld_frame(sFuGCBlocksGfx, 1, 1, 1),
    overworld_frame(sFuGCBlocksGfx, 1, 1, 2), overworld_frame(sFuGCBlocksGfx, 1, 1, 3),
    overworld_frame(sFuGCBlocksGfx, 1, 1, 4), overworld_frame(sFuGCBlocksGfx, 1, 1, 5),
};

#define FUGC_FRAME(n) static const union AnimCmd sAnim_FuGC##n[] = { ANIMCMD_FRAME(n, 1), ANIMCMD_END };
FUGC_FRAME(0) FUGC_FRAME(1) FUGC_FRAME(2) FUGC_FRAME(3) FUGC_FRAME(4) FUGC_FRAME(5)
FUGC_FRAME(6) FUGC_FRAME(7) FUGC_FRAME(8) FUGC_FRAME(9) FUGC_FRAME(10) FUGC_FRAME(11)
FUGC_FRAME(12) FUGC_FRAME(13) FUGC_FRAME(14) FUGC_FRAME(15) FUGC_FRAME(16) FUGC_FRAME(17) FUGC_FRAME(18)
static const union AnimCmd *const sAnims_FuGCFrames[] =
{
    sAnim_FuGC0, sAnim_FuGC1, sAnim_FuGC2, sAnim_FuGC3, sAnim_FuGC4, sAnim_FuGC5,
    sAnim_FuGC6, sAnim_FuGC7, sAnim_FuGC8, sAnim_FuGC9, sAnim_FuGC10, sAnim_FuGC11,
    sAnim_FuGC12, sAnim_FuGC13, sAnim_FuGC14, sAnim_FuGC15, sAnim_FuGC16, sAnim_FuGC17, sAnim_FuGC18,
};

static void SpriteCB_FuGCDummy(struct Sprite *sprite)
{
}

static const struct SpriteTemplate sFuGCTypeTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUGC_PAL_TYPES_A,
    .oam = &gOamData_AffineOff_ObjNormal_32x16,
    .anims = sAnims_FuGCFrames,
    .images = sFuGCTypeImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuGCDummy,
};
static const struct SpriteTemplate sFuGCBlockTemplate =
{
    .tileTag = TAG_NONE,
    .paletteTag = FUGC_PAL_BLOCKS,
    .oam = &gOamData_AffineOff_ObjNormal_8x8,
    .anims = sAnims_FuGCFrames,
    .images = sFuGCBlockImages,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FuGCDummy,
};

static s32 FuGC_Cos(u32 angle)
{
    return gSineTable[(angle & 0xFF) + 64]; // 256 .. -256
}

static s32 FuGC_Rand(s32 spread)
{
    return spread <= 0 ? 0 : (s32)(Random() % (2 * spread + 1)) - spread;
}

static u8 FuGC_LoadPal(u32 tag, const u16 *colors)
{
    u8 slot;

    if (!TryLoadPal(tag))
        return 0xFF;
    slot = IndexOfSpritePaletteTag(tag);
    if (slot != 0xFF)
        LoadPalette(colors, OBJ_PLTT_ID(slot), PLTT_SIZE_4BPP);
    return slot;
}

static struct Sprite *FuGC_CreateSprite(const struct SpriteTemplate *template, s16 x, s16 y, u8 sub, u8 pal, u8 anim)
{
    u8 spriteId;
    struct Sprite *s;

    if (pal == 0xFF)
        return NULL;
    spriteId = CreateSpriteUnchecked(template, x, y, sub);
    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++; // telt mee voor waitforvisualfinish; opruimen met DestroyAnimSprite
    s = &gSprites[spriteId];
    s->oam.paletteNum = pal;
    s->oam.priority = 1;
    StartSpriteAnim(s, anim);
    return s;
}

// ---------------------------------------------------------------------------
// Beeldregels van BG3: per tegelrij horizontaal verschoven (scheuren) en verticaal geschaald met cos(angle),
// zodat het beeld om FUGC_CENTER_Y heen op zijn kop klapt. Loopt tot AnimTask_FuGCRestore hem stopt.
// ---------------------------------------------------------------------------
static void FuGC_WriteScanlines(void)
{
    u32 *buf = (u32 *)gScanlineEffectRegBuffers[gScanlineEffect.srcBuffer];
    s32 c = FuGC_Cos(sFuGC.angle), step, src, y;

    if (c >= 0 && c < 10)
        c = 10;
    else if (c < 0 && c > -10)
        c = -10;
    step = 65536 / c;
    src = (FUGC_CENTER_Y << 8) - FUGC_CENTER_Y * step;
    for (y = 0; y < DISPLAY_HEIGHT; y++, src += step)
    {
        u16 h = gBattle_BG3_X + sFuGC.bands[y >> 3];
        u16 v = gBattle_BG3_Y + (src >> 8) - y;

        buf[y] = h | (v << 16);
    }
}

static void AnimTask_FuGCScan_Step(u8 taskId)
{
    s32 i;

    if (sFuGC.stop)
    {
        gScanlineEffect.state = 3;
        DestroyAnimVisualTask(taskId);
        return;
    }
    // elke 4 frames nieuwe scheuren: per twee tegelrijen, de helft blijft recht
    if ((++sFuGC.timer & 3) == 0)
    {
        for (i = 0; i < 20; i += 2)
        {
            s32 off = (Random() & 1) ? FuGC_Rand(sFuGC.tear) : 0;

            sFuGC.bands[i] = off;
            sFuGC.bands[i + 1] = (Random() & 1) ? off : 0;
        }
    }
    FuGC_WriteScanlines();
}

void AnimTask_FuGCScan(u8 taskId)
{
    struct ScanlineEffectParams params;

    memset(&sFuGC, 0, sizeof(sFuGC));
    memset(sFuGCTypeSprites, MAX_SPRITES, sizeof(sFuGCTypeSprites));
    if (IsContest())
    {
        sFuGC.stop = TRUE;
        DestroyAnimVisualTask(taskId);
        return;
    }
    // zo schuift bij een scheur hetzelfde beeld naar binnen
    CpuCopy16(FUGC_MAP, FUGC_MAP + 0x400, 0x800);
    params.dmaDest = &REG_BG3HOFS;
    params.dmaControl = SCANLINE_EFFECT_DMACNT_32BIT;
    params.initState = 1;
    params.unused9 = 0;
    FuGC_WriteScanlines();
    CpuCopy16(gScanlineEffectRegBuffers[gScanlineEffect.srcBuffer], gScanlineEffectRegBuffers[gScanlineEffect.srcBuffer ^ 1], DISPLAY_HEIGHT * 4);
    ScanlineEffect_SetParams(params);
    gTasks[taskId].func = AnimTask_FuGCScan_Step;
}

// arg0: scheuren gaan naar deze grootte, arg1: per hoeveel frames een stap van 1 (0 = meteen)
void AnimTask_FuGCTear(u8 taskId)
{
    s16 *d = gTasks[taskId].data;

    if (d[0] == 0)
    {
        d[0] = 1;
        d[1] = gBattleAnimArgs[0];
        d[2] = gBattleAnimArgs[1];
    }
    if (d[2] == 0)
        sFuGC.tear = d[1];
    if (sFuGC.tear == d[1])
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    if (++d[3] >= d[2])
    {
        d[3] = 0;
        sFuGC.tear += sFuGC.tear < d[1] ? 1 : -1;
    }
}

// ---------------------------------------------------------------------------
// Besmetting: stroken van twee tegels breed raken om de beurt kapot, van de gebruiker af naar buiten. In een
// strook wordt een stuk van de kolom vervangen door tegels van een andere plek; om de strook ook in het verkeerde
// palet. arg0: frames per stap. Alles op vaste tabellen, dus geordend en elke keer hetzelfde.
// ---------------------------------------------------------------------------
static const u8 sFuGCInfect[][4] = // eerste rij, aantal rijen, rijen verschoven, paletten verschoven
{
    { 2, 6, 5, 0 }, { 0, 4, 9, 1 }, { 7, 7, 3, 0 }, { 4, 5, 6, 2 }, { 0, 14, 7, 0 },
    { 9, 4, 4, 1 }, { 1, 7, 10, 0 }, { 5, 8, 2, 2 },
};

static void FuGC_CorruptStrip(u32 col, u32 k)
{
    const u8 *p = sFuGCInfect[k % ARRAY_COUNT(sFuGCInfect)];
    u32 x, y;

    for (x = col; x < col + 2 && x < 32; x++)
    {
        for (y = p[0]; y < p[0] + p[1] && y < FUGC_ROWS; y++)
        {
            u32 e = FUGC_MAP[((y + p[2]) % FUGC_ROWS) * 32 + (x + 32 - (k & 1) * 6) % 32];
            u32 pal = e >> 12;

            if (p[3] != 0 && pal >= 2 && pal <= 4)
                pal = 2 + (pal - 2 + p[3]) % 3;
            e = (e & 0xFFF) | (pal << 12);
            FUGC_MAP[y * 32 + x] = e;
            FUGC_MAP[0x400 + y * 32 + x] = e;
        }
    }
}

static u32 FuGC_AttackerCol(void)
{
    s32 x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);

    if (x < 0)
        x = 0;
    if (x > 239)
        x = 239;
    return (x >> 4) * 2; // even tegelkolom
}

// k-de strook van de gebruiker af: 0, +1, -1, +2, -2, ... ; geeft -1 als die buiten beeld valt
static s32 FuGC_StripCol(u32 k, u32 cols)
{
    s32 col = FuGC_AttackerCol() + ((k & 1) ? (s32)(k + 1) : -(s32)k);

    return (col < 0 || col >= (s32)cols) ? -1 : col;
}

void AnimTask_FuGCInfect(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    s32 col;

    if (d[0] == 0)
    {
        d[0] = 1;
        d[1] = gBattleAnimArgs[0];
        if (sFuGC.stop) // contest
            d[2] = 32;
    }
    if (++d[3] < d[1])
        return;
    d[3] = 0;
    while (d[2] < 32) // stroken buiten beeld kosten geen tijd
    {
        col = FuGC_StripCol(d[2], 30);
        d[2]++;
        if (col >= 0)
        {
            FuGC_CorruptStrip(col, d[2]);
            return;
        }
    }
    DestroyAnimVisualTask(taskId);
}

// ---------------------------------------------------------------------------
// De kapotte stad: de tegels worden in één keer overschreven (de oude kaart wijst dan naar de verkeerde tegels,
// zoals bij een echte glitch), daarna wordt de kaart strook voor strook van de gebruiker af goedgezet.
// ---------------------------------------------------------------------------
static EWRAM_DATA u16 *sFuGCMapBuffer = NULL;

static void AnimTask_FuGCCity_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    u32 n, x, y;

    for (n = 0; n < 2 && d[0] < 64; d[0]++)
    {
        s32 col = FuGC_StripCol(d[0], 32);

        if (col < 0)
            continue;
        n++;
        for (y = 0; y < 32; y++)
        {
            for (x = col; x < (u32)col + 2; x++)
            {
                FUGC_MAP[y * 32 + x] = sFuGCMapBuffer[y * 32 + x];
                FUGC_MAP[0x400 + y * 32 + x] = sFuGCMapBuffer[y * 32 + x];
            }
        }
    }
    if (d[0] >= 64)
    {
        FREE_AND_SET_NULL(sFuGCMapBuffer);
        DestroyAnimVisualTask(taskId);
    }
}

void AnimTask_FuGCCity(u8 taskId)
{
    if (sFuGC.stop)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    FuBattleBg_Stop();
    DecompressDataWithHeaderVram(sFuGCCityTiles, (void *)BG_CHAR_ADDR(2));
    LoadPalette(sFuGCCityPals, BG_PLTT_ID(2), 3 * PLTT_SIZE_4BPP);
    sFuGCMapBuffer = malloc_and_decompress(sFuGCCityMap, NULL);
    if (sFuGCMapBuffer == NULL)
    {
        DecompressDataWithHeaderVram(sFuGCCityMap, FUGC_MAP);
        CpuCopy16(FUGC_MAP, FUGC_MAP + 0x400, 0x800);
        DestroyAnimVisualTask(taskId);
        return;
    }
    gTasks[taskId].func = AnimTask_FuGCCity_Step;
}

// Negatief van de stad en (kort) van de battlers, op het moment dat het beeld op zijn kant staat
static void FuGC_InvertBg(void)
{
    u32 i;

    for (i = BG_PLTT_ID(2); i < BG_PLTT_ID(5); i++)
    {
        gPlttBufferUnfaded[i] ^= 0x7FFF;
        gPlttBufferFaded[i] = gPlttBufferUnfaded[i];
    }
}

static u32 FuGC_BattlerPals(void)
{
    u32 mask = 0;
    enum BattlerId battler;

    for (battler = 0; battler < gBattlersCount; battler++)
    {
        if (IsBattlerSpriteVisible(battler))
            mask |= 1u << (16 + battler);
    }
    return mask;
}

// ---------------------------------------------------------------------------
// De typetabel: alle 19 typeblokjes (5 + 5 + 5 + 4) verschijnen om de beurt, wachten even, klappen samen met de stad op
// hun kop, blijven zo even staan en verdwijnen om de beurt.
// arg0 frames per blokje, arg1 wachten rechtop, arg2 duur van het klappen, arg3 wachten op de kop
// ---------------------------------------------------------------------------
enum { FUGC_POP, FUGC_HOLD, FUGC_FLIP, FUGC_HOLD2, FUGC_VANISH };

static void FuGC_PlaceTypes(u8 matrix)
{
    s32 c = FuGC_Cos(sFuGC.angle), i;
    s32 a = c < 0 ? -c : c;

    if (matrix != 0xFF && a >= 16)
        SetOamMatrix(matrix, 0x100, 0, 0, 65536 / c);
    for (i = 0; i < FUGC_TYPES; i++)
    {
        struct Sprite *s;

        if (sFuGCTypeSprites[i] == MAX_SPRITES)
            continue;
        s = &gSprites[sFuGCTypeSprites[i]];
        s->y2 = ((s->y - FUGC_CENTER_Y) * (c - 256)) >> 8;
        s->invisible = a < 16;
    }
}

static void AnimTask_FuGCTypeTable_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    s32 i, t;
    struct Sprite *s;
    s32 inRow;

    d[1]++;
    switch (d[0])
    {
    case FUGC_POP:
        if (d[1] < d[4])
            return;
        d[1] = 0;
        i = d[2]++;
        inRow = min(FUGC_COLUMNS, FUGC_TYPES - i / FUGC_COLUMNS * FUGC_COLUMNS); // de laatste rij is korter: midden onder de rest
        s = FuGC_CreateSprite(&sFuGCTypeTemplate, 120 - (inRow - 1) * 17 + (i % FUGC_COLUMNS) * 34, FUGC_CENTER_Y - 27 + (i / FUGC_COLUMNS) * 18, 1,
                             d[9 + sFuGCTypePal[i]], i);
        if (s != NULL)
        {
            sFuGCTypeSprites[i] = s - gSprites;
            if (d[8] != 0xFF)
            {
                s->oam.affineMode = ST_OAM_AFFINE_NORMAL;
                s->oam.matrixNum = d[8];
            }
        }
        if (i % 4 == 0)
            PlaySE(SE_BALL_TRAY_BALL);
        if (d[2] == FUGC_TYPES)
            d[0]++;
        break;
    case FUGC_HOLD:
        if (d[1] < d[5])
            return;
        d[1] = 0;
        d[0]++;
        PlaySE(SE_M_TELEPORT);
        break;
    case FUGC_FLIP:
        // vloeiend van 0 naar 128: versnellen en afremmen
        t = (d[1] * 256) / d[6];
        if (t > 256)
            t = 256;
        t = t < 128 ? (t * t) / 128 : 256 - ((256 - t) * (256 - t)) / 128;
        sFuGC.angle = t / 2;
        if (!d[3] && sFuGC.angle >= 64)
        {
            d[3] = TRUE;
            FuGC_InvertBg();
            InvertPlttBuffer(FuGC_BattlerPals());
        }
        FuGC_PlaceTypes(d[8]);
        if (d[1] >= d[6])
        {
            d[1] = 0;
            d[0]++;
            sFuGC.tear = 14;
            UnfadePlttBuffer(FuGC_BattlerPals());
            PlaySE(SE_M_SELF_DESTRUCT);
        }
        break;
    case FUGC_HOLD2:
        if (d[1] == 8)
            sFuGC.tear = 2;
        // de klap: het geheel stuitert een paar pixels na
        for (i = 0; i < FUGC_TYPES; i++)
        {
            if (sFuGCTypeSprites[i] != MAX_SPRITES)
                gSprites[sFuGCTypeSprites[i]].x2 = d[1] < 8 ? ((d[1] & 2) ? 3 : -3) : 0;
        }
        if (d[1] < d[7])
            return;
        d[1] = 0;
        d[2] = 0;
        d[0]++;
        break;
    case FUGC_VANISH:
        if (d[2] < FUGC_TYPES)
        {
            i = d[2]++;
            if (sFuGCTypeSprites[i] != MAX_SPRITES)
            {
                s = &gSprites[sFuGCTypeSprites[i]];
                s->oam.affineMode = ST_OAM_AFFINE_OFF; // de matrix is van allemaal samen
                s->oam.matrixNum = 0;
                DestroyAnimSprite(s);
                sFuGCTypeSprites[i] = MAX_SPRITES;
            }
            return;
        }
        if (d[8] != 0xFF)
            FreeOamMatrix(d[8]);
        DestroyAnimVisualTask(taskId);
        break;
    }
}

void AnimTask_FuGCTypeTable(u8 taskId)
{
    s16 *d = gTasks[taskId].data;

    if (sFuGC.stop)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    d[4] = gBattleAnimArgs[0];
    d[5] = gBattleAnimArgs[1];
    d[6] = gBattleAnimArgs[2];
    d[7] = gBattleAnimArgs[3];
    d[8] = AllocOamMatrix(); // één matrix voor alle blokjes: ze klappen als één tabel
    if (d[8] != 0xFF)
        SetOamMatrix(d[8], 0x100, 0, 0, 0x100);
    d[9] = FuGC_LoadPal(FUGC_PAL_TYPES_A, &sFuGCTypesPals[0]);
    d[10] = FuGC_LoadPal(FUGC_PAL_TYPES_B, &sFuGCTypesPals[16]);
    d[11] = FuGC_LoadPal(FUGC_PAL_TYPES_C, &sFuGCTypesPals[32]);
    gTasks[taskId].func = AnimTask_FuGCTypeTable_Step;
}

// ---------------------------------------------------------------------------
// Losse pixelblokken die in stappen van een halve tegel van de gebruiker af springen (op een raster, niet vloeiend).
// arg0 aantal, arg1 frames ertussen
// ---------------------------------------------------------------------------
static void SpriteCB_FuGCBlock(struct Sprite *sprite)
{
    if (++sprite->data[0] % 3 == 0)
    {
        sprite->x += sprite->data[1];
        sprite->y += sprite->data[2];
        if (sprite->data[0] % 9 == 0)
            sprite->data[2] = -sprite->data[2] / 2;
        sprite->data[3]--;
    }
    if (sprite->data[3] < 3)
        sprite->invisible = sprite->data[0] & 1;
    if (sprite->data[3] <= 0 || sprite->y < 4 || sprite->y > FUGC_MAX_Y || sprite->x < 4 || sprite->x > 236)
        DestroyAnimSprite(sprite);
}

static void AnimTask_FuGCBlocks_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;
    static const s8 sDirs[][2] = { { 8, 0 }, { -8, 0 }, { 8, -4 }, { -8, -4 }, { 4, -8 }, { -4, -8 }, { 8, 4 }, { -8, 4 } };
    struct Sprite *s;

    if (++d[3] < d[1])
        return;
    d[3] = 0;
    if (d[2] >= d[0])
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    s = FuGC_CreateSprite(&sFuGCBlockTemplate, (d[4] + FuGC_Rand(2) * 8) | 4, (d[5] + FuGC_Rand(2) * 8) | 4, 2, d[6], d[2] % ARRAY_COUNT(sFuGCBlockImages));
    if (s != NULL)
    {
        s->data[1] = sDirs[d[2] % ARRAY_COUNT(sDirs)][0];
        s->data[2] = sDirs[d[2] % ARRAY_COUNT(sDirs)][1];
        s->data[3] = 6 + Random() % 5;
        s->callback = SpriteCB_FuGCBlock;
    }
    d[2]++;
}

void AnimTask_FuGCBlocks(u8 taskId)
{
    s16 *d = gTasks[taskId].data;

    d[0] = gBattleAnimArgs[0];
    d[1] = gBattleAnimArgs[1];
    d[2] = 0;
    d[4] = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    d[5] = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    d[6] = FuGC_LoadPal(FUGC_PAL_BLOCKS, sFuGCBlocksPal);
    gTasks[taskId].func = AnimTask_FuGCBlocks_Step;
}

// Flits over alle drie de achtergrondpaletten. arg0 begin-sterkte (0-16), arg1 kleur
void AnimTask_FuGCBgFlash(u8 taskId)
{
    s16 *d = gTasks[taskId].data;

    if (d[0] == 0)
    {
        d[0] = 1;
        d[1] = gBattleAnimArgs[0];
        d[2] = gBattleAnimArgs[1];
    }
    BlendPalettes(FUGC_BG_PALS, d[1], (u16)d[2]);
    if (d[1] <= 0)
        DestroyAnimVisualTask(taskId);
    else
        d[1] = max(0, d[1] - 2);
}

// ---------------------------------------------------------------------------
// Harde knip terug naar de gewone achtergrond (met de blijvende verstoring uit FuGlitch_CorruptBattleBg als
// Glitch City aan staat); de laatste scheuren doven uit en dan stopt de beeldregeltaak.
// ---------------------------------------------------------------------------
static void AnimTask_FuGCRestore_Step(u8 taskId)
{
    s16 *d = gTasks[taskId].data;

    if (++d[0] % 2 == 0)
    {
        if (sFuGC.tear > 0)
        {
            sFuGC.tear--;
            return;
        }
        sFuGC.stop = TRUE;
        DestroyAnimVisualTask(taskId);
    }
}

void AnimTask_FuGCRestore(u8 taskId)
{
    if (IsContest())
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    sFuGC.angle = 0;
    sFuGC.tear = 8;
    if (B_TERRAIN_BG_CHANGE == TRUE)
        DrawTerrainTypeBattleBackground(); // zonder terrein tekent deze de gewone achtergrond
    else
        DrawMainBattleBackground();
    CpuCopy16(FUGC_MAP, FUGC_MAP + 0x400, 0x800);
    FuGC_WriteScanlines();
    gTasks[taskId].func = AnimTask_FuGCRestore_Step;
}

// Blijvende verstoring zolang Glitch City duurt: een paar vaste blokken in de achtergrond. De ene helft toont
// tegels van een andere plek in dezelfde achtergrond, de andere helft stukken van de kapotte stad (de stadstegels
// staan achter die van de achtergrond, vanaf tegel 256) in de paletten van de achtergrond, dus in verkeerde kleuren.
// Vaste plekken, zodat het er na het tasmenu of een wissel hetzelfde uitziet.
// ---------------------------------------------------------------------------
#define FUGC_CITY_BASE 256

static const struct { u8 x, y, w, h; bool8 city; s8 sx, sy; u8 pal; } sFuGCScars[] = // sx/sy: verschuiving, of bij city de plek in de stad
{
    {  2,  1, 4, 1, FALSE,  9,  5, 0 },
    {  0,  3, 2, 4, TRUE,   0,  6, 1 },
    { 12,  0, 2, 4, FALSE,  4,  8, 0 },
    { 14,  2, 4, 2, TRUE,  12, 10, 0 },
    { 13,  6, 2, 3, FALSE, 12, -5, 1 },
    { 28,  2, 2, 5, TRUE,  28,  2, 2 },
    { 25,  1, 3, 1, FALSE, -9,  6, 1 },
    { 15,  8, 3, 1, TRUE,  12,  4, 1 },
    {  0,  9, 3, 1, FALSE, 17, -4, 2 },
    { 27, 10, 3, 2, TRUE,  10,  2, 0 },
    { 24, 12, 4, 1, FALSE, -5, -9, 1 },
};

void FuGlitch_CorruptBattleBg(void)
{
    u32 i, x, y;
    u16 *city = NULL;

    if (!(gFieldStatuses & STATUS_FIELD_GLITCH_CITY) || IsContest())
        return;
    if (B_TERRAIN_BG_CHANGE == FALSE || gFieldTimers.terrain == B_TERRAIN_NONE) // terreinachtergronden gebruiken alle tegels zelf
        city = malloc_and_decompress(sFuGCCityMap, NULL);
    if (city != NULL)
        DecompressDataWithHeaderVram(sFuGCCityTiles, (void *)(BG_CHAR_ADDR(2) + FUGC_CITY_BASE * TILE_SIZE_4BPP));
    for (i = 0; i < ARRAY_COUNT(sFuGCScars); i++)
    {
        if (sFuGCScars[i].city && city == NULL)
            continue;
        for (y = 0; y < sFuGCScars[i].h; y++)
        {
            for (x = 0; x < sFuGCScars[i].w; x++)
            {
                u32 at = (sFuGCScars[i].y + y) * 32 + sFuGCScars[i].x + x;
                u32 e, pal;

                if (sFuGCScars[i].city)
                    e = city[(sFuGCScars[i].sy + y) * 32 + sFuGCScars[i].sx + x] + FUGC_CITY_BASE;
                else
                    e = FUGC_MAP[at + sFuGCScars[i].sy * 32 + sFuGCScars[i].sx];
                pal = e >> 12;
                if (pal >= 2 && pal <= 4)
                    pal = 2 + (pal - 2 + sFuGCScars[i].pal) % 3;
                FUGC_MAP[at] = (e & 0xFFF) | (pal << 12);
            }
        }
    }
    TRY_FREE_AND_SET_NULL(city);
}
