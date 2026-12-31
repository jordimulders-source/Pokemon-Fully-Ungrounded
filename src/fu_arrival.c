#include "global.h"
#include "decompress.h"
#include "event_data.h"
#include "field_player_avatar.h"
#include "fu_arrival.h"
#include "gpu_regs.h"
#include "main.h"
#include "map_name_popup.h"
#include "overworld.h"
#include "palette.h"
#include "scanline_effect.h"
#include "sprite.h"
#include "task.h"
#include "constants/region_map_sections.h"
#include "constants/rgb.h"

// Fully Ungrounded: filmpje bij het eerste bezoek aan een grote plek (Jordi, 30 dec: variant B).
// De kaart verdwijnt achter een wolkenveeg, het filmpje komt eronder vandaan, en aan het eind andersom.
// Het filmpje draait tussen WarpIntoMap en het laden van de nieuwe kaart. Tekening: tools/concept/sfeer_rom.py.

struct CalturaFrame { u8 landY, mountainY, skyY; s16 cabinX, cabinY; u8 cabinW; };
struct CalturaCabin { u16 offset; u8 shape, size; u16 bytes; };
struct CalturaPiece { s16 x, y; u16 tile; u8 shape, size; };
struct CalturaCloud { u8 first, count; s16 x, y, drift, speed; u8 start; };
struct CalturaLetter { u8 x, y; u16 tile; u8 delay; };
struct CalturaDot { u16 pos; u8 start; u8 len:7; u8 white:1; };

#include "data/fu_arrival_caltura.h"

#define SWEEP_SPEED(n)    ((n) * 172 / 10)
#define STRIP_W           64
#define STRIP_INSIDE      8   // zoveel kolommen aan de binnenkant van de strook zijn helemaal wit
#define STRIP_TILE        64
#define TAG_STRIP         (0x5FA0 | BLEND_IMMUNE_FLAG)
#define FIRST_FRAME       5   // de wolken hebben het beeld dan net helemaal bedekt
#define PHASE2_FRAME      105 // de voorste wolken zijn weg: hun tegels maken plaats voor de letters
#define NAME_FRAME        189
#define CLOSE_FRAME       (CALTURA_FRAMES - 25)
#define NUM_SKY_CLOUDS    4
#define CABLE_POINTS      40
#define CABLE_BLANK       64  // lege rij van de kabellaag

#define LAND_MAP          27  // 27-28, 64 rijen
#define MOUNTAIN_MAP      29
#define SKY_MAP           30
#define CABLE_MAP         31

enum { ARRIVAL_NONE, ARRIVAL_SWEEP_OUT, ARRIVAL_FILM, ARRIVAL_LOADING, ARRIVAL_SWEEP_IN };

struct Film
{
    u16 cable[2][DISPLAY_HEIGHT + 1][2];
    u32 water[2][CALTURA_WATER_TILES * TILE_SIZE_4BPP / 4];
    s16 frame;
    s16 close;      // beeldjes sinds de slotveeg begon, 0 = nog niet
    u8 oamCount;
    u8 landY, mountainY;
    u8 show;        // welke helft van de dubbele buffers in beeld is
    u8 waterReady;
    u8 stripLoaded; // 0 = linkerstrook, 1 = rechterstrook
    const struct CalturaCabin *cabin;
};

static EWRAM_DATA struct Film sFilm = {0};
static EWRAM_DATA u8 sState = ARRIVAL_NONE;
static EWRAM_DATA u16 sCloudPal[16] = {0};
static EWRAM_DATA u16 sCover = 0; // venster 0; pas in de VBlank gezet, tegelijk met de sprites
static EWRAM_DATA u8 sStripSprites[DISPLAY_HEIGHT / 32] = {0};

