// Fully Ungrounded: de opening van de game, voor het titelscherm. Ingevoegd in src/battle_transition.c, na mamallpa_intro.h en
// realm_intro.h (hij gebruikt hun akkers, bladeren, vlammen en hulpjes). Draaiboek van Jordi (22 dec):
//   1. de wereld      Altiplano (112 bpm, maat = 128 beelden): akkers bij zonsopgang (2 maten), dan elke maat een ander landschap:
//                     zoutvlakte, rode lagune, sneeuwbergen, jungle, de grote waterval
//   2. dubbelgevecht  Battle! Trainer (188 bpm, maat = 76,25 beelden), zijn intro van 6 maten: Wagogogon en Gengas vliegen erin en
//                     vallen aan (Flash Cannon, Shadow Ball), dan Nocticue en Picapau (Psybeam, Charge Beam); alles botst
//   3. battle shots   maat 7-14 (het hoofdthema): vier echte aanvalsanimaties (src/fu_opening_shots.c)
//   4. de scherf      maat 15-17: het Realm Trio als schaduwen in een gebroken beeld; hun ogen lichten op, inzoomen tot zwart
//   5. Mamallpa       maat 18-21, schermvullend; dan zwart en het titelscherm
// A, B, Start en Select slaan over. Tijd = echte VBlanks sinds de start van het nummer. Art: tools/grounded/opening.py.
// Een landschap is één beeld van het hele videogeheugen: het wordt tijdens het vorige uitgepakt in het werkgeheugen en springt er in
// één keer in. Het bewegen gebeurt daarom in de VBlank (anders zou het beeld tijdens het uitpakken haperen).

#include "fu_opening_shots.h"
#include "fu_opening_pal.h"
#include "decompress.h"

static const u32 sLand_SaltA[] = INCGFX_U32("graphics/opening/salt_a.bin", ".smol");
static const u32 sLand_SaltB[] = INCGFX_U32("graphics/opening/salt_b.bin", ".smol");
static const u32 sLand_LagoonA[] = INCGFX_U32("graphics/opening/lagoon_a.bin", ".smol");
static const u32 sLand_LagoonB[] = INCGFX_U32("graphics/opening/lagoon_b.bin", ".smol");
static const u32 sLand_SnowA[] = INCGFX_U32("graphics/opening/snow_a.bin", ".smol");
static const u32 sLand_SnowB[] = INCGFX_U32("graphics/opening/snow_b.bin", ".smol");
static const u32 sLand_JungleA[] = INCGFX_U32("graphics/opening/jungle_a.bin", ".smol");
static const u32 sLand_JungleB[] = INCGFX_U32("graphics/opening/jungle_b.bin", ".smol");
static const u32 sLand_FallsA[] = INCGFX_U32("graphics/opening/falls_a.bin", ".smol");
static const u32 sLand_FallsB[] = INCGFX_U32("graphics/opening/falls_b.bin", ".smol");
static const u32 sLand_DuelA[] = INCGFX_U32("graphics/opening/duel_a.bin", ".smol");
static const u32 sLand_DuelB[] = INCGFX_U32("graphics/opening/duel_b.bin", ".smol");
static const u32 sOpening_ProjGfx[] = INCGFX_U32("graphics/opening/projectiles.png", ".4bpp.smol");
static const u32 sOpening_LifeGfx[] = INCGFX_U32("graphics/opening/life.png", ".4bpp");
static const u16 sOpening_FlamigoPal[] = INCGFX_U16("graphics/pokemon/flamigo/overworld_normal.pal", ".gbapal");
static const u32 sOpening_ShardGfx[] = INCGFX_U32("graphics/opening/shards.png", ".8bpp.smol");
static const u32 sOpening_BigGfx[] = INCGFX_U32("graphics/opening/mamallpa.png", ".8bpp.smol");

#define OP_BAR        128                       // Altiplano
#define OP_FIELD_LEN  (2 * OP_BAR)
#define OP_LAND_END   (OP_FIELD_LEN + 5 * OP_BAR)
#define OP_B(n)       (((n) * 4880) >> 8)       // tel n van Battle! Trainer (19,06 beelden)
#define OP_SHOTS      OP_B(24)                  // maat 7
#define OP_SHARD      OP_B(56)                  // maat 15
#define OP_BIG        OP_B(69)
#define OP_END        OP_B(84)
#define OP_LIFE       16                        // sprites in een landschap
#define OP_STAGE_SIZE 0x10000
#define OP_MONS       4                         // Pokémon in een landschap (frontsprites, twee houdingen)
#define OP_MON_SIZE   (128 * TILE_SIZE_4BPP)
#define OP_MON_TILE   512
#define OP_MON_PAL    2                         // 2-5, hun spiegelingen 6-9

enum { LAND_FIELD, LAND_SALT, LAND_LAGOON, LAND_SNOW, LAND_JUNGLE, LAND_FALLS, LAND_DUEL };
enum { PART_LANDS, PART_DUEL, PART_SHOTS, PART_SHARD, PART_BIG };

struct Land
{
    const u32 *gfx[2];         // twee helften van 32 KB
    const u16 *cnt;            // BG3, BG2, BG1, BG0
    const u16 (*pal)[16];
};

static const struct Land sLands[] =
{
    [LAND_SALT] = {{sLand_SaltA, sLand_SaltB}, sLandCnt_salt, sLandPal_salt},
    [LAND_LAGOON] = {{sLand_LagoonA, sLand_LagoonB}, sLandCnt_lagoon, sLandPal_lagoon},
    [LAND_SNOW] = {{sLand_SnowA, sLand_SnowB}, sLandCnt_snow, sLandPal_snow},
    [LAND_JUNGLE] = {{sLand_JungleA, sLand_JungleB}, sLandCnt_jungle, sLandPal_jungle},
    [LAND_FALLS] = {{sLand_FallsA, sLand_FallsB}, sLandCnt_falls, sLandPal_falls},
    [LAND_DUEL] = {{sLand_DuelA, sLand_DuelB}, sLandCnt_duel, sLandPal_duel},
};

struct Opening
{
    u32 start;                 // vblankCounter1 bij de start van het nummer
    u8 *mons;                  // de Pokémon van het volgende landschap, uitgepakt (heap)
    u8 mon[OP_MONS * 2];       // even = Pokémon, oneven = spiegeling
    u8 *stage;                 // het volgende landschap, uitgepakt (heap)
    u8 part, step;
    u8 land;                   // in beeld
    volatile u8 staged;        // klaar in stage (0 = niets)
    u8 sun;
    u8 flowers[ARRAY_COUNT(sMamallpaFlowers)];
    u8 life[OP_LIFE];
    u8 page, shot;
    volatile u8 skip;          // er is op een knop gedrukt (ook tijdens het laden)
    u16 keys;
};

static EWRAM_DATA struct Opening sOpening = {0};

static void CB2_Opening(void);

static s32 Opening_Time(void)
{
    return gMain.vblankCounter1 - sOpening.start;
}

// overslaan: in de VBlank gelezen, zodat een korte druk ook tijdens het uitpakken telt
void VBlankCB_OpeningKeys(void)
{
    u16 now = ~REG_KEYINPUT & KEYS_MASK;
    if (now & ~sOpening.keys & (A_BUTTON | B_BUTTON | START_BUTTON | SELECT_BUTTON))
        sOpening.skip = TRUE;
    sOpening.keys = now;
}

static void VBlankCB_OpeningDuel(void)
{
    VBlankCB_OpeningKeys();
    VBlankCB_Realm();
}

