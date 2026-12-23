#include "global.h"
#include "battle.h"
#include "config/quickstart.h"
#include "quickstart.h"
#include "title_screen.h"
#include "sprite.h"
#include "gba/m4a_internal.h"
#include "clear_save_data_menu.h"
#include "decompress.h"
#include "event_data.h"
#include "intro.h"
#include "m4a.h"
#include "main.h"
#include "malloc.h"
#include "main_menu.h"
#include "palette.h"
#include "random.h"
#include "reset_rtc_screen.h"
#include "berry_fix_program.h"
#include "sound.h"
#include "sprite.h"
#include "task.h"
#include "scanline_effect.h"
#include "gpu_regs.h"
#include "trig.h"
#include "graphics.h"
#include "constants/rgb.h"
#include "constants/songs.h"


// Fully Ungrounded: de berg van Mamallpa als plek waar je naar kijkt. De lucht trekt door (sterren, wolken), het land staat
// stil (camera-deining: "een beetje gek", Jordi), er staat wind op de akkers en het wordt langzaam ochtend, dag, avond en nacht.
// Af en toe verschijnt Mamallpa over de berg, opent haar ogen, kijkt een paar seconden en wordt weer berg.
// Lagen: BG0 akkers, BG1 Mamallpa, BG2 berg, BG3 lucht (boven TITLE_SKY_ROWS) en verre bergen; logo, wolken, zon = sprites.
// Art en paletten: tools/grounded/titelscherm.py.

#include "data/title_screen_fu.h"

static const u32 sTitleSkyTiles[] = INCGFX_U32("graphics/title_screen/fu_sky.png", ".4bpp.smol");
static const u32 sTitleMountainTiles[] = INCGFX_U32("graphics/title_screen/fu_mountain.png", ".4bpp.smol");
static const u32 sTitleSkyMap[] = INCGFX_U32("graphics/title_screen/fu_sky_map.bin", ".smolTM");
static const u32 sTitleLandMap[] = INCGFX_U32("graphics/title_screen/fu_land_map.bin", ".smolTM");
static const u32 sTitleMountainMap[] = INCGFX_U32("graphics/title_screen/fu_mountain_map.bin", ".smolTM");
static const u32 sTitleHerMap[] = INCGFX_U32("graphics/title_screen/fu_her_map.bin", ".smolTM");
static const u32 sTitleLogoGfx[] = INCGFX_U32("graphics/title_screen/fu_logo.png", ".4bpp.smol");
static const u32 sTitleVersionGfx[] = INCGFX_U32("graphics/title_screen/fu_version.png", ".4bpp.smol");
static const u32 sTitleStartGfx[] = INCGFX_U32("graphics/title_screen/fu_start.png", ".4bpp.smol");
static const u32 sTitleCloudsGfx[] = INCGFX_U32("graphics/title_screen/fu_clouds.png", ".4bpp.smol");
static const u32 sTitleSparkGfx[] = INCGFX_U32("graphics/title_screen/fu_spark.png", ".4bpp.smol");
static const u32 sTitleShineGfx[] = INCGFX_U32("graphics/title_screen/logo_shine.png", ".4bpp.smol");
static const u32 sTitleSunGfx[] = INCGFX_U32("graphics/battle_transitions/mamallpa_sun.png", ".4bpp.smol");
static const u32 sTitleFlowerGfx[] = INCGFX_U32("graphics/battle_transitions/mamallpa_flower.png", ".4bpp.smol");
static const u32 sTitlePetalGfx[] = INCGFX_U32("graphics/battle_transitions/mamallpa_petal.png", ".4bpp.smol");

#define CLEAR_SAVE_BUTTON_COMBO (B_BUTTON | SELECT_BUTTON | DPAD_UP)
#define RESET_RTC_BUTTON_COMBO (B_BUTTON | SELECT_BUTTON | DPAD_LEFT)
#define BERRY_UPDATE_BUTTON_COMBO (B_BUTTON | SELECT_BUTTON)
#define A_B_START_SELECT (A_BUTTON | B_BUTTON | START_BUTTON | SELECT_BUTTON)

enum
{
    TAG_LOGO = 1000, TAG_VERSION, TAG_START, TAG_SHINE, TAG_CLOUDS, TAG_SPARK, TAG_SUN, TAG_FLOWER, TAG_PETAL,
};
// vaste spritepaletten; vanaf PAL_COUNT is vrij (Quickstart-tekst)
enum { PAL_LOGO, PAL_VERSION, PAL_START, PAL_SUN, PAL_CANTUTA, PAL_LILA, PAL_CLOUD, PAL_COUNT };
enum { BGPAL_SKY, BGPAL_FAR, BGPAL_MOUNTAIN, BGPAL_LAND, BGPAL_BODY, BGPAL_FACE, BGPAL_EYES };
enum { HOUR_NIGHT, HOUR_DAWN, HOUR_DAY, HOUR_DUSK };
enum { EYES_OPEN, EYES_HALF, EYES_CLOSED };

#define SB_SKY      28
#define SB_LAND     29
#define SB_MOUNTAIN 30
#define SB_HER      31

#define PHASE1_FRAMES 256   // logo onder de sterren (zelfde maat als de muziek van het origineel)
#define PHASE2_FRAMES 144   // FULLY UNGROUNDED komt op
#define RISE_FRAMES   (PHASE1_FRAMES + PHASE2_FRAMES)

