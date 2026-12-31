#include "global.h"
#include "decompress.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "fu_nachtrit.h"
#include "gpu_regs.h"
#include "m4a.h"
#include "main.h"
#include "malloc.h"
#include "overworld.h"
#include "palette.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "task.h"
#include "constants/event_object_movement.h"
#include "constants/songs.h"
#include "constants/species.h"

// Fully Ungrounded: de nachtrit (Jordi, 31 dec: "Maak de nachtrit"). Wachten op het perron, dan Hexpress met zijn sleep
// Wagogogons door de nacht, een tunnel in. A, B of START slaat hem over. Tekening: tools/grounded/nachtrit.py.
// Alles volgt uit de tijd. In een script: fadescreen FADE_TO_BLACK; special FuNightRide_Start; waitstate.

struct NightPiece { s16 x, y; u16 tile; u8 pal, shape, size; };
struct NightSpark { s16 x, y; u8 start, speed, drift, rise; };

#include "data/fu_nachtrit.h"

#define PLATFORM_FRAMES 312
#define ENTER           102   // de trein komt in beeld
#define RAMP            69    // zolang duurt het tot het landschap op snelheid is
#define SPEED           8     // pixels per beeldje
#define TUNNEL          498
#define INSIDE          543
#define FACE_ONLY       603
#define RIDE_FRAMES     720
#define SKIP_FRAMES     16

#define RAIL_Y          134
#define WAGONS          3
#define WAGON_GAP       116
#define TRACK2_ROW      40    // het spoor op snelheid staat in de kaart zoveel rijen lager

#define TILE_WAG        HEX_TILES
#define TILE_LIGHT      (TILE_WAG + WAGONS * WAG_TILES)
#define TILE_CAP        TILE_LIGHT
#define TILE_MID        (TILE_LIGHT + 32)
#define TILE_RAIL       (TILE_LIGHT + 64)
#define TILE_RAIL_TIP   (TILE_LIGHT + 72)
#define TILE_SPARK      (TILE_LIGHT + 80)
#define PAL_LIGHT       TRAIN_PALS
#define PAL_TUNNEL      15

enum { UPLOAD_NONE, UPLOAD_ROCK, UPLOAD_INSIDE };

struct NightRide
{
    u16 lines[2][DISPLAY_HEIGHT][6];    // BG1, BG2 en BG3, telkens HOFS en VOFS
    ALIGNED(4) u16 rockMap[0x800];
    ALIGNED(4) u16 tunnelMap[0x800];
    u32 tunnelGfx[0x200];
    u16 playerPal[16];
    s16 time;
    s16 skip;
    s16 fade;                           // 0-32, wat er nu in het palet staat
    u16 bg0Hofs;
    u16 bg1Vofs;
    u16 blend;
    u8 playerPalNum;
    u8 page;
    u8 upload;
    u8 oam;
    bool8 riding;
    bool8 ready;
};

static EWRAM_DATA struct NightRide *sNight = NULL;

static const u32 sPerron_Gfx[] = INCGFX_U32("graphics/nachtrit/perron_tegels.bin", ".smol");
static const u32 sPerron_Maps[] = INCGFX_U32("graphics/nachtrit/perron_kaart.bin", ".smol");
static const u32 sLand_Gfx[] = INCGFX_U32("graphics/nachtrit/land_tegels.bin", ".smol");
static const u32 sLand_Maps[] = INCGFX_U32("graphics/nachtrit/land_kaart.bin", ".smol");
static const u32 sRock_Map[] = INCGFX_U32("graphics/nachtrit/rots_kaart.bin", ".smol");
static const u32 sTunnel_Gfx[] = INCGFX_U32("graphics/nachtrit/tunnel_tegels.bin", ".smol");
static const u32 sTunnel_Map[] = INCGFX_U32("graphics/nachtrit/tunnel_kaart.bin", ".smol");
static const u32 sLight_Gfx[] = INCBIN_U32("graphics/nachtrit/licht.bin");
static const u32 sHex_Gfx[] = INCBIN_U32("graphics/nachtrit/hex.bin");   // vier beelden achter elkaar
static const u32 sWag_Gfx[] = INCBIN_U32("graphics/nachtrit/wag.bin");

