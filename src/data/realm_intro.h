// Fully Ungrounded: de gevechtsintro's van het Realm Trio (B_TRANSITION_KUNTURAY / _PUMAKAY / _YAKURAY). Ingevoegd in
// src/battle_transition.c, na mamallpa_intro.h. Eén motor, drie werelden. Vier maten van hun thema (MUS_FU_VS_TRIO_D,
// 160 bpm): sikuri-roep, de lange kreet op tel 6-8, bombo op 0, 9, 12 en 14; op tel 16 zet de band in en begint het gevecht.
//   Kunturay  zijn schaduw glijdt over de kaart en het licht slokt haar op; boven de wolken komt hij uit de zon aanzweven;
//             rook verduistert de zon en hij wordt een silhouet; op de bombo breekt het vuur door en hij duikt op je af
//   Pumakay   op elke dreun verliest de kaart kleur; een kale mijn bij nacht, alleen zijn ogen en strepen gloeien; vanaf de
//             kreet groeit het bos in golven vanuit zijn poten terug en wordt het dag; hij springt
//   Yakuray   het water stijgt over de kaart; de camera zakt langs de rotsen; eerst gaat de ene kop open, dan de andere (ze
//             slapen nooit tegelijk); de poort van Uku Pacha licht achter hem op, zielen cirkelen, alles golft en hij stijgt op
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
static const u32 sRealm_YakurayTiles[] = INCGFX_U32("graphics/battle_transitions/realm_yakuray.png", ".4bpp.smol");
static const u32 sRealm_YakFloorTiles[] = INCGFX_U32("graphics/battle_transitions/realm_yak_floor.png", ".4bpp.smol");
static const u32 sRealm_YakWaterTiles[] = INCGFX_U32("graphics/battle_transitions/realm_yak_water.png", ".4bpp.smol");
static const u32 sRealm_YakDeepMap[] = INCGFX_U32("graphics/battle_transitions/realm_yak_deep_map.bin", ".smolTM");
static const u32 sRealm_YakWallMap[] = INCGFX_U32("graphics/battle_transitions/realm_yak_wall_map.bin", ".smolTM");
static const u32 sRealm_YakurayMap[] = INCGFX_U32("graphics/battle_transitions/realm_yakuray_map.bin", ".smolTM");
static const u32 sRealm_YakFloorMap[] = INCGFX_U32("graphics/battle_transitions/realm_yak_floor_map.bin", ".smolTM");
static const u32 sRealm_YakWaterMap[] = INCGFX_U32("graphics/battle_transitions/realm_yak_water_map.bin", ".smolTM");
static const u32 sRealm_KunturayGfx[] = INCGFX_U32("graphics/battle_transitions/realm_kunturay.png", ".4bpp.smol");
static const u32 sRealm_PumakayGfx[] = INCGFX_U32("graphics/battle_transitions/realm_pumakay.png", ".4bpp.smol");
static const u32 sRealm_GlowGfx[] = INCGFX_U32("graphics/battle_transitions/realm_glow.png", ".4bpp");
static const u32 sRealm_EmberGfx[] = INCGFX_U32("graphics/battle_transitions/realm_ember.png", ".4bpp");
static const u32 sRealm_LeafGfx[] = INCGFX_U32("graphics/battle_transitions/realm_leaf.png", ".4bpp");
static const u32 sRealm_BubbleGfx[] = INCGFX_U32("graphics/battle_transitions/realm_bubble.png", ".4bpp");
static const u32 sRealm_SoulGfx[] = INCGFX_U32("graphics/battle_transitions/realm_soul.png", ".4bpp");