// Mamallpa: beelden per stap
#define HER_APPEAR 170      // zij komt door de berg heen
#define HER_MELT   110      // de rest van de berg lost op
#define HER_SLEEP  70
#define HER_BLINK  14       // ogen half
#define HER_STARE  270
#define HER_MELTED (HER_APPEAR + HER_MELT)
#define HER_OPEN   (HER_MELTED + HER_SLEEP)
#define HER_CLOSE  (HER_OPEN + HER_BLINK + HER_STARE)
#define HER_RETURN (HER_CLOSE + HER_BLINK + HER_SLEEP)
#define HER_END    (HER_RETURN + HER_MELT + HER_APPEAR)

#define NUM_CLOUDS  5
#define NUM_SPARKS  7
#define NUM_PETALS  6

struct TitleScreen
{
    u16 lines[2][DISPLAY_HEIGHT + 1] ALIGNED(4);   // BG3HOFS per rij: [0] opbouw, [1] voor de HBlank-DMA
    u16 bgH[3], bgV[3];
    u16 time;       // beelden sinds de start, voor alles wat beweegt
    u16 day;        // plek in de dag
    u16 rise;       // 0..RISE_FRAMES: het land komt omhoog
    u16 her;        // 0 = weg
    u16 herWait;
    u8 from, to, k; // uur van de dag, k = 0..255
    u8 light;       // 0 nacht .. 255 dag
    u8 eyes;
    bool8 leaving;
    u8 dim;         // 0..255: hoe donker de achtergrond is (hoofdmenu)
    bool8 allColors; // alle paletten in één beeld
};

static EWRAM_DATA struct TitleScreen sTitle = {0};

static void MainCB2(void);
static void Task_TitleScreenPhase1(u8);
static void Task_TitleScreenPhase2(u8);
static void Task_TitleScreenPhase3(u8);
static void CB2_GoToMainMenu(void);
static void CB2_GoToClearSaveDataScreen(void);
static void CB2_GoToResetRtcScreen(void);
static void CB2_GoToBerryFixScreen(void);
static void CB2_GoToCopyrightScreen(void);

// Oplopende blend; de intro gebruikt hem voor het Game Freak-logo
const u16 gTitleScreenAlphaBlend[64] =
{
    BLDALPHA_BLEND(16, 0),
    BLDALPHA_BLEND(16, 1),
    BLDALPHA_BLEND(16, 2),
    BLDALPHA_BLEND(16, 3),
    BLDALPHA_BLEND(16, 4),
    BLDALPHA_BLEND(16, 5),
    BLDALPHA_BLEND(16, 6),
    BLDALPHA_BLEND(16, 7),
    BLDALPHA_BLEND(16, 8),
    BLDALPHA_BLEND(16, 9),
    BLDALPHA_BLEND(16, 10),
    BLDALPHA_BLEND(16, 11),
    BLDALPHA_BLEND(16, 12),
    BLDALPHA_BLEND(16, 13),
    BLDALPHA_BLEND(16, 14),
    BLDALPHA_BLEND(16, 15),
    BLDALPHA_BLEND(15, 16),
    BLDALPHA_BLEND(14, 16),
    BLDALPHA_BLEND(13, 16),
    BLDALPHA_BLEND(12, 16),
    BLDALPHA_BLEND(11, 16),
    BLDALPHA_BLEND(10, 16),
    BLDALPHA_BLEND(9, 16),
    BLDALPHA_BLEND(8, 16),
    BLDALPHA_BLEND(7, 16),
    BLDALPHA_BLEND(6, 16),
    BLDALPHA_BLEND(5, 16),
    BLDALPHA_BLEND(4, 16),
    BLDALPHA_BLEND(3, 16),
    BLDALPHA_BLEND(2, 16),
    BLDALPHA_BLEND(1, 16),
    BLDALPHA_BLEND(0, 16),
    [32 ... 63] = BLDALPHA_BLEND(0, 16)
};


#define tCounter    data[0]
#define tSkipToNext data[1]

// ---------------------------------------------------------------- sprites
static const struct OamData sOam_64x64 = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 0, .paletteNum = PAL_LOGO};
static const struct OamData sOam_64x32 = {.shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 0};
static const struct OamData sOam_16x16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 0};
static const struct OamData sOam_8x8 = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 0};

static const union AnimCmd sAnim_0[] = {ANIMCMD_FRAME(0, 1), ANIMCMD_END};
static const union AnimCmd sAnim_4[] = {ANIMCMD_FRAME(4, 1), ANIMCMD_END};
static const union AnimCmd sAnim_8[] = {ANIMCMD_FRAME(8, 1), ANIMCMD_END};
static const union AnimCmd sAnim_12[] = {ANIMCMD_FRAME(12, 1), ANIMCMD_END};
static const union AnimCmd sAnim_32[] = {ANIMCMD_FRAME(32, 1), ANIMCMD_END};
static const union AnimCmd sAnim_64[] = {ANIMCMD_FRAME(64, 1), ANIMCMD_END};
static const union AnimCmd sAnim_128[] = {ANIMCMD_FRAME(128, 1), ANIMCMD_END};
static const union AnimCmd sAnim_Petal[] =
{
    ANIMCMD_FRAME(0, 10),
    ANIMCMD_FRAME(1, 10),
    ANIMCMD_FRAME(0, 10, .hFlip = TRUE),
    ANIMCMD_FRAME(1, 10, .vFlip = TRUE),
    ANIMCMD_JUMP(0)
};
static const union AnimCmd *const sAnims_Logo[] = {sAnim_0, sAnim_64, sAnim_128};
static const union AnimCmd *const sAnims_64x32[] = {sAnim_0, sAnim_32, sAnim_64};
static const union AnimCmd *const sAnims_Flower[] = {sAnim_0, sAnim_4, sAnim_8, sAnim_12};
static const union AnimCmd *const sAnims_Petal[] = {sAnim_Petal};

