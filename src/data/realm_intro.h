// Fully Ungrounded: de gevechtsintro's van het Realm Trio (B_TRANSITION_KUNTURAY / _PUMAKAY / _YAKURAY). Ingevoegd in
// src/battle_transition.c, na mamallpa_intro.h. Eén motor, drie werelden. Vier maten van hun thema (MUS_FU_VS_TRIO_D,
// 160 bpm): sikuri-roep, de lange kreet op tel 6-8, bombo op 0, 9, 12 en 14; op tel 16 zet de band in en begint het gevecht.
//   Kunturay  zijn schaduw glijdt over de kaart; boven de wolken schiet ze over de wolkenzee naar de zon; rook, dan vuur
//   Pumakay   op elke dreun verliest de kaart kleur; in de kale mijn slaat zijn onzichtbare stap na stap groen uit de grond,
//             zigzag naar de camera toe, tot het bos terug is; dan valt zijn schaduw over de bomen
//   Yakuray   het water stijgt over de kaart; de camera zakt langs de rotsen; blauwe vlammen gaan een voor een aan en hun
//             licht werpt zijn schaduw in de poort
// Slot (tel 14-16), bij alle drie: het beeld met zijn schaduw als bitmap (mode 4) en een extreme inzoom, het donker in.
// Bewust zonder Pokémon-sprites (Jordi, 22 dec: "de sprites überhaupt moeten eruit"): schaduwen = omtrek van het model.
// Tijd = echte VBlanks sinds de start (Tapu_Elapsed). Art en paletten: tools/grounded/realm_intro.py.

struct RealmBlock { s8 x, y; u8 w, h; };
#include "realm_intro_pal.h"

static const u32 sRealm_KunSkyTiles[] = INCGFX_U32("graphics/battle_transitions/realm_kun_sky.png", ".4bpp.smol");
static const u32 sRealm_KunSeaTiles[] = INCGFX_U32("graphics/battle_transitions/realm_kun_sea.png", ".4bpp.smol");
static const u32 sRealm_KunSmokeTiles[] = INCGFX_U32("graphics/battle_transitions/realm_kun_smoke.png", ".4bpp.smol");
static const u32 sRealm_KunShadowTiles[] = INCGFX_U32("graphics/battle_transitions/realm_kun_shadow.png", ".4bpp.smol");
static const u32 sRealm_KunSkyMap[] = INCGFX_U32("graphics/battle_transitions/realm_kun_sky_map.bin", ".smolTM");
static const u32 sRealm_KunSeaMap[] = INCGFX_U32("graphics/battle_transitions/realm_kun_sea_map.bin", ".smolTM");
static const u32 sRealm_KunSmokeMap[] = INCGFX_U32("graphics/battle_transitions/realm_kun_smoke_map.bin", ".smolTM");
static const u32 sRealm_KunFrontMap[] = INCGFX_U32("graphics/battle_transitions/realm_kun_front_map.bin", ".smolTM");
static const u32 sRealm_KunShadowMap[] = INCGFX_U32("graphics/battle_transitions/realm_kun_shadow_map.bin", ".smolTM");
static const u32 sRealm_PumSkyTiles[] = INCGFX_U32("graphics/battle_transitions/realm_pum_sky.png", ".4bpp.smol");
static const u32 sRealm_PumMineTiles[] = INCGFX_U32("graphics/battle_transitions/realm_pum_mine.png", ".4bpp.smol");
static const u32 sRealm_PumForestTiles[] = INCGFX_U32("graphics/battle_transitions/realm_pum_forest.png", ".4bpp.smol");
static const u32 sRealm_PumFrontTiles[] = INCGFX_U32("graphics/battle_transitions/realm_pum_front.png", ".4bpp.smol");
static const u32 sRealm_PumSkyMap[] = INCGFX_U32("graphics/battle_transitions/realm_pum_sky_map.bin", ".smolTM");
static const u32 sRealm_PumMineMap[] = INCGFX_U32("graphics/battle_transitions/realm_pum_mine_map.bin", ".smolTM");
static const u32 sRealm_PumForestMap[] = INCGFX_U32("graphics/battle_transitions/realm_pum_forest_map.bin", ".smolTM");
static const u32 sRealm_PumFrontMap[] = INCGFX_U32("graphics/battle_transitions/realm_pum_front_map.bin", ".smolTM");
static const u32 sRealm_YakDeepTiles[] = INCGFX_U32("graphics/battle_transitions/realm_yak_deep.png", ".4bpp.smol");
static const u32 sRealm_YakWallTiles[] = INCGFX_U32("graphics/battle_transitions/realm_yak_wall.png", ".4bpp.smol");
static const u32 sRealm_YakFloorTiles[] = INCGFX_U32("graphics/battle_transitions/realm_yak_floor.png", ".4bpp.smol");
static const u32 sRealm_YakWaterTiles[] = INCGFX_U32("graphics/battle_transitions/realm_yak_water.png", ".4bpp.smol");
static const u32 sRealm_YakDeepMap[] = INCGFX_U32("graphics/battle_transitions/realm_yak_deep_map.bin", ".smolTM");
static const u32 sRealm_YakWallMap[] = INCGFX_U32("graphics/battle_transitions/realm_yak_wall_map.bin", ".smolTM");
static const u32 sRealm_YakFloorMap[] = INCGFX_U32("graphics/battle_transitions/realm_yak_floor_map.bin", ".smolTM");
static const u32 sRealm_YakWaterMap[] = INCGFX_U32("graphics/battle_transitions/realm_yak_water_map.bin", ".smolTM");
static const u32 sRealm_SilKunFlatGfx[] = INCGFX_U32("graphics/battle_transitions/realm_sil_kunflat.png", ".4bpp.smol");
static const u32 sRealm_SilKunUpGfx[] = INCGFX_U32("graphics/battle_transitions/realm_sil_kunup.png", ".4bpp.smol");
static const u32 sRealm_SilPumakayGfx[] = INCGFX_U32("graphics/battle_transitions/realm_sil_pumakay.png", ".4bpp.smol");
static const u32 sRealm_SilYakurayGfx[] = INCGFX_U32("graphics/battle_transitions/realm_sil_yakuray.png", ".4bpp.smol");
static const u32 sRealm_FlameGfx[] = INCGFX_U32("graphics/battle_transitions/realm_flame.png", ".4bpp.smol");
static const u32 sRealm_StillKunturay[] = INCGFX_U32("graphics/battle_transitions/realm_kunturay_still.png", ".8bpp.smol");
static const u32 sRealm_StillPumakay[] = INCGFX_U32("graphics/battle_transitions/realm_pumakay_still.png", ".8bpp.smol");
static const u32 sRealm_StillYakuray[] = INCGFX_U32("graphics/battle_transitions/realm_yakuray_still.png", ".8bpp.smol");
static const u32 sRealm_EmberGfx[] = INCGFX_U32("graphics/battle_transitions/realm_ember.png", ".4bpp");
static const u32 sRealm_LeafGfx[] = INCGFX_U32("graphics/battle_transitions/realm_leaf.png", ".4bpp");
static const u32 sRealm_BubbleGfx[] = INCGFX_U32("graphics/battle_transitions/realm_bubble.png", ".4bpp");
static const u32 sRealm_SoulGfx[] = INCGFX_U32("graphics/battle_transitions/realm_soul.png", ".4bpp");