static const u32 sStripLeft_Gfx[] = INCGFX_U32("graphics/arrival/veeg_links.bin", ".smol");
static const u32 sStripRight_Gfx[] = INCGFX_U32("graphics/arrival/veeg_rechts.bin", ".smol");
static const u32 sCaltura_BgGfx[] = INCGFX_U32("graphics/arrival/caltura_tegels.bin", ".smol");
static const u32 sCaltura_Maps[] = INCGFX_U32("graphics/arrival/caltura_kaart.bin", ".smol");
static const u32 sCaltura_Obj1[] = INCGFX_U32("graphics/arrival/caltura_obj1.bin", ".smol");
static const u32 sCaltura_Obj2[] = INCGFX_U32("graphics/arrival/caltura_obj2.bin", ".smol");
static const u32 sCaltura_CabinGfx[] = INCBIN_U32("graphics/arrival/caltura_cabine.bin");
static const u32 sCaltura_Dots[] = INCBIN_U32("graphics/arrival/caltura_water.bin");

static const struct OamData sOam_Strip =
{
    .shape = SPRITE_SHAPE(64x32),
    .size = SPRITE_SIZE(64x32),
    .priority = 0,
};

static const struct SpriteTemplate sStripTemplate =
{
    .tileTag = TAG_STRIP,
    .paletteTag = TAG_STRIP,
    .oam = &sOam_Strip,
    .callback = SpriteCallbackDummy,
};

static void CB2_LoadFilm(void);
static void CB2_Film(void);
static void VBlankCB_Film(void);
static void Task_SweepOut(u8 taskId);
static void Task_SweepIn(u8 taskId);

#define tTimer data[0]

// ---- wanneer
static bool32 HasFilm(const struct MapHeader *header)
{
    if (!header->showMapName || FlagGet(FLAG_HIDE_MAP_NAME_POPUP) || IsPlaceSeen(header->regionMapSectionId))
        return FALSE;
    return header->regionMapSectionId == MAPSEC_START_TOWN;
}

bool32 FuArrival_IsSweepingOut(void)
{
    return sState == ARRIVAL_SWEEP_OUT && FuncIsActiveTask(Task_SweepOut);
}

// de kaart wordt net geladen of komt onder de wolken vandaan: de naam stond al in het filmpje
bool32 FuArrival_IsArriving(void)
{
    return sState >= ARRIVAL_FILM;
}

// ---- kleuren van dit moment van de dag
static void TintPalettes(u32 palettes, u16 *src, u16 *dst, const struct MapHeader *header)
{
    if (MapHasNaturalLight(header->mapType))
        TimeMixPalettes(palettes, src, dst, &gTimeBlend.startBlend, &gTimeBlend.endBlend, gTimeBlend.weight);
    else
        CpuCopy16(src, dst, PLTT_SIZE);
}

static void LoadCloudPalette(const struct MapHeader *header)
{
    u16 pal[16];

    UpdateTimeOfDay(TRUE);
    CpuCopy16(sCaltura_ObjPal[0], pal, sizeof(pal));
    CpuCopy16(pal, sCloudPal, sizeof(pal));
    if (MapHasNaturalLight(header->mapType))
        TimeMixPalettes(1, pal, sCloudPal, &gTimeBlend.startBlend, &gTimeBlend.endBlend, gTimeBlend.weight);
}

// ---- de wolkenveeg over de gewone kaart: een strook wolkenrand als sprites, daarachter een venster waarin alleen de
// (witte) achtergrondkleur te zien is
static void CreateStrip(const u32 *gfx)
{
    struct CompressedSpriteSheet sheet = { gfx, STRIP_W * DISPLAY_HEIGHT / 2, TAG_STRIP };
    struct SpritePalette pal = { sCloudPal, TAG_STRIP };
    u32 i;

    memset(sStripSprites, MAX_SPRITES, sizeof(sStripSprites));
    if (LoadSpritePalette(&pal) == 0xFF)
        return; // alle paletten in gebruik: dan een rechte rand
    LoadCompressedSpriteSheet(&sheet);
    if (GetSpriteTileStartByTag(TAG_STRIP) == 0xFFFF)
        return;
    for (i = 0; i < ARRAY_COUNT(sStripSprites); i++)
    {
        sStripSprites[i] = CreateSprite(&sStripTemplate, -STRIP_W, i * 32 + 16, 0);
        if (sStripSprites[i] != MAX_SPRITES)
        {
            gSprites[sStripSprites[i]].oam.tileNum += i * 32;
            gSprites[sStripSprites[i]].invisible = TRUE;
        }
    }
}