// wanneer de lamp anders brandt; tussendoor brandt hij gewoon
static const struct { u8 from, to, light; } sLamp[] =
{
    {90, 94, 11}, {102, 106, 6}, {138, 142, 6}, {145, 150, 14}, {157, 161, 0}, {166, 168, 22}, {174, 255, 0},
};

static void CB2_NightRide(void);

// 0-256 in, 0-256 uit, begint en eindigt zacht
static s32 Smooth(s32 t, s32 length)
{
    s32 u = t <= 0 ? 0 : t >= length ? 256 : t * 256 / length;
    return (u * u * (768 - 2 * u)) >> 16;
}

static u32 Scale(u32 color, u32 k)
{
    return ((((color & 0x7C1F) * k) >> 5) & 0x7C1F) | ((((color & 0x03E0) * k) >> 5) & 0x03E0);
}

static void ScalePalette(const u16 *src, u32 dest, u32 count, u32 k)
{
    u32 i;
    for (i = 0; i < count; i++)
        gPlttBufferFaded[dest + i] = Scale(src[i], k);
}

static void VBlankCB_NightRide(void)
{
    struct NightRide *n = sNight;

    DmaStop(0);
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    if (n == NULL)
        return;

    if (n->riding)
    {
        // de beelden van de trein wisselen; elk beeldje hooguit één stuk, dan past het in de VBlank
        u32 t = n->time, step = t >> 3;
        if ((t & 3) == 0)
            DmaCopy32(3, (const u8 *)sHex_Gfx + ((t >> 2) & 3) * HEX_TILES * TILE_SIZE_4BPP, OBJ_VRAM0, HEX_TILES * TILE_SIZE_4BPP);
        else if ((t & 7) <= WAGONS)
            DmaCopy32(3, (const u8 *)sWag_Gfx + ((step + (t & 7)) & 3) * WAG_TILES * TILE_SIZE_4BPP, OBJ_VRAM0 + (TILE_WAG + ((t & 7) - 1) * WAG_TILES) * TILE_SIZE_4BPP, WAG_TILES * TILE_SIZE_4BPP);
    }
    if (n->upload == UPLOAD_ROCK)
    {
        DmaCopy32(3, n->rockMap, BG_SCREEN_ADDR(24), sizeof(n->rockMap));
    }
    else if (n->upload == UPLOAD_INSIDE)
    {
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_1D_MAP | DISPCNT_BG0_ON | DISPCNT_OBJ_ON);
        SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(3) | BGCNT_CHARBASE(0) | BGCNT_16COLOR | BGCNT_SCREENBASE(24) | BGCNT_TXT512x256);
        DmaCopy32(3, n->tunnelMap, BG_SCREEN_ADDR(24), sizeof(n->tunnelMap));
        DmaCopy32(3, n->tunnelGfx, VRAM, sizeof(n->tunnelGfx));
    }
    n->upload = UPLOAD_NONE;
    REG_BG0HOFS = n->bg0Hofs;
    REG_BLDALPHA = n->blend;
    if (n->riding)
    {
        const u16 *line = n->lines[n->page][0];
        REG_BG1HOFS = line[0], REG_BG1VOFS = line[1];
        REG_BG2HOFS = line[2], REG_BG2VOFS = line[3];
        REG_BG3HOFS = line[4], REG_BG3VOFS = line[5];
        DmaSet(0, line + 6, &REG_BG1HOFS, ((DMA_ENABLE | DMA_START_HBLANK | DMA_REPEAT | DMA_SRC_INC | DMA_DEST_RELOAD | DMA_32BIT) << 16) | 3);
    }
    else
    {
        REG_BG1VOFS = n->bg1Vofs;
    }
}