// ---------------------------------------------------------------- de Pokémon in de landschappen
// Echte frontsprites op ware grootte. x en y gelden halverwege het landschap, snelheden in 1/16 pixel per beeld. Wie op de grond staat
// schuift met de grond onder zijn voeten mee. priority: 0 voor alles, 1 achter de voorgrond (BG0), 2 ook achter BG1.
struct LandMon
{
    u16 species;
    u8 land, priority;
    s16 x, y;
    s8 vx, vy;
    u8 flip:1;
    u8 floats:1;               // deint
    u8 beat;                   // wisselt om de zoveel beelden van houding; 0 = eerste, 1 = tweede houding
    u8 mirror;                 // spiegeling zoveel pixels lager (zout, water)
};

static const struct LandMon sLandMons[] =
{
    {SPECIES_KISKIDDO, LAND_FIELD, 1, 128, 40, -15, 2, FALSE, TRUE, 9, 0},
    {SPECIES_PALPACA, LAND_FIELD, 0, 34, 118, -1, 0, TRUE, FALSE, 40, 0},
    {SPECIES_ZAPACHA, LAND_FIELD, 0, 204, 119, -1, 0, FALSE, FALSE, 32, 0},
    {SPECIES_CUYBY, LAND_FIELD, 0, 76, 138, -1, 0, TRUE, FALSE, 24, 0},

    {SPECIES_SALTICONDA, LAND_SALT, 1, 172, 112, -25, 0, FALSE, FALSE, 28, 61},
    {SPECIES_SILICOBRA_REGIONAL, LAND_SALT, 1, 60, 106, -20, 0, TRUE, FALSE, 24, 39},
    {SPECIES_ALTARIA_REGIONAL, LAND_SALT, 2, 120, 34, -10, 0, FALSE, TRUE, 14, 0},

    {SPECIES_FLAMIGO, LAND_LAGOON, 1, 196, 104, -26, 0, FALSE, FALSE, 0, 59},
    {SPECIES_SOULIBRI, LAND_LAGOON, 1, 84, 44, 22, -3, TRUE, TRUE, 6, 0},

    {SPECIES_SKINGUIN, LAND_SNOW, 0, 112, 120, 30, 0, TRUE, FALSE, 20, 0},
    {SPECIES_YETITOWEL, LAND_SNOW, 1, 190, 116, -34, 0, FALSE, FALSE, 20, 0},
    {SPECIES_CLIONICE, LAND_SNOW, 1, 60, 50, -12, 3, FALSE, TRUE, 16, 0},
    {SPECIES_SLOSHIE, LAND_SNOW, 1, 44, 124, -34, 0, FALSE, FALSE, 28, 0},

    {SPECIES_VOLUGO, LAND_JUNGLE, 1, 140, 40, -34, 12, FALSE, TRUE, 8, 0},
    {SPECIES_MOSAGUAR, LAND_JUNGLE, 2, 112, 104, 12, 0, TRUE, FALSE, 12, 0},
    {SPECIES_NOCTICUE, LAND_JUNGLE, 2, 224, 100, -11, 0, FALSE, FALSE, 28, 0},
    {SPECIES_PITALEAP, LAND_JUNGLE, 1, 60, 122, -26, 0, FALSE, FALSE, 26, 0},

    {SPECIES_PICARAIO, LAND_FALLS, 1, 64, 74, 18, -3, TRUE, TRUE, 8, 0},
    {SPECIES_ROWMATE, LAND_FALLS, 1, 140, 112, 10, 0, FALSE, TRUE, 12, 0},
    {SPECIES_HARPIARY, LAND_FALLS, 1, 202, 38, -9, 2, FALSE, TRUE, 1, 0},
};

static const struct LandMon *Opening_LandMons(u32 land, u32 *count)
{
    u32 first = 0, n = 0;
    while (first < ARRAY_COUNT(sLandMons) && sLandMons[first].land != land)
        first++;
    while (first + n < ARRAY_COUNT(sLandMons) && n < OP_MONS && sLandMons[first + n].land == land)
        n++;
    *count = n;
    return &sLandMons[first];
}

static void Opening_UnpackMons(u32 land)
{
    u32 i, count;
    const struct LandMon *mon = Opening_LandMons(land, &count);
    for (i = 0; i < count; i++)
        HandleLoadSpecialPokePic(TRUE, sOpening.mons + i * OP_MON_SIZE, mon[i].species, 0);
}

static void Opening_ShowMons(u32 land)
{
    u32 i, count;
    const struct LandMon *mon = Opening_LandMons(land, &count);
    memset(sOpening.mon, MAX_SPRITES, sizeof(sOpening.mon));
    if (count == 0)
        return;
    DmaCopy32(3, sOpening.mons, (void *)(OBJ_VRAM0 + OP_MON_TILE * TILE_SIZE_4BPP), OP_MONS * OP_MON_SIZE);
    for (i = 0; i < count; i++)
    {
        sOpening.mon[i * 2] = Realm_Sprite(SPRITE_SHAPE(64x64), SPRITE_SIZE(64x64), OP_MON_TILE + i * 128, OP_MON_PAL + i, mon[i].priority, 5 + i);
        if (mon[i].mirror)
            sOpening.mon[i * 2 + 1] = Realm_Sprite(SPRITE_SHAPE(64x64), SPRITE_SIZE(64x64), OP_MON_TILE + i * 128, OP_MON_PAL + OP_MONS + i, mon[i].priority, 20 + i);
    }
}

// t = beelden vanaf het midden van het landschap; kleur: eerst shade (nacht), dan to (wit)
static void Opening_MonScene(s32 t, u16 shade, s32 dark, u16 to, s32 k)
{
    u32 i, j, c, count;
    const struct LandMon *mon = Opening_LandMons(sOpening.land, &count);
    for (i = 0; i < count; i++)
    {
        const u16 *pal = GetMonSpritePalFromSpecies(mon[i].species, FALSE, FALSE);
        s32 x = mon[i].x + (mon[i].vx * t >> 4), y = mon[i].y + (mon[i].vy * t >> 4);
        u32 frame = (mon[i].beat < 2) ? mon[i].beat : ((t + 256) / mon[i].beat) & 1;
        if (mon[i].floats)
            y += Sin((t * 5 + i * 80) & 0xFF, 3);
        for (j = 0; j < 2; j++)
        {
            u8 id = sOpening.mon[i * 2 + j];
            if (id >= MAX_SPRITES)
                continue;
            Realm_PartFrame(id, OP_MON_TILE + i * 128 + frame * 64);
            gSprites[id].oam.matrixNum = (mon[i].flip ? ST_OAM_HFLIP : 0) | (j ? ST_OAM_VFLIP : 0);   // geen animatie, dus zelf spiegelen
            Realm_PlaceSprite(id, x + (j ? Sin((t * 6) & 0xFF, 1) : 0), y + j * mon[i].mirror, x > -32 && x < DISPLAY_WIDTH + 32);
        }
        for (c = 1; c < 16; c++)
        {
            u16 color = Tapu_Blend(pal[c], shade, dark);
            gPlttBufferFaded[OBJ_PLTT_ID(OP_MON_PAL + i) + c] = Tapu_Blend(color, to, k);
            if (mon[i].mirror)
                gPlttBufferFaded[OBJ_PLTT_ID(OP_MON_PAL + OP_MONS + i) + c] = Tapu_Blend(Tapu_Blend(color, (sOpening.land == LAND_SALT) ? RGB(27, 28, 30) : RGB(22, 6, 7), 10), to, k);
        }
    }
}

