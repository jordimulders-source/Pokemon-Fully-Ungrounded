// Fully Ungrounded: de opening van de game, voor het titelscherm. Ingevoegd in src/battle_transition.c, na mamallpa_intro.h en
// realm_intro.h (hij gebruikt hun akkers, bladeren, vlammen en hulpjes). Draaiboek van Jordi (22 dec):
//   1. de wereld      Altiplano (112 bpm, maat = 128 beelden): akkers bij zonsopgang (2 maten), dan elke maat een ander landschap:
//                     zoutvlakte, rode lagune, sneeuwbergen, jungle, de grote waterval
//   2. dubbelgevecht  Battle! Trainer (188 bpm, maat = 76,25 beelden), zijn intro van 6 maten: Wagogogon en Gengas vliegen erin en
//                     vallen aan (Flash Cannon, Shadow Ball), dan Nocticue en Picapau (Psybeam, Charge Beam); alles botst
//   3. battle shots   maat 8-15: vier echte aanvalsanimaties (src/fu_opening_shots.c)
//      eromheen (Jordi: "even lekker grappig onszelf gaan prijzen"): maat 7 "New moves!!", maat 16-17 "New regional forms!!",
//                     maat 18-20 "New evolutions!!", maat 21 "And...", maat 22-23 "A new type!!" met het
//                     Cosmic-logo, maat 24-26 de ruimte met Cosmodome, Singulord en Sunova
//   4. de scherf      maat 27-30: het Realm Trio als schaduwen in een gebroken beeld; hun ogen lichten op, inzoomen tot zwart
//   5. Mamallpa       daarna, schermvullend; dan zwart en het titelscherm
// A, B, Start en Select slaan over. Tijd = echte VBlanks sinds de start van het nummer. Art: tools/grounded/opening.py.
// Een landschap is één beeld van het hele videogeheugen: het wordt tijdens het vorige uitgepakt in het werkgeheugen en springt er in
// één keer in. Het bewegen gebeurt daarom in de VBlank (anders zou het beeld tijdens het uitpakken haperen).

#include "fu_opening_shots.h"
#include "fu_opening_pal.h"
#include "fu_opening_grass_pal.h"
#include "decompress.h"

static const u32 sOpening_GrassTiles[] = INCGFX_U32("graphics/opening/grass.png", ".4bpp");
static const u32 sOpening_GrassMap[] = INCGFX_U32("graphics/opening/grass_map.bin", ".smolTM");
static const u32 sOpening_PresentsGfx[] = INCGFX_U32("graphics/opening/presents.png", ".4bpp");
static const u32 sOpening_LeafGfx[] = INCGFX_U32("graphics/opening/leaf.png", ".4bpp");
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
static const u32 sLand_MovesA[] = INCGFX_U32("graphics/opening/promo_moves_a.bin", ".smol");
static const u32 sLand_MovesB[] = INCGFX_U32("graphics/opening/promo_moves_b.bin", ".smol");
static const u32 sLand_FormsA[] = INCGFX_U32("graphics/opening/promo_forms_a.bin", ".smol");
static const u32 sLand_FormsB[] = INCGFX_U32("graphics/opening/promo_forms_b.bin", ".smol");
static const u32 sLand_EvosA[] = INCGFX_U32("graphics/opening/promo_evos_a.bin", ".smol");
static const u32 sLand_EvosB[] = INCGFX_U32("graphics/opening/promo_evos_b.bin", ".smol");
static const u32 sLand_SpaceA[] = INCGFX_U32("graphics/opening/promo_space_a.bin", ".smol");
static const u32 sLand_SpaceB[] = INCGFX_U32("graphics/opening/promo_space_b.bin", ".smol");
static const u32 sOpening_ProjGfx[] = INCGFX_U32("graphics/opening/projectiles.png", ".4bpp.smol");
static const u32 sOpening_LifeGfx[] = INCGFX_U32("graphics/opening/life.png", ".4bpp");
static const u16 sOpening_FlamigoPal[] = INCGFX_U16("graphics/pokemon/flamigo/overworld_normal.pal", ".gbapal");
static const u32 sOpening_ShardGfx[] = INCGFX_U32("graphics/opening/shards.png", ".8bpp.smol");
static const u32 sOpening_BigGfx[] = INCGFX_U32("graphics/opening/mamallpa.png", ".8bpp.smol");