// ---- het perron
static void LoadPlatform(void)
{
    u32 id;

    DecompressDataWithHeaderVram(sPerron_Gfx, (void *)VRAM);
    DecompressDataWithHeaderVram(sPerron_Maps, (void *)BG_SCREEN_ADDR(28));
    SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(0) | BGCNT_16COLOR | BGCNT_SCREENBASE(29) | BGCNT_TXT512x256);
    SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(0) | BGCNT_16COLOR | BGCNT_SCREENBASE(28) | BGCNT_TXT256x256);
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG0 | BLDCNT_EFFECT_BLEND | BLDCNT_TGT2_BG1 | BLDCNT_TGT2_OBJ | BLDCNT_TGT2_BD);

    id = CreateObjectGraphicsSprite(GetPlayerAvatarGraphicsIdByStateId(PLAYER_AVATAR_STATE_NORMAL), SpriteCallbackDummy, PLAYER_X + 8, PLAYER_Y + 16, 0);
    if (id != MAX_SPRITES)
    {
        gSprites[id].oam.priority = 1;
        StartSpriteAnim(&gSprites[id], ANIM_STD_FACE_NORTH);
        sNight->playerPalNum = gSprites[id].oam.paletteNum;
        CpuCopy16(&gPlttBufferUnfaded[OBJ_PLTT_ID(sNight->playerPalNum)], sNight->playerPal, PLTT_SIZE_4BPP);
    }
    CpuFill16(0, gPlttBufferFaded, PLTT_SIZE);
    sNight->bg0Hofs = -DISPLAY_WIDTH;
    sNight->blend = BLDALPHA_BLEND(16, 16);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_1D_MAP | DISPCNT_BG0_ON | DISPCNT_BG1_ON | DISPCNT_OBJ_ON);
}

static void PlatformFrame(s32 t, s32 fade)
{
    struct NightRide *n = sNight;
    s32 lamp = 32, i, j;

    for (i = 0; i < ARRAY_COUNT(sLamp); i++)
    {
        if (t >= sLamp[i].from && (t < sLamp[i].to || sLamp[i].to == 255))
        {
            lamp = sLamp[i].light;
            if (t == sLamp[i].from)
                PlaySE(SE_SWITCH);
        }
    }
    if (t < 24)
        fade = fade * t / 24;
    if (t > 285)
        fade = fade * max(0, 306 - t) / 21;

    for (i = 0; i < PERRON_PALS; i++)
    {
        for (j = 1; j < 16; j++)
        {
            u32 on = sPerron_On[i][j], off = sPerron_Off[i][j];
            gPlttBufferFaded[BG_PLTT_ID(i) + j] = Scale(Scale(on, lamp) + Scale(off, 32 - lamp), fade);
        }
    }
    ScalePalette(sPerron_Glow[0], BG_PLTT_ID(15), 16, fade);
    for (i = 1; i < 16; i++)
    {
        // zijn plek ligt voor twee derde in het licht van de lamp
        s32 z = lamp * 2 / 3;
        u32 c = n->playerPal[i];
        u32 r = (c & 31) * (10 * 32 + 22 * z) >> 10, g = ((c >> 5) & 31) * (9 * 32 + 19 * z) >> 10, b = (c >> 10) * (16 * 32 + 5 * z) >> 10;
        gPlttBufferFaded[OBJ_PLTT_ID(n->playerPalNum) + i] = Scale(r | (g << 5) | (b << 10), fade);
    }

    // het groene licht komt van rechts, net als de trein, en kruipt over de rails; de grond begint te trillen
    n->bg0Hofs = -DISPLAY_WIDTH + (252 * Smooth(t - 198, 78) >> 8);
    n->blend = BLDALPHA_BLEND((t / 5) & 1 ? 16 : 13, 16);
    n->bg1Vofs = t > 216 && ((t >> 1) & 3) == 0;
    if (t == 200)
        PlaySE(SE_TRUCK_MOVE);
}