// ---------------------------------------------------------------- maat 1-2: de akkers
static bool32 Opening_LoadField(void)
{
    u32 i;
    switch (sOpening.step++)
    {
    case 0:
        DecompressDataWithHeaderVram(sMamallpa_SkyTiles, (void *)BG_CHAR_ADDR(0));
        DecompressDataWithHeaderVram(sMamallpa_FarTiles, (void *)BG_CHAR_ADDR(3));
        break;
    case 1:
        DecompressDataWithHeaderVram(sMamallpa_SkyMap, (void *)BG_SCREEN_ADDR(28));
        DecompressDataWithHeaderVram(sMamallpa_FarMap, (void *)BG_SCREEN_ADDR(29));
        DecompressDataWithHeaderVram(sMamallpa_LandMap, (void *)BG_SCREEN_ADDR(31));
        for (i = 0; i < ARRAY_COUNT(sSheets_Mamallpa); i++)
            if (sSheets_Mamallpa[i].tag == MM_TAG_SUN || sSheets_Mamallpa[i].tag == MM_TAG_FLOWER)
                LoadSpriteSheet(&sSheets_Mamallpa[i]);
        Opening_UnpackMons(LAND_FIELD);
        break;
    default:
        SetGpuReg(REG_OFFSET_BG3CNT, BGCNT_PRIORITY(3) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(28) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(3) | BGCNT_SCREENBASE(29) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(31) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG3_ON | DISPCNT_BG2_ON | DISPCNT_OBJ_ON);
        sRI->bg0 = TRUE;
        sRI->bg1 = FALSE;
        memset(sOpening.flowers, MAX_SPRITES, sizeof(sOpening.flowers));
        sOpening.sun = Mamallpa_CreateSprite(&sTemplate_MamallpaSun, 172, 140, 20);
        Opening_ShowMons(LAND_FIELD);
        return TRUE;
    }
    return FALSE;
}

static void Opening_FieldScene(s32 t)
{
    static const u16 (*const sPals[])[16] = {sMamallpaPal_Sky, sMamallpaPal_Far, NULL, sMamallpaPal_Land};
    struct RealmIntro *ri = sRI;
    s32 i, p, from = 0, k, black, white, dark;

    k = Realm_Ramp(t, 10, OP_BAR) >> 4;             // nacht wordt ochtend wordt dag
    if (t >= OP_BAR)
    {
        from = 1;
        k = Realm_Ramp(t, OP_BAR, OP_FIELD_LEN + 30) >> 4;
    }
    black = 16 - (Realm_Ramp(t, 0, 50) >> 4);
    white = Realm_Ramp(t, OP_FIELD_LEN - 8, OP_FIELD_LEN) >> 4;
    dark = max(black, 8 - (Realm_Ramp(t, 0, OP_BAR) >> 5));
    for (p = 0; p < 4; p++)
        for (i = 1; i < 16 && sPals[p] != NULL; i++)
            gPlttBufferFaded[p * 16 + i] = Tapu_Blend(Tapu_Blend(Tapu_Blend(sPals[p][from][i], sPals[p][from + 1][i], k), RGB_BLACK, black), RGB_WHITE, white);
    for (i = 1; i < 16; i++)
    {
        gPlttBufferFaded[OBJ_PLTT_ID(MM_OBJPAL) + i] = Tapu_Blend(sMamallpaPal_Sun[i], RGB_WHITE, white);
        gPlttBufferFaded[OBJ_PLTT_ID(MM_OBJPAL + 1) + i] = Tapu_Blend(Tapu_Blend(sMamallpaPal_Cantuta[i], RGB(2, 2, 8), dark), RGB_WHITE, white);
        gPlttBufferFaded[OBJ_PLTT_ID(MM_OBJPAL + 2) + i] = Tapu_Blend(Tapu_Blend(sMamallpaPal_Lila[i], RGB(2, 2, 8), dark), RGB_WHITE, white);
    }
    Opening_MonScene(t - OP_BAR, RGB(2, 2, 8), dark, RGB_WHITE, white);
    gPlttBufferFaded[0] = gPlttBufferFaded[10];
    ri->lineMode = RI_LINES_NONE;
    ri->hofs[0] = t / 16;
    ri->hofs[2] = t / 40;
    if (sOpening.sun < MAX_SPRITES)
        gSprites[sOpening.sun].y = Realm_Lerp(146, 72, Realm_Ease(t, 24, OP_FIELD_LEN));
    for (i = 0; i < (s32)ARRAY_COUNT(sMamallpaFlowers); i++)   // de cantuta's gaan open, van het midden naar buiten
    {
        struct Sprite *sprite;
        if (sOpening.flowers[i] == MAX_SPRITES && t >= OP_BAR / 2 + i * 7)
        {
            sOpening.flowers[i] = Mamallpa_CreateSprite(&sTemplate_MamallpaFlower, 0, 0, 10);
            if (sOpening.flowers[i] < MAX_SPRITES)
            {
                gSprites[sOpening.flowers[i]].oam.paletteNum = MM_OBJPAL + 1 + (i % 3 == 1);
                gSprites[sOpening.flowers[i]].hFlip = i & 1;
            }
        }
        if (sOpening.flowers[i] >= MAX_SPRITES)
            continue;
        sprite = &gSprites[sOpening.flowers[i]];
        sprite->x = sMamallpaFlowers[i][0] - ri->hofs[0] - (Sin((t * 3 + sMamallpaFlowers[i][0]) & 0xFF, 2) + 2) / 2;
        sprite->y = sMamallpaFlowers[i][1] - 7;
    }
}

// ---------------------------------------------------------------- de landschappen
// het klaargezette landschap in één keer in beeld (het beeld is dan effen wit)
static void Opening_ShowLand(u32 land)
{
    const struct Land *l = &sLands[land];
    u32 i;

    DmaStop(0);
    DmaCopy32(3, sOpening.stage, (void *)VRAM, OP_STAGE_SIZE);
    for (i = 0; i < 4; i++)
        SetGpuReg(REG_OFFSET_BG3CNT - i * 2, l->cnt[i]);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG3_ON | DISPCNT_BG2_ON | DISPCNT_OBJ_ON);
    memset(sRI->hofs, 0, sizeof(sRI->hofs));
    memset(sRI->vofs, 0, sizeof(sRI->vofs));
    sRI->lineMode = RI_LINES_NONE;
    sRI->bg0 = sRI->bg1 = TRUE;
    sRI->bldcnt = 0;
    ResetSpriteData();
    memset(sOpening.life, MAX_SPRITES, sizeof(sOpening.life));
    Opening_ShowMons(land);
    if (land == LAND_LAGOON || land == LAND_SNOW)
    {
        CpuCopy32(sOpening_LifeGfx, (void *)OBJ_VRAM0, sizeof(sOpening_LifeGfx));
        for (i = 0; i < OP_LIFE; i++)
        {
            if (land == LAND_SNOW)
                sOpening.life[i] = Realm_Sprite(SPRITE_SHAPE(8x8), SPRITE_SIZE(8x8), 16 + (i & 1), 1, 0, 0);
            else if (i < 12)   // even = Flamigo, oneven = zijn spiegeling
                sOpening.life[i] = Realm_Sprite(SPRITE_SHAPE(32x32), SPRITE_SIZE(32x32), 0, i & 1, 1, 10 + (i & 1));
        }
    }
    sOpening.land = land;
    sOpening.staged = 0;
}

static void Opening_LandPalette(const u16 (*pal)[16], u16 to, s32 k)
{
    u32 p, i;
    for (p = 0; p < 4; p++)
        for (i = 1; i < 16; i++)
            gPlttBufferFaded[p * 16 + i] = Tapu_Blend(pal[p][i], to, k);
    for (i = 1; i < 16; i++)
    {
        gPlttBufferFaded[OBJ_PLTT_ID(0) + i] = Tapu_Blend(sOpening_FlamigoPal[i], to, k);
        gPlttBufferFaded[OBJ_PLTT_ID(1) + i] = (sOpening.land == LAND_SNOW) ? RGB_WHITE : Tapu_Blend(Tapu_Blend(sOpening_FlamigoPal[i], RGB(22, 6, 7), 10), to, k);
    }
}