#define RI_BEAT(n)     (((n) * 5734) >> 8)   // 160 bpm bij 59,73 beelden per seconde
#define RI_LOAD        (RI_BEAT(3) + 4)      // kaart helemaal wit of zwart: laden
#define RI_START       RI_BEAT(4)            // de wereld in beeld
#define RI_END         (RI_BEAT(16) + 2)
#define RI_PARTS       20
#define RI_STILL_SIZE  (DISPLAY_WIDTH * DISPLAY_HEIGHT)
#define RI_BLOCKS      17
#define RI_FLAMES      8
#define RI_ZOOM        RI_BEAT(14)           // vanaf hier het slotbeeld
#define RI_OBJPAL_SIL   10
#define RI_OBJPAL_PART  11
#define RI_OBJPAL_FLAME 12
#define RI_TILE_SIL    0                     // schaduw(en)
#define RI_TILE_FLAME  512                   // 8 standen van 32 tiles
#define RI_TILE_PART   960
#define RI_TILE_SOUL   976

enum { RI_KUNTURAY, RI_PUMAKAY, RI_YAKURAY };
enum { RI_LINES_NONE, RI_LINES_WINDOW, RI_LINES_WAVE };   // venster = WIN0H + WIN1H per lijn; golf = BG1-3 per lijn

struct RealmArt
{
    const u32 *tiles[4];      // charblock 0-3 (NULL = geen)
    const u32 *maps[4];       // BG3, BG2, BG1, BG0
    u8 charBase[4];
    const u16 (*pals[4])[16]; // BG-palet 0-3, standen
    const u16 *partPal;
    const u32 *still;         // slotbeeld, 240x160 bitmap
    const u16 *stillPal;
    u8 zoomX, zoomY;          // punt waar de camera op inzoomt
};

static const struct RealmArt sRealmArt[] =
{
    [RI_KUNTURAY] =
    {
        .tiles = {sRealm_KunSkyTiles, sRealm_KunSeaTiles, sRealm_KunSmokeTiles, NULL},
        .maps = {sRealm_KunSkyMap, sRealm_KunSeaMap, sRealm_KunSmokeMap, sRealm_KunFrontMap}, .charBase = {0, 1, 2, 2},
        .pals = {sRealmPal_KunSky, sRealmPal_KunSea, sRealmPal_KunSmoke, sRealmPal_KunFront},
        .partPal = sRealmPal_Ember[0], .still = sRealm_StillKunturay, .stillPal = sRealmStillPal_kunturay, .zoomX = 126, .zoomY = 92,
    },
    [RI_PUMAKAY] =
    {
        .tiles = {sRealm_PumSkyTiles, sRealm_PumMineTiles, sRealm_PumForestTiles, sRealm_PumFrontTiles},
        .maps = {sRealm_PumSkyMap, sRealm_PumMineMap, sRealm_PumForestMap, sRealm_PumFrontMap}, .charBase = {0, 1, 2, 3},
        .pals = {sRealmPal_PumSky, sRealmPal_PumMine, sRealmPal_PumForest, sRealmPal_PumFront},
        .partPal = sRealmPal_Leaf[0], .still = sRealm_StillPumakay, .stillPal = sRealmStillPal_pumakay, .zoomX = 122, .zoomY = 82,
    },
    [RI_YAKURAY] =
    {
        .tiles = {sRealm_YakDeepTiles, sRealm_YakWallTiles, NULL, sRealm_YakFloorTiles},
        .maps = {sRealm_YakDeepMap, sRealm_YakWallMap, NULL, sRealm_YakFloorMap}, .charBase = {0, 1, 2, 3},
        .pals = {sRealmPal_YakDeep, sRealmPal_YakWall, NULL, sRealmPal_YakFloor},
        .partPal = sRealmPal_Soul[0], .still = sRealm_StillYakuray, .stillPal = sRealmStillPal_yakuray, .zoomX = 119, .zoomY = 100,
    },
};

struct RealmIntro
{
    u16 lines[2][(DISPLAY_HEIGHT + 1) * 6] ALIGNED(4);   // [0] opbouw, [1] wat de HBlank-DMA leest
    u16 field[PLTT_SIZE / 2];                            // kleuren van de kaart bij de start
    s16 fieldY2[MAX_SPRITES];
    s16 hofs[4], vofs[4];                                // BG0-3
    s16 camX, camY;
    s32 last;
    u16 bldcnt, bldalpha, win0v, winin, winout;
    u8 bldy, lineMode, who, loadStep;
    bool8 window, bg1, bg0, zoomed;
    s16 affine[4];
    s32 affineX, affineY;
    u8 *still;                                           // uitgepakt slotbeeld (heap)
    u8 parts[RI_PARTS], blocks[RI_BLOCKS], flames[RI_FLAMES];
};

static EWRAM_DATA struct RealmIntro *sRI = NULL;

static void VBlankCB_Realm(void)
{
    struct RealmIntro *ri = sRI;
    u32 i;

    DmaStop(0);
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    if (ri == NULL)
        return;
    if (ri->zoomed)
    {
        SetGpuReg(REG_OFFSET_BLDCNT, ri->bldcnt);
        SetGpuReg(REG_OFFSET_BLDY, ri->bldy);
        SetGpuReg(REG_OFFSET_BG2PA, ri->affine[0]);
        SetGpuReg(REG_OFFSET_BG2PB, ri->affine[1]);
        SetGpuReg(REG_OFFSET_BG2PC, ri->affine[2]);
        SetGpuReg(REG_OFFSET_BG2PD, ri->affine[3]);
        REG_BG2X = ri->affineX;
        REG_BG2Y = ri->affineY;
        return;
    }
    for (i = 0; i < 4; i++)
    {
        SetGpuReg(REG_OFFSET_BG0HOFS + i * 4, ri->hofs[i]);
        SetGpuReg(REG_OFFSET_BG0VOFS + i * 4, ri->vofs[i]);
    }
    SetGpuReg(REG_OFFSET_BLDCNT, ri->bldcnt);
    SetGpuReg(REG_OFFSET_BLDALPHA, ri->bldalpha);
    SetGpuReg(REG_OFFSET_BLDY, ri->bldy);
    SetGpuReg(REG_OFFSET_WIN0V, ri->win0v);
    SetGpuReg(REG_OFFSET_WIN1V, ri->win0v);
    SetGpuReg(REG_OFFSET_WININ, ri->winin);
    SetGpuReg(REG_OFFSET_WINOUT, ri->winout);
    ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON | DISPCNT_WIN1_ON | DISPCNT_OBJWIN_ON | DISPCNT_BG1_ON | DISPCNT_BG0_ON);
    SetGpuRegBits(REG_OFFSET_DISPCNT, (ri->window ? DISPCNT_WIN0_ON : 0) | (ri->lineMode == RI_LINES_WINDOW ? DISPCNT_WIN1_ON : 0)
                                    | (ri->bg1 ? DISPCNT_BG1_ON : 0) | (ri->bg0 ? DISPCNT_BG0_ON : 0));
    if (ri->lineMode != RI_LINES_NONE)
    {
        u32 n = (ri->lineMode == RI_LINES_WINDOW) ? 2 : 6;
        u32 offset = (ri->lineMode == RI_LINES_WINDOW) ? REG_OFFSET_WIN0H : REG_OFFSET_BG1HOFS;
        DmaCopy16(3, ri->lines[0], ri->lines[1], DISPLAY_HEIGHT * n * 2);
        for (i = 0; i < n; i++)
            SetGpuReg(offset + i * 2, ri->lines[1][i]);
        DmaSet(0, &ri->lines[1][n], REG_ADDR_DISPCNT + offset,
               n | ((DMA_SRC_INC | DMA_DEST_RELOAD | DMA_REPEAT | DMA_16BIT | DMA_START_HBLANK | DMA_ENABLE) << 16));
    }
}