#define TITLE_TEMPLATE(name, tag, oamData, animTable, cb)                                        \
static const struct SpriteTemplate name =                                                       \
{                                                                                               \
    .tileTag = tag, .paletteTag = TAG_NONE, .oam = oamData, .anims = animTable, .callback = cb,  \
}

static void SpriteCB_Start(struct Sprite *sprite);
static void SpriteCB_Shine(struct Sprite *sprite);
static void SpriteCB_Cloud(struct Sprite *sprite);
static void SpriteCB_Sun(struct Sprite *sprite);
static void SpriteCB_Flower(struct Sprite *sprite);
static void SpriteCB_Spark(struct Sprite *sprite);
static void SpriteCB_Petal(struct Sprite *sprite);

TITLE_TEMPLATE(sTemplate_Logo, TAG_LOGO, &sOam_64x64, sAnims_Logo, SpriteCallbackDummy);
TITLE_TEMPLATE(sTemplate_Version, TAG_VERSION, &sOam_64x32, sAnims_64x32, SpriteCallbackDummy);
TITLE_TEMPLATE(sTemplate_Start, TAG_START, &sOam_64x32, sAnims_64x32, SpriteCB_Start);
TITLE_TEMPLATE(sTemplate_Shine, TAG_SHINE, &sOam_64x64, sAnims_Logo, SpriteCB_Shine);
TITLE_TEMPLATE(sTemplate_Cloud, TAG_CLOUDS, &sOam_64x32, sAnims_64x32, SpriteCB_Cloud);
TITLE_TEMPLATE(sTemplate_Sun, TAG_SUN, &sOam_64x64, sAnims_Logo, SpriteCB_Sun);
TITLE_TEMPLATE(sTemplate_Flower, TAG_FLOWER, &sOam_16x16, sAnims_Flower, SpriteCB_Flower);
TITLE_TEMPLATE(sTemplate_Spark, TAG_SPARK, &sOam_8x8, sAnims_Flower, SpriteCB_Spark);
TITLE_TEMPLATE(sTemplate_Petal, TAG_PETAL, &sOam_8x8, sAnims_Petal, SpriteCB_Petal);

static const struct CompressedSpriteSheet sSheets_Title[] =
{
    {sTitleLogoGfx, 192 * TILE_SIZE_4BPP, TAG_LOGO},
    {sTitleVersionGfx, 96 * TILE_SIZE_4BPP, TAG_VERSION},
    {sTitleStartGfx, 32 * TILE_SIZE_4BPP, TAG_START},
    {sTitleShineGfx, 64 * TILE_SIZE_4BPP, TAG_SHINE},
    {sTitleCloudsGfx, 96 * TILE_SIZE_4BPP, TAG_CLOUDS},
    {sTitleSparkGfx, 16 * TILE_SIZE_4BPP, TAG_SPARK},
    {sTitleSunGfx, 64 * TILE_SIZE_4BPP, TAG_SUN},
    {sTitleFlowerGfx, 16 * TILE_SIZE_4BPP, TAG_FLOWER},
    {sTitlePetalGfx, 2 * TILE_SIZE_4BPP, TAG_PETAL},
};

// soort, y, snelheid (1/256 pixel per beeld), startplek, prioriteit: 3 = achter de berg, 2 = ervoor (maar achter Mamallpa)
static const struct { u8 kind, y, speed, x, priority; } sClouds[NUM_CLOUDS] =
{
    {0, 74, 34, 214, 3},
    {1, 30, 22, 20, 3},
    {2, 88, 28, 60, 3},
    {2, 14, 17, 170, 3},
    {1, 124, 46, 250, 2},
};

#define sIndex data[0]
#define sTimer data[1]

static u32 CreateTitleSprite(const struct SpriteTemplate *template, s32 x, s32 y, u32 subpriority, u32 palette, u32 anim, u32 index)
{
    u32 id = CreateSprite(template, x, y, subpriority);
    if (id < MAX_SPRITES)
    {
        gSprites[id].oam.paletteNum = palette;
        gSprites[id].sIndex = index;
        StartSpriteAnim(&gSprites[id], anim);
    }
    return id;
}

static void SpriteCB_Start(struct Sprite *sprite)
{
    sprite->invisible = (++sprite->sTimer & 63) >= 44;
}

// de glans loopt als venster over het logo; het venster licht op (BLDY)
static void SpriteCB_Shine(struct Sprite *sprite)
{
    if (sprite->x < DISPLAY_WIDTH + 32)
        sprite->x += sprite->sIndex;
    else
        DestroySprite(sprite);
}

static void StartShine(s32 x, u32 speed)
{
    u32 id = CreateTitleSprite(&sTemplate_Shine, x, 34, 0, PAL_START, 0, speed);
    if (id < MAX_SPRITES)
        gSprites[id].oam.objMode = ST_OAM_OBJ_WINDOW;
}

static void SpriteCB_Cloud(struct Sprite *sprite)
{
    u32 i = sprite->sIndex;
    u32 x = (sClouds[i].x * 256 + sprite->data[2] * 256 * 304 + sTitle.time * sClouds[i].speed) >> 8;
    sprite->x = (s32)(x % 304) - 32;
    sprite->y = sClouds[i].y + (sClouds[i].priority == 2 ? (u16)(-sTitle.bgV[2]) & 0xFF : 0);
    sprite->invisible = sprite->y > DISPLAY_HEIGHT + 16;
}