// grond in perspectief: per beeldlijn een eigen snelheid (camera = pixels op de onderste lijn)
static void Opening_GroundLines(s32 t, s32 horizon, s32 camera, s32 farX)
{
    struct RealmIntro *ri = sRI;
    s32 i;
    ri->lineMode = RI_LINES_WAVE;
    for (i = 0; i < DISPLAY_HEIGHT; i++)
    {
        u16 *line = &ri->lines[0][i * 6];
        s32 d = i - horizon + 3;
        line[0] = 136 + (d > 0 ? (camera - 128) * d / (DISPLAY_HEIGHT - horizon + 3) : 0);
        line[1] = 0;
        line[2] = farX + ((d > 3) ? Sin((i * 11 + t * 5) & 0xFF, 2) : 0);   // spiegeling rimpelt
        line[3] = 0;
        line[4] = ri->hofs[3];
        line[5] = 0;
    }
}

static void Opening_LandScene(s32 t)
{
    static const struct { s16 x; u8 y; } sFlock[] = {{70, 100}, {112, 104}, {190, 99}, {228, 112}, {300, 118}, {30, 126}};
    struct RealmIntro *ri = sRI;
    s32 i, white;

    white = max(16 - (Realm_Ramp(t, 0, 10) >> 4), Realm_Ramp(t, OP_BAR - 7, OP_BAR - 1) >> 4);
    if (sOpening.land == LAND_FALLS)
        white = max(16 - (Realm_Ramp(t, 0, 10) >> 4), Realm_Ramp(t, OP_BAR - 24, OP_BAR - 1) >> 4);
    Opening_LandPalette(sLands[sOpening.land].pal, RGB_WHITE, white);
    Opening_MonScene(t - OP_BAR / 2, RGB_WHITE, 0, RGB_WHITE, white);
    gPlttBufferFaded[0] = RGB_WHITE;
    switch (sOpening.land)
    {
    case LAND_SALT:
        ri->hofs[3] = t / 6;
        ri->hofs[0] = t * 5 / 2;
        Opening_GroundLines(t, 78, t * 2, t / 3);
        break;
    case LAND_LAGOON:
        ri->hofs[3] = t / 6;
        ri->hofs[0] = t * 3;
        Opening_GroundLines(t, 86, t * 2, t / 3);
        for (i = 0; i < 6; i++)
        {
            s32 y = sFlock[i].y, x = sFlock[i].x - (t * 2 - 128) * (y - 83) / 77;
            Realm_PlaceSprite(sOpening.life[i * 2], x, y - 12, TRUE);
            Realm_PlaceSprite(sOpening.life[i * 2 + 1], x + Sin((t * 6 + i * 50) & 0xFF, 1), y + 17, TRUE);
            if (sOpening.life[i * 2 + 1] < MAX_SPRITES)
            {
                gSprites[sOpening.life[i * 2]].hFlip = i & 1;
                gSprites[sOpening.life[i * 2 + 1]].hFlip = i & 1;
                gSprites[sOpening.life[i * 2 + 1]].vFlip = TRUE;
            }
        }
        break;
    case LAND_SNOW:
        ri->hofs[3] = t / 8;
        ri->hofs[2] = t / 3;
        ri->hofs[1] = t;
        ri->hofs[0] = t * 3;
        for (i = 0; i < OP_LIFE; i++)
        {
            s32 speed = 3 + (i & 1) * 2 + (i % 3);
            Realm_PlaceSprite(sOpening.life[i], (i * 67 + 1024 - t * speed / 2 + Sin((t * 2 + i * 37) & 0xFF, 8)) % 256 - 8, (i * 41 + t * speed / 3) % 176 - 8, TRUE);
        }
        break;
    case LAND_JUNGLE:
        ri->hofs[3] = t / 8;
        ri->hofs[2] = t * 2 / 3;
        ri->hofs[1] = t * 3 / 2;
        ri->hofs[0] = t * 5 / 2;
        break;
    case LAND_FALLS:
        ri->hofs[3] = ri->hofs[2] = ri->hofs[1] = t / 4;
        ri->hofs[0] = t;
        ri->vofs[3] = -t * 5;
        ri->vofs[2] = ri->vofs[1] = Realm_Lerp(14, 0, Realm_Ease(t, 0, OP_BAR));
        ri->vofs[0] = ri->vofs[1] / 2;
        break;
    }
}

static void VBlankCB_OpeningLands(void)
{
    s32 t = Opening_Time() + 1;   // het volgende beeld

    VBlankCB_OpeningKeys();
    VBlankCB_Realm();
    if (sOpening.step != 0xFF || sOpening.part != PART_LANDS)
        return;
    if (t < OP_FIELD_LEN)
    {
        Opening_FieldScene(t);
    }
    else
    {
        u32 land = min(LAND_SALT + (t - OP_FIELD_LEN) / OP_BAR, LAND_FALLS);
        if (land != sOpening.land && sOpening.staged == land)
            Opening_ShowLand(land);
        if (land == sOpening.land)
            Opening_LandScene(t - OP_FIELD_LEN - (land - LAND_SALT) * OP_BAR);
    }
    AnimateSprites();
    BuildOamBuffer();
}

// ---------------------------------------------------------------- het dubbelgevecht
enum { OBJ_WAGO, OBJ_GENGAS, OBJ_NOCTI, OBJ_PICA, OBJ_LIGHT, OBJ_SHADOW, OBJ_TIP, OBJ_RINGS, OBJ_SPARKS = OBJ_RINGS + 4, OBJ_COUNT = OBJ_SPARKS + 8 };
#define OP_TILE_PROJ 384      // per 64: light 0-1, shadow 0-1, ring; daarna vonken
#define OP_TILE_SPARK (OP_TILE_PROJ + 5 * 64)
#define sDuelObj (sRI->parts)  // 20 + 17 + 8 plekken achter elkaar (parts, blocks, flames)
STATIC_ASSERT(OBJ_COUNT <= RI_PARTS + RI_BLOCKS + RI_FLAMES, sOpeningDuelSprites);

static const u16 sDuelSpecies[] = {SPECIES_WAGOGOGON, SPECIES_GENGAS, SPECIES_NOCTICUE, SPECIES_PICAPAU};

static void Opening_LoadDuel(void)
{
    u32 i;
    u8 *obj = (u8 *)&sRI->parts;

    Opening_ShowLand(LAND_DUEL);
    for (i = 0; i < 4; i++)
    {
        HandleLoadSpecialPokePic(i < 2, sOpening.stage, sDuelSpecies[i], 0);
        CpuCopy32(sOpening.stage, (void *)(OBJ_VRAM0 + (i < 2 ? i * 128 : 256 + (i - 2) * 64) * TILE_SIZE_4BPP), (i < 2 ? 128 : 64) * TILE_SIZE_4BPP);
    }
    DecompressDataWithHeaderVram(sOpening_ProjGfx, (void *)(OBJ_VRAM0 + OP_TILE_PROJ * TILE_SIZE_4BPP));
    for (i = 0; i < OBJ_COUNT; i++)
    {
        u32 tile = 0, pal, pri = 1, sub = 10;
        if (i < 4)
            tile = (i < 2) ? i * 128 : 256 + (i - 2) * 64, pal = i, sub = 20 + i;
        else if (i == OBJ_LIGHT)
            tile = OP_TILE_PROJ, pal = 4;
        else if (i == OBJ_TIP)
            tile = OP_TILE_PROJ, pal = 7;
        else if (i == OBJ_SHADOW)
            tile = OP_TILE_PROJ + 128, pal = 5;
        else if (i < OBJ_SPARKS)
            tile = OP_TILE_PROJ + 256, pal = 6;
        else
            tile = OP_TILE_SPARK, pal = 4 + (i & 3), sub = 5;
        if (i >= OBJ_SPARKS)
            obj[i] = Realm_Sprite(SPRITE_SHAPE(16x16), SPRITE_SIZE(16x16), tile, pal, pri, sub);
        else
            obj[i] = Realm_Sprite(SPRITE_SHAPE(64x64), SPRITE_SIZE(64x64), tile, pal, pri, sub);
    }
}