static void MoveStrip(s32 x)
{
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sStripSprites); i++)
    {
        if (sStripSprites[i] == MAX_SPRITES)
            continue;
        gSprites[sStripSprites[i]].x = x + STRIP_W / 2;
        gSprites[sStripSprites[i]].invisible = (x <= -STRIP_W || x >= DISPLAY_WIDTH);
    }
}

static void SetCover(s32 left, s32 right)
{
    left = max(0, min(DISPLAY_WIDTH, left));
    right = max(0, min(DISPLAY_WIDTH, right));
    if (right <= left)
        left = right = DISPLAY_WIDTH;
    sCover = WIN_RANGE(left, right);
}

static void OpenFieldWindow(void)
{
    SetGpuReg(REG_OFFSET_WININ, WININ_WIN1_BG_ALL | WININ_WIN1_OBJ);
    SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG_ALL | WINOUT_WIN01_OBJ | WINOUT_WINOBJ_BG0);
}

static void RestoreFieldWindow(void) // als in InitOverworldGraphicsRegisters
{
    SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG_ALL | WININ_WIN0_OBJ | WININ_WIN1_BG_ALL | WININ_WIN1_OBJ);
    SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG0 | WINOUT_WINOBJ_BG0);
    SetGpuReg(REG_OFFSET_WIN0H, 0xFF);
    SetGpuReg(REG_OFFSET_WIN0V, 0xFF);
}

// een nieuwe fade schrijft zijn beginkleur midden in een beeld naar het scherm: geef hem dan de wolkenkleur mee
void FuArrival_TintFadeStart(void)
{
    if (sState == ARRIVAL_LOADING)
        gPlttBufferFaded[0] = sCloudPal[1];
}

// tijdens het laden zijn de tegels er eerder dan de kleuren: alles dicht tot de veeg begint
void FuArrival_CoverLoading(void)
{
    if (sState == ARRIVAL_LOADING)
        OpenFieldWindow();
}

bool32 FuArrival_StartSweepOut(void)
{
    const struct MapHeader *header = GetDestinationWarpMapHeader();

    sState = ARRIVAL_NONE;
    if (!HasFilm(header) || GetFlashLevel() != 0) // in het donker is venster 0 al bezet
        return FALSE;
    HideMapNamePopUpWindow();
    LoadCloudPalette(header);
    CreateStrip(sStripRight_Gfx);
    OpenFieldWindow();
    SetCover(0, 0);
    sState = ARRIVAL_SWEEP_OUT;
    CreateTask(Task_SweepOut, 80);
    return TRUE;
}

static void Task_SweepOut(u8 taskId)
{
    s32 x = SWEEP_SPEED(++gTasks[taskId].tTimer) - STRIP_W;

    MoveStrip(x);
    SetCover(0, x + STRIP_INSIDE);
    if (x >= DISPLAY_WIDTH)
        DestroyTask(taskId);
}

void FuArrival_StartSweepIn(void)
{
    if (sState != ARRIVAL_LOADING)
        return;
    LoadCloudPalette(&gMapHeader);
    CreateStrip(sStripLeft_Gfx);
    OpenFieldWindow();
    SetCover(0, DISPLAY_WIDTH);
    sState = ARRIVAL_SWEEP_IN;
    CreateTask(Task_SweepIn, 80);
}

static void Task_SweepIn(u8 taskId)
{
    s32 x;

    if (gTasks[taskId].tTimer == 0 && gPaletteFade.active)
        return; // de kleuren van de kaart staan nog niet goed
    x = SWEEP_SPEED(++gTasks[taskId].tTimer) - STRIP_W;
    MoveStrip(x);
    SetCover(x + STRIP_W - STRIP_INSIDE, DISPLAY_WIDTH);
    if (x >= DISPLAY_WIDTH)
    {
        u32 i;

        for (i = 0; i < ARRAY_COUNT(sStripSprites); i++)
        {
            if (sStripSprites[i] != MAX_SPRITES)
                DestroySprite(&gSprites[sStripSprites[i]]);
        }
        FreeSpriteTilesByTag(TAG_STRIP);
        FreeSpritePaletteByTag(TAG_STRIP);
        RestoreFieldWindow();
        sState = ARRIVAL_NONE;
        DestroyTask(taskId);
    }
}