#define RI_BEAT(n)     (((n) * 5734) >> 8)   // 160 bpm bij 59,73 beelden per seconde
#define RI_LOAD        (RI_BEAT(3) + 4)      // kaart helemaal wit of zwart: laden
#define RI_START       RI_BEAT(4)            // de wereld in beeld
#define RI_END         (RI_BEAT(16) + 2)
#define RI_PARTS       20
#define RI_BLOCKS      11
#define RI_OBJPAL_MON  10
#define RI_OBJPAL_PART 11
#define RI_OBJPAL_GLOW 12                    // en 13
#define RI_TILE_MON    0                     // OBJ-tiles: Kunturay 400
#define RI_TILE_GLOW   448
#define RI_TILE_PART   464
#define RI_TILE_SOUL   480
#define RI_WALK_Y      147                   // Pumakays poten

enum { RI_KUNTURAY, RI_PUMAKAY, RI_YAKURAY };
enum { RI_LINES_NONE, RI_LINES_WINDOW, RI_LINES_WAVE };   // venster = WIN0H + WIN1H per lijn; golf = BG1-3 per lijn

struct RealmArt
{
    const u32 *tiles[4];      // charblock 0-3 (NULL = geen)
    const u32 *maps[4];       // BG3, BG2, BG1, BG0
    u8 charBase[4];
    const u16 (*pals[4])[16]; // BG-palet 0-3, standen
    const u32 *mon;
    const u16 *monPal;
    const u16 *partPal;
};