static void SpriteCB_Sun(struct Sprite *sprite)
{
    static const u8 sHeight[] = {[HOUR_NIGHT] = 136, [HOUR_DAWN] = 66, [HOUR_DAY] = 22, [HOUR_DUSK] = 72};
    s32 a = sHeight[sTitle.from], b = sHeight[sTitle.to];
    sprite->y = a + (b - a) * sTitle.k / 256;
    sprite->x = 120 - (s16)sTitle.bgH[2];
    sprite->invisible = sprite->y > 124;   // dan staat de berg er helemaal voor
}

static void SpriteCB_Flower(struct Sprite *sprite)
{
    u32 i = sprite->sIndex;
    s32 open = sTitle.light * 6 / 256 - (s32)(i % 3);
    s32 gust = Sin((sTitle.time / 5) & 0xFF, 2) + 1;   // vlagen wind: eerst links, dan rechts

    StartSpriteAnimIfDifferent(sprite, min(max(open, 1), 3));
    sprite->x = sTitleFlowers[i][0] - (s16)sTitle.bgH[0];
    sprite->x2 = Sin((sTitle.time * 2 - sTitleFlowers[i][0]) & 0xFF, 1 + max(gust, 0)) / 2;
    sprite->y = sTitleFlowers[i][1] - 7 + (-sTitle.bgV[0] & 0xFF);
}

// vuurvliegjes boven de akkers, alleen in het donker
static void SpriteCB_Spark(struct Sprite *sprite)
{
    u32 i = sprite->sIndex, t = sTitle.time + i * 611;
    sprite->x = 18 + i * 34 + Sin((t / 3) & 0xFF, 13) + Sin((t / 7 + i * 60) & 0xFF, 9) - (s16)sTitle.bgH[0];
    sprite->y = 138 + (i * 5) % 12 + Sin((t / 2 + 70) & 0xFF, 6);
    sprite->invisible = sTitle.light > 70 || sTitle.rise < RISE_FRAMES || Sin((t + i * 37) & 0xFF, 16) < 3;
}

// blaadjes op de wind, alleen als de bloemen open zijn
static void SpriteCB_Petal(struct Sprite *sprite)
{
    u32 i = sprite->sIndex, t = sTitle.time + i * 197, lap = t % 420;
    if (lap == 0 || sprite->sTimer == 0)
        sprite->sTimer = (sTitle.light > 110) ? 1 : 2;   // alleen aan de rand beginnen
    if (lap == 0)
        sprite->sTimer = (sTitle.light > 110) ? 1 : 2;
    sprite->x = 252 - lap * 2 / 3;
    sprite->y = 96 + (i * 23) % 44 + lap / 16 + Sin((lap * 2 + i * 50) & 0xFF, 7);
    sprite->invisible = (sprite->sTimer != 1);
}

#undef sIndex
#undef sTimer

// ---------------------------------------------------------------- licht
static const struct { u8 from, to; u16 frames; } sHours[] =
{
    {HOUR_NIGHT, HOUR_NIGHT, 300},
    {HOUR_NIGHT, HOUR_DAWN, 640},
    {HOUR_DAWN, HOUR_DAWN, 160},
    {HOUR_DAWN, HOUR_DAY, 640},
    {HOUR_DAY, HOUR_DAY, 480},
    {HOUR_DAY, HOUR_DUSK, 640},
    {HOUR_DUSK, HOUR_DUSK, 160},
    {HOUR_DUSK, HOUR_NIGHT, 640},
    {HOUR_NIGHT, HOUR_NIGHT, 300},
};

static void UpdateHour(void)
{
    static const u8 sLight[] = {[HOUR_NIGHT] = 0, [HOUR_DAWN] = 130, [HOUR_DAY] = 255, [HOUR_DUSK] = 120};
    u32 i, t = sTitle.day;

    for (i = 0; t >= sHours[i].frames; )
    {
        t -= sHours[i].frames;
        if (++i == ARRAY_COUNT(sHours))
        {
            i = 0;
            sTitle.day = t;
        }
    }
    sTitle.from = sHours[i].from;
    sTitle.to = sHours[i].to;
    sTitle.k = t * 256 / sHours[i].frames;
    sTitle.light = sLight[sTitle.from] + (sLight[sTitle.to] - sLight[sTitle.from]) * sTitle.k / 256;
}

static u32 MixColor(u32 a, u32 b, u32 k)   // k = 0..256
{
    s32 r = a & 31, g = (a >> 5) & 31, bl = (a >> 10) & 31;
    r += (((s32)(b & 31) - r) * (s32)k + 128) >> 8;
    g += (((s32)((b >> 5) & 31) - g) * (s32)k + 128) >> 8;
    bl += (((s32)((b >> 10) & 31) - bl) * (s32)k + 128) >> 8;
    return r | (g << 5) | (bl << 10);
}

static void SetColor(u32 i, u32 color)
{
    if (sTitle.dim != 0 && i / 16 != OBJ_PLTT_ID(PAL_VERSION) / 16)
        color = MixColor(color, RGB(1, 1, 4), sTitle.dim);
    gPlttBufferUnfaded[i] = color;
    if (!gPaletteFade.active)
        gPlttBufferFaded[i] = color;
}