// ---- de rit
static s32 Distance(s32 t)
{
    s32 u = t - ENTER;
    return u <= 0 ? 0 : u < RAMP ? SPEED * u * u / (2 * RAMP) : SPEED * RAMP / 2 + SPEED * (u - RAMP);
}

static s32 TrainX(s32 t)
{
    if (t < ENTER + RAMP)
        return 4 + SPEED * RAMP / 2 - (SPEED * (t - ENTER) - Distance(t));
    return 4 - (226 * (Smooth(t - 264, 54) - Smooth(t - 384, 54)) >> 8);
}

static void LoadLand(void)
{
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    ResetSpriteData();
    DecompressDataWithHeaderVram(sLand_Gfx, (void *)VRAM);
    DecompressDataWithHeaderVram(sLand_Maps, (void *)BG_SCREEN_ADDR(24));
    DecompressDataWithHeaderWram(sRock_Map, sNight->rockMap);
    DecompressDataWithHeaderWram(sTunnel_Map, sNight->tunnelMap);
    DecompressDataWithHeaderWram(sTunnel_Gfx, sNight->tunnelGfx);
    CpuCopy32(sLight_Gfx, (void *)OBJ_VRAM0 + TILE_LIGHT * TILE_SIZE_4BPP, sizeof(sLight_Gfx));
    CpuFill16(0, gPlttBufferFaded, PLTT_SIZE);
    SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(1) | BGCNT_16COLOR | BGCNT_SCREENBASE(24) | BGCNT_TXT512x256);
    SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(0) | BGCNT_16COLOR | BGCNT_SCREENBASE(26) | BGCNT_TXT512x256);
    SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(1) | BGCNT_16COLOR | BGCNT_SCREENBASE(28) | BGCNT_TXT512x256);
    SetGpuReg(REG_OFFSET_BG3CNT, BGCNT_PRIORITY(3) | BGCNT_CHARBASE(0) | BGCNT_16COLOR | BGCNT_SCREENBASE(30) | BGCNT_TXT512x256);
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT2_ALL);
    sNight->fade = -1;
}

static void AddSprite(s32 x, s32 y, u32 shape, u32 size, u32 tile, u32 pal, bool32 flip, bool32 blend)
{
    struct OamData *oam;

    if (x >= DISPLAY_WIDTH || x <= -64 || y >= DISPLAY_HEIGHT || y <= -64 || sNight->oam >= 128)
        return;
    oam = &gMain.oamBuffer[sNight->oam++];
    *oam = gDummyOamData;
    oam->affineMode = ST_OAM_AFFINE_OFF;
    oam->x = x;
    oam->y = y;
    oam->shape = shape;
    oam->size = size;
    oam->tileNum = tile;
    oam->paletteNum = pal;
    oam->priority = 1;
    oam->matrixNum = flip ? ST_OAM_HFLIP : 0;
    oam->objMode = blend ? ST_OAM_OBJ_BLEND : ST_OAM_OBJ_NORMAL;
}

static void AddPieces(const struct NightPiece *piece, u32 count, s32 x, s32 y, u32 tile)
{
    for (; count != 0; count--, piece++)
        AddSprite(x + piece->x, y + piece->y, piece->shape, piece->size, tile + piece->tile, piece->pal, FALSE, FALSE);
}

static void AddSparks(s32 t, s32 trainX)
{
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sSparks); i++)
    {
        const struct NightSpark *s = &sSparks[i];
        s32 phase = (s->start + (s->speed * t >> 4)) & 0xFF;
        s32 x = trainX + s->x + (phase * s->drift >> 8);
        s32 y = s->y - (phase * s->rise >> 8);
        s32 color = phase < 90 ? 0 : phase < 180 ? 1 : 2;
        bool32 large = phase < 102 && (i & 1);
        if (x > -8)
            AddSprite(x - 3, y - 3, SPRITE_SHAPE(8x8), SPRITE_SIZE(8x8), TILE_SPARK + color * 2 + (large ? 0 : 1), PAL_LIGHT, FALSE, FALSE);
    }
}