// sprite met midden (x, y), zoom (256 = ware grootte, hoogstens 512) en draaiing, matrix m
static void Opening_Place(u32 which, u32 m, s32 x, s32 y, s32 zoom, u32 angle, bool32 show)
{
    u8 id = ((u8 *)&sRI->parts)[which];
    struct Sprite *sprite;
    s32 c, s;
    u32 mode;

    if (id == MAX_SPRITES)
        return;
    sprite = &gSprites[id];
    zoom = max(zoom, 16);
    c = Cos(angle & 0xFF, 256) * 256 / zoom;
    s = Sin(angle & 0xFF, 256) * 256 / zoom;
    SetOamMatrix(m, c, s, -s, c);
    // dubbel zo groot vak alleen als het moet: per beeldlijn is er maar plaats voor een paar grote
    mode = (zoom > 256 || (angle & 0x3F)) ? ST_OAM_AFFINE_DOUBLE : (zoom == 256 && angle == 0) ? ST_OAM_AFFINE_OFF : ST_OAM_AFFINE_NORMAL;
    if ((zoom <= 256 && which >= OBJ_LIGHT))
        mode = ST_OAM_AFFINE_NORMAL;
    sprite->oam.affineMode = mode;
    sprite->oam.matrixNum = (mode == ST_OAM_AFFINE_OFF) ? 0 : m;
    CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, mode);
    Realm_PlaceSprite(id, x, y, show && x > -124 && x < DISPLAY_WIDTH + 124 && y > -60 && y < 223);
}

static void Opening_Tile(u32 which, u32 tile)
{
    Realm_PartFrame(((u8 *)&sRI->parts)[which], tile);
}

// vonken die van een punt naar buiten spatten
static void Opening_Sparks(s32 t, s32 x, s32 y, s32 reach, bool32 show)
{
    s32 i;
    for (i = 0; i < 8; i++)
    {
        s32 age = (t * 4 + i * 11) % 32, r = age * reach / 32;
        u8 id = ((u8 *)&sRI->parts)[OBJ_SPARKS + i];
        Opening_Tile(OBJ_SPARKS + i, OP_TILE_SPARK + (age > 16) * 4);
        Realm_PlaceSprite(id, x + Cos((i * 97 + t) & 0xFF, r), y + Sin((i * 97 + t) & 0xFF, r), show);
    }
}

// Charge Beam: getekende straal op BG1 (vier beelden onder elkaar), begint als punt op (x0, y); x1 = zijn kop, met een lichtbal erop
static void Opening_Beam(s32 t, s32 x0, s32 x1, s32 y)
{
    sRI->window = TRUE;
    sRI->win0v = WIN_RANGE(max(y - 32, 0), y + 32);
    sRI->winin = WININ_WIN0_ALL | WININ_WIN1_ALL;
    sRI->winout = WINOUT_WIN01_ALL & ~WINOUT_WIN01_BG1;
    SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(x0, min(x1, DISPLAY_WIDTH)));
    sRI->bg1 = TRUE;
    sRI->hofs[1] = -x0;
    sRI->vofs[1] = ((t >> 1) & 3) * 64 + 32 - y;
    Opening_Tile(OBJ_TIP, OP_TILE_PROJ + ((t >> 1) & 1) * 64);
    Opening_Place(OBJ_TIP, 12, x1, y, 190, t * 7, x1 < DISPLAY_WIDTH + 30);
}

static void Opening_DuelMon(u32 who, s32 x, s32 y, s32 zoom, u32 frame, bool32 show)
{
    if (who < 2)
        Opening_Tile(who, who * 128 + frame * 64);
    Opening_Place(who, who, x, y, zoom, 0, show);
}