static void UpdateColors(void)
{
    static const struct { const u16 (*pal)[16]; u16 offset; } sPals[] =
    {
        {sTitlePal_Sky, BG_PLTT_ID(BGPAL_SKY)},
        {sTitlePal_Far, BG_PLTT_ID(BGPAL_FAR)},
        {sTitlePal_Mountain, BG_PLTT_ID(BGPAL_MOUNTAIN)},
        {sTitlePal_Land, BG_PLTT_ID(BGPAL_LAND)},
        {sTitlePal_Body, BG_PLTT_ID(BGPAL_BODY)},
        {sTitlePal_Face, BG_PLTT_ID(BGPAL_FACE)},
        {sTitlePal_Eyes, BG_PLTT_ID(BGPAL_EYES)},
        {sTitlePal_Version, OBJ_PLTT_ID(PAL_VERSION)},
        {sTitlePal_Sun, OBJ_PLTT_ID(PAL_SUN)},
        {sTitlePal_Cantuta, OBJ_PLTT_ID(PAL_CANTUTA)},
        {sTitlePal_Lila, OBJ_PLTT_ID(PAL_LILA)},
        {sTitlePal_Cloud, OBJ_PLTT_ID(PAL_CLOUD)},
    };
    u32 p, i, part = sTitle.time & 3;

    // elk beeld een kwart van de paletten; in het begin alles
    for (p = 0; p < ARRAY_COUNT(sPals); p++)
    {
        if (sTitle.time > 4 && (p & 3) != part && !sTitle.allColors)
            continue;
        for (i = 1; i < 16; i++)
            SetColor(sPals[p].offset + i, MixColor(sPals[p].pal[sTitle.from][i], sPals[p].pal[sTitle.to][i], sTitle.k));
    }
    // sterren fonkelen om en om: naar de lucht op hun hoogte en terug
    if (part == 1)
    {
        for (i = 0; i < 3; i++)
        {
            u32 sky = gPlttBufferUnfaded[BG_PLTT_ID(BGPAL_SKY) + 2 + i * 2];
            u32 star = MixColor(sTitlePal_Sky[sTitle.from][13 + i], sTitlePal_Sky[sTitle.to][13 + i], sTitle.k);
            SetColor(BG_PLTT_ID(BGPAL_SKY) + 13 + i, MixColor(star, sky, 80 + Sin((sTitle.time * 2 + i * 85) & 0xFF, 80)));
        }
    }
    // de verre bergen komen op uit de lucht
    if (sTitle.rise < RISE_FRAMES)
    {
        u32 k = min(sTitle.rise, 256);
        for (i = 1; i < 9; i++)
            SetColor(BG_PLTT_ID(BGPAL_FAR) + i, MixColor(sTitlePal_Sky[HOUR_NIGHT][8], sTitlePal_Far[HOUR_NIGHT][i], k));
    }
}

// ---------------------------------------------------------------- lagen
static void UpdateLayers(void)
{
    s32 y, left = RISE_FRAMES - sTitle.rise, ease = left * left / (RISE_FRAMES * RISE_FRAMES / 256);
    u32 sky = sTitle.time / 14, far = 2;   // het land staat stil (Jordi), alleen de lucht trekt door

    sTitle.bgH[0] = 8;
    sTitle.bgH[1] = sTitle.bgH[2] = 0;
    sTitle.bgV[0] = -((ease * 44) >> 8);
    sTitle.bgV[1] = sTitle.bgV[2] = -((ease * 94) >> 8);
    for (y = 0; y < DISPLAY_HEIGHT; y++)
        sTitle.lines[0][y] = (y < TITLE_SKY_ROWS) ? -sky : far;
    sTitle.lines[0][DISPLAY_HEIGHT] = -sky;
}

static void SetEyes(u32 eyes)
{
    u32 y;
    if (sTitle.eyes == eyes)
        return;
    sTitle.eyes = eyes;
    for (y = 0; y < TITLE_EYES_H; y++)
        CpuCopy16(&sTitleEyes[eyes][y * TITLE_EYES_W], (u16 *)BG_SCREEN_ADDR(SB_HER) + (TITLE_EYES_Y + y) * 32 + TITLE_EYES_X, TITLE_EYES_W * 2);
}

static void SetHerBlend(u32 target, u32 alpha)
{
    u32 below = (target == BLDCNT_TGT1_BG1) ? BLDCNT_TGT2_BG2 : 0;
    SetGpuReg(REG_OFFSET_BLDCNT, target | BLDCNT_EFFECT_BLEND | below | BLDCNT_TGT2_BG3 | BLDCNT_TGT2_OBJ | BLDCNT_TGT2_BD);
    SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(alpha, 16 - alpha));
}

static void UpdateHer(void)
{
    u32 t, back;

    if (sTitle.her == 0)
    {
        if (sTitle.herWait != 0)
        {
            sTitle.herWait--;
            return;
        }
        SetEyes(EYES_CLOSED);
        SetHerBlend(BLDCNT_TGT1_BG1, 0);
        SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG1_ON);
    }
    t = ++sTitle.her;
    if (t >= HER_END)
    {
        ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG1_ON);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        sTitle.her = 0;
        sTitle.herWait = 1500 + Random() % 1200;
        return;
    }
    // heen en terug zijn elkaars spiegelbeeld
    back = (t < HER_RETURN) ? t : HER_END - t;
    if (back < HER_APPEAR)
    {
        SetHerBlend(BLDCNT_TGT1_BG1, back * 16 / HER_APPEAR);
    }
    else if (back < HER_MELTED)
    {
        SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG2_ON);
        SetHerBlend(BLDCNT_TGT1_BG2, 16 - (back - HER_APPEAR) * 16 / HER_MELT);
    }
    else
    {
        ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG2_ON);
    }
    if (t == HER_OPEN || t == HER_CLOSE)
        SetEyes(EYES_HALF);
    else if (t == HER_OPEN + HER_BLINK)
        SetEyes(EYES_OPEN);
    else if (t == HER_CLOSE + HER_BLINK)
        SetEyes(EYES_CLOSED);
}