// na TransferPlttBuffer: de kaart zelf laat de achtergrondkleur nergens zien
void FuArrival_FieldVBlank(void)
{
    if (sState == ARRIVAL_NONE)
        return;
    if (sState == ARRIVAL_LOADING || (sState == ARRIVAL_SWEEP_IN && !FuncIsActiveTask(Task_SweepIn)))
    {
        if (sState == ARRIVAL_LOADING)
            RestoreFieldWindow();
        sState = ARRIVAL_NONE; // de kaart kwam zonder veeg in beeld, of er kwam een ander scherm tussendoor
        return;
    }
    *(vu16 *)PLTT = sCloudPal[1];
    REG_WIN0H = sCover;
    REG_WIN0V = WIN_RANGE(0, DISPLAY_HEIGHT);
}

// ---- het filmpje zelf
bool32 FuArrival_TryPlay(void)
{
    if (sState >= ARRIVAL_FILM)
    {
        sState = ARRIVAL_LOADING;
        return FALSE;
    }
    if (!HasFilm(&gMapHeader))
    {
        sState = ARRIVAL_NONE;
        return FALSE;
    }
    sState = ARRIVAL_FILM;
    SetPlaceSeen(gMapHeader.regionMapSectionId);
    SetMainCallback1(NULL);
    SetMainCallback2(CB2_LoadFilm);
    return TRUE;
}

static void LoadStrip(u32 right)
{
    DecompressDataWithHeaderVram(right ? sStripRight_Gfx : sStripLeft_Gfx, (void *)OBJ_VRAM0 + STRIP_TILE * TILE_SIZE_4BPP);
    sFilm.stripLoaded = right;
}

static void CB2_LoadFilm(void)
{
    static const u16 sMapBuffer[] = { LAND_MAP, MOUNTAIN_MAP, SKY_MAP };
    u32 i;
    u16 *map;

    SetVBlankCallback(NULL);
    SetHBlankCallback(NULL);
    ScanlineEffect_Stop();
    ResetTasks();
    ResetSpriteData();
    ResetPaletteFade();
    LoadCloudPalette(&gMapHeader);
    memset(&sFilm, 0, sizeof(sFilm));
    sFilm.frame = FIRST_FRAME;

    // zolang alles uit staat is alleen de achtergrondkleur te zien: het wit van de wolken
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    *(vu16 *)PLTT = sCloudPal[1];
    DmaClearLarge16(3, (void *)VRAM, VRAM_SIZE, 0x1000);

    DecompressDataWithHeaderVram(sCaltura_BgGfx, (void *)VRAM);
    DecompressDataWithHeaderVram(sCaltura_Maps, (void *)BG_SCREEN_ADDR(sMapBuffer[0]));
    map = (u16 *)BG_SCREEN_ADDR(CABLE_MAP);
    map[16] = 1; // op rij 0 staat het trapje met streepjes, de rest van de laag is leeg
    DecompressDataWithHeaderVram(sCaltura_Obj1, (void *)OBJ_VRAM0 + CALTURA_OBJ1_TILE * TILE_SIZE_4BPP);
    LoadStrip(FALSE);

    CpuFill16(0, gPlttBufferUnfaded, PLTT_SIZE);
    CpuCopy16(sCaltura_BgPal, gPlttBufferUnfaded, sizeof(sCaltura_BgPal));
    CpuCopy16(sCaltura_ObjPal, &gPlttBufferUnfaded[OBJ_PLTT_ID(0)], sizeof(sCaltura_ObjPal));
    CpuCopy16(sCaltura_ObjPal[0], &gPlttBufferUnfaded[OBJ_PLTT_ID(3)], PLTT_SIZE_4BPP); // letters: altijd even helder
    CpuCopy16(gPlttBufferUnfaded, gPlttBufferFaded, PLTT_SIZE);
    TintPalettes(PALETTES_BG | (7 << 16), gPlttBufferUnfaded, gPlttBufferFaded, &gMapHeader);
    gPlttBufferFaded[0] = sCloudPal[1];

    for (i = 0; i < 2; i++)
        CpuCopy32((void *)VRAM + CALTURA_WATER_TILE * TILE_SIZE_4BPP, sFilm.water[i], sizeof(sFilm.water[i]));

    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_MOSAIC, 0);
    SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(0) | BGCNT_16COLOR | BGCNT_SCREENBASE(LAND_MAP) | BGCNT_TXT256x512);
    SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(0) | BGCNT_16COLOR | BGCNT_SCREENBASE(CABLE_MAP) | BGCNT_TXT256x256);
    SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(0) | BGCNT_16COLOR | BGCNT_SCREENBASE(MOUNTAIN_MAP) | BGCNT_TXT256x256);
    SetGpuReg(REG_OFFSET_BG3CNT, BGCNT_PRIORITY(3) | BGCNT_CHARBASE(0) | BGCNT_16COLOR | BGCNT_SCREENBASE(SKY_MAP) | BGCNT_TXT256x256);
    for (i = REG_OFFSET_BG0HOFS; i <= REG_OFFSET_BG3VOFS; i += 2)
        SetGpuReg(i, 0);
    SetGpuReg(REG_OFFSET_WININ, WININ_WIN1_BG_ALL | WININ_WIN1_OBJ);
    SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG_ALL | WINOUT_WIN01_OBJ);
    SetCover(0, DISPLAY_WIDTH);
    ResetOamRange(0, 128);
    LoadOam();
    Overworld_PlaySpecialMapMusic();
    SetMainCallback2(CB2_Film);
}