static void Opening_DuelScene(s32 t, s32 last)
{
    struct RealmIntro *ri = sRI;
    s32 i, k, p, flash = 0, shake = 0, speed, charge;
    bool32 ours = (t >= OP_B(8) && t < OP_B(16)), clash = (t >= OP_B(16));
    const s32 base = ours ? OP_B(8) : 0;

    for (i = 0; i < OBJ_COUNT; i++)
        Realm_PlaceSprite(((u8 *)&ri->parts)[i], 0, 0, FALSE);

    ri->window = ri->bg1 = FALSE;
    if (!clash)
    {
        // twee aan twee: erin vliegen (tel 0 en 2), opladen, vuren (tel 4 en 5), wit op tel 8
        s32 a = ours ? OBJ_NOCTI : OBJ_WAGO, side = ours ? -1 : 1;
        s32 inA = Realm_Ease(t, base, base + 26), inB = Realm_Ease(t, base + OP_B(2), base + OP_B(2) + 26);
        s32 ax = ours ? 62 : 84, ay = ours ? 112 : 96, bx = ours ? 136 : 178, by = ours ? 100 : 60;
        s32 fireA = base + OP_B(4), fireB = base + OP_B(5) + 6;

        if (last < base + 1 || (last < base + OP_B(2) && t >= base + OP_B(2)))
            PlayCry_NormalNoDucking(sDuelSpecies[a + (t >= base + OP_B(2))], side * 30, 100, CRY_PRIORITY_NORMAL);
        if (last < fireA && t >= fireA)
            PlaySE(ours ? SE_M_PSYBEAM : SE_M_HYPER_BEAM);
        if (last < fireB && t >= fireB)
            PlaySE(ours ? SE_M_THUNDERBOLT : SE_M_FAINT_ATTACK);
        flash = 16 - (Realm_Ramp(t, base, base + 10) >> 4);
        flash = max(flash, Realm_Ramp(t, base + OP_B(8) - 10, base + OP_B(8) - 2) >> 4);
        ax += Realm_Lerp(side * 220, 0, inA) + Sin((t * 3) & 0xFF, 4);
        bx += Realm_Lerp(side * 220, 0, inB) + Sin((t * 3 + 90) & 0xFF, 4);
        ay += Realm_Lerp(ours ? 40 : -40, 0, inA) + Sin((t * 5) & 0xFF, 3);
        by += Realm_Lerp(ours ? 40 : -40, 0, inB) + Sin((t * 5 + 70) & 0xFF, 3);
        if (t >= fireA)
            ax += side * max(10 - (t - fireA), 0);     // terugslag
        if (t >= fireB)
            bx += side * max(10 - (t - fireB), 0);
        Opening_DuelMon(a, ax, ay, Realm_Lerp(512, 384, inA), t >= fireA - 16, TRUE);
        Opening_DuelMon(a + 1, bx, by, Realm_Lerp(512, 384, inB), t >= fireB - 16, t >= base + OP_B(2));
        charge = Realm_Ramp(t, base + OP_B(3), fireA);
        if (!ours)
        {
            // Flash Cannon laadt op en komt op de camera af; Shadow Ball erachteraan
            k = Realm_Ramp(t, fireA, base + OP_B(8));
            k = k * k >> 8;
            Opening_Tile(OBJ_LIGHT, OP_TILE_PROJ + ((t >> 2) & 1) * 64);
            Opening_Place(OBJ_LIGHT, 4, Realm_Lerp(ax - 34, 40, k), Realm_Lerp(ay + 2, 122, k), (t < fireA) ? charge / 2 : Realm_Lerp(128, 512, k), t * 3, charge > 0);
            k = Realm_Ramp(t, fireB, base + OP_B(8) + 6);
            k = k * k >> 8;
            charge = Realm_Ramp(t, base + OP_B(4), fireB);
            Opening_Tile(OBJ_SHADOW, OP_TILE_PROJ + 128 + ((t >> 2) & 1) * 64);
            Opening_Place(OBJ_SHADOW, 5, Realm_Lerp(bx - 36, 128, k), Realm_Lerp(by + 18, 124, k), (t < fireB) ? charge / 2 : Realm_Lerp(128, 512, k), -t * 4, charge > 0);
            Opening_Sparks(t, (t < fireB) ? ax - 34 : bx - 36, (t < fireB) ? ay + 2 : by + 18, 40, t >= base + OP_B(3));
        }
        else
        {
            // Psybeam: ringen achter elkaar; Charge Beam: een rechte straal
            for (i = 0; i < 4; i++)
            {
                s32 age = t - fireA - i * 9;
                Opening_Place(OBJ_RINGS + i, 8 + i, ax + 30 + age * 5, ay - 20 - age * 5 / 3, min(80 + age * 7, 256), 0xF0, age >= 0);
            }
            charge = Realm_Ramp(t, base + OP_B(4), fireB);
            k = t - fireB;
            Opening_Tile(OBJ_LIGHT, OP_TILE_PROJ + ((t >> 2) & 1) * 64);
            if (k >= 0)
                Opening_Beam(t, bx + 34, bx + 34 + k * 16, by - 12);
            Opening_Place(OBJ_LIGHT, 4, bx + 34, by - 12, (k < 0) ? charge * 3 / 4 : max(192 - k * 12, 84) + Sin((t * 16) & 0xFF, 12), t * 5, charge > 0);
            Opening_Sparks(t, (t < fireB) ? ax + 34 : bx + 34, (t < fireB) ? ay - 16 : by - 12, 44, t >= base + OP_B(3));
        }
        if (t >= fireA)
            shake = ((t >> 1) & 1) ? 2 : -2;
        speed = 6;
    }
    else
    {
        // alles botst: links wij, rechts zij
        s32 push = Realm_Ramp(t, OP_B(20), OP_B(24));
        p = Realm_Ease(t, OP_B(16), OP_B(17) + 8);
        k = 122 + Sin((t * 4) & 0xFF, 10);
        if (last < OP_B(18) && t >= OP_B(18))
            PlaySE(SE_M_EXPLOSION);
        flash = max(16 - (Realm_Ramp(t, OP_B(16), OP_B(16) + 10) >> 4), Realm_Ramp(t, OP_B(23) - 6, OP_B(24) - 3) >> 4);
        if (t >= OP_B(18))
            flash = max(flash, 12 - (t - OP_B(18)));
        Opening_DuelMon(OBJ_NOCTI, Realm_Lerp(-60, 34, p), 124 + Sin((t * 5) & 0xFF, 2), 256, 0, TRUE);
        Opening_DuelMon(OBJ_PICA, Realm_Lerp(-90, 40, p), 62 + Sin((t * 5 + 60) & 0xFF, 2), 256, 0, TRUE);
        Opening_DuelMon(OBJ_WAGO, Realm_Lerp(320, 206, p), 116 + Sin((t * 5 + 20) & 0xFF, 2), 256, 1, TRUE);
        Opening_DuelMon(OBJ_GENGAS, Realm_Lerp(300, 200, p), 48 + Sin((t * 5 + 90) & 0xFF, 2), 256, 1, TRUE);
        if (t >= OP_B(17))
        {
            s32 a = Realm_Ramp(t, OP_B(17), OP_B(18));
            for (i = 0; i < 4; i++)
            {
                s32 u = (t * 6 + i * 64) & 0xFF;
                if (t < OP_B(18))
                    u = u * a >> 8;
                Opening_Place(OBJ_RINGS + i, 8 + i, Realm_Lerp(58, k - 8, u), Realm_Lerp(118, 84, u), 90 + (u >> 1), 0xF4, TRUE);
            }
            Opening_Beam(t, 54, Realm_Lerp(54, k, a), 70);
            Opening_Tile(OBJ_LIGHT, OP_TILE_PROJ + ((t >> 2) & 1) * 64);
            Opening_Tile(OBJ_SHADOW, OP_TILE_PROJ + 128 + ((t >> 2) & 1) * 64);
            if (t < OP_B(18))
            {
                Opening_Place(OBJ_LIGHT, 4, Realm_Lerp(180, k + 6, a), Realm_Lerp(118, 90, a), 200, t * 3, TRUE);
                Opening_Place(OBJ_SHADOW, 5, Realm_Lerp(176, k + 6, a), Realm_Lerp(54, 70, a), 200, -t * 4, TRUE);
            }
            else
            {
                Opening_Place(OBJ_LIGHT, 4, k, 80, Realm_Lerp(260, 512, push), t * 3, TRUE);
                Opening_Place(OBJ_SHADOW, 5, k + 24, 80 + Sin((t * 7) & 0xFF, 5), Realm_Lerp(200, 256, push), -t * 4, TRUE);
                shake = ((t >> 1) & 1) ? 3 : -3;
            }
        }
        Opening_Sparks(t, k, 80, 90, t >= OP_B(18));
        speed = 5;
    }

    if (ours || (clash && (t & 8) && t >= OP_B(18)))
        Opening_LandPalette(sLandPal_duelOurs, RGB_WHITE, flash);
    else
        Opening_LandPalette(sLandPal_duel, RGB_WHITE, flash);
    gPlttBufferFaded[0] = RGB_WHITE;
    for (p = 0; p < 4; p++)
    {
        const u16 *mon = GetMonSpritePalFromSpecies(sDuelSpecies[p], FALSE, FALSE);
        for (i = 1; i < 16; i++)
        {
            gPlttBufferFaded[OBJ_PLTT_ID(p) + i] = Tapu_Blend(mon[i], RGB_WHITE, flash);
            gPlttBufferFaded[OBJ_PLTT_ID(4 + p) + i] = Tapu_Blend(sProjPal[p][i], RGB_WHITE, flash);
        }
    }
    // de snelheidslijnen: bij hen naar links, bij ons naar rechts
    if (ours)
        speed = -speed;
    ri->hofs[3] = t * speed;
    ri->hofs[2] = t * speed * 2;
    ri->hofs[0] = t * speed * 3 / 2 + shake;
    ri->vofs[0] = ri->vofs[3] = ri->vofs[2] = shake;
}

// ---------------------------------------------------------------- battle shots
static const u8 sShotEnd[] = {10, 16, 23, 32};   // tellen na OP_SHOTS: de langste animaties krijgen de meeste tijd
static const struct FuShot sShots[] =
{
    {SPECIES_PYROWYRM, SPECIES_COSMODOME, MOVE_GRAND_FINALE, BATTLE_ENVIRONMENT_GRASS, FALSE, 34},
    {SPECIES_KUDORO, SPECIES_GLYPTITAN, MOVE_TWIN_BLADES, BATTLE_ENVIRONMENT_CAVE, FALSE, 4},
    {SPECIES_ORBIWATCH, SPECIES_PITAREX, MOVE_ORBITAL_STRIKE, BATTLE_ENVIRONMENT_GRASS, TRUE, 10},
    {SPECIES_SINGULORD, SPECIES_MOSAGUAR, MOVE_DRACO_METEOR, BATTLE_ENVIRONMENT_CAVE, TRUE, 2},
};

// ---------------------------------------------------------------- bitmapscènes (mode 4): de scherf en Mamallpa
static void VBlankCB_Bitmap(void)
{
    VBlankCB_OpeningKeys();
    DmaStop(0);
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    if (sRI == NULL)
        return;
    SetGpuReg(REG_OFFSET_BG2PA, sRI->affine[0]);
    SetGpuReg(REG_OFFSET_BG2PB, 0);
    SetGpuReg(REG_OFFSET_BG2PC, 0);
    SetGpuReg(REG_OFFSET_BG2PD, sRI->affine[3]);
    REG_BG2X = sRI->affineX;
    REG_BG2Y = sRI->affineY;
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_4 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG2_ON | DISPCNT_OBJ_ON | (sOpening.page ? (1 << 4) : 0));
}