static void UpdateScene(void)
{
    sTitle.time++;
    UpdateHour();
    UpdateLayers();
    UpdateColors();
}

static void StartSkyDma(void)
{
    DmaCopy16(3, sTitle.lines[0], sTitle.lines[1], sizeof(sTitle.lines[1]));
    SetGpuReg(REG_OFFSET_BG3HOFS, sTitle.lines[1][0]);
    DmaSet(0, &sTitle.lines[1][1], REG_ADDR_BG3HOFS,
           ((DMA_ENABLE | DMA_START_HBLANK | DMA_REPEAT | DMA_SRC_INC | DMA_DEST_RELOAD | DMA_16BIT) << 16) | 1);
}

static void VBlankCB(void)
{
    DmaStop(0);
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    SetGpuReg(REG_OFFSET_BG0HOFS, sTitle.bgH[0]);
    SetGpuReg(REG_OFFSET_BG0VOFS, sTitle.bgV[0]);
    SetGpuReg(REG_OFFSET_BG1HOFS, sTitle.bgH[1]);
    SetGpuReg(REG_OFFSET_BG1VOFS, sTitle.bgV[1]);
    SetGpuReg(REG_OFFSET_BG2HOFS, sTitle.bgH[2]);
    SetGpuReg(REG_OFFSET_BG2VOFS, sTitle.bgV[2]);
    if (!sTitle.leaving)
        StartSkyDma();
}

static void CreateTitleSprites(bool32 logo)
{
    u32 i, id;

    for (i = 0; logo && i < 3; i++)
        CreateTitleSprite(&sTemplate_Logo, 56 + i * 64, 32, 1, PAL_LOGO, i, 0);
    for (i = 0; i < NUM_CLOUDS; i++)
    {
        id = CreateTitleSprite(&sTemplate_Cloud, 0, 0, 10 + i, PAL_CLOUD, sClouds[i].kind, i);
        if (id < MAX_SPRITES)
            gSprites[id].oam.priority = sClouds[i].priority;
    }
    id = CreateTitleSprite(&sTemplate_Sun, 120, 136, 30, PAL_SUN, 0, 0);
    if (id < MAX_SPRITES)
        gSprites[id].oam.priority = 3;
    for (i = 0; i < ARRAY_COUNT(sTitleFlowers); i++)
        CreateTitleSprite(&sTemplate_Flower, 0, 0, 6, (i % 3 == 1) ? PAL_LILA : PAL_CANTUTA, 1, i);
    for (i = 0; i < NUM_SPARKS; i++)
        CreateTitleSprite(&sTemplate_Spark, 0, 0, 4, PAL_START, 0, i);
    for (i = 0; i < NUM_PETALS; i++)
        CreateTitleSprite(&sTemplate_Petal, 0, 0, 5, (i & 1) ? PAL_LILA : PAL_CANTUTA, 0, i);
}

static void LoadTitleSpriteGfx(void)
{
    gReservedSpritePaletteCount = PAL_COUNT;
    for (u32 i = 0; i < ARRAY_COUNT(sSheets_Title); i++)
        LoadCompressedSpriteSheet(&sSheets_Title[i]);
    LoadPalette(sTitlePal_Logo, OBJ_PLTT_ID(PAL_LOGO), PLTT_SIZE_4BPP);
    LoadPalette(sTitlePal_Start, OBJ_PLTT_ID(PAL_START), PLTT_SIZE_4BPP);
}

// ---------------------------------------------------------------- achtergrond van het hoofdmenu
// Hetzelfde uitzicht, op hetzelfde uur, gedimd. BG0 en SB_HER zijn van het menu: de akkers gaan naar BG1 en de bergtegels
// naar blok 3, zodat tegels 592 t/m 1535 vrij zijn voor het venster.
#define MOUNTAIN_TILES 178 // daarna komen de tegels van Mamallpa

void TitleBackdrop_Init(bool32 showLogo)
{
    void *tiles = AllocZeroed(GetDecompressedDataSize(sTitleMountainTiles));

    if (tiles != NULL)
    {
        DecompressDataWithHeaderWram(sTitleMountainTiles, tiles);
        DmaCopy32(3, tiles, (void *)BG_CHAR_ADDR(3), MOUNTAIN_TILES * TILE_SIZE_4BPP);
        Free(tiles);
    }
    DecompressDataWithHeaderVram(sTitleSkyTiles, (void *)BG_CHAR_ADDR(0));
    DecompressDataWithHeaderVram(sTitleSkyMap, (void *)BG_SCREEN_ADDR(SB_SKY));
    DecompressDataWithHeaderVram(sTitleLandMap, (void *)BG_SCREEN_ADDR(SB_LAND));
    DecompressDataWithHeaderVram(sTitleMountainMap, (void *)BG_SCREEN_ADDR(SB_MOUNTAIN));
    LoadTitleSpriteGfx();

    sTitle.rise = RISE_FRAMES;
    sTitle.leaving = FALSE;
    sTitle.dim = 90;
    CreateTitleSprites(showLogo);
    for (u32 i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].oam.priority == 0 && gSprites[i].template != &sTemplate_Logo)
            gSprites[i].oam.priority = 1; // bloemen en blaadjes horen bij de akkers, achter de kaart
    }
    for (u32 i = 0; showLogo && i < 3; i++)
        CreateTitleSprite(&sTemplate_Version, 56 + i * 64, 69, 0, PAL_VERSION, i, 0);
    sTitle.allColors = TRUE;
    UpdateScene();
    sTitle.allColors = FALSE;

    SetGpuReg(REG_OFFSET_BG3VOFS, 0);
    SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(SB_LAND) | BGCNT_16COLOR | BGCNT_TXT256x256);
    SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(3) | BGCNT_SCREENBASE(SB_MOUNTAIN) | BGCNT_16COLOR | BGCNT_TXT256x256);
    SetGpuReg(REG_OFFSET_BG3CNT, BGCNT_PRIORITY(3) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(SB_SKY) | BGCNT_16COLOR | BGCNT_TXT256x256);
}