#define OP_BAR        128                       // Altiplano
#define OP_GRASS      (4 * OP_BAR)              // het gras met het blaadje; daarna begint de klok van de landschappen
#define OP_GRASS_RISE 330                       // de camera gaat omhoog
#define OP_GRASS_END  (OP_GRASS + 30)
#define OP_GRASS_H    208                       // hoogte van het gras, met 48 rijen losse punten bovenaan
#define OP_FIELD_LEN  (2 * OP_BAR)
#define OP_LAND_END   (OP_FIELD_LEN + 5 * OP_BAR)
#define OP_B(n)       (((n) * 4880) >> 8)       // tel n van Battle! Trainer (19,06 beelden)
#define OP_MOVES      OP_B(24)                  // maat 7: "New moves!!"
#define OP_SHOTS_BEAT 28
#define OP_SHOTS      OP_B(OP_SHOTS_BEAT)       // maat 8
#define OP_FORMS      OP_B(60)                  // maat 16: "New regional forms!!"
#define OP_EVOS       OP_B(68)                  // maat 18: "New evolutions!!"
#define OP_AND        OP_B(80)                  // maat 21: "And..."
#define OP_TYPE       OP_B(84)                  // maat 22: "A new type!!" met het Cosmic-logo
#define OP_SPACE      OP_B(91)                  // maat 24: de ruimte
#define OP_SHARD      OP_B(104)                 // maat 27
#define OP_BIG        OP_B(117)
#define OP_END        OP_B(132)
#define OP_LIFE       16                        // sprites in een landschap
#define OP_STAGE_SIZE 0x10000
#define OP_MONS       4                         // Pokémon in een landschap (frontsprites, twee houdingen)
#define OP_MON_SIZE   (128 * TILE_SIZE_4BPP)
#define OP_MON_TILE   512
#define OP_MON_PAL    2                         // 2-5, hun spiegelingen 6-9

enum { LAND_FIELD, LAND_SALT, LAND_LAGOON, LAND_SNOW, LAND_JUNGLE, LAND_FALLS, LAND_DUEL, LAND_MOVES, LAND_FORMS, LAND_EVOS, LAND_SPACE };
enum { PART_LANDS, PART_DUEL, PART_MOVES, PART_SHOTS, PART_FORMS, PART_EVOS, PART_SPACE, PART_SHARD, PART_BIG };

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
    [LAND_MOVES] = {{sLand_MovesA, sLand_MovesB}, sLandCnt_promo_moves, sLandPal_promo_moves},
    [LAND_FORMS] = {{sLand_FormsA, sLand_FormsB}, sLandCnt_promo_forms, sLandPal_promo_forms},
    [LAND_EVOS] = {{sLand_EvosA, sLand_EvosB}, sLandCnt_promo_evos, sLandPal_promo_evos},
    [LAND_SPACE] = {{sLand_SpaceA, sLand_SpaceB}, sLandCnt_promo_space, sLandPal_promo_space},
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
    u8 presents[3], leaf;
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
    {SPECIES_NACLSTACK, LAND_SALT, 1, 222, 90, -12, 0, FALSE, FALSE, 0, 37},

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
    {SPECIES_ROWMATE, LAND_FALLS, 1, 140, 104, -22, 0, FALSE, TRUE, 12, 0},   // tweede: zie Opening_Capsize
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

// ---------------------------------------------------------------- het gras
// Laag in het gras valt een blaadje, "Sick Blik productions presents", en dan gaat de camera langzaam omhoog naar de akkers.
#define OP_TILE_PRESENTS 128
#define OP_TILE_LEAF     320
#define OP_GRASS_TILES   (32 * OP_GRASS_H / 8)
#define OP_GRASS_FRAMES  16                     // de wind: elke halm buigt zelf (opening_gras.py)
#define OP_GRASS_VRAM    (BG_CHAR_ADDR(1) + 80 * TILE_SIZE_4BPP)   // na de lucht en de akkers

// verschuift een sprite van de akkers mee met de camera (rise = zoveel pixels moet de camera nog omhoog)
static void Opening_RaiseSprite(u8 id, s32 rise, bool32 hidden)
{
    if (id >= MAX_SPRITES)
        return;
    gSprites[id].y2 = -rise;
    gSprites[id].invisible = hidden || gSprites[id].y - rise < -32;
}