static s32 Bump(s32 distance, s32 k)
{
    return distance > 300 && ((distance + k * 40) & 127) < 18;   // elke las in de rails geeft een tikje
}

static void DrawTrain(s32 t, s32 s, bool32 inside)
{
    s32 x = TrainX(t), i;

    sNight->oam = 0;
    if (t > ENTER - 6 && t < FACE_ONLY)
        AddSparks(t, x);
    if (t > ENTER - 6)
    {
        AddPieces(sHex_Pieces, ARRAY_COUNT(sHex_Pieces), x, RAIL_Y - 125 - Bump(s, 0), 0);
        for (i = 0; i < WAGONS; i++)
            AddPieces(sWag_Pieces, ARRAY_COUNT(sWag_Pieces), x + 216 + WAGON_GAP * i, RAIL_Y - 94 - Bump(s, i + 1), TILE_WAG + i * WAG_TILES);
    }
    if (!inside)
    {
        // het licht loopt over de rails voor hem uit
        s32 tip = min(DISPLAY_WIDTH - (Smooth(t - 42, 78) * 60 >> 8), x - 26);
        if (tip > -64)
        {
            AddSprite(tip, 124, SPRITE_SHAPE(32x16), SPRITE_SIZE(32x16), TILE_RAIL_TIP, PAL_LIGHT, FALSE, FALSE);
            for (i = tip + 32; i < x + 32 && i < DISPLAY_WIDTH; i += 32)
                AddSprite(i, 124, SPRITE_SHAPE(32x16), SPRITE_SIZE(32x16), TILE_RAIL, PAL_LIGHT, FALSE, FALSE);
        }
        // de gloed onder de trein
        AddSprite(x + 4, 124, SPRITE_SHAPE(64x32), SPRITE_SIZE(64x32), TILE_CAP, PAL_LIGHT, FALSE, TRUE);
        AddSprite(x + 68, 124, SPRITE_SHAPE(64x32), SPRITE_SIZE(64x32), TILE_MID, PAL_LIGHT, FALSE, TRUE);
        AddSprite(x + 168, 124, SPRITE_SHAPE(64x32), SPRITE_SIZE(64x32), TILE_CAP, PAL_LIGHT, TRUE, TRUE);
        AddSprite(x + 132, 124, SPRITE_SHAPE(64x32), SPRITE_SIZE(64x32), TILE_MID, PAL_LIGHT, FALSE, TRUE);
        for (i = 0; i < WAGONS; i++)
        {
            AddSprite(x + 218 + WAGON_GAP * i, 124, SPRITE_SHAPE(64x32), SPRITE_SIZE(64x32), TILE_CAP, PAL_LIGHT, FALSE, TRUE);
            AddSprite(x + 270 + WAGON_GAP * i, 124, SPRITE_SHAPE(64x32), SPRITE_SIZE(64x32), TILE_CAP, PAL_LIGHT, TRUE, TRUE);
        }
    }
    for (i = sNight->oam; i < 128; i++)
        gMain.oamBuffer[i] = gDummyOamData;
}

// elke strook van het land schuift met zijn eigen snelheid langs
static void DrawLand(s32 t, s32 s)
{
    static const struct { u8 until, speed; } sGround[] = {{95, 31}, {100, 41}, {107, 54}, {115, 69}, {124, 84}};
    u16 (*line)[6] = sNight->lines[sNight->page ^ 1];
    s32 y, strip = 0;
    s32 clouds = -((s * 3 >> 8) + t / 20), pines = -(s * 31 >> 8), trees = -(s * 87 >> 8), hills = -(s * 9 >> 8), ground = -(s * 31 >> 8);
    bool32 fast = s > 60;

    for (y = 0; y < DISPLAY_HEIGHT; y++, line++)
    {
        (*line)[0] = trees;
        (*line)[1] = 0;
        (*line)[2] = y < 66 ? clouds : pines;
        (*line)[3] = 0;
        (*line)[5] = 0;
        if (y < 42)
            (*line)[4] = 0;
        else if (y < 90)
            (*line)[4] = hills;
        else if (y < 124)
        {
            if (y == sGround[strip].until)
                ground = -(s * sGround[++strip].speed >> 8);
            (*line)[4] = ground;
        }
        else
        {
            (*line)[4] = -s;
            (*line)[5] = fast ? TRACK2_ROW : 0;
        }
    }
    sNight->page ^= 1;
}