// alles 8-bits: de strepen op het water herhalen zich na 256 stappen
IWRAM_INIT ARM_FUNC NOINLINE static void DrawWaterDots(u8 *dest, u32 phase)
{
    const struct CalturaDot *dot = (const struct CalturaDot *)sCaltura_Dots;
    const struct CalturaDot *end = dot + CALTURA_WATER_DOTS;

    for (; dot < end; dot++)
    {
        if ((u8)(phase - dot->start) < dot->len)
        {
            u8 *p = &dest[dot->pos >> 1];
            u32 color = dot->white ? CALTURA_WHITE : CALTURA_LIGHT;

            if (dot->pos & 1)
                *p = (*p & 0x0F) | (color << 4);
            else
                *p = (*p & 0xF0) | color;
        }
    }
}

// de rode kabel van boven de camera naar het station; per beeldlijn schuift de laag naar de goede plek
static void BuildCable(u16 (*buf)[2], u32 landY)
{
    s32 endY = (56 << 8) + landY * 236;
    s32 topY = -30 << 8;
    s32 i, line, x0, y0, x1, y1;

    for (line = 0; line <= DISPLAY_HEIGHT; line++)
        buf[line][0] = 0, buf[line][1] = CABLE_BLANK;

    x0 = 118 << 8;
    y0 = topY;
    for (i = CABLE_POINTS - 1; i >= 0; i--)
    {
        x1 = (172 << 8) - i * (54 << 8) / CABLE_POINTS;
        y1 = endY + (topY - endY) * i / CABLE_POINTS + sCaltura_CableSag[i];
        if (y1 > y0)
        {
            s32 step = ((x1 - x0) << 8) / (y1 - y0); // zijwaarts per beeldlijn
            s32 width = max(1, min(8, (step + 128) >> 8));

            for (line = max(0, (y0 + 128) >> 8); line < min(DISPLAY_HEIGHT, (y1 + 128) >> 8); line++)
            {
                s32 x = x0 + ((((line << 8) - y0) * step) >> 8);

                buf[line][0] = 16 * 8 - ((x + 128) >> 8);
                buf[line][1] = (width - 1) - line;
            }
        }
        x0 = x1;
        y0 = y1;
    }
    for (line = 0; line <= DISPLAY_HEIGHT; line++)
    {
        if (buf[line][1] == CABLE_BLANK)
            buf[line][1] = CABLE_BLANK - (line & 63);
    }
}