// t = beelden sinds de start; geeft terug hoeveel pixels de camera nog omhoog moet
static s32 Opening_GrassScene(s32 t)
{
    struct RealmIntro *ri = sRI;
    s32 i, y, black, text, up, rise, fall, sway, turn;

    if (t >= OP_GRASS_END)
    {
        if (ri->bg1)
        {
            ri->bg1 = FALSE;
            ri->lineMode = RI_LINES_NONE;
            ri->bldcnt = 0;
            ri->vofs[0] = ri->vofs[2] = ri->vofs[3] = 0;
            for (i = 0; i < 3; i++)
                Realm_PlaceSprite(sOpening.presents[i], 0, 0, FALSE);
            Realm_PlaceSprite(sOpening.leaf, 0, 0, FALSE);
        }
        return 0;
    }
    up = 128 - Cos(Realm_Ramp(t, OP_GRASS_RISE, OP_GRASS_END) / 2, 128);   // 0-256, rustig weg en rustig aan
    rise = 160 - (160 * up >> 8);
    black = 16 - (Realm_Ramp(t, 0, 60) >> 4);
    text = min(Realm_Ramp(t, 120, 165), 256 - Realm_Ramp(t, OP_GRASS_RISE - 30, OP_GRASS_RISE + 15)) >> 4;
    for (i = 1; i < 16; i++)
    {
        gPlttBufferFaded[BG_PLTT_ID(2) + i] = Tapu_Blend(sOpeningPal_Grass[i], RGB_BLACK, black);
        gPlttBufferFaded[OBJ_PLTT_ID(0) + i] = Tapu_Blend(sOpeningPal_Leaf[i], RGB_BLACK, black);
        gPlttBufferFaded[OBJ_PLTT_ID(1) + i] = sOpeningPal_Presents[i];
    }
    ri->bldcnt = BLDCNT_TGT2_ALL;
    ri->bldalpha = BLDALPHA_BLEND(text, 16 - text);
    for (i = 0; i < 3; i++)
        Realm_PlaceSprite(sOpening.presents[i], 56 + i * 64, 66, text != 0);

    // de wind: om de acht beelden een nieuw beeld, in vier stukken
    if (!(t & 1))
    {
        u32 part = (t / 2) & 3, size = OP_GRASS_TILES / 4 * TILE_SIZE_4BPP;
        DmaCopy32(3, (const u8 *)sOpening_GrassTiles + ((t / 8) % OP_GRASS_FRAMES * 4 + part) * size, (void *)(OP_GRASS_VRAM + part * size), size);
    }
    // per beeldlijn een eigen hoogte: boven en onder het gras een lege rij
    ri->vofs[0] = rise;
    ri->lineMode = RI_LINES_WAVE;
    for (y = 0; y < DISPLAY_HEIGHT; y++)
    {
        u16 *line = &ri->lines[0][y * 6];
        s32 row = y + 48 - (OP_GRASS_H * up >> 8);

        if (row < 0 || row >= OP_GRASS_H)
            row = 240;
        line[0] = 0;
        line[1] = row - y;
        line[2] = ri->hofs[2];
        line[3] = rise * 3 / 4;
        line[4] = ri->hofs[3];
        line[5] = rise / 2;
    }

    // het blaadje schommelt omlaag en blijft tussen de halmen hangen
    fall = Realm_Ramp(t, 36, 300);
    sway = 256 - Realm_Ramp(t, 230, 300);
    turn = Sin((t * 3 / 2) & 0xFF, 34) * sway >> 8;
    if (sOpening.leaf < MAX_SPRITES)
    {
        struct Sprite *sprite = &gSprites[sOpening.leaf];
        s32 flat = 256 + (Cos((t * 3) & 0xFF, 150) + 150) * sway / 256;    // kantelt: dwars op de nerf smaller
        s32 c = Cos((turn + 20) & 0xFF, 256), s = Sin((turn + 20) & 0xFF, 256);

        SetOamMatrix(30, c, s, -s * flat / 256, c * flat / 256);
        sprite->oam.affineMode = ST_OAM_AFFINE_DOUBLE;
        sprite->oam.matrixNum = 30;
        CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, ST_OAM_AFFINE_DOUBLE);
        y = Realm_Lerp(-24, 128, fall) - (abs(Sin((t * 3 / 2) & 0xFF, 9)) * sway >> 8) + (OP_GRASS_H * up >> 8);
        Realm_PlaceSprite(sOpening.leaf, 150 - (fall * 44 >> 8) + (Sin((t * 3 / 2 + 64) & 0xFF, 38) * sway >> 8), y, t > 30 && y < DISPLAY_HEIGHT + 24);
    }
    return rise;
}

// ---------------------------------------------------------------- de akkers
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
    case 2:
        CpuCopy32(sOpening_GrassTiles, (void *)OP_GRASS_VRAM, OP_GRASS_TILES * TILE_SIZE_4BPP);
        CpuFill32(0, (void *)(OP_GRASS_VRAM + OP_GRASS_TILES * TILE_SIZE_4BPP), TILE_SIZE_4BPP);
        DecompressDataWithHeaderVram(sOpening_GrassMap, (void *)BG_SCREEN_ADDR(30));
        CpuCopy32(sOpening_PresentsGfx, (void *)(OBJ_VRAM0 + OP_TILE_PRESENTS * TILE_SIZE_4BPP), sizeof(sOpening_PresentsGfx));
        CpuCopy32(sOpening_LeafGfx, (void *)(OBJ_VRAM0 + OP_TILE_LEAF * TILE_SIZE_4BPP), sizeof(sOpening_LeafGfx));
        for (i = 21; i < 32; i++)   // de akkers lopen door achter het gras
            CpuCopy16((void *)(BG_SCREEN_ADDR(31) + 20 * 64), (void *)(BG_SCREEN_ADDR(31) + i * 64), 64);
        break;
    default:
        SetGpuReg(REG_OFFSET_BG3CNT, BGCNT_PRIORITY(3) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(28) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(3) | BGCNT_SCREENBASE(29) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(1) | BGCNT_SCREENBASE(30) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(31) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG3_ON | DISPCNT_BG2_ON | DISPCNT_OBJ_ON);
        sRI->bg0 = TRUE;
        sRI->bg1 = TRUE;
        memset(sOpening.flowers, MAX_SPRITES, sizeof(sOpening.flowers));
        sOpening.sun = Mamallpa_CreateSprite(&sTemplate_MamallpaSun, 172, 140, 20);
        Opening_ShowMons(LAND_FIELD);
        for (i = 0; i < ARRAY_COUNT(sOpening.mon); i++)
            if (sOpening.mon[i] < MAX_SPRITES)
                gSprites[sOpening.mon[i]].oam.priority++;   // achter het gras (BG1), voor de akkers (BG0)
        for (i = 0; i < 3; i++)
        {
            sOpening.presents[i] = Realm_Sprite(SPRITE_SHAPE(64x64), SPRITE_SIZE(64x64), OP_TILE_PRESENTS + i * 64, 1, 0, 2);
            if (sOpening.presents[i] < MAX_SPRITES)
                gSprites[sOpening.presents[i]].oam.objMode = ST_OAM_OBJ_BLEND;
        }
        sOpening.leaf = Realm_Sprite(SPRITE_SHAPE(32x32), SPRITE_SIZE(32x32), OP_TILE_LEAF, 0, 0, 1);
        return TRUE;
    }
    return FALSE;
}