// ---------------- hulpjes
// 0-256, lineair van tel (in achtsten) a tot b
static s32 Realm_Ramp(s32 t, s32 from, s32 to)
{
    if (t <= from)
        return 0;
    if (t >= to)
        return 256;
    return (t - from) * 256 / (to - from);
}

static s32 Realm_Ease(s32 t, s32 from, s32 to)
{
    s32 k = 256 - Realm_Ramp(t, from, to);
    return 256 - ((k * k) >> 8);
}

static s32 Realm_Lerp(s32 a, s32 b, s32 k)
{
    return a + (((b - a) * k) >> 8);
}

// klap op een tel: meteen op 256, daarna uitdovend
static s32 Realm_Hit(s32 t, s32 beat, s32 decay)
{
    s32 age = t - RI_BEAT(beat);
    if (age < 0 || age >= decay)
        return 0;
    return 256 - age * 256 / decay;
}

// BG-palet n: van stand a naar b (k 0-16), daarna naar kleur `to` (m 0-16)
static void Realm_BgPal(u32 n, u32 a, u32 b, s32 k, u16 to, s32 m)
{
    const u16 (*pal)[16] = sRealmArt[sRI->who].pals[n];
    u32 i;
    for (i = 1; i < 16; i++)
        gPlttBufferFaded[n * 16 + i] = Tapu_Blend(Tapu_Blend(pal[a][i], pal[b][i], k), to, m);
}

static void Realm_Shake(s32 t, s32 beat, s32 power, s32 *shake)
{
    static const s8 sThud[] = {4, 6, 4, 1, -3, -4, -2, 0, 2, 2, 1, 0};
    s32 age = t - RI_BEAT(beat);
    if (age >= 0 && age < (s32)ARRAY_COUNT(sThud))
        *shake += sThud[age] * power / 4;
}

// ---------------- sprites
static const struct OamData sOam_Realm = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};
static const struct SpriteFrameImage sRealm_NoImage[] = {{NULL, 0}};
static const struct SpriteTemplate sTemplate_Realm =
{
    .tileTag = TAG_NONE, .paletteTag = TAG_NONE, .oam = &sOam_Realm, .anims = gDummySpriteAnimTable, .images = sRealm_NoImage,
    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};

static u8 Realm_Sprite(u32 shape, u32 size, u32 tile, u32 palette, u32 priority, u32 subpriority)
{
    u8 id = CreateSprite(&sTemplate_Realm, 0, 0, subpriority);
    struct Sprite *sprite;
    if (id == MAX_SPRITES)
        return id;
    sprite = &gSprites[id];
    sprite->oam.shape = shape;
    sprite->oam.size = size;
    sprite->oam.tileNum = tile;
    sprite->oam.paletteNum = palette;
    sprite->oam.priority = priority;
    sprite->animBeginning = FALSE;
    sprite->animPaused = TRUE;
    sprite->invisible = TRUE;
    CalcCenterToCornerVec(sprite, shape, size, ST_OAM_AFFINE_OFF);
    return id;
}

#define RI_FLAT ARRAY_COUNT(sRealmBlocks_KunFlat)   // Kunturay: eerst de platte schaduw, dan de rechtopstaande

// een schaduw: donkere, doorschijnende sprites in de vorm van het model
static void Realm_CreateShadow(const struct RealmBlock *blocks, u32 count, u32 first, u32 tile, u32 priority)
{
    u32 i;
    for (i = 0; i < count; i++)
    {
        u32 w = blocks[i].w, h = blocks[i].h;
        u32 shape = (w == h) ? ST_OAM_SQUARE : (w > h) ? ST_OAM_H_RECTANGLE : ST_OAM_V_RECTANGLE;
        u8 id = Realm_Sprite(shape, (max(w, h) == 64) ? 3 : 2, tile, RI_OBJPAL_SIL, priority, 20);
        sRI->blocks[first + i] = id;
        tile += w * h / 64;
        if (id == MAX_SPRITES)
            continue;
        gSprites[id].oam.objMode = ST_OAM_OBJ_BLEND;
        gSprites[id].data[0] = blocks[i].x;
        gSprites[id].data[1] = blocks[i].y;
    }
}

static void Realm_CreateSprites(void)
{
    u32 i;

    for (i = 0; i < RI_PARTS; i++)
    {
        if (sRI->who == RI_YAKURAY && i < RI_PARTS / 2)
            sRI->parts[i] = Realm_Sprite(SPRITE_SHAPE(16x16), SPRITE_SIZE(16x16), RI_TILE_SOUL, RI_OBJPAL_PART, 1, 10);
        else
            sRI->parts[i] = Realm_Sprite(SPRITE_SHAPE(8x8), SPRITE_SIZE(8x8), RI_TILE_PART, RI_OBJPAL_PART, 1, 10);
    }
    memset(sRI->blocks, MAX_SPRITES, sizeof(sRI->blocks));
    memset(sRI->flames, MAX_SPRITES, sizeof(sRI->flames));
    if (sRI->who == RI_KUNTURAY)
    {
        Realm_CreateShadow(sRealmBlocks_KunFlat, ARRAY_COUNT(sRealmBlocks_KunFlat), 0, RI_TILE_SIL, 1);
        Realm_CreateShadow(sRealmBlocks_KunUp, ARRAY_COUNT(sRealmBlocks_KunUp), RI_FLAT, RI_TILE_SIL + 288, 1);
    }
    else if (sRI->who == RI_PUMAKAY)
    {
        Realm_CreateShadow(sRealmBlocks_Pumakay, ARRAY_COUNT(sRealmBlocks_Pumakay), 0, RI_TILE_SIL, 1);
    }
    else
    {
        Realm_CreateShadow(sRealmBlocks_Yakuray, ARRAY_COUNT(sRealmBlocks_Yakuray), 0, RI_TILE_SIL, 3);
        for (i = 0; i < RI_FLAMES; i++)
            sRI->flames[i] = Realm_Sprite(SPRITE_SHAPE(32x64), SPRITE_SIZE(32x64), RI_TILE_FLAME, RI_OBJPAL_FLAME, 1, 12);
    }
}