static void AddOam(s32 x, s32 y, u32 tile, u32 shape, u32 size, u32 palette, u32 priority)
{
    static const u8 sSizes[3][4][2] =
    {
        { {8, 8}, {16, 16}, {32, 32}, {64, 64} },
        { {16, 8}, {32, 8}, {32, 16}, {64, 32} },
        { {8, 16}, {8, 32}, {16, 32}, {32, 64} },
    };
    struct OamData *oam;

    // wat buiten beeld valt telt niet mee: in de eerste halve seconde zijn bijna alle 128 sprites nodig
    if (x <= -sSizes[shape][size][0] || x >= DISPLAY_WIDTH || y <= -sSizes[shape][size][1] || y >= DISPLAY_HEIGHT || sFilm.oamCount >= 128)
        return;
    oam = &gMain.oamBuffer[sFilm.oamCount++];
    *(u32 *)oam = 0;
    oam->x = x;
    oam->y = y;
    oam->shape = shape;
    oam->size = size;
    oam->tileNum = tile;
    oam->paletteNum = palette;
    oam->priority = priority;
}

static void AddStrip(s32 x)
{
    u32 i;

    for (i = 0; i < DISPLAY_HEIGHT / 32; i++)
        AddOam(x, i * 32, STRIP_TILE + i * 32, SPRITE_SHAPE(64x32), SPRITE_SIZE(64x32), 0, 0);
}

static void AddCloud(const struct CalturaCloud *cloud, s32 x, s32 y, u32 priority)
{
    const struct CalturaPiece *piece = &sCaltura_Pieces[cloud->first];
    u32 i;

    for (i = 0; i < cloud->count; i++, piece++)
        AddOam(x + piece->x, y + piece->y, piece->tile, piece->shape, piece->size, 0, priority);
}

static void AddSprites(const struct CalturaFrame *data)
{
    s32 frame = sFilm.frame;
    s32 i, x;

    // vlak voor de camera
    if (frame < PHASE2_FRAME)
    {
        for (i = ARRAY_COUNT(sCaltura_Clouds) - 1; i >= NUM_SKY_CLOUDS; i--)
        {
            const struct CalturaCloud *cloud = &sCaltura_Clouds[i];
            s32 k = max(0, frame - cloud->start);

            AddCloud(cloud, cloud->x + cloud->speed * (k * 60 + k * k) / 3600 + cloud->drift * frame / (60 * 256),
                     cloud->y + k * k * 70 / 3600 - frame / 10, 0);
        }
    }
    else
    {
        for (i = 0; i < (s32)ARRAY_COUNT(sCaltura_Letters); i++)
        {
            const struct CalturaLetter *letter = &sCaltura_Letters[i];
            s32 k = frame - NAME_FRAME - letter->delay;
            u32 rise;

            if (k < 0)
                break;
            rise = sCaltura_LetterRise[min(k, (s32)ARRAY_COUNT(sCaltura_LetterRise) - 1)];
            if (rise != 255)
                AddOam(letter->x, letter->y + rise, letter->tile, SPRITE_SHAPE(32x32), SPRITE_SIZE(32x32), 3, 0);
        }
    }

    sFilm.cabin = &sCaltura_Cabins[data->cabinW - CALTURA_CABIN_MIN];
    AddOam(data->cabinX, data->cabinY, 0, sFilm.cabin->shape, sFilm.cabin->size, 1, 0);

    // de blauwe cabines boven het dal
    if (frame >= PHASE2_FRAME)
    {
        for (i = 0; i < 2; i++)
        {
            x = ((frame * 19573 / 1000 + i * (1 << 13)) & 0x3FFF) * 62 >> 14;
            AddOam(96 + x - 3, sCaltura_BlueCable[x] + data->landY, CALTURA_BLUE_TILE, SPRITE_SHAPE(8x16), SPRITE_SIZE(8x16), 2, 1);
        }
    }
    for (i = NUM_SKY_CLOUDS - 1; i >= 0; i--)
    {
        const struct CalturaCloud *cloud = &sCaltura_Clouds[i];

        AddCloud(cloud, cloud->x + cloud->drift * frame / (60 * 256), cloud->y + data->skyY, 3);
    }
}

static void EndFilm(void)
{
    SetVBlankCallback(NULL);
    DmaStop(0);
    SetGpuReg(REG_OFFSET_DISPCNT, 0); // het wit blijft staan tot de kaart er is
    ResetOamRange(0, 128);
    gMain.state = 0;
    SetMainCallback2(CB2_LoadMap);
}