static const struct RealmArt sRealmArt[] =
{
    [RI_KUNTURAY] =
    {
        .tiles = {sRealm_KunSkyTiles, sRealm_KunSeaTiles, sRealm_KunSmokeTiles, NULL},
        .maps = {sRealm_KunSkyMap, sRealm_KunSeaMap, sRealm_KunSmokeMap, sRealm_KunFrontMap}, .charBase = {0, 1, 2, 2},
        .pals = {sRealmPal_KunSky, sRealmPal_KunSea, sRealmPal_KunSmoke, sRealmPal_KunFront},
        .mon = sRealm_KunturayGfx, .monPal = sRealmPal_Kunturay[0], .partPal = sRealmPal_Ember[0],
    },
    [RI_PUMAKAY] =
    {
        .tiles = {sRealm_PumSkyTiles, sRealm_PumMineTiles, sRealm_PumForestTiles, sRealm_PumFrontTiles},
        .maps = {sRealm_PumSkyMap, sRealm_PumMineMap, sRealm_PumForestMap, sRealm_PumFrontMap}, .charBase = {0, 1, 2, 3},
        .pals = {sRealmPal_PumSky, sRealmPal_PumMine, sRealmPal_PumForest, sRealmPal_PumFront},
        .mon = sRealm_PumakayGfx, .monPal = sRealmPal_Pumakay[0], .partPal = sRealmPal_Leaf[0],
    },
    [RI_YAKURAY] =
    {
        .tiles = {sRealm_YakDeepTiles, sRealm_YakWallTiles, sRealm_YakurayTiles, sRealm_YakFloorTiles},
        .maps = {sRealm_YakDeepMap, sRealm_YakWallMap, sRealm_YakurayMap, sRealm_YakFloorMap}, .charBase = {0, 1, 2, 3},
        .pals = {sRealmPal_YakDeep, sRealmPal_YakWall, NULL, sRealmPal_YakFloor},
        .monPal = sRealmPal_Yakuray[0], .partPal = sRealmPal_Soul[0],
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
    bool8 window, bg1, bg0;
    u8 blocks[RI_BLOCKS], parts[RI_PARTS], glow[2];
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

static void Realm_MonPal(u32 dest, u16 dark, s32 k, u16 to, s32 m)
{
    const u16 *pal = sRealmArt[sRI->who].monPal;
    u32 i;
    for (i = 1; i < 16; i++)
        gPlttBufferFaded[dest + i] = Tapu_Blend(Tapu_Blend(pal[i], dark, k), to, m);
}

static void Realm_GlowPal(u32 n, u32 r, u32 g, u32 b, s32 k)
{
    u32 i;
    for (i = 1; i < 16; i++)
    {
        u32 level = i * k;   // max 15 * 256
        gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_GLOW + n) + i] = RGB(r * level / 3840, g * level / 3840, b * level / 3840);
    }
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

static void Realm_CreateSprites(void)
{
    const struct RealmBlock *blocks = (sRI->who == RI_KUNTURAY) ? sRealmBlocks_Kunturay : sRealmBlocks_Pumakay;
    u32 i, tile = RI_TILE_MON, count = (sRI->who == RI_KUNTURAY) ? ARRAY_COUNT(sRealmBlocks_Kunturay)
                                     : (sRI->who == RI_PUMAKAY) ? ARRAY_COUNT(sRealmBlocks_Pumakay) : 0;

    memset(sRI->blocks, MAX_SPRITES, sizeof(sRI->blocks));
    for (i = 0; i < count; i++)
    {
        u32 w = blocks[i].w, h = blocks[i].h;
        u32 shape = (w == h) ? ST_OAM_SQUARE : (w > h) ? ST_OAM_H_RECTANGLE : ST_OAM_V_RECTANGLE;
        u32 size = (max(w, h) == 64) ? 3 : 2;   // 64x64, 64x32, 32x64 = 3; 32x32, 16x32 = 2
        sRI->blocks[i] = Realm_Sprite(shape, size, tile, RI_OBJPAL_MON, 1, 20);
        tile += w * h / 64;
        if (sRI->blocks[i] == MAX_SPRITES)
            continue;
        gSprites[sRI->blocks[i]].data[0] = blocks[i].x;
        gSprites[sRI->blocks[i]].data[1] = blocks[i].y;
    }
    for (i = 0; i < RI_PARTS; i++)
    {
        if (sRI->who == RI_YAKURAY && i < RI_PARTS / 2)
            sRI->parts[i] = Realm_Sprite(SPRITE_SHAPE(16x16), SPRITE_SIZE(16x16), RI_TILE_SOUL, RI_OBJPAL_PART, 1, 10);
        else
            sRI->parts[i] = Realm_Sprite(SPRITE_SHAPE(8x8), SPRITE_SIZE(8x8), RI_TILE_PART, RI_OBJPAL_PART, 1, 10);
    }
    for (i = 0; i < 2; i++)
    {
        sRI->glow[i] = Realm_Sprite(SPRITE_SHAPE(32x32), SPRITE_SIZE(32x32), RI_TILE_GLOW, RI_OBJPAL_GLOW + i, 1, 5);
        if (sRI->glow[i] != MAX_SPRITES)
            gSprites[sRI->glow[i]].oam.objMode = ST_OAM_OBJ_BLEND;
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

// het model op (cx, cy) met zoom 256 = 1:1 (max 512)
static void Realm_PlaceMon(s32 cx, s32 cy, s32 zoom, bool32 show)
{
    u32 i, mode = (zoom == 256) ? ST_OAM_AFFINE_OFF : (zoom < 256) ? ST_OAM_AFFINE_NORMAL : ST_OAM_AFFINE_DOUBLE;

    if (zoom != 256)
        SetOamMatrix(0, 65536 / zoom, 0, 0, 65536 / zoom);
    for (i = 0; i < RI_BLOCKS; i++)
    {
        struct Sprite *sprite;
        if (sRI->blocks[i] == MAX_SPRITES)
            continue;
        sprite = &gSprites[sRI->blocks[i]];
        if (sprite->oam.affineMode != mode)
        {
            sprite->oam.affineMode = mode;
            sprite->oam.matrixNum = 0;
            CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, mode);
        }
        Realm_PlaceSprite(sRI->blocks[i], cx + ((sprite->data[0] * zoom) >> 8), cy + ((sprite->data[1] * zoom) >> 8), show);
    }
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
            DecompressDataWithHeaderVram(art->maps[i], (void *)BG_SCREEN_ADDR(28 + i));
    }
    else if (i == 6)
    {
        if (art->mon != NULL)
            DecompressDataWithHeaderVram(art->mon, (void *)(OBJ_VRAM0 + RI_TILE_MON * TILE_SIZE_4BPP));
    }
    else
    {
        CpuCopy16(sRealm_GlowGfx, (void *)(OBJ_VRAM0 + RI_TILE_GLOW * TILE_SIZE_4BPP), sizeof(sRealm_GlowGfx));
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
        ri->bldcnt = BLDCNT_EFFECT_NONE | BLDCNT_TGT2_ALL;   // alleen de gloed-sprites mengen
        ri->bldalpha = BLDALPHA_BLEND(16, 16);
        Realm_CreateSprites();
        return TRUE;
    }
    return FALSE;
}

// het laatste stuk: alles naar wit of zwart
static void Realm_FadeOut(s32 t, s32 from, u32 effect)
{
    s32 k = Realm_Ramp(t, from, RI_BEAT(16)) >> 4;
    if (k == 0)
        return;
    sRI->bldcnt = BLDCNT_TGT1_ALL | effect | BLDCNT_TGT2_ALL;
    sRI->bldy = k;
}

// ---------------- Kunturay: Hanan Pacha
static void Realm_KunturayScene(s32 t)
{
    struct RealmIntro *ri = sRI;
    s32 i, white, dusk, fire, dark, x, y, zoom, off, hit, shake = 0;
    u16 light = RGB(31, 31, 28);

    white = 16 - (Realm_Ramp(t, RI_START, RI_BEAT(5) + 6) >> 4);
    dusk = Realm_Ramp(t, RI_BEAT(9), RI_BEAT(11)) >> 4;
    hit = max(Realm_Hit(t, 12, 20), Realm_Hit(t, 14, 24));
    fire = max(Realm_Hit(t, 12, 22) >> 4, Realm_Ease(t, RI_BEAT(13) + 12, RI_BEAT(14) + 2) >> 4);
    if (hit > 200)
        white = max(white, (hit - 200) >> 4);
    for (i = 0; i < 4; i++)
    {
        if (dusk < 16)
            Realm_BgPal(i, 0, 1, dusk, light, white);
        else
            Realm_BgPal(i, 1, 2, fire, light, white);
    }
    gPlttBufferFaded[0] = gPlttBufferFaded[8];
    // hij is eerst donker tegen de zon, wordt dan verlicht, verdwijnt in de rook en vlamt op
    dark = 13 - (Realm_Ramp(t, RI_BEAT(7), RI_BEAT(8) + 8) * 13 >> 8);
    dark = max(dark, dusk * 14 / 16);
    if (dusk == 16)
        dark = 14 - fire * 14 / 16;
    Realm_MonPal(OBJ_PLTT_ID(RI_OBJPAL_MON), (dusk != 0) ? RGB(3, 1, 2) : RGB(14, 6, 8), dark, light, white);
    for (i = 1; i < 16; i++)
        gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_PART) + i] = sRealmArt[ri->who].partPal[i];

    Realm_Shake(t, 12, 3, &shake);
    Realm_Shake(t, 14, 5, &shake);
    // de camera stijgt uit de wolken op
    off = Realm_Lerp(64, 0, Realm_Ease(t, RI_START, RI_BEAT(8)));
    ri->vofs[2] = off + shake;
    ri->vofs[0] = off + max(off / 8, 0) - 4 + shake;
    ri->vofs[3] = -(off >> 3);
    ri->hofs[2] = -(t >> 1);
    ri->hofs[0] = -t - (t >> 1);
    ri->hofs[1] = t >> 1;
    i = Realm_Ease(t, RI_BEAT(8) + 10, RI_BEAT(12));
    i = Realm_Lerp(96, 4, i) + Realm_Lerp(0, 60, Realm_Ease(t, RI_BEAT(14), RI_BEAT(16)));
    ri->vofs[1] = -i;
    ri->bg1 = (t >= RI_BEAT(8) + 10);

    // hij komt uit de zon aanzweven, zonder een vleugelslag
    i = Realm_Ease(t, RI_BEAT(5), RI_BEAT(9));
    zoom = Realm_Lerp(36, 256, i);
    x = 124 + (Cos((t * 2) & 0xFF, 14) * (256 - i) >> 8) + Sin((t * 2) & 0xFF, 3);
    y = Realm_Lerp(58, 78, i) + Sin((t * 3) & 0xFF, 3) + shake;
    if (t >= RI_BEAT(15))   // de duik
    {
        i = Realm_Ramp(t, RI_BEAT(15), RI_BEAT(16));
        i = (i * i) >> 8;
        zoom = Realm_Lerp(256, 512, i);
        y += i >> 3;
    }
    else if (t >= RI_BEAT(14) + 12)   // even terug
    {
        y -= Realm_Ease(t, RI_BEAT(14) + 12, RI_BEAT(15)) >> 5;
    }
    Realm_PlaceMon(x, y, zoom, t >= RI_BEAT(5));

    for (i = 0; i < RI_PARTS; i++)   // vonken
    {
        s32 age = (t * (3 + (i & 1)) / 2 + i * 37) % 128, px = (i * 71 + 23) % 240;
        Realm_PartFrame(ri->parts[i], RI_TILE_PART + min(age / 32, 3));
        Realm_PlaceSprite(ri->parts[i], px + Sin((age * 3 + i * 50) & 0xFF, 10), 168 - age * 5 / 4, t >= RI_BEAT(12) + (i & 7) * 3 && t < RI_BEAT(15) && age > 2);
    }
    Realm_PlaceSprite(ri->glow[0], 0, 0, FALSE);
    Realm_PlaceSprite(ri->glow[1], 0, 0, FALSE);
    Realm_FadeOut(t, RI_BEAT(15) + 6, BLDCNT_EFFECT_LIGHTEN);
}