static void Realm_PlaceSprite(u8 id, s32 x, s32 y, bool32 show)
{
    if (id == MAX_SPRITES)
        return;
    gSprites[id].x = x;
    gSprites[id].y = y;
    gSprites[id].invisible = !show || x < -64 || x > DISPLAY_WIDTH + 64 || y < -60 || y > DISPLAY_HEIGHT + 63;
}

// schaduw met midden (cx, cy), zoom 256 = ware grootte (nooit groter)
static void Realm_PlaceShadow(u32 first, u32 count, s32 cx, s32 cy, s32 zoom, bool32 show)
{
    u32 i, matrix = (first != 0);
    if (show)
        SetOamMatrix(matrix, 65536 / zoom, 0, 0, 65536 / zoom);
    for (i = first; i < first + count; i++)
    {
        struct Sprite *sprite;
        if (sRI->blocks[i] == MAX_SPRITES)
            continue;
        sprite = &gSprites[sRI->blocks[i]];
        sprite->oam.affineMode = show ? ST_OAM_AFFINE_NORMAL : ST_OAM_AFFINE_OFF;
        sprite->oam.matrixNum = show ? matrix : 0;
        // delen (niet schuiven): rondt naar het midden af, dus nooit een naad tussen twee blokken
        Realm_PlaceSprite(sRI->blocks[i], cx + sprite->data[0] * zoom / 256, cy + sprite->data[1] * zoom / 256, show);
    }
}

// hoe donker de schaduw is: 0-16
static void Realm_ShadowDepth(s32 k)
{
    sRI->bldalpha = BLDALPHA_BLEND(k, 16 - k);
}

static void Realm_PartFrame(u8 id, u32 tile)
{
    if (id != MAX_SPRITES)
        gSprites[id].oam.tileNum = tile;
}

// ---------------- de kaart (tel 0-3)
static void Realm_FieldScene(s32 t)
{
    struct RealmIntro *ri = sRI;
    s32 shake = 0, k = 0, i, water = 0;
    u16 to = RGB_BLACK;
    bool32 grey = FALSE;

    if (ri->who == RI_KUNTURAY)
    {
        // zijn schaduw glijdt schuin over de kaart; daarna valt alles weg in licht
        s32 p = Realm_Ramp(t, RI_BEAT(0) + 6, RI_BEAT(2) + 16);
        ri->vofs[0] = -Realm_Lerp(170, -84, p);
        ri->hofs[0] = Realm_Lerp(-16, 16, p);
        k = Realm_Ramp(t, RI_BEAT(1) + 8, RI_BEAT(3) + 2) >> 4;
        to = RGB(31, 31, 28);
    }
    else if (ri->who == RI_PUMAKAY)
    {
        // elke dreun haalt kleur weg
        for (i = 0; i < 3; i++)
        {
            Realm_Shake(t, i, 3 + i, &shake);
            k += Realm_Ease(t, RI_BEAT(i), RI_BEAT(i) + 10) / 3;
        }
        k = min((k + 2) >> 4, 16);
        grey = TRUE;
        i = Realm_Ramp(t, RI_BEAT(2) + 4, RI_BEAT(3) + 2);
        ri->bldy = i >> 4;
    }
    else
    {
        // het water stijgt; eronder golft de kaart en wordt ze blauw
        water = Realm_Lerp(168, -14, Realm_Ramp(t, 4, RI_BEAT(2) + 14));
        water += (Sin((t * 5) & 0xFF, 5) * Realm_Ramp(t, 4, 20)) >> 8;
        ri->win0v = WIN_RANGE(min(max(water, 0), DISPLAY_HEIGHT), DISPLAY_HEIGHT);
        ri->vofs[0] = -water;
        ri->hofs[0] = t;
        k = Realm_Ramp(t, RI_BEAT(1), RI_BEAT(3) + 2) >> 4;
        to = RGB(0, 1, 5);
        for (i = 0; i < DISPLAY_HEIGHT; i++)
        {
            u16 *line = &ri->lines[0][i * 6];
            s32 x = ri->camX, y = ri->camY;
            if (i > water + 12)
                x += Sin((i * 5 + t * 6) & 0xFF, 1 + min((i - water) / 24, 4));
            line[0] = line[2] = line[4] = x;
            line[1] = line[3] = line[5] = y;
        }
    }
    for (i = 1; i < 4; i++)
    {
        ri->hofs[i] = ri->camX;
        ri->vofs[i] = ri->camY + shake;
    }
    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse)
            gSprites[i].y2 = ri->fieldY2[i] - shake;
    if (k != ri->last)
    {
        for (i = 0; i < PLTT_SIZE / 2; i++)
        {
            u16 c = ri->field[i];
            if (i >= 15 * 16 && i < 16 * 16)   // palet 15 = onze laag over de kaart
                continue;
            if (grey)
            {
                u32 l = ((c & 31) * 5 + ((c >> 5) & 31) * 9 + ((c >> 10) & 31) * 2) >> 4;
                gPlttBufferFaded[i] = Tapu_Blend(c, RGB(l, l, l), k);
            }
            else
            {
                gPlttBufferFaded[i] = Tapu_Blend(c, to, k);
            }
        }
        if (ri->who == RI_KUNTURAY)
            gPlttBufferFaded[15 * 16 + 1] = Tapu_Blend(RGB(3, 2, 6), to, k);
        if (ri->who == RI_YAKURAY)
        {
            gPlttBufferFaded[15 * 16 + 1] = Tapu_Blend(RGB(28, 31, 31), to, k);
            gPlttBufferFaded[15 * 16 + 2] = Tapu_Blend(RGB(14, 25, 28), to, k);
            gPlttBufferFaded[15 * 16 + 3] = Tapu_Blend(RGB(3, 11, 19), to, k);
        }
        ri->last = k;
    }
}

static void Realm_FieldInit(void)
{
    struct RealmIntro *ri = sRI;
    u16 *tilemap, *tileset;

    ri->camX = sTransitionData->cameraX;
    ri->camY = sTransitionData->cameraY;
    ri->bg1 = TRUE;
    ri->bg0 = TRUE;
    ri->win0v = WIN_RANGE(0, DISPLAY_HEIGHT);
    ri->last = -1;
    if (ri->who == RI_PUMAKAY)
    {
        ri->bldcnt = BLDCNT_TGT1_ALL | BLDCNT_EFFECT_DARKEN;
        return;
    }
    GetBg0TilesDst(&tilemap, &tileset);
    ri->vofs[0] = (ri->who == RI_KUNTURAY) ? -170 : 0;
    ri->bldcnt = BLDCNT_TGT1_BG0 | BLDCNT_EFFECT_BLEND | BLDCNT_TGT2_ALL;
    if (ri->who == RI_KUNTURAY)
    {
        ri->bldalpha = BLDALPHA_BLEND(8, 9);
        DecompressDataWithHeaderVram(sRealm_KunShadowTiles, tileset);
        DecompressDataWithHeaderVram(sRealm_KunShadowMap, tilemap);
    }
    else
    {
        ri->bldalpha = BLDALPHA_BLEND(9, 8);
        ri->window = TRUE;
        ri->lineMode = RI_LINES_WAVE;
        ri->win0v = WIN_RANGE(DISPLAY_HEIGHT, DISPLAY_HEIGHT);
        ri->winin = WININ_WIN0_ALL;
        ri->winout = WINOUT_WIN01_BG1 | WINOUT_WIN01_BG2 | WINOUT_WIN01_BG3 | WINOUT_WIN01_OBJ;
        SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(0, DISPLAY_WIDTH));
        DecompressDataWithHeaderVram(sRealm_YakWaterTiles, tileset);
        DecompressDataWithHeaderVram(sRealm_YakWaterMap, tilemap);
    }
}