static void RidePalettes(s32 t, s32 fade, bool32 inside)
{
    u32 i, j;

    if (t < 36)
        fade = fade * Smooth(t, 36) >> 8;
    if (!inside)
    {
        if (fade == sNight->fade)
            return;
        sNight->fade = fade;
        ScalePalette(sLand_Pal[0], BG_PLTT_ID(0), LAND_PALS * 16, fade);
        ScalePalette(sTrain_Pal[0], OBJ_PLTT_ID(0), TRAIN_PALS * 16, fade);
        ScalePalette(sLight_Pal[0], OBJ_PLTT_ID(PAL_LIGHT), 16, fade);
        return;
    }
    else
    {
        // in de tunnel geeft alleen het vuur licht; aan het eind blijven oog en grijns over
        s32 on = Smooth(t - INSIDE, 21), rest = 256 - Smooth(t - FACE_ONLY, 30), face = 256 - Smooth(t - 657, 7);
        rest = (fade * on >> 8) * rest >> 8;
        face = (fade * on >> 8) * face >> 8;
        CpuFill16(0, gPlttBufferFaded, BG_PLTT_SIZE);
        ScalePalette(sTunnel_Pal[0], BG_PLTT_ID(PAL_TUNNEL), 16, rest);
        ScalePalette(sLight_Pal[0], OBJ_PLTT_ID(PAL_LIGHT), 16, rest);
        for (i = 0; i < TRAIN_PALS; i++)
        {
            for (j = 1; j < 16; j++)
            {
                u32 k = (sTrain_Face[i] >> j) & 1 ? face : (sTrain_Glows[i] >> j) & 1 ? rest : 0;
                gPlttBufferFaded[OBJ_PLTT_ID(i) + j] = Scale(sTrain_Pal[i][j], k);
            }
        }
    }
}

static void RideFrame(s32 t, s32 fade)
{
    struct NightRide *n = sNight;
    s32 s = Distance(t);
    bool32 inside = t >= INSIDE;
    u32 i;

    if (t < TUNNEL)
        n->bg0Hofs = -(s * 3 >> 1);
    else if (!inside)
        n->bg0Hofs = 272 - SPEED * (t - TUNNEL);
    else
        n->bg0Hofs = -s;
    if (t == TUNNEL)
    {
        n->upload = UPLOAD_ROCK;
    }
    else if (t == TUNNEL + 31)
    {
        // het open stuk is rechts uit beeld; het komt links terug als donkere rots
        for (i = 0; i < 0x800; i++)
        {
            u32 x = (i & 31) + (i >= 0x400 ? 32 : 0);
            if (x >= 34)
                n->rockMap[i] = ROCK_DARK;
        }
        n->upload = UPLOAD_ROCK;
    }
    else if (t == INSIDE)
    {
        n->upload = UPLOAD_INSIDE;
    }
    if (!inside)
        DrawLand(t, s);
    DrawTrain(t, s, inside);
    RidePalettes(t, fade, inside);
    n->blend = BLDALPHA_BLEND((t / 5) % 3 == 0 ? 13 : 16, 16);

    if (t == ENTER - 4)
        PlayCry_Normal(SPECIES_HEXPRESS, 0);
}