static void Opening_FieldScene(s32 t)
{
    static const u16 (*const sPals[])[16] = {sMamallpaPal_Sky, sMamallpaPal_Far, NULL, sMamallpaPal_Land};
    struct RealmIntro *ri = sRI;
    s32 i, p, from = 0, k, white, dark, rise;

    k = Realm_Ramp(t, 10, OP_BAR) >> 4;             // nacht wordt ochtend wordt dag
    if (t >= OP_BAR)
    {
        from = 1;
        k = Realm_Ramp(t, OP_BAR, OP_FIELD_LEN + 30) >> 4;
    }
    white = Realm_Ramp(t, OP_FIELD_LEN - 8, OP_FIELD_LEN) >> 4;
    dark = 8 - (Realm_Ramp(t, 0, OP_BAR) >> 5);
    for (p = 0; p < 4; p++)
        for (i = 1; i < 16 && sPals[p] != NULL; i++)
            gPlttBufferFaded[p * 16 + i] = Tapu_Blend(Tapu_Blend(sPals[p][from][i], sPals[p][from + 1][i], k), RGB_WHITE, white);
    for (i = 1; i < 16; i++)
    {
        gPlttBufferFaded[OBJ_PLTT_ID(MM_OBJPAL) + i] = Tapu_Blend(sMamallpaPal_Sun[i], RGB_WHITE, white);
        gPlttBufferFaded[OBJ_PLTT_ID(MM_OBJPAL + 1) + i] = Tapu_Blend(Tapu_Blend(sMamallpaPal_Cantuta[i], RGB(2, 2, 8), dark), RGB_WHITE, white);
        gPlttBufferFaded[OBJ_PLTT_ID(MM_OBJPAL + 2) + i] = Tapu_Blend(Tapu_Blend(sMamallpaPal_Lila[i], RGB(2, 2, 8), dark), RGB_WHITE, white);
    }
    Opening_MonScene(t - OP_BAR, RGB(2, 2, 8), dark, RGB_WHITE, white);
    gPlttBufferFaded[0] = gPlttBufferFaded[10];
    ri->hofs[0] = t / 16;
    ri->hofs[2] = t / 40;
    rise = Opening_GrassScene(t + OP_GRASS);
    for (i = 0; i < (s32)ARRAY_COUNT(sOpening.mon); i++)
        if (sOpening.mon[i] < MAX_SPRITES)
            Opening_RaiseSprite(sOpening.mon[i], rise, gSprites[sOpening.mon[i]].invisible);
    if (sOpening.sun < MAX_SPRITES)
    {
        gSprites[sOpening.sun].y = Realm_Lerp(146, 72, Realm_Ease(t, 24, OP_FIELD_LEN));
        Opening_RaiseSprite(sOpening.sun, rise, FALSE);
    }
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
                gSprites[sOpening.flowers[i]].oam.priority = 1;
            }
        }
        if (sOpening.flowers[i] >= MAX_SPRITES)
            continue;
        sprite = &gSprites[sOpening.flowers[i]];
        sprite->x = sMamallpaFlowers[i][0] - ri->hofs[0] - (Sin((t * 3 + sMamallpaFlowers[i][0]) & 0xFF, 2) + 2) / 2;
        sprite->y = sMamallpaFlowers[i][1] - 7;
        Opening_RaiseSprite(sOpening.flowers[i], rise, FALSE);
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
    if (land == LAND_LAGOON || land == LAND_SNOW || land == LAND_FALLS)
    {
        CpuCopy32(sOpening_LifeGfx, (void *)OBJ_VRAM0, sizeof(sOpening_LifeGfx));
        for (i = 0; i < OP_LIFE; i++)
        {
            if (land != LAND_LAGOON)               // vlokken, of druppels van de plons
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
        gPlttBufferFaded[OBJ_PLTT_ID(1) + i] = (sOpening.land != LAND_LAGOON) ? RGB_WHITE : Tapu_Blend(Tapu_Blend(sOpening_FlamigoPal[i], RGB(22, 6, 7), 10), to, k);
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

// Rowmate peddelt vooruit, kiepert voorover en gaat kopje onder in de nevel; dan een plons
static void Opening_Capsize(s32 t)
{
    u8 id = sOpening.mon[2];
    s32 i, x, tip = Realm_Ramp(t, 42, 78), sink = Realm_Ramp(t, 58, 86);

    if (id >= MAX_SPRITES)
        return;
    x = 206 - min(t, 50) * 3 / 2;
    if (tip != 0)
    {
        struct Sprite *sprite = &gSprites[id];
        u32 angle = (tip * tip >> 8) * 100 / 256;      // eerst traag, dan houdt niets hem meer
        s32 c = Cos(angle, 256), s = Sin(angle, 256);
        SetOamMatrix(30, c, -s, s, c);
        sprite->oam.affineMode = ST_OAM_AFFINE_DOUBLE;
        sprite->oam.matrixNum = 30;
        CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, ST_OAM_AFFINE_DOUBLE);
        x -= tip * 10 >> 8;
    }
    Realm_PlaceSprite(id, x, 94 + (tip == 0 ? Sin((t * 5) & 0xFF, 2) : 0) + (sink * sink >> 8) * 80 / 256, sink < 256);
    for (i = 0; i < OP_LIFE; i++)
    {
        s32 age = t - 72 - (i & 3) * 2, vx = (i * 2 - OP_LIFE + 1);
        Realm_PlaceSprite(sOpening.life[i], x - 6 + vx * age / 12, 126 - age * (28 + i * 7 % 16) / 12 + age * age / 14, age > 0 && age < 36);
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
        Opening_Capsize(t);
        break;
    }
}

static void VBlankCB_OpeningLands(void)
{
    s32 t = Opening_Time() + 1 - OP_GRASS;   // het volgende beeld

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
    if (zoom <= 256 && which >= OBJ_LIGHT && sOpening.part == PART_DUEL)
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
static const u8 sShotEnd[] = {10, 16, 25, 32};   // tellen na OP_SHOTS: de langste animaties krijgen de meeste tijd
static const struct FuShot sShots[] =
{
    {SPECIES_PYROWYRM, SPECIES_ORBIWATCH, MOVE_GRAND_FINALE, BATTLE_ENVIRONMENT_GRASS, FALSE, 34},
    {SPECIES_KUDORO, SPECIES_GLYPTITAN, MOVE_TWIN_BLADES, BATTLE_ENVIRONMENT_CAVE, FALSE, 4},
    {SPECIES_MALHYDRA, SPECIES_PITAREX, MOVE_GLITCH_CITY, BATTLE_ENVIRONMENT_GRASS, TRUE, 2},
    {SPECIES_CRYOMET, SPECIES_MOSAGUAR, MOVE_MOONFALL, BATTLE_ENVIRONMENT_CAVE, TRUE, 10},
};

// ---------------------------------------------------------------- New moves!!, New regional forms!!, New evolutions!!
// Eén systeem: de snelheidslijnen van het dubbelgevecht (BG3, BG2), wolken of balken (BG1), letters (BG0) en Pokémon op de tel. Bij een evolutie
// staan oud en nieuw op dezelfde plek: de oude wordt wit, wisselt snel met de nieuwe en die springt eruit.
#define OP_PROMO_MONS  12
#define OBJ_PROMO_STAR OP_PROMO_MONS      // twee keer 8 vonken
#define OP_PROMO_STARS 16
STATIC_ASSERT(OBJ_PROMO_STAR + OP_PROMO_STARS <= RI_PARTS + RI_BLOCKS + RI_FLAMES, sOpeningPromoSprites);

struct PromoMon
{
    u16 species;
    u8 x, y;                   // midden
    u8 beat;                   // op deze tel verschijnt hij (0 = staat er al)
    u8 frames;                 // 2 = beweegt
    s8 name;                   // naam die met hem oplicht (-1 = geen)
    u8 from;                   // evolueert uit de vorige in de lijst
};

static const u8 sPromoNameColor[] = {3, 4, 5, 6, 10, 11};   // in het palet van BG0 (12 = de balk)

static const struct PromoMon sPromoMoves[] =
{
    {SPECIES_PYROWYRM, 34, 124, 0, 2, -1}, {SPECIES_KUDORO, 91, 124, 1, 2, -1}, {SPECIES_MALHYDRA, 149, 124, 2, 2, -1}, {SPECIES_CRYOMET, 206, 124, 3, 2, -1},
};

static const struct PromoMon sPromoForms[] =
{
    {SPECIES_VILEPLUME, 31, 45, 0, 1, -1}, {SPECIES_VILEPLUME_REGIONAL, 89, 45, 1, 2, 0},
    {SPECIES_POLIWRATH, 151, 45, 0, 1, -1}, {SPECIES_POLIWRATH_REGIONAL, 209, 45, 2, 2, 1},
    {SPECIES_ALTARIA, 31, 119, 0, 1, -1}, {SPECIES_ALTARIA_REGIONAL, 89, 119, 3, 2, 2},
    {SPECIES_ALAKAZAM, 151, 119, 0, 1, -1}, {SPECIES_ALAKAZAM_REGIONAL, 209, 119, 4, 2, 3},
};

static const struct PromoMon sPromoEvos[] =
{
    {SPECIES_LEDIAN, 42, 45, 0, 1, -1}, {SPECIES_LEDINAUT, 42, 45, 2, 1, 0, TRUE},
    {SPECIES_OCTILLERY, 120, 45, 0, 1, -1}, {SPECIES_KRASSAULT, 120, 45, 3, 1, 1, TRUE},
    {SPECIES_BANETTE, 198, 45, 0, 1, -1}, {SPECIES_SHUPPETTO, 198, 45, 4, 1, 2, TRUE},
    {SPECIES_KRICKETUNE, 42, 119, 0, 1, -1}, {SPECIES_KRICKESTRO, 42, 119, 5, 1, 3, TRUE},
    {SPECIES_SUNFLORA, 120, 119, 0, 1, -1}, {SPECIES_SUNOVA, 120, 119, 6, 1, 4, TRUE},
    {SPECIES_DUNSPARCE, 198, 119, 0, 1, -1}, {SPECIES_DUNDRAGOON, 198, 119, 7, 1, 5, TRUE},
};

static const struct PromoMon sPromoSpace[] =
{
    {SPECIES_COSMODOME, 58, 100, 0, 2, -1}, {SPECIES_SINGULORD, 176, 56, 0, 2, -1}, {SPECIES_SUNOVA, 122, 0, 0, 2, -1},
};

static const struct { const struct PromoMon *mons; u8 count; } sPromos[] =
{
    {sPromoMoves, ARRAY_COUNT(sPromoMoves)}, {sPromoForms, ARRAY_COUNT(sPromoForms)}, {sPromoEvos, ARRAY_COUNT(sPromoEvos)},
    {sPromoSpace, ARRAY_COUNT(sPromoSpace)},
};

static void Opening_LoadPromo(u32 land)
{
    const struct PromoMon *mon = sPromos[land - LAND_MOVES].mons;
    u32 i, tile = 0, c, count = sPromos[land - LAND_MOVES].count;
    u8 *obj = (u8 *)&sRI->parts;

    c = (land == LAND_SPACE) ? RGB_BLACK : RGB_WHITE;      // zwart of een flits tijdens het uitpakken
    CpuFill16(c, gPlttBufferFaded, PLTT_SIZE);
    CpuFill16(c, (void *)PLTT, PLTT_SIZE);
    SetVBlankCallback(VBlankCB_OpeningKeys);
    DmaStop(0);
    DecompressDataWithHeaderWram(sLands[land].gfx[0], sOpening.stage);
    DecompressDataWithHeaderWram(sLands[land].gfx[1], sOpening.stage + OP_STAGE_SIZE / 2);
    Opening_ShowLand(land);
    SetGpuReg(REG_OFFSET_MOSAIC, 0);
    sRI->window = FALSE;
    memset(obj, MAX_SPRITES, OBJ_COUNT);
    for (i = 0; i < count; i++)
    {
        HandleLoadSpecialPokePic(TRUE, sOpening.stage, mon[i].species, 0);
        CpuCopy32(sOpening.stage, (void *)(OBJ_VRAM0 + tile * TILE_SIZE_4BPP), mon[i].frames * 64 * TILE_SIZE_4BPP);
        obj[i] = Realm_Sprite(SPRITE_SHAPE(64x64), SPRITE_SIZE(64x64), tile, i, (mon[i].y > 80) ? 1 : 2, 20 - i);
        if (obj[i] < MAX_SPRITES)
            gSprites[obj[i]].data[0] = tile;
        tile += mon[i].frames * 64;
    }
    DecompressDataWithHeaderWram(sOpening_ProjGfx, sOpening.stage);
    CpuCopy32(sOpening.stage + 5 * 64 * TILE_SIZE_4BPP, (void *)(OBJ_VRAM0 + tile * TILE_SIZE_4BPP), 8 * TILE_SIZE_4BPP);
    for (i = 0; i < OP_PROMO_STARS; i++)
    {
        obj[OBJ_PROMO_STAR + i] = Realm_Sprite(SPRITE_SHAPE(16x16), SPRITE_SIZE(16x16), tile, 15, 1, 1);
        if (obj[OBJ_PROMO_STAR + i] < MAX_SPRITES)
            gSprites[obj[OBJ_PROMO_STAR + i]].data[0] = tile;
    }
    SetVBlankCallback(VBlankCB_OpeningDuel);
}

static void Opening_PromoScene(s32 t, s32 last, s32 length)
{
    const struct Land *land = &sLands[sOpening.land];
    const struct PromoMon *mon = sPromos[sOpening.land - LAND_MOVES].mons;
    u32 i, c, count = sPromos[sOpening.land - LAND_MOVES].count, burst = 0;
    s32 white = max(16 - (Realm_Ramp(t, 0, 14) >> 4), Realm_Ramp(t, length - 5, length - 1) >> 4), shake = 0;
    u8 *obj = (u8 *)&sRI->parts;

    Opening_LandPalette(land->pal, RGB_WHITE, white);
    for (c = 0; c < OP_PROMO_STARS; c++)
        Realm_PlaceSprite(obj[OBJ_PROMO_STAR + c], 0, 0, FALSE);
    for (i = 0; i < count; i++)
    {
        s32 at = OP_B(mon[i].beat), age = t - at, zoom = 256, y = mon[i].y, k = white;
        const u16 *pal = GetMonSpritePalFromSpecies(mon[i].species, FALSE, FALSE);
        bool32 show = (mon[i].beat == 0 || age >= 0);
        u32 tile = (obj[i] < MAX_SPRITES) ? gSprites[obj[i]].data[0] : 0;

        if (mon[i].from && age < 0)                        // nog niet: alleen als wit silhouet, om en om met zijn voorganger
        {
            show = (age > -12 && ((age >> 1) & 1));
            zoom = 176 - age * -4;
            k = 16;
        }
        else if (i + 1 < count && mon[i + 1].from)         // de voorganger
        {
            s32 left = OP_B(mon[i + 1].beat) - t;
            show = (left > 0 && !(left < 12 && ((-left >> 1) & 1)));
            k = max(k, 16 - (Realm_Ramp(left, 10, 24) >> 4));
            if (left < 12)
                zoom = 256 - (12 - left) * 8;
        }
        else if (mon[i].beat != 0 || sOpening.land == LAND_MOVES)   // hij springt erin
        {
            zoom = 256 + (Realm_Ramp(8 - age, 0, 8) >> 1);
            k = max(k, 16 - (Realm_Ramp(age, 2, 14) >> 4));
            if (age >= 0 && age < 20)
                y -= Sin(age * 128 / 20, 8);
            if (age >= 0 && age < 6)
                shake = (age & 1) ? 2 : -2;
            if (last < at && age >= 0 && mon[i].beat != 0)
                PlaySE(mon[i].from ? SE_SHINY : SE_M_MEGA_KICK2);
            if (age >= 0 && age < 26 && burst < 2)         // vonken
            {
                for (c = 0; c < 8; c++)
                {
                    u8 id = obj[OBJ_PROMO_STAR + burst * 8 + c];
                    s32 r = 14 + Realm_Ease(age, 0, 26) * 34 / 256;
                    if (id < MAX_SPRITES)
                        Realm_PartFrame(id, gSprites[id].data[0] + (age > 14) * 4);
                    Realm_PlaceSprite(id, mon[i].x + Cos((c * 32 + 12 + age) & 0xFF, r), mon[i].y + Sin((c * 32 + 12 + age) & 0xFF, r), age < 20 || (age & 1));
                }
                burst++;
            }
        }
        if (mon[i].frames == 2)
            Realm_PartFrame(obj[i], tile + ((age > 14 && (age / 14) & 1) ? 64 : 0));
        Opening_Place(i, i, mon[i].x, y, zoom, 0, show);
        for (c = 1; c < 16; c++)
            gPlttBufferFaded[OBJ_PLTT_ID(i) + c] = Tapu_Blend(pal[c], RGB_WHITE, k);
        if (mon[i].name >= 0 && age < 0)                   // zijn naam is nog onzichtbaar
            gPlttBufferFaded[48 + sPromoNameColor[mon[i].name]] = gPlttBufferFaded[48 + 12];
    }
    for (c = 1; c < 16; c++)
        gPlttBufferFaded[OBJ_PLTT_ID(15) + c] = sProjPal[0][c];
    // de lijnen razen voorbij, de letters vallen erin
    sRI->hofs[3] = (sOpening.land == LAND_FORMS) ? -t * 3 : t * 3;
    sRI->hofs[2] = sRI->hofs[3] * 2;
    if (sOpening.land == LAND_MOVES)
    {
        sRI->hofs[1] = t * 4;
        sRI->vofs[0] = Realm_Lerp(80, 0, Realm_Ease(t, 2, 14)) + shake;
        sRI->vofs[1] = shake;
    }
    else
    {
        sRI->hofs[0] = shake / 2;     // hier staan ook de namen op, voor de Pokémon langs
    }
}

// And... / A new type!! / de ruimte: één beeld. Eerst alles zwart op de woorden na, dan springt het licht aan
static void Opening_SpaceScene(s32 t, s32 last)
{
    const struct Land *land = &sLands[LAND_SPACE];
    const s32 type = OP_TYPE - OP_AND, space = OP_SPACE - OP_AND, end = OP_SHARD - OP_AND;
    s32 white = (t >= type) ? 16 - (Realm_Ramp(t, type, type + 16) >> 4) : 0;
    s32 dark = (t < type) ? 16 : 0, away = Realm_Ramp(t, space - 14, space + 12), out = Realm_Ramp(t, end - 14, end - 2) >> 4;
    s32 i, c, float_ = t - space;
    u8 *obj = (u8 *)&sRI->parts;

    for (i = 0; i < 4; i++)
        for (c = 1; c < 16; c++)
            gPlttBufferFaded[i * 16 + c] = Tapu_Blend(Tapu_Blend(Tapu_Blend(land->pal[i][c], RGB_BLACK, max(dark, (i == 1) ? 9 - (away * 9 >> 8) : 0)), RGB_WHITE, white), RGB_BLACK, out);   // planeten gedimd achter de letters
    gPlttBufferFaded[0] = RGB_BLACK;
    if (t < type)                                          // And, en dan op elke tel een punt
    {
        gPlttBufferFaded[48 + 5] = Tapu_Blend(RGB_BLACK, RGB_WHITE, Realm_Ramp(t, 2, 12) >> 4);
        for (i = 0; i < 3; i++)
            gPlttBufferFaded[48 + 6 + i] = (t >= OP_B(1) + i * 14) ? RGB_WHITE : RGB_BLACK;
    }
    else if (last < type)                                  // het woord eruit, het logo erin
    {
        u8 *map = (u8 *)VRAM + ((land->cnt[3] >> 8) & 31) * 0x800;
        CpuFill16(*(u16 *)(map + 19 * 64), map + 7 * 64, 5 * 64);   // de lege tegel van deze laag
        PlaySE(SE_M_MEGA_KICK2);
    }
    // het logo deint; daarna schuiven de letters weg en blijft de ruimte over
    away = away * away >> 8;
    sRI->bg0 = (away < 256);
    sRI->bg1 = (t >= type && away < 256);
    sRI->vofs[0] = away * 60 >> 8;
    sRI->vofs[1] = (away * 146 >> 8) + ((t < type + 10) ? ((t & 2) ? 2 : -2) : (away == 0) ? Sin((t * 3) & 0xFF, 2) : 0);
    sRI->hofs[3] = t / 12;
    sRI->hofs[2] = t / 24;
    for (i = 0; i < 3; i++)
    {
        const struct PromoMon *mon = &sPromoSpace[i];
        const u16 *pal = GetMonSpritePalFromSpecies(mon->species, FALSE, FALSE);
        s32 x = mon->x + Sin((t * 2 + i * 90) & 0xFF, 3), y = mon->y + Sin((t * 3 + i * 70) & 0xFF, 4), k;
        if (i == 2)                                        // Sunova komt langzaam van onderen
            y = 200 - (Realm_Ease(float_, 16, end - space - 24) * 98 >> 8);
        else                                               // de andere twee drijven rustig het beeld in
            x += (i ? 1 : -1) * (256 - Realm_Ease(float_, -8, 40)) * 110 / 256;
        if (obj[i] < MAX_SPRITES)
            Realm_PartFrame(obj[i], gSprites[obj[i]].data[0] + ((t / 32 + i) & 1) * 64);
        Realm_PlaceSprite(obj[i], x, y, float_ > -8 && y < 192 && x > -32 && x < DISPLAY_WIDTH + 32);
        for (c = 1; c < 16; c++)
        {
            k = Tapu_Blend(pal[c], RGB_BLACK, out);
            gPlttBufferFaded[OBJ_PLTT_ID(i) + c] = k;
        }
    }
    for (c = 1; c < 16; c++)
        gPlttBufferFaded[OBJ_PLTT_ID(15) + c] = Tapu_Blend(sProjPal[0][c], RGB_BLACK, out);
    for (i = 0; i < OP_PROMO_STARS; i++)                   // een paar sterren fonkelen
    {
        s32 phase = (t + i * 23) % 92;
        u8 id = obj[OBJ_PROMO_STAR + i];
        if (id < MAX_SPRITES)
        {
            Realm_PartFrame(id, gSprites[id].data[0] + (phase < 5 || phase > 12) * 4);
            gSprites[id].oam.priority = 2;
            gSprites[id].subpriority = 40;
        }
        Realm_PlaceSprite(id, (i * 97 + (t + i * 23) / 92 * 61) % 240, (i * 53 + (t + i * 23) / 92 * 37) % 150, t >= type && i < 8 && phase < 18);
    }
}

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
    t -= OP_GRASS;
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

    while (shot < ARRAY_COUNT(sShots) - 1 && t >= OP_B(OP_SHOTS_BEAT + sShotEnd[shot]))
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
    if (sOpening.part == PART_DUEL && t >= OP_MOVES)
    {
        Opening_LoadPromo(LAND_MOVES);
        sOpening.part = PART_MOVES;
        sRI->last = OP_MOVES - 1;
    }
    if (sOpening.part == PART_MOVES && t >= OP_SHOTS)
        sOpening.part = PART_SHOTS;
    if (sOpening.part == PART_SHOTS)
    {
        if (t < OP_FORMS)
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
        Opening_LoadPromo(LAND_FORMS);
        sRI->last = OP_FORMS - 1;
        sOpening.part = PART_FORMS;
    }
    if (sOpening.part == PART_FORMS && t >= OP_EVOS)
    {
        Opening_LoadPromo(LAND_EVOS);
        sRI->last = OP_EVOS - 1;
        sOpening.part = PART_EVOS;
    }
    if (sOpening.part == PART_EVOS && t >= OP_AND)
    {
        Opening_LoadPromo(LAND_SPACE);
        sRI->last = OP_AND - 1;
        sOpening.part = PART_SPACE;
    }
    if (sOpening.part == PART_SPACE && t >= OP_SHARD)
    {
        SetVBlankCallback(VBlankCB_OpeningKeys);
        DmaStop(0);
        SetGpuReg(REG_OFFSET_DISPCNT, 0);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BG2CNT, 0);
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
    else if (sOpening.part == PART_MOVES)
        Opening_PromoScene(t - OP_MOVES, last - OP_MOVES, OP_SHOTS - OP_MOVES);
    else if (sOpening.part == PART_FORMS)
        Opening_PromoScene(t - OP_FORMS, last - OP_FORMS, OP_EVOS - OP_FORMS);
    else if (sOpening.part == PART_EVOS)
        Opening_PromoScene(t - OP_EVOS, last - OP_EVOS, OP_AND - OP_EVOS);
    else if (sOpening.part == PART_SPACE)
        Opening_SpaceScene(t - OP_AND, last - OP_AND);
    else if (sOpening.part == PART_SHARD)
        Opening_ShardScene(t - OP_SHARD, last - OP_SHARD);
    else
        Opening_BigScene(t - OP_BIG);
    AnimateSprites();
    BuildOamBuffer();
    gPaletteFade.bufferTransferDisabled = FALSE;
}