// ---------------- laden, stap voor stap onder een effen beeld
static bool32 Realm_Load(void)
{
    struct RealmIntro *ri = sRI;
    const struct RealmArt *art = &sRealmArt[ri->who];
    u32 i = ri->loadStep++;

    if (i == 0)
    {
        CpuFill16((ri->who == RI_KUNTURAY) ? RGB(31, 31, 28) : (ri->who == RI_PUMAKAY) ? RGB_BLACK : RGB(0, 1, 5), gPlttBufferFaded, PLTT_SIZE);
        // alle kaartsprites weg (alle OBJ-ruimte voor ons); ObjectEvent blijft ongemoeid, na het gevecht staat iedereen er weer
        ResetSpriteData();
        ri->lineMode = RI_LINES_NONE;
        ri->window = FALSE;
        ri->bldcnt = 0;
        ri->bldy = 0;
        ri->bg0 = ri->bg1 = FALSE;
    }
    else if (i <= 4)
    {
        if (art->tiles[i - 1] != NULL)
            DecompressDataWithHeaderVram(art->tiles[i - 1], (void *)BG_CHAR_ADDR(i - 1));
    }
    else if (i == 5)
    {
        for (i = 0; i < 4; i++)
            if (art->maps[i] != NULL)
                DecompressDataWithHeaderVram(art->maps[i], (void *)BG_SCREEN_ADDR(28 + i));
    }
    else if (i == 6)
    {
        if (ri->who == RI_KUNTURAY)
        {
            DecompressDataWithHeaderVram(sRealm_SilKunFlatGfx, (void *)(OBJ_VRAM0 + RI_TILE_SIL * TILE_SIZE_4BPP));
            DecompressDataWithHeaderVram(sRealm_SilKunUpGfx, (void *)(OBJ_VRAM0 + (RI_TILE_SIL + 288) * TILE_SIZE_4BPP));
        }
        else if (ri->who == RI_PUMAKAY)
        {
            DecompressDataWithHeaderVram(sRealm_SilPumakayGfx, (void *)(OBJ_VRAM0 + RI_TILE_SIL * TILE_SIZE_4BPP));
        }
        else
        {
            DecompressDataWithHeaderVram(sRealm_SilYakurayGfx, (void *)(OBJ_VRAM0 + RI_TILE_SIL * TILE_SIZE_4BPP));
            DecompressDataWithHeaderVram(sRealm_FlameGfx, (void *)(OBJ_VRAM0 + RI_TILE_FLAME * TILE_SIZE_4BPP));
        }
    }
    else if (i == 7)
    {
        ri->still = Alloc(RI_STILL_SIZE);   // geen ruimte: dan zonder inzoom (alleen de fade)
        if (ri->still != NULL)
            DecompressDataWithHeaderWram(art->still, ri->still);
    }
    else
    {
        CpuCopy16((ri->who == RI_KUNTURAY) ? sRealm_EmberGfx : (ri->who == RI_PUMAKAY) ? sRealm_LeafGfx : sRealm_BubbleGfx,
                  (void *)(OBJ_VRAM0 + RI_TILE_PART * TILE_SIZE_4BPP), (ri->who == RI_YAKURAY) ? sizeof(sRealm_BubbleGfx) : sizeof(sRealm_EmberGfx));
        CpuCopy16(sRealm_SoulGfx, (void *)(OBJ_VRAM0 + RI_TILE_SOUL * TILE_SIZE_4BPP), sizeof(sRealm_SoulGfx));
        for (i = 0; i < 4; i++)   // maps[0] = BG3 (achterste) ... maps[3] = BG0
            SetGpuReg(REG_OFFSET_BG3CNT - i * 2, BGCNT_PRIORITY(3 - i) | BGCNT_CHARBASE(art->charBase[i]) | BGCNT_SCREENBASE(28 + i)
                                               | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG_ALL_ON | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
        memset(ri->hofs, 0, sizeof(ri->hofs));
        memset(ri->vofs, 0, sizeof(ri->vofs));
        ri->bg0 = TRUE;
        ri->bg1 = FALSE;
        ri->bldcnt = BLDCNT_EFFECT_NONE | BLDCNT_TGT2_ALL;   // alleen de schaduw mengt
        Realm_ShadowDepth(0);
        Realm_CreateSprites();
        return TRUE;
    }
    return FALSE;
}

// ---------------- het slot: het beeld met de schaduw als bitmap, en de camera erin
static void Realm_ZoomScene(s32 t)
{
    struct RealmIntro *ri = sRI;
    const struct RealmArt *art = &sRealmArt[ri->who];
    s32 k, zoom, inv, angle = 0, i, flash;

    if (!ri->zoomed)
    {
        if (ri->still == NULL)   // geen geheugen: gewoon donker worden
        {
            ri->bldcnt = BLDCNT_TGT1_ALL | BLDCNT_EFFECT_DARKEN;
            ri->bldy = Realm_Ramp(t, RI_ZOOM, RI_BEAT(16)) >> 4;
            return;
        }
        VBlankIntrWait();   // in de VBlank wisselen; de flits van de tel dekt het af
        DmaStop(0);
        ResetSpriteData();
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_4 | DISPCNT_BG2_ON);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(0));
        DmaCopy32(3, ri->still, (void *)BG_VRAM, RI_STILL_SIZE);
        ri->zoomed = TRUE;
    }
    // eerst een langzame aanloop, dan steeds harder erin
    k = Realm_Ramp(t, RI_BEAT(14) + 10, RI_BEAT(16) - 4);
    k = (((k * k) >> 8) * k) >> 8;
    zoom = 256 + Realm_Ramp(t, RI_ZOOM, RI_BEAT(15)) / 9 + k * 13;   // tot ruim 14x
    inv = 65536 / zoom;
    if (ri->who == RI_YAKURAY)   // de draaikolk in
        angle = (Realm_Ramp(t, RI_BEAT(15), RI_BEAT(16)) * 72) >> 8;
    ri->affine[0] = (gSineTable[(angle + 64) & 0xFF] * inv) >> 8;
    ri->affine[1] = -(gSineTable[angle & 0xFF] * inv) >> 8;
    ri->affine[2] = (gSineTable[angle & 0xFF] * inv) >> 8;
    ri->affine[3] = ri->affine[0];
    ri->affineX = (art->zoomX << 8) - ri->affine[0] * art->zoomX - ri->affine[1] * art->zoomY;
    ri->affineY = (art->zoomY << 8) - ri->affine[2] * art->zoomX - ri->affine[3] * art->zoomY;

    flash = Realm_Hit(t, 14, 20) >> 4;
    for (i = 1; i < 256; i++)
        gPlttBufferFaded[i] = Tapu_Blend(art->stillPal[i], (ri->who == RI_YAKURAY) ? RGB(26, 31, 31) : RGB(31, 31, 26), flash);
    gPlttBufferFaded[0] = RGB_BLACK;
    ri->bldcnt = BLDCNT_TGT1_ALL | BLDCNT_EFFECT_DARKEN;
    ri->bldy = Realm_Ramp(t, RI_BEAT(16) - 10, RI_BEAT(16)) >> 4;
}