// ---- begin en eind
// het rommelen van de trein: ver weg op het perron, vol als hij langskomt, weg in de tunnel (256 = gewoon)
static void Rumble(bool32 riding, s32 t, s32 fade)
{
    s32 volume;

    if (!riding)
        volume = t < 200 ? 256 : 70 * Smooth(t - 200, 100) >> 8;
    else if (t < TUNNEL)
        volume = 50 + (130 * Smooth(t - ENTER + 40, 90) >> 8);
    else
        volume = (180 - (80 * Smooth(t - TUNNEL, 45) >> 8)) * (256 - Smooth(t - FACE_ONLY, 80)) >> 8;
    m4aMPlayVolumeControl(&gMPlayInfo_SE1, TRACKS_ALL, volume * fade / 32);
}

static void EndNightRide(void)
{
    SetVBlankCallback(NULL);
    DmaStop(0);
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    ResetSpriteData();
    FreeAllSpritePalettes();
    CpuFill16(0, gPlttBufferFaded, PLTT_SIZE);
    CpuFill16(0, gPlttBufferUnfaded, PLTT_SIZE);
    m4aMPlayStop(&gMPlayInfo_SE1);
    m4aMPlayVolumeControl(&gMPlayInfo_SE1, TRACKS_ALL, 256);
    ResetMapMusic();   // anders denkt de kaart dat zijn muziek nog loopt
    TRY_FREE_AND_SET_NULL(sNight);
    SetMainCallback2(gMain.savedCallback);
}

static void CB2_NightRide(void)
{
    struct NightRide *n = sNight;
    s32 fade = 32;

    if (n->skip == 0 && JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON))
        n->skip = 1;
    if (n->skip != 0)
    {
        fade = 32 - 32 * n->skip / SKIP_FRAMES;
        if (n->skip++ > SKIP_FRAMES)
        {
            EndNightRide();
            return;
        }
    }
    if (!n->riding)
    {
        if (n->time == PLATFORM_FRAMES)
        {
            SetVBlankCallback(NULL);
            LoadLand();
            n->riding = TRUE;
            n->time = 0;
            RideFrame(0, fade);
            SetVBlankCallback(VBlankCB_NightRide);
            VBlankIntrWait();
            SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_1D_MAP | DISPCNT_BG_ALL_ON | DISPCNT_OBJ_ON);
            return;
        }
        PlatformFrame(n->time, fade);
        AnimateSprites();
        BuildOamBuffer();
    }
    else
    {
        if (n->time >= RIDE_FRAMES)
        {
            EndNightRide();
            return;
        }
        RideFrame(n->time, fade);
    }
    Rumble(n->riding, n->time, fade);
    n->time++;
}

void CB2_InitNightRide(void)
{
    u32 i;

    SetVBlankCallback(NULL);
    SetHBlankCallback(NULL);
    ScanlineEffect_Stop();
    DmaStop(0);
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    ResetTasks();
    ResetPaletteFade();
    ResetSpriteData();
    FreeAllSpritePalettes();
    CleanupOverworldWindowsAndTilemaps();
    DmaClearLarge16(3, (void *)VRAM, VRAM_SIZE, 0x1000);
    CpuFill16(0, gPlttBufferUnfaded, PLTT_SIZE);
    CpuFill16(0, gPlttBufferFaded, PLTT_SIZE);
    for (i = REG_OFFSET_BG0HOFS; i <= REG_OFFSET_BG3VOFS; i += 2)
        SetGpuReg(i, 0);
    SetGpuReg(REG_OFFSET_MOSAIC, 0);
    sNight = AllocZeroed(sizeof(*sNight));
    if (sNight == NULL)
    {
        SetMainCallback2(gMain.savedCallback);
        return;
    }
    FadeOutBGM(4);
    LoadPlatform();
    SetVBlankCallback(VBlankCB_NightRide);
    EnableInterrupts(INTR_FLAG_VBLANK);
    SetMainCallback2(CB2_NightRide);
}

void FuNightRide_Start(void)
{
    gMain.savedCallback = CB2_ReturnToFieldContinueScriptPlayMapMusic;
    SetMainCallback2(CB2_InitNightRide);
}