void TitleBackdrop_Update(void)
{
    sTitle.day++;
    UpdateScene();
}

void TitleBackdrop_VBlank(void)
{
    DmaStop(0);
    SetGpuReg(REG_OFFSET_BG1HOFS, sTitle.bgH[0]);
    SetGpuReg(REG_OFFSET_BG1VOFS, sTitle.bgV[0]);
    SetGpuReg(REG_OFFSET_BG2HOFS, sTitle.bgH[2]);
    SetGpuReg(REG_OFFSET_BG2VOFS, sTitle.bgV[2]);
    StartSkyDma();
}

void TitleBackdrop_Stop(void)
{
    DmaStop(0);
}

void CB2_InitTitleScreen(void)
{

    if (IS_FRLG)
    {
        CB2_InitTitleScreenFrlg();
        return;
    }
    switch (gMain.state)
    {
    default:
    case 0:
        SetVBlankCallback(NULL);
        ScanlineEffect_Stop();
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDALPHA, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
        *((u16 *)PLTT) = RGB_BLACK;
        SetGpuReg(REG_OFFSET_DISPCNT, 0);
        SetGpuReg(REG_OFFSET_BG3VOFS, 0);
        DmaFill16(3, 0, (void *)VRAM, VRAM_SIZE);
        DmaFill32(3, 0, (void *)OAM, OAM_SIZE);
        DmaFill16(3, 0, (void *)(PLTT + 2), PLTT_SIZE - 2);
        ResetPaletteFade();
        gMain.state = 1;
        break;
    case 1:
        DecompressDataWithHeaderVram(sTitleSkyTiles, (void *)BG_CHAR_ADDR(0));
        DecompressDataWithHeaderVram(sTitleMountainTiles, (void *)BG_CHAR_ADDR(2));
        DecompressDataWithHeaderVram(sTitleSkyMap, (void *)BG_SCREEN_ADDR(SB_SKY));
        DecompressDataWithHeaderVram(sTitleLandMap, (void *)BG_SCREEN_ADDR(SB_LAND));
        DecompressDataWithHeaderVram(sTitleMountainMap, (void *)BG_SCREEN_ADDR(SB_MOUNTAIN));
        DecompressDataWithHeaderVram(sTitleHerMap, (void *)BG_SCREEN_ADDR(SB_HER));
        ResetTasks();
        ResetSpriteData();
        FreeAllSpritePalettes();
        LoadTitleSpriteGfx();
        gMain.state = 2;
        break;
    case 2:
        memset(&sTitle, 0, sizeof(sTitle));
        CreateTitleSprites(TRUE);
        UpdateScene();
        gTasks[CreateTask(Task_TitleScreenPhase1, 0)].tCounter = PHASE1_FRAMES;
        gMain.state = 3;
        break;
    case 3:
        BeginNormalPaletteFade(PALETTES_ALL, 1, 16, 0, RGB_BLACK);   // de opening eindigt in het donker
        SetVBlankCallback(VBlankCB);
        gMain.state = 4;
        break;
    case 4:
        SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG_ALL | WININ_WIN0_OBJ | WININ_WIN1_BG_ALL | WININ_WIN1_OBJ);
        SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG_ALL | WINOUT_WIN01_OBJ | WINOUT_WINOBJ_ALL);
        SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_OBJ | BLDCNT_EFFECT_LIGHTEN);
        SetGpuReg(REG_OFFSET_BLDY, 12);
        SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(SB_LAND) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(2) | BGCNT_SCREENBASE(SB_HER) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(2) | BGCNT_SCREENBASE(SB_MOUNTAIN) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG3CNT, BGCNT_PRIORITY(3) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(SB_SKY) | BGCNT_16COLOR | BGCNT_TXT256x256);
        EnableInterrupts(INTR_FLAG_VBLANK);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0
                                    | DISPCNT_OBJ_1D_MAP
                                    | DISPCNT_BG0_ON
                                    | DISPCNT_BG2_ON
                                    | DISPCNT_BG3_ON
                                    | DISPCNT_OBJ_ON
                                    | DISPCNT_OBJWIN_ON);
        m4aSongNumStart(MUS_FU_TITLE_CUMBIA);
        gMain.state = 5;
        break;
    case 5:
        AnimateSprites();
        BuildOamBuffer();
        if (!UpdatePaletteFade())
        {
            StartShine(0, 4);
            SetMainCallback2(MainCB2);
        }
        break;
    }
}