// ---------------- Kunturay: Hanan Pacha
static void Realm_KunturayScene(s32 t)
{
    struct RealmIntro *ri = sRI;
    s32 i, white, dusk, fire, rays, off, wake, shake = 0, sx = 0, sy = 0;
    u16 light = RGB(31, 31, 28);

    white = 16 - (Realm_Ramp(t, RI_START, RI_BEAT(5)) >> 4);
    dusk = Realm_Ramp(t, RI_BEAT(8) + 12, RI_BEAT(10) + 12) >> 4;
    fire = Realm_Hit(t, 12, 34) >> 4;
    fire = max(fire, Realm_Ramp(t, RI_BEAT(13) + 8, RI_BEAT(14)) >> 4);
    if (Realm_Hit(t, 12, 20) > 200)
        white = 3;
    rays = (Realm_Ramp(t, RI_BEAT(6), RI_BEAT(6) + 10) - Realm_Ramp(t, RI_BEAT(8), RI_BEAT(8) + 12)) >> 5;   // stralen op de kreet
    for (i = 0; i < 4; i++)
    {
        if (dusk == 0)
            Realm_BgPal(i, 0, 2, rays, light, white);
        else if (dusk < 16)
            Realm_BgPal(i, 0, 1, dusk, light, white);
        else
            Realm_BgPal(i, 1, 2, fire, light, white);
    }
    gPlttBufferFaded[0] = gPlttBufferFaded[8];
    for (i = 1; i < 16; i++)
        gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_PART) + i] = sRealmArt[ri->who].partPal[i];
    gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_SIL) + 1] = (t < RI_BEAT(9)) ? RGB(9, 5, 13) : RGB(3, 1, 2);

    Realm_Shake(t, 12, 4, &shake);
    // de camera stijgt uit de wolken op en vliegt eroverheen
    off = Realm_Lerp(64, 0, Realm_Ease(t, RI_START, RI_BEAT(7)));
    ri->vofs[2] = off + shake;
    ri->vofs[0] = off + max(off / 8, 0) - 4 + shake;
    ri->vofs[3] = -(off >> 3);
    ri->hofs[2] = -t;
    ri->hofs[0] = -t * 5 / 2;
    ri->hofs[1] = t >> 1;
    ri->vofs[1] = -Realm_Lerp(96, 34, Realm_Ease(t, RI_BEAT(8) + 10, RI_BEAT(12)));
    ri->bg1 = (t >= RI_BEAT(8) + 10);

    // zijn schaduw schiet van achter de camera over de wolkenzee naar de horizon
    if (t >= RI_BEAT(5) && t < RI_BEAT(8) + 8)
    {
        s32 k = Realm_Ease(t, RI_BEAT(5), RI_BEAT(8)), zoom = Realm_Lerp(256, 26, k);
        sx = Realm_Lerp(230, 124, k) - Sin((k / 2) & 0xFF, 34);
        sy = Realm_Lerp(200, 93, k);
        Realm_PlaceShadow(0, RI_FLAT, sx, sy, zoom, TRUE);
        Realm_ShadowDepth(min(9, Realm_Ramp(t, RI_BEAT(8) - 6, RI_BEAT(8) + 8) == 0 ? 9 : 9 - (Realm_Ramp(t, RI_BEAT(8) - 6, RI_BEAT(8) + 8) * 9 >> 8)));
        wake = zoom >> 5;
    }
    else
    {
        Realm_PlaceShadow(0, RI_FLAT, 0, 0, 256, FALSE);
        wake = 0;
    }
    // de wolken golven in zijn kielzog
    ri->lineMode = RI_LINES_WAVE;
    for (i = 0; i < DISPLAY_HEIGHT; i++)
    {
        u16 *line = &ri->lines[0][i * 6];
        s32 d = abs(i - sy);
        line[0] = ri->hofs[1];
        line[1] = ri->vofs[1];
        line[2] = ri->hofs[2] + ((wake != 0 && d < 40) ? Sin((i * 9 - t * 10) & 0xFF, wake * (40 - d) / 40) : 0);
        line[3] = ri->vofs[2];
        line[4] = 0;
        line[5] = ri->vofs[3];
    }
    // op de klap staat hij een tel lang voor de zon
    i = Realm_Hit(t, 12, 34);
    Realm_PlaceShadow(RI_FLAT, ARRAY_COUNT(sRealmBlocks_KunUp), 124, 78 + shake, Realm_Lerp(236, 150, i), i > 0);
    if (i > 0)
        Realm_ShadowDepth(min(15, i >> 3));

    for (i = 0; i < RI_PARTS; i++)   // vonken
    {
        s32 age = (t * (3 + (i & 1)) / 2 + i * 37) % 128, px = (i * 71 + 23) % 240;
        Realm_PartFrame(ri->parts[i], RI_TILE_PART + min(age / 32, 3));
        Realm_PlaceSprite(ri->parts[i], px + Sin((age * 3 + i * 50) & 0xFF, 10), 168 - age * 5 / 4, t >= RI_BEAT(10) + (i & 7) * 5 && age > 2);
    }
}

// ---------------- Pumakay: Kay Pacha
#define RI_STEPS 7