static void CB2_Film(void)
{
    const struct CalturaFrame *data;
    void (*drawDots)(u8 *, u32) = DrawWaterDots;
    s32 x, opened = sFilm.frame - FIRST_FRAME;
    u32 back = sFilm.show ^ 1;

    sFilm.oamCount = 0;

    // de veeg: eerst weg van het beeld, aan het eind eroverheen
    if (sFilm.close == 0 && SWEEP_SPEED(opened) - STRIP_W >= DISPLAY_WIDTH)
    {
        if (!sFilm.stripLoaded)
            LoadStrip(TRUE); // staat nu nergens in beeld
        if (sFilm.frame >= CLOSE_FRAME || JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON))
            sFilm.close = 1;
    }
    if (sFilm.close != 0)
    {
        x = SWEEP_SPEED(sFilm.close++) - STRIP_W;
        if (x >= DISPLAY_WIDTH + SWEEP_SPEED(1))
        {
            EndFilm();
            return;
        }
        SetCover(0, x + STRIP_INSIDE);
        AddStrip(x);
    }
    else
    {
        x = SWEEP_SPEED(opened) - STRIP_W;
        SetCover(x + STRIP_W - STRIP_INSIDE, DISPLAY_WIDTH);
        AddStrip(x);
    }

    if (sFilm.frame == PHASE2_FRAME)
        DecompressDataWithHeaderVram(sCaltura_Obj2, (void *)OBJ_VRAM0 + CALTURA_OBJ2_TILE * TILE_SIZE_4BPP);

    data = &sCaltura_Frames[sFilm.frame];
    AddSprites(data);
    ResetOamRange(sFilm.oamCount, 128);
    BuildCable(sFilm.cable[back], data->landY);
    sFilm.landY = data->landY;
    sFilm.mountainY = data->mountainY;

    // het water om en om met de rest: 30 beelden per seconde is genoeg
    if (data->landY < 76 && (sFilm.frame & 1))
    {
        CpuFastCopy(sFilm.water[0], sFilm.water[1], sizeof(sFilm.water[0]));
        drawDots((u8 *)sFilm.water[1], sFilm.frame * 169 >> 8);
        sFilm.waterReady = TRUE;
    }

    sFilm.show = back;
    if (sFilm.frame < CALTURA_FRAMES)
        sFilm.frame++;
    if (gMain.vblankCallback == NULL)
    {
        SetVBlankCallback(VBlankCB_Film);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG_ALL_ON | DISPCNT_OBJ_ON | DISPCNT_WIN0_ON);
    }
}

static void VBlankCB_Film(void)
{
    const struct CalturaCabin *cabin = sFilm.cabin;

    DmaStop(0);
    if (gMain.callback2 != CB2_Film)
        return;
    LoadOam();
    DmaCopy16(3, gPlttBufferFaded, (void *)PLTT, PLTT_SIZE);
    REG_WIN0H = sCover;
    REG_WIN0V = WIN_RANGE(0, DISPLAY_HEIGHT);
    REG_BG0VOFS = -sFilm.landY;
    REG_BG2VOFS = -sFilm.mountainY;
    REG_BG1HOFS = sFilm.cable[sFilm.show][0][0];
    REG_BG1VOFS = sFilm.cable[sFilm.show][0][1];
    DmaSet(0, sFilm.cable[sFilm.show][1], &REG_BG1HOFS,
           ((DMA_ENABLE | DMA_START_HBLANK | DMA_REPEAT | DMA_SRC_INC | DMA_DEST_RELOAD | DMA_16BIT) << 16) | 2);
    DmaCopy32(3, &sCaltura_CabinGfx[cabin->offset / 4], (void *)OBJ_VRAM0, cabin->bytes);
    if (sFilm.waterReady)
    {
        DmaCopy32(3, sFilm.water[1], (void *)VRAM + CALTURA_WATER_TILE * TILE_SIZE_4BPP, sizeof(sFilm.water[1]));
        sFilm.waterReady = FALSE;
    }
}