static void MainCB2(void)
{
    RunTasks();
    UpdateScene();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static bool32 SkipPhase(u8 taskId)
{
    if (JOY_NEW(A_B_START_SELECT))
        gTasks[taskId].tSkipToNext = TRUE;
    return gTasks[taskId].tSkipToNext;
}

// het logo onder de sterren; daaronder komt het land langzaam omhoog
static void Task_TitleScreenPhase1(u8 taskId)
{
    u32 i;

    if (!SkipPhase(taskId) && gTasks[taskId].tCounter != 0)
    {
        if (gTasks[taskId].tCounter == 176)
        {
            StartShine(0, 8);
            StartShine(-80, 8);
        }
        else if (gTasks[taskId].tCounter == 64)
        {
            StartShine(0, 4);
        }
        sTitle.rise++;
        gTasks[taskId].tCounter--;
        return;
    }
    // FULLY UNGROUNDED komt op als doorzichtige sprite
    ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_OBJWIN_ON);
    FreeSpriteTilesByTag(TAG_SHINE);
    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Shine)
            DestroySprite(&gSprites[i]);
    SetGpuReg(REG_OFFSET_BLDY, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_EFFECT_NONE | BLDCNT_TGT2_ALL);
    SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(0, 16));
    for (i = 0; i < 3; i++)
    {
        u32 id = CreateTitleSprite(&sTemplate_Version, 56 + i * 64, 69, 0, PAL_VERSION, i, 0);
        if (id < MAX_SPRITES)
            gSprites[id].oam.objMode = ST_OAM_OBJ_BLEND;
    }
    gTasks[taskId].tCounter = PHASE2_FRAMES;
    gTasks[taskId].func = Task_TitleScreenPhase2;
}

static void Task_TitleScreenPhase2(u8 taskId)
{
    u32 i;

    if (!SkipPhase(taskId) && gTasks[taskId].tCounter != 0)
    {
        u32 k = min((PHASE2_FRAMES - gTasks[taskId].tCounter) / 4, 16);
        SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(k, 16 - k));
        sTitle.rise++;
        gTasks[taskId].tCounter--;
        return;
    }
    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse)
            gSprites[i].oam.objMode = ST_OAM_OBJ_NORMAL;
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    sTitle.rise = RISE_FRAMES;
    CreateTitleSprite(&sTemplate_Start, DISPLAY_WIDTH / 2, 157, 0, PAL_START, 0, 0);
    if (QUICKSTART && QUICKSTART_HUD && !BATTLE_SIM)
        CreateQuickstartHud();
    sTitle.herWait = 720 + (Random() ^ gMain.vblankCounter1) % 900;
    gTasks[taskId].func = Task_TitleScreenPhase3;
}

static void LeaveTitleScreen(MainCallback callback, u32 color)
{
    sTitle.leaving = TRUE;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, color);
    SetMainCallback2(callback);
}

static void Task_TitleScreenPhase3(u8 taskId)
{
    if (QUICKSTART && !BATTLE_SIM && JOY_NEW(SELECT_BUTTON))
        Quickstart();

    if (JOY_NEW(A_BUTTON) || JOY_NEW(START_BUTTON))
    {
        FadeOutBGM(4);
        LeaveTitleScreen(CB2_GoToMainMenu, BATTLE_SIM ? RGB_WHITEALPHA : RGB_BLACK);
    }
    else if (JOY_HELD(CLEAR_SAVE_BUTTON_COMBO) == CLEAR_SAVE_BUTTON_COMBO)
    {
        LeaveTitleScreen(CB2_GoToClearSaveDataScreen, RGB_BLACK);
    }
    else if (JOY_HELD(RESET_RTC_BUTTON_COMBO) == RESET_RTC_BUTTON_COMBO && CanResetRTC() == TRUE)
    {
        FadeOutBGM(4);
        LeaveTitleScreen(CB2_GoToResetRtcScreen, RGB_BLACK);
    }
    else if (JOY_HELD(BERRY_UPDATE_BUTTON_COMBO) == BERRY_UPDATE_BUTTON_COMBO)
    {
        FadeOutBGM(4);
        LeaveTitleScreen(CB2_GoToBerryFixScreen, RGB_BLACK);
    }
    else
    {
        sTitle.day++;
        UpdateHer();
        // muziek afgelopen: terug naar de intro, maar niet terwijl zij er is
        if ((gMPlayInfo_BGM.status & 0xFFFF) == 0 && sTitle.her == 0)
            LeaveTitleScreen(CB2_GoToCopyrightScreen, RGB_WHITEALPHA);
    }
}

static void CB2_GoToMainMenu(void)
{
    if (!UpdatePaletteFade())
        SetMainCallback2(CB2_InitMainMenu);
}

static void CB2_GoToCopyrightScreen(void)
{
    if (!UpdatePaletteFade())
        SetMainCallback2(CB2_InitCopyrightScreenAfterTitleScreen);
}

static void CB2_GoToClearSaveDataScreen(void)
{
    if (!UpdatePaletteFade())
        SetMainCallback2(CB2_InitClearSaveDataScreen);
}

static void CB2_GoToResetRtcScreen(void)
{
    if (!UpdatePaletteFade())
        SetMainCallback2(CB2_InitResetRtcScreen);
}

static void CB2_GoToBerryFixScreen(void)
{
    if (!UpdatePaletteFade())
    {
        m4aMPlayAllStop();
        SetMainCallback2(CB2_InitBerryFixProgram);
    }
}