// ---------------- Pumakay: Kay Pacha
// halve breedte van het teruggegroeide stuk op lijn dy (-1 = niets)
static s32 Realm_GrowthEdge(s32 radius, s32 dy)
{
    s32 h = radius * radius - dy * dy * 2;
    return (h <= 0) ? -1 : Sqrt(h);
}

static void Realm_PumakayScene(s32 t)
{
    static const u8 sBeat[] = {6, 9, 12, 14};
    static const s16 sRadius[] = {70, 122, 190, 330};
    struct RealmIntro *ri = sRI;
    s32 i, black, day, dark, x = 122, y, zoom = 256, radius = 0, ring = 0, shake = 0, glow, pulse = 0;

    black = 16 - (Realm_Ramp(t, RI_START, RI_BEAT(5)) >> 4);
    for (i = 0; i < 4; i++)
    {
        s32 k = Realm_Ease(t, RI_BEAT(sBeat[i]), RI_BEAT(sBeat[i]) + 30), prev = (i == 0) ? 0 : sRadius[i - 1];
        if (t >= RI_BEAT(sBeat[i]))
        {
            radius = Realm_Lerp(prev, sRadius[i], k);
            ring = radius + 3 + ((256 - k) >> 4);
            pulse = 256 - k;
        }
        if (i > 0)
            Realm_Shake(t, sBeat[i], 2 + i, &shake);
    }
    day = Realm_Ramp(t, RI_BEAT(6), RI_BEAT(14)) >> 4;
    for (i = 0; i < 4; i++)
        Realm_BgPal(i, 0, 1, day, RGB_BLACK, black);
    for (i = 1; i < 16; i++)   // het nieuwe groen licht bij elke golf op
        gPlttBufferFaded[2 * 16 + i] = Tapu_Blend(gPlttBufferFaded[2 * 16 + i], RGB(28, 31, 16), pulse >> 5);
    gPlttBufferFaded[0] = gPlttBufferFaded[1];
    dark = 15 - (Realm_Ramp(t, RI_BEAT(6), RI_BEAT(9) + 8) * 15 >> 8);
    Realm_MonPal(OBJ_PLTT_ID(RI_OBJPAL_MON), RGB(1, 2, 4), dark, RGB_BLACK, black);
    glow = Realm_Ramp(t, RI_BEAT(4) + 12, RI_BEAT(5) + 8);
    // ogen en strepen: zijn eigen paars, ook in het donker
    gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_MON) + PUMAKAY_EYE] =
        Tapu_Blend(RGB(1, 2, 4), Tapu_Blend(sRealmPal_Pumakay[0][PUMAKAY_EYE], RGB(31, 20, 31), pulse >> 5), glow >> 4);
    for (i = 1; i < 16; i++)
        gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_PART) + i] = sRealmArt[ri->who].partPal[i];
    Realm_GlowPal(0, 26, 8, 30, ((glow * (200 + Cos((t * 5) & 0xFF, 50))) >> 8) * (256 - Realm_Ramp(t, RI_BEAT(9), RI_BEAT(11))) >> 8);

    // het bos: BG1 binnen het venster; daaromheen een ring van licht
    ri->bg1 = (radius > 0);
    if (radius >= 300)   // overal bos: geen venster meer nodig
        radius = 0;
    ri->window = (radius > 0);
    ri->winin = WININ_WIN0_BG_ALL | WININ_WIN0_OBJ | WININ_WIN1_BG0 | WININ_WIN1_BG2 | WININ_WIN1_BG3 | WININ_WIN1_OBJ | WININ_WIN1_CLR;
    ri->winout = WINOUT_WIN01_BG0 | WINOUT_WIN01_BG2 | WINOUT_WIN01_BG3 | WINOUT_WIN01_OBJ;
    ri->win0v = WIN_RANGE(0, DISPLAY_HEIGHT);
    ri->lineMode = (radius > 0) ? RI_LINES_WINDOW : RI_LINES_NONE;
    ri->bldy = 0;
    if (radius > 0)
    {
        ri->bldcnt = BLDCNT_TGT1_BG2 | BLDCNT_TGT1_BG3 | BLDCNT_EFFECT_LIGHTEN | BLDCNT_TGT2_ALL;
        ri->bldy = 3 + (pulse >> 5);
        for (i = 0; i < DISPLAY_HEIGHT; i++)
        {
            // hoogstens één wortel per lijn (anders haalt hij het beeld niet); daarna de rafelige rand
            s32 a = Realm_GrowthEdge(radius, i - 138), b = (a > 24) ? a + (ring - radius) * radius / a : Realm_GrowthEdge(ring, i - 138);
            s32 rag = Sin((i * 11 + t / 3) & 0xFF, 5) + Sin((i * 27 + t) & 0xFF, 3);
            if (a > 0)
                a += rag;
            if (b > 0)
                b += rag;
            ri->lines[0][i * 2] = (a <= 0) ? 0 : WIN_RANGE(max(x - a, 0), min(x + a, DISPLAY_WIDTH));
            ri->lines[0][i * 2 + 1] = (b <= 0) ? 0 : WIN_RANGE(max(x - b, 0), min(x + b, DISPLAY_WIDTH));
        }
    }
    for (i = 1; i < 4; i++)
        ri->vofs[i] = shake;
    i = Realm_Ease(t, RI_BEAT(12), RI_BEAT(14));   // de varens vooraan
    ri->vofs[0] = -Realm_Lerp(90, 0, i);
    ri->hofs[0] = Sin((t * 2) & 0xFF, 2);
    ri->bg0 = (t >= RI_BEAT(12));

    y = RI_WALK_Y - PUMAKAY_H / 2 - shake;
    if (t >= RI_BEAT(15))   // de sprong
    {
        i = Realm_Ramp(t, RI_BEAT(15), RI_BEAT(16));
        zoom = Realm_Lerp(256, 512, (i * i) >> 8);
        y -= Realm_Ease(t, RI_BEAT(15), RI_BEAT(16)) * 34 >> 8;
    }
    else if (t >= RI_BEAT(14) + 10)   // door de poten
    {
        y += Realm_Ease(t, RI_BEAT(14) + 10, RI_BEAT(15)) >> 6;
    }
    Realm_PlaceMon(x, y, zoom, TRUE);
    Realm_PlaceSprite(ri->glow[0], x - PUMAKAY_W / 2 + PUMAKAY_EYE_X, y - PUMAKAY_H / 2 + PUMAKAY_EYE_Y, glow > 0 && t < RI_BEAT(11));
    Realm_PlaceSprite(ri->glow[1], 0, 0, FALSE);

    for (i = 0; i < RI_PARTS; i++)   // bladeren en paarse vonken cirkelen om hem heen omhoog
    {
        s32 age = (t * 2 + i * 29) % 144, r = 24 + age * 2 / 3;
        Realm_PartFrame(ri->parts[i], RI_TILE_PART + ((i % 5 == 4) ? 3 : (age / 8 + i) % 3));
        if (ri->parts[i] != MAX_SPRITES)
            gSprites[ri->parts[i]].subpriority = (((age * 2 + i * 40) & 0xFF) < 128) ? 10 : 30;   // voor of achter hem langs
        Realm_PlaceSprite(ri->parts[i], x + Cos((age * 2 + i * 40) & 0xFF, r), 146 - age + Sin((age * 2 + i * 40) & 0xFF, r / 4),
                          t >= RI_BEAT(6) + 8 + i * 4);
    }
    if (t >= RI_BEAT(15) + 6)
    {
        Realm_FadeOut(t, RI_BEAT(15) + 6, BLDCNT_EFFECT_LIGHTEN);
    }
}