static void Realm_PumakayScene(s32 t)
{
    // elke tel een stap, zigzag van achter in het dal naar de camera toe
    static const struct { u8 x, y, r; } sSteps[RI_STEPS] =
    {
        {146, 117, 22}, {96, 121, 34}, {156, 126, 50}, {76, 131, 70}, {172, 138, 96}, {70, 146, 130}, {128, 154, 230},
    };
    struct RealmIntro *ri = sRI;
    s32 i, j, black, day, shake = 0, pulse = 0, step, age, radius[RI_STEPS], inverse[RI_STEPS], count = 0;
    bool32 full = t >= RI_BEAT(12) + 6;

    black = 16 - (Realm_Ramp(t, RI_START, RI_BEAT(5) - 4) >> 4);
    for (i = 0; i < RI_STEPS; i++)
    {
        s32 start = RI_BEAT(5 + i);
        if (t < start)
            break;
        radius[i] = Realm_Lerp(6, sSteps[i].r, Realm_Ease(t, start, start + 26));
        if (i == RI_STEPS - 1)
            radius[i] += Realm_Ramp(t, start + 10, RI_BEAT(12) + 6);
        inverse[i] = 300 / radius[i];
        pulse = Realm_Hit(t, 5 + i, 20);
        Realm_Shake(t, 5 + i, 1 + i / 2, &shake);
        count++;
    }
    day = Realm_Ramp(t, RI_BEAT(7), RI_BEAT(13)) >> 4;
    for (i = 0; i < 4; i++)
        Realm_BgPal(i, 0, 1, day, RGB_BLACK, black);
    for (i = 1; i < 16; i++)   // het nieuwe groen licht bij elke stap op
        gPlttBufferFaded[2 * 16 + i] = Tapu_Blend(gPlttBufferFaded[2 * 16 + i], RGB(28, 31, 16), pulse >> 5);
    gPlttBufferFaded[0] = gPlttBufferFaded[1];
    for (i = 1; i < 16; i++)
        gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_PART) + i] = sRealmArt[ri->who].partPal[i];
    gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_SIL) + 1] = RGB(0, 2, 3);

    // het bos: BG1 binnen het venster; daaromheen een ring van licht
    ri->bg1 = (count > 0);
    ri->window = (count > 0 && !full);
    ri->winin = WININ_WIN0_BG_ALL | WININ_WIN0_OBJ | WININ_WIN1_BG0 | WININ_WIN1_BG2 | WININ_WIN1_BG3 | WININ_WIN1_OBJ | WININ_WIN1_CLR;
    ri->winout = WINOUT_WIN01_BG0 | WINOUT_WIN01_BG2 | WINOUT_WIN01_BG3 | WINOUT_WIN01_OBJ;
    ri->win0v = WIN_RANGE(0, DISPLAY_HEIGHT);
    ri->lineMode = ri->window ? RI_LINES_WINDOW : RI_LINES_NONE;
    ri->bldcnt = BLDCNT_TGT2_ALL;
    ri->bldy = 0;
    if (ri->window)
    {
        ri->bldcnt = BLDCNT_TGT1_BG2 | BLDCNT_TGT1_BG3 | BLDCNT_EFFECT_LIGHTEN | BLDCNT_TGT2_ALL;
        ri->bldy = 3 + (pulse >> 5);
        s16 left[DISPLAY_HEIGHT + 1], right[DISPLAY_HEIGHT + 1];
        for (i = 0; i <= DISPLAY_HEIGHT; i++)
        {
            left[i] = DISPLAY_WIDTH;
            right[i] = 0;
            for (j = 0; j < count; j++)   // ronde vlekken (parabool: geen wortels nodig)
            {
                s32 dy = i - sSteps[j].y, w;
                if (dy < -radius[j] || dy > radius[j])
                    continue;
                w = radius[j] - ((dy * dy * inverse[j]) >> 8);
                if (w <= 0)
                    continue;
                left[i] = min(left[i], sSteps[j].x - w);
                right[i] = max(right[i], sSteps[j].x + w);
            }
            // geen platte trappen waar twee vlekken samenkomen: van lijn tot lijn hoogstens 7 breder
            if (i > 0 && left[i - 1] < right[i - 1] && left[i] < right[i])
            {
                left[i] = max(left[i], left[i - 1] - 7);
                right[i] = min(right[i], right[i - 1] + 7);
            }
        }
        for (i = DISPLAY_HEIGHT - 1; i >= 0; i--)
        {
            s32 a, b;
            if (left[i + 1] < right[i + 1] && left[i] < right[i])
            {
                left[i] = max(left[i], left[i + 1] - 7);
                right[i] = min(right[i], right[i + 1] + 7);
            }
            if (left[i] >= right[i])
            {
                ri->lines[0][i * 2] = ri->lines[0][i * 2 + 1] = 0;
                continue;
            }
            // rafelige rand
            a = left[i] - Sin((i * 11 + t / 3) & 0xFF, 5) - Sin((i * 27 + t) & 0xFF, 3);
            b = right[i] + Sin((i * 13 + 40 + t / 3) & 0xFF, 5) + Sin((i * 23 + t) & 0xFF, 3);
            a = min(max(a, 0), DISPLAY_WIDTH);
            b = min(max(b, 0), DISPLAY_WIDTH);
            ri->lines[0][i * 2] = (a < b) ? WIN_RANGE(a, b) : 0;
            j = 3 + (pulse >> 5);
            ri->lines[0][i * 2 + 1] = (a < b) ? WIN_RANGE(max(a - j, 0), min(b + j, DISPLAY_WIDTH)) : 0;
        }
    }
    for (i = 1; i < 4; i++)
        ri->vofs[i] = shake;
    ri->vofs[0] = -Realm_Lerp(90, 0, Realm_Ease(t, RI_BEAT(11) + 8, RI_BEAT(13)));   // de varens vooraan
    ri->hofs[0] = Sin((t * 2) & 0xFF, 2);
    ri->bg0 = (t >= RI_BEAT(11) + 8);

    // zijn schaduw valt over het bos en groeit
    i = Realm_Ease(t, RI_BEAT(12), RI_BEAT(14));
    j = Realm_Lerp(120, 256, i);
    Realm_PlaceShadow(0, ARRAY_COUNT(sRealmBlocks_Pumakay), 122, 150 - (j * 64 >> 8), j, t >= RI_BEAT(12));
    if (t >= RI_BEAT(12))
        Realm_ShadowDepth(i * 15 >> 8);

    // bij elke stap spatten bladeren op
    step = min(max((t - RI_BEAT(5)) * 256 / 5734, 0), RI_STEPS - 1);
    age = t - RI_BEAT(5 + step);
    for (i = 0; i < RI_PARTS; i++)
    {
        s32 a = i * 256 / RI_PARTS, x, y;
        if (full)   // daarna dwarrelen ze naar beneden
        {
            s32 fall = (t + i * 23) % 170;
            x = (i * 53 + 17) % 240 + Sin((fall * 3 + i * 40) & 0xFF, 12);
            y = fall - 6;
        }
        else
        {
            x = sSteps[step].x + (Cos(a, 5 + (i & 3)) * age * (3 + step) >> 4);
            y = sSteps[step].y - 4 - age * (3 + (i & 3)) * (4 + step) / 8 + age * age / 7;
        }
        Realm_PartFrame(ri->parts[i], RI_TILE_PART + ((i % 5 == 4) ? 3 : (t / 5 + i) % 3));
        Realm_PlaceSprite(ri->parts[i], x, y, count > 0 && age >= 0);
    }
}