static void Opening_LoadBitmap(const u32 *gfx)
{
    CpuFill16(RGB_BLACK, gPlttBufferFaded, PLTT_SIZE);
    ResetSpriteData();
    DecompressDataWithHeaderWram(gfx, sOpening.stage);
    CpuCopy32(sOpening.stage, (void *)VRAM, RI_STILL_SIZE);
    sOpening.page = 0;
    sRI->affine[0] = sRI->affine[3] = 256;
    sRI->affineX = sRI->affineY = 0;
}

// elke scherf zoomt in op zijn eigen punt; de breuken blijven staan
struct ShardSpan { const u8 *row; u16 *dest; s32 u, du, count; };

static __attribute__((noinline, section(".iwram.code"), target("arm"), long_call)) void Opening_DrawSpan(const struct ShardSpan *s)
{
    const u8 *row = s->row;
    u16 *dest = s->dest;
    s32 u = s->u, du = s->du, n = s->count;
    while (n-- > 0)
    {
        u32 a = row[u >> 16];
        u += du;
        *dest++ = a | row[u >> 16] << 8;
        u += du;
    }
}

static void Opening_DrawShards(const s32 *zoom)
{
    static const u8 sCenter[][2] = {{14, 91}, {104, 41}, {162, 82}};   // net naast de ogen: het donker in
    u16 *page = (u16 *)(sOpening.page ? VRAM : VRAM + 0xA000);
    struct ShardSpan span;
    s32 y, i;

    for (y = 0; y < DISPLAY_HEIGHT; y++)
    {
        const u8 *sp = sShardSpans[y];
        s32 from[3] = {0, sp[1], sp[3]}, to[3] = {sp[0], sp[2], DISPLAY_WIDTH};
        for (i = 0; i < 3; i++)
        {
            s32 a = (from[i] + 1) & ~1, b = to[i] & ~1, cx = sCenter[i][0], cy = sCenter[i][1];
            if (a >= b)
                continue;
            span.du = 0x1000000 / zoom[i];             // zoom 256 = ware grootte
            span.row = &sOpening.stage[(cy + (y - cy) * 256 / zoom[i]) * DISPLAY_WIDTH];
            span.u = (cx << 16) + 0x8000 + (a - cx) * span.du;
            span.dest = page + y * (DISPLAY_WIDTH / 2) + a / 2;
            span.count = (b - a) / 2;
            Opening_DrawSpan(&span);
        }
    }
    sOpening.page ^= 1;
}

#define OP_SHARD_LEAVES 10
#define OP_SHARD_FLAMES 3

static void Opening_LoadShards(void)
{
    u32 i;
    Opening_LoadBitmap(sOpening_ShardGfx);
    DecompressDataWithHeaderVram(sRealm_FlameGfx, (void *)(OBJ_VRAM0 + 512 * TILE_SIZE_4BPP));   // mode 4: alleen tiles vanaf 512
    CpuCopy16(sRealm_LeafGfx, (void *)(OBJ_VRAM0 + RI_TILE_PART * TILE_SIZE_4BPP), sizeof(sRealm_LeafGfx));
    for (i = 0; i < OP_SHARD_LEAVES; i++)
        sRI->parts[i] = Realm_Sprite(SPRITE_SHAPE(8x8), SPRITE_SIZE(8x8), RI_TILE_PART, 1, 0, 1);
    for (i = 0; i < OP_SHARD_FLAMES; i++)
        sRI->flames[i] = Realm_Sprite(SPRITE_SHAPE(32x64), SPRITE_SIZE(32x64), 512, 2, 0, 5);
}

static void Opening_ShardScene(s32 t, s32 last)
{
    // Kunturay, Pumakay, Yakuray: wanneer de scherf er is, en wanneer de ogen
    static const u8 sIn[] = {0, 2, 4}, sEyes[] = {6, 7, 8};
    static const u8 sFlamePos[][2] = {{134, 142}, {126, 156}, {230, 112}};
    static const u8 sOrder[] = {1, 0, 2};
    s32 i, s, zoom[3], start = OP_B(9), away = Realm_Ramp(t, OP_B(9), OP_B(12) + 8);

    for (s = 0; s < 3; s++)
    {
        s32 in = Realm_Ramp(t, OP_B(sIn[s]), OP_B(sIn[s]) + 12), black, white, lit;
        const u16 *pal = &sShardPal[1 + s * 80];
        if (last < OP_B(sIn[s]) + 1 && t >= OP_B(sIn[s]))
            PlaySE(SE_M_ICY_WIND);
        if (last < OP_B(sEyes[s]) && t >= OP_B(sEyes[s]))
            PlaySE(SE_M_DETECT);
        white = (t >= OP_B(sIn[s])) ? 16 - (in >> 4) : 0;
        black = (t >= OP_B(sIn[s])) ? 0 : 16;
        // de zon ademt, de rest wacht; vanaf de ogen wordt het donkerder
        black = max(black, (Realm_Ramp(t, OP_B(6), OP_B(8)) >> 7) + Sin((t * 6 + s * 80) & 0xFF, 1) + (away * 14 >> 8));
        black = min(max(black, 0), 16);
        for (i = 0; i < 77; i++)
            gPlttBufferFaded[1 + s * 80 + i] = Tapu_Blend(Tapu_Blend(pal[i], RGB_BLACK, black), RGB_WHITE, white);
        lit = Realm_Ramp(t, OP_B(sEyes[s]), OP_B(sEyes[s]) + 8) >> 4;
        gPlttBufferFaded[78 + s * 80] = Tapu_Blend(Tapu_Blend(Tapu_Blend(pal[77], pal[78], lit), RGB_BLACK, max(black * (16 - lit) / 16, (Realm_Ramp(away, 120, 200) >> 4))), RGB_WHITE, white);
    }
    gPlttBufferFaded[0] = RGB_BLACK;
    for (i = 1; i < 16; i++)
    {
        s32 k = (t < OP_B(2)) ? 16 : 0;
        gPlttBufferFaded[OBJ_PLTT_ID(1) + i] = Tapu_Blend(sRealmPal_Leaf[0][i], RGB_BLACK, k);
        k = (t < OP_B(4)) ? 16 : 0;
        gPlttBufferFaded[OBJ_PLTT_ID(2) + i] = Tapu_Blend(sRealmPal_Flame[0][i], RGB_BLACK, k);
    }
    for (i = 0; i < OP_SHARD_LEAVES; i++)   // bladeren draaien om Pumakay heen
    {
        s32 a = t * 2 + i * 26, x = 58 + Cos(a & 0xFF, 50 + away), y = 112 + Sin(a & 0xFF, 34 + away) + Sin((t * 5 + i * 60) & 0xFF, 4);
        Realm_PartFrame(sRI->parts[i], RI_TILE_PART + ((i % 5 == 4) ? 3 : (t / 5 + i) % 3));
        Realm_PlaceSprite(sRI->parts[i], x, y, t >= OP_B(2) && y < 156 && y > 66 + x / 5 && x < 116 - (y - 80) / 3 && away < 128);
    }
    for (i = 0; i < OP_SHARD_FLAMES; i++)
    {
        Realm_PartFrame(sRI->flames[i], 512 + ((t / 4 + i * 3) & 7) * 32);
        Realm_PlaceSprite(sRI->flames[i], sFlamePos[i][0], sFlamePos[i][1] - 12 + away, t >= OP_B(4) && away < 128);
    }
    if (t >= start)
    {
        for (i = 0; i < 3; i++)
        {
            s32 k = Realm_Ramp(t, start + sOrder[i] * 5, OP_B(12) + 8);
            k = k * k >> 8;
            k = k * k >> 8;
            zoom[i] = 256 + k * 16 + Realm_Ramp(t, start, OP_B(12)) / 3;
        }
        Opening_DrawShards(zoom);
    }
}