// ---------------- Yakuray: Uku Pacha
static void Realm_YakurayScene(s32 t)
{
    struct RealmIntro *ri = sRI;
    s32 i, black, deep, gate, y, amp, sink, body, eyeL, eyeR;
    u16 night = RGB(0, 1, 5);

    black = 16 - (Realm_Ramp(t, RI_START, RI_BEAT(4) + 14) >> 4);
    deep = Realm_Ramp(t, RI_BEAT(5), RI_BEAT(6) + 4) >> 4;
    gate = (Realm_Ramp(t, RI_BEAT(9), RI_BEAT(9) + 10) * 6 + Realm_Ramp(t, RI_BEAT(12), RI_BEAT(12) + 8) * 6
          + Realm_Ramp(t, RI_BEAT(14), RI_BEAT(14) + 8) * 4) >> 8;
    for (i = 0; i < 4; i++)
    {
        if (i == 2)
            continue;
        if (gate == 0)
            Realm_BgPal(i, 0, 1, deep, night, black);
        else
            Realm_BgPal(i, 1, 2, gate, RGB(26, 31, 31), max(Realm_Hit(t, 12, 14), Realm_Hit(t, 14, 16)) >> 6);
    }
    gPlttBufferFaded[0] = gPlttBufferFaded[5];
    body = 15 - gate * 15 / 16;
    Realm_MonPal(2 * 16, RGB(1, 2, 5), body, night, black);
    // de ene kop wordt wakker op de kreet, de andere pas later
    eyeL = Realm_Ramp(t, RI_BEAT(6) + 4, RI_BEAT(6) + 14);
    eyeR = Realm_Ramp(t, RI_BEAT(8), RI_BEAT(8) + 10);
    gPlttBufferFaded[2 * 16 + YAKURAY_EYE] = Tapu_Blend(RGB(1, 2, 5), RGB(31, 28, 10), eyeL >> 4);
    gPlttBufferFaded[2 * 16 + YAKURAY_EYE + 1] = Tapu_Blend(RGB(1, 2, 5), RGB(31, 28, 10), eyeR >> 4);
    i = 256 - Realm_Ramp(t, RI_BEAT(12), RI_BEAT(14));   // in het licht geen gloed meer
    Realm_GlowPal(0, 28, 22, 5, (eyeL * i >> 8) * (220 + Cos((t * 4) & 0xFF, 36)) >> 8);
    Realm_GlowPal(1, 28, 22, 5, (eyeR * i >> 8) * (220 + Cos((t * 4 + 90) & 0xFF, 36)) >> 8);
    for (i = 1; i < 16; i++)
        gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_PART) + i] = Tapu_Blend(sRealmArt[ri->who].partPal[i], night, max(black, 8 - gate));

    // de camera zakt langs de rotsen naar de bodem
    sink = Realm_Ease(t, RI_BEAT(3), RI_BEAT(7));
    ri->vofs[2] = Realm_Lerp(0, 300, sink) & 0xFF;
    ri->vofs[0] = -Realm_Lerp(90, 0, sink);
    ri->bg1 = (t >= RI_BEAT(6));
    y = 62 + Sin((t * 3) & 0xFF, 2) - (Realm_Ease(t, RI_BEAT(12), RI_BEAT(13)) * 5 >> 8);
    i = Realm_Ramp(t, RI_BEAT(14) + 8, RI_BEAT(16));
    y -= (i * i >> 8) * 46 >> 8;
    amp = 1 + (Realm_Hit(t, 9, 30) >> 6) + (Realm_Hit(t, 12, 36) >> 5) + (Realm_Hit(t, 14, 30) >> 5) + (i >> 4);
    ri->lineMode = RI_LINES_WAVE;
    for (i = 0; i < DISPLAY_HEIGHT; i++)
    {
        u16 *line = &ri->lines[0][i * 6];
        s32 phase = i * 4 + t * 5;
        line[0] = Sin(phase & 0xFF, amp);
        line[1] = -y;
        line[2] = Sin((phase + 60) & 0xFF, amp / 2);
        line[3] = ri->vofs[2];
        line[4] = Sin((phase + 128) & 0xFF, amp);
        line[5] = 0;
    }
    ri->hofs[0] = Sin((t * 2) & 0xFF, 1);

    i = y + YAKURAY_EYE_L_Y;
    Realm_PlaceSprite(ri->glow[0], YAKURAY_EYE_L_X - Sin((i * 4 + t * 5) & 0xFF, amp), i, eyeL > 0 && t < RI_BEAT(14));
    i = y + YAKURAY_EYE_R_Y;
    Realm_PlaceSprite(ri->glow[1], YAKURAY_EYE_R_X - Sin((i * 4 + t * 5) & 0xFF, amp), i, eyeR > 0 && t < RI_BEAT(14));

    for (i = 0; i < RI_PARTS / 2; i++)   // zielen: uit de poort, in een steeds wijdere kring
    {
        s32 age = t - RI_BEAT(9) - i * 9, a = age * 2 + i * 103, r = 12 + age * 2 / 3;
        Realm_PartFrame(ri->parts[i], RI_TILE_SOUL + ((t / 6 + i) & 3) * 4);
        if (ri->parts[i] != MAX_SPRITES)
            gSprites[ri->parts[i]].oam.priority = (Sin(a & 0xFF, 16) > 0) ? 1 : 2;   // achter hem langs, dan ervoor
        Realm_PlaceSprite(ri->parts[i], 122 + Cos(a & 0xFF, r), 76 + Sin(a & 0xFF, r / 2) - age / 8, age > 0);
    }
    for (; i < RI_PARTS; i++)   // luchtbellen
    {
        s32 age = (t * (4 + i % 3) / 2 + i * 43) % 190;
        Realm_PartFrame(ri->parts[i], RI_TILE_PART + (i & 1));
        Realm_PlaceSprite(ri->parts[i], (i * 83 + 11) % 232 + Sin((age * 4 + i * 30) & 0xFF, 5), 170 - age, TRUE);
    }
    Realm_FadeOut(t, RI_BEAT(15), BLDCNT_EFFECT_DARKEN);
}

static void Realm_Scene(s32 t)
{
    if (sRI->who == RI_KUNTURAY)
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
        FREE_AND_SET_NULL(sRI);
        FadeScreenBlack();
        DestroyTask(taskId);
        return;
    }
}