// ---------------- Yakuray: Uku Pacha
static void Realm_YakurayScene(s32 t)
{
    // de vlammen gaan van buiten naar binnen aan, de laatste vlak voor de poort: beat in halve tellen
    static const struct { u8 x, y, beat2; } sFlames[RI_FLAMES] =
    {
        {24, 138, 12}, {216, 136, 13}, {46, 144, 15}, {198, 144, 16}, {64, 146, 18}, {182, 146, 19}, {82, 148, 21}, {164, 148, 22},
    };
    struct RealmIntro *ri = sRI;
    s32 i, black, deep, gate, amp, sink, flicker;
    u16 night = RGB(0, 1, 5);

    black = 16 - (Realm_Ramp(t, RI_START, RI_BEAT(4) + 14) >> 4);
    deep = Realm_Ramp(t, RI_BEAT(4) + 16, RI_BEAT(6)) >> 4;
    flicker = ((Sin((t * 23) & 0xFF, 5) + Sin((t * 37 + 50) & 0xFF, 4)) >> 3);   // vuurlicht beeft
    gate = 0;   // elke vlam geeft een beetje licht
    for (i = 0; i < RI_FLAMES; i++)
        gate += Realm_Ramp(t, RI_BEAT(sFlames[i].beat2) / 2, RI_BEAT(sFlames[i].beat2) / 2 + 8) * 7 / 4;
    gate = min(gate >> 8, 14);
    if (gate > 4)
        gate = min(max(gate + flicker, 0), 16);
    for (i = 0; i < 4; i++)
    {
        if (i == 2)   // BG1 is hier leeg
            continue;
        if (gate == 0)
            Realm_BgPal(i, 0, 1, deep, night, black);
        else
            Realm_BgPal(i, 1, 2, gate, RGB(26, 31, 31), Realm_Hit(t, 12, 14) >> 6);
    }
    gPlttBufferFaded[0] = gPlttBufferFaded[5];
    for (i = 1; i < 16; i++)
    {
        gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_PART) + i] = Tapu_Blend(sRealmArt[ri->who].partPal[i], night, max(black, 8 - gate));
        gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_FLAME) + i] = sRealmPal_Flame[0][i];
    }
    gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_SIL) + 1] = RGB(0, 1, 3);

    // de camera zakt langs de rotsen naar de bodem
    sink = Realm_Ease(t, RI_BEAT(3), RI_BEAT(6));
    ri->vofs[2] = Realm_Lerp(0, 300, sink) & 0xFF;
    ri->vofs[0] = -Realm_Lerp(90, 0, sink);
    amp = 1 + (Realm_Hit(t, 9, 30) >> 6) + (Realm_Hit(t, 12, 36) >> 6);
    ri->lineMode = RI_LINES_WAVE;
    for (i = 0; i < DISPLAY_HEIGHT; i++)
    {
        u16 *line = &ri->lines[0][i * 6];
        s32 phase = i * 4 + t * 5;
        line[0] = 0;
        line[1] = 0;
        line[2] = Sin((phase + 60) & 0xFF, amp / 2);
        line[3] = ri->vofs[2];
        line[4] = Sin((phase + 128) & 0xFF, amp);
        line[5] = 0;
    }
    ri->hofs[0] = Sin((t * 2) & 0xFF, 1);

    for (i = 0; i < RI_FLAMES; i++)
    {
        s32 age = t - RI_BEAT(sFlames[i].beat2) / 2;
        Realm_PartFrame(ri->flames[i], RI_TILE_FLAME + ((t / 4 + i * 3) & 7) * 32);
        Realm_PlaceSprite(ri->flames[i], sFlames[i].x, sFlames[i].y - 26 + max(0, 24 - age * 3), age >= 0);
        if (ri->flames[i] != MAX_SPRITES)
            gSprites[ri->flames[i]].oam.priority = 1;
    }

    // het vuurlicht werpt zijn schaduw in de poort: hij groeit en beeft mee met de vlammen
    i = Realm_Ease(t, RI_BEAT(9), RI_BEAT(14));
    {
        s32 zoom = min(Realm_Lerp(130, 250, i) + flicker * 3, 256);
        Realm_PlaceShadow(0, ARRAY_COUNT(sRealmBlocks_Yakuray), 122 + Sin((t * 3) & 0xFF, 2), 138 - (zoom * 62 >> 8), zoom, t >= RI_BEAT(9));
        Realm_ShadowDepth(min(Realm_Ramp(t, RI_BEAT(9), RI_BEAT(11)) * 13 >> 8, 13));
    }

    for (i = 0; i < RI_PARTS / 2; i++)   // vlammetjes die loskomen en omhoog drijven
    {
        s32 from = i % RI_FLAMES, age = (t + i * 31) % 96;
        Realm_PartFrame(ri->parts[i], RI_TILE_SOUL + ((t / 6 + i) & 3) * 4);
        Realm_PlaceSprite(ri->parts[i], sFlames[from].x + Sin((age * 4 + i * 60) & 0xFF, 6), sFlames[from].y - 40 - age,
                          t >= RI_BEAT(sFlames[from].beat2) / 2 + 20 && age < 80);
    }
    for (; i < RI_PARTS; i++)   // luchtbellen
    {
        s32 age = (t * (4 + i % 3) / 2 + i * 43) % 190;
        Realm_PartFrame(ri->parts[i], RI_TILE_PART + (i & 1));
        Realm_PlaceSprite(ri->parts[i], (i * 83 + 11) % 232 + Sin((age * 4 + i * 30) & 0xFF, 5), 170 - age, TRUE);
    }
}

static void Realm_Scene(s32 t)
{
    if (t >= RI_ZOOM)
        Realm_ZoomScene(t);
    else if (sRI->who == RI_KUNTURAY)
        Realm_KunturayScene(t);
    else if (sRI->who == RI_PUMAKAY)
        Realm_PumakayScene(t);
    else
        Realm_YakurayScene(t);
}

static void Task_RealmIntro(u8 taskId)
{
    s32 t = Tapu_Elapsed();
    u32 i;

    switch (gTasks[taskId].tState)
    {
    case 0:
        InitTransitionData();
        ScanlineEffect_Clear();
        sRI = AllocZeroed(sizeof(*sRI));
        if (sRI == NULL)
        {
            FadeScreenBlack();
            DestroyTask(taskId);
            return;
        }
        i = gTasks[FindTaskIdByFunc(Task_BattleTransition)].tTransitionId;
        sRI->who = (i == B_TRANSITION_KUNTURAY) ? RI_KUNTURAY : (i == B_TRANSITION_PUMAKAY) ? RI_PUMAKAY : RI_YAKURAY;
        CpuCopy16(gPlttBufferFaded, sRI->field, PLTT_SIZE);
        for (i = 0; i < MAX_SPRITES; i++)
            sRI->fieldY2[i] = gSprites[i].y2;
        Realm_FieldInit();
        Realm_FieldScene(t);
        SetVBlankCallback(VBlankCB_Realm);
        gTasks[taskId].tState++;
        break;
    case 1:
        gPaletteFade.bufferTransferDisabled = TRUE;
        if (t < RI_LOAD)
            Realm_FieldScene(t);
        else
            gTasks[taskId].tState++;
        gPaletteFade.bufferTransferDisabled = FALSE;
        break;
    case 2:
        if (Realm_Load())
            gTasks[taskId].tState++;
        break;
    case 3:
        gPaletteFade.bufferTransferDisabled = TRUE;
        Realm_Scene(max(t, RI_START));
        gPaletteFade.bufferTransferDisabled = FALSE;
        if (t >= RI_END)
            gTasks[taskId].tState++;
        break;
    default:
        DmaStop(0);
        SetVBlankCallback(VBlankCB_BattleTransition);
        ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON | DISPCNT_WIN1_ON | DISPCNT_OBJWIN_ON);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
        ResetSpriteData();
        FadeScreenBlack();
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP);   // het slot staat in mode 4
        TRY_FREE_AND_SET_NULL(sRI->still);
        FREE_AND_SET_NULL(sRI);
        DestroyTask(taskId);
        return;
    }
}