static void Opening_BigScene(s32 t)
{
    s32 i, light, eyes, out, zoom;

    eyes = Realm_Ramp(t, 4, 26) >> 4;                  // eerst alleen haar ogen
    light = Realm_Ramp(t, OP_B(3), OP_B(6)) >> 4;      // dan het licht achter haar
    out = Realm_Ramp(t, OP_END - OP_BIG - 40, OP_END - OP_BIG - 6) >> 4;
    for (i = 1; i < 256; i++)
    {
        s32 k = (i > 230) ? eyes : (i <= 60) ? light : Realm_Ramp(t, OP_B(3) + 12, OP_B(7) + 8) >> 4;
        gPlttBufferFaded[i] = Tapu_Blend(Tapu_Blend(RGB_BLACK, sBigPal[i], k), RGB_BLACK, out);
    }
    gPlttBufferFaded[0] = RGB_BLACK;
    zoom = 256 - (Realm_Ease(t, 0, OP_END - OP_BIG) * 30 >> 8);   // heel langzaam dichterbij
    sRI->affine[0] = sRI->affine[3] = zoom;
    sRI->affineX = (100 << 8) - 100 * zoom;
    sRI->affineY = (58 << 8) - 58 * zoom;
}

// ---------------------------------------------------------------- besturing
static void Opening_Free(void)
{
    SetVBlankCallback(NULL);
    DmaStop(0);
    FuShots_End();
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDY, 0);
    SetGpuReg(REG_OFFSET_MOSAIC, 0);
    ResetSpriteData();
    TRY_FREE_AND_SET_NULL(sOpening.mons);
    TRY_FREE_AND_SET_NULL(sOpening.stage);
    TRY_FREE_AND_SET_NULL(sRI);
}

static bool32 Opening_Alloc(void)
{
    sRI = AllocZeroed(sizeof(*sRI));
    sOpening.stage = Alloc(OP_STAGE_SIZE);
    if (sOpening.part == PART_LANDS && (sOpening.mons = Alloc(OP_MONS * OP_MON_SIZE)) == NULL)
        return FALSE;
    return sRI != NULL && sOpening.stage != NULL;
}

static void Opening_End(void)
{
    Opening_Free();
    gPaletteFade.bufferTransferDisabled = FALSE;
    SetMainCallback2(CB2_InitTitleScreen);
}

void CB2_InitOpening(void)
{
    SetVBlankCallback(NULL);
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    CpuFill16(RGB_BLACK, (void *)PLTT, PLTT_SIZE);
    DmaFill16(3, 0, (void *)VRAM, VRAM_SIZE);
    DmaFill32(3, 0, (void *)OAM, OAM_SIZE);
    ScanlineEffect_Stop();
    ResetTasks();
    ResetPaletteFade();
    ResetSpriteData();
    FreeAllSpritePalettes();
    memset(&sOpening, 0, sizeof(sOpening));
    if (!Opening_Alloc())
    {
        Opening_End();
        return;
    }
    CpuFill16(RGB_BLACK, gPlttBufferFaded, PLTT_SIZE);
    m4aSongNumStart(MUS_FU_ALTIPLANO);
    sOpening.start = gMain.vblankCounter1;
    sOpening.keys = KEYS_MASK;       // wat nu al ingedrukt is telt niet
    EnableInterrupts(INTR_FLAG_VBLANK);
    SetVBlankCallback(VBlankCB_OpeningLands);
    SetMainCallback2(CB2_Opening);
}

static void Opening_Lands(s32 t)
{
    if (sOpening.step != 0xFF)
    {
        if (Opening_LoadField())
            sOpening.step = 0xFF;
    }
    else if (t >= OP_LAND_END && sOpening.staged == LAND_DUEL)
    {
        // het gevecht barst los: nieuw nummer, nieuwe klok
        SetVBlankCallback(VBlankCB_OpeningKeys);
        DmaStop(0);
        CpuFill16(RGB_WHITE, gPlttBufferFaded, PLTT_SIZE);
        CpuFill16(RGB_WHITE, (void *)PLTT, PLTT_SIZE);
        sOpening.part = PART_DUEL;
        TRY_FREE_AND_SET_NULL(sOpening.mons);
        Opening_LoadDuel();
        m4aMPlayAllStop();
        m4aSongNumStart(MUS_FU_VS_TRAINER_A);
        sOpening.start = gMain.vblankCounter1;
        sOpening.shot = 0xFF;
        sRI->last = -1;
        SetVBlankCallback(VBlankCB_OpeningDuel);
    }
    else if (sOpening.staged == 0 && sOpening.land < LAND_DUEL && (sOpening.land != LAND_FIELD || t > 30))
    {
        u32 next = sOpening.land + 1;
        DecompressDataWithHeaderWram(sLands[next].gfx[0], sOpening.stage);
        DecompressDataWithHeaderWram(sLands[next].gfx[1], sOpening.stage + OP_STAGE_SIZE / 2);
        Opening_UnpackMons(next);
        sOpening.staged = next;
    }
}

static void Opening_Shots(s32 t)
{
    u32 shot = 0;

    while (shot < ARRAY_COUNT(sShots) - 1 && t >= OP_B(24 + sShotEnd[shot]))
        shot++;

    if (sOpening.shot == 0xFF)       // het gevechtsgeheugen is groot: eerst het onze terug
    {
        SetVBlankCallback(VBlankCB_OpeningKeys);
        DmaStop(0);
        TRY_FREE_AND_SET_NULL(sOpening.stage);
        TRY_FREE_AND_SET_NULL(sRI);
        gPaletteFade.bufferTransferDisabled = FALSE;
        FuShots_Start();
    }
    if (shot != sOpening.shot && shot < ARRAY_COUNT(sShots))
    {
        sOpening.shot = shot;
        FuShots_Load(&sShots[shot]);
        FuShots_Show();
    }
    FuShots_Frame();
}

static void CB2_Opening(void)
{
    s32 t = Opening_Time(), last;

    if (sOpening.skip || (sOpening.part != PART_LANDS && t >= OP_END))
    {
        m4aMPlayAllStop();
        Opening_End();
        return;
    }
    if (sOpening.part == PART_DUEL && t >= OP_SHOTS)
        sOpening.part = PART_SHOTS;
    if (sOpening.part == PART_SHOTS)
    {
        if (t < OP_SHARD)
        {
            Opening_Shots(t);
            return;
        }
        Opening_Free();
        SetVBlankCallback(VBlankCB_OpeningKeys);
        if (!Opening_Alloc())
        {
            Opening_End();
            return;
        }
        gPaletteFade.bufferTransferDisabled = TRUE;
        Opening_LoadShards();
        sRI->last = -1;
        sOpening.part = PART_SHARD;
        SetVBlankCallback(VBlankCB_Bitmap);
    }
    gPaletteFade.bufferTransferDisabled = TRUE;
    if (sOpening.part == PART_LANDS)
    {
        gPaletteFade.bufferTransferDisabled = FALSE;
        Opening_Lands(t);
        return;                      // het beeld zelf loopt in de VBlank
    }
    if (sOpening.part == PART_SHARD && t >= OP_BIG)
    {
        Opening_LoadBitmap(sOpening_BigGfx);
        sOpening.part = PART_BIG;
    }
    if (t >= OP_END - 90 && sRI->last < OP_END - 90)
        FadeOutBGM(4);
    last = sRI->last;
    sRI->last = t;
    if (sOpening.part == PART_DUEL)
        Opening_DuelScene(t, last);
    else if (sOpening.part == PART_SHARD)
        Opening_ShardScene(t - OP_SHARD, last - OP_SHARD);
    else
        Opening_BigScene(t - OP_BIG);
    AnimateSprites();
    BuildOamBuffer();
    gPaletteFade.bufferTransferDisabled = FALSE;
}
