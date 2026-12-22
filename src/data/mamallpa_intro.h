// Fully Ungrounded: gevechtsintro van Mamallpa (de Pachamama), B_TRANSITION_MAMALLPA. Ingevoegd in src/battle_transition.c.
// Precies vier maten van haar thema (MUS_FU_VS_MAMALLPA_SIKURI_B, 120 bpm): de zampoña-roep; op de eerste bombo (tel 16)
// is het beeld wit en begint het gevecht. Tijd = echte VBlanks sinds de start van de muziek (Tapu_Elapsed).
//   maat 1  het hart van de aarde klopt; de wereld sluit zich op elke tel verder in een chakana om de speler
//   maat 2  sterrennacht: de aarde groeit omhoog tot haar berg (de gesteentebanden van haar eigen palet)
//   maat 3  'pacha' is ook tijd: nacht -> dageraad -> dag; de banden lichten van onder naar boven op, de berg ademt en
//           op de akkers bloeien cantuta's open
//   maat 4  de drie treden van de chakana achter haar top: goud, groen, blauw (de drie werelden van het Realm Trio, zelfde
//           volgorde als haar gevechtsanimatie), dan licht
// Art en paletten: tools/grounded/mamallpa_intro.py.

#include "mamallpa_intro_pal.h"

static const u32 sMamallpa_SkyTiles[] = INCGFX_U32("graphics/battle_transitions/mamallpa_sky.png", ".4bpp.smol");
static const u32 sMamallpa_MountainTiles[] = INCGFX_U32("graphics/battle_transitions/mamallpa_mountain.png", ".4bpp.smol");
static const u32 sMamallpa_LandTiles[] = INCGFX_U32("graphics/battle_transitions/mamallpa_land.png", ".4bpp.smol");
static const u32 sMamallpa_SkyMap[] = INCGFX_U32("graphics/battle_transitions/mamallpa_sky_map.bin", ".smolTM");
static const u32 sMamallpa_FarMap[] = INCGFX_U32("graphics/battle_transitions/mamallpa_far_map.bin", ".smolTM");
static const u32 sMamallpa_MountainMap[] = INCGFX_U32("graphics/battle_transitions/mamallpa_mountain_map.bin", ".smolTM");
static const u32 sMamallpa_LandMap[] = INCGFX_U32("graphics/battle_transitions/mamallpa_land_map.bin", ".smolTM");
static const u8 sMamallpa_SunGfx[] = INCGFX_U8("graphics/battle_transitions/mamallpa_sun.png", ".4bpp");
static const u8 sMamallpa_FlowerGfx[] = INCGFX_U8("graphics/battle_transitions/mamallpa_flower.png", ".4bpp");
static const u8 sMamallpa_PetalGfx[] = INCGFX_U8("graphics/battle_transitions/mamallpa_petal.png", ".4bpp");

#define MM_TAG_SUN    0x7B01
#define MM_TAG_FLOWER 0x7B02
#define MM_TAG_PETAL  0x7B03
#define MM_PETALS     14
#define MM_OBJPAL     13    // OBJ-paletten 13-15 (de kaartsprites zijn dan verborgen)

#define MM_BEAT(n)    (((n) * 7645) >> 8)   // 120 bpm bij 59,73 beelden per seconde
#define MM_CLOSED     MM_BEAT(3) + 16       // chakana dicht: laden
#define MM_SUN_Y      51                    // eindstand van de zon = midden van de chakana
#define MM_TILT       14                    // zover kijkt de camera aan het eind van maat 3 omhoog (dan past het hele kruis)
#define MM_BLANK_ROW  200                   // lege rij in elke tilemap

enum { MM_BG_SKY, MM_BG_FAR, MM_BG_MOUNTAIN, MM_BG_LAND, MM_BG_COUNT };
enum { MM_LINES_NONE, MM_LINES_WINDOW, MM_LINES_MOUNTAIN };

struct MamallpaIntro
{
    u16 lines[2][DISPLAY_HEIGHT + 1] ALIGNED(4);   // [0] opbouw, [1] wat de HBlank-DMA leest
    u16 field[PLTT_SIZE / 2];                      // kleuren van de kaart bij de start
    s16 fieldY2[MAX_SPRITES];
    bool8 ours[MAX_SPRITES];
    u8 flowers[ARRAY_COUNT(sMamallpaFlowers)];
    u8 petals[MM_PETALS];
    u8 sun;
    u8 state, loadStep;
    u8 lineMode;
    u8 bldy;
    bool8 landscape;                               // eigen lagen in beeld i.p.v. de kaart
    u16 bldcnt;
    s16 camX, camY, shake;
    s16 farOff, landOff, mountainOff, tilt;
    s32 last;
};

static EWRAM_DATA struct MamallpaIntro *sMM = NULL;

static void VBlankCB_Mamallpa(void)
{
    struct MamallpaIntro *mm = sMM;

    DmaStop(0);
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    if (mm == NULL)
        return;
    if (mm->landscape)
    {
        SetGpuReg(REG_OFFSET_BG3HOFS, 0);
        SetGpuReg(REG_OFFSET_BG2HOFS, 0);
        SetGpuReg(REG_OFFSET_BG1HOFS, 0);
        SetGpuReg(REG_OFFSET_BG0HOFS, 0);
        SetGpuReg(REG_OFFSET_BG3VOFS, 0);
        SetGpuReg(REG_OFFSET_BG2VOFS, mm->shake - mm->farOff);
        SetGpuReg(REG_OFFSET_BG1VOFS, -mm->mountainOff);
        SetGpuReg(REG_OFFSET_BG0VOFS, mm->shake - mm->landOff);
    }
    else
    {
        SetGpuReg(REG_OFFSET_BG1HOFS, mm->camX);
        SetGpuReg(REG_OFFSET_BG2HOFS, mm->camX);
        SetGpuReg(REG_OFFSET_BG3HOFS, mm->camX);
        SetGpuReg(REG_OFFSET_BG1VOFS, mm->camY + mm->shake);
        SetGpuReg(REG_OFFSET_BG2VOFS, mm->camY + mm->shake);
        SetGpuReg(REG_OFFSET_BG3VOFS, mm->camY + mm->shake);
    }
    SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(0, DISPLAY_HEIGHT));
    SetGpuReg(REG_OFFSET_BLDCNT, mm->bldcnt);
    SetGpuReg(REG_OFFSET_BLDY, mm->bldy);
    if (mm->lineMode == MM_LINES_WINDOW)
        SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
    else
        ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON | DISPCNT_WIN1_ON | DISPCNT_OBJWIN_ON);
    if (mm->lineMode != MM_LINES_NONE)
    {
        u32 offset = (mm->lineMode == MM_LINES_WINDOW) ? REG_OFFSET_WIN0H : REG_OFFSET_BG1VOFS;
        DmaCopy16(3, mm->lines[0], mm->lines[1], sizeof(mm->lines[1]));
        SetGpuReg(offset, mm->lines[1][0]);
        DmaSet(0, &mm->lines[1][1], REG_ADDR_DISPCNT + offset, B_TRANS_DMA_FLAGS);
    }
}

// ---------------------------------------------------------------- hulpjes
// 0..256, snel begin en zacht einde
static s32 Mamallpa_EaseOut(s32 t, s32 start, s32 length)
{
    s32 k = 256 - (t - start) * 256 / length;
    if (t <= start)
        return 0;
    if (t >= start + length)
        return 256;
    return 256 - ((k * k) >> 8);
}

static s32 Mamallpa_Lerp(s32 a, s32 b, s32 k)
{
    return a + (((b - a) * k) >> 8);
}

// het Andeskruis: drie treden; radius = van het midden tot de punt van een arm
static void Mamallpa_ChakanaWindow(s32 cx, s32 cy, s32 radius)
{
    s32 y, step = radius / 3;
    for (y = 0; y < DISPLAY_HEIGHT; y++)
    {
        s32 dy = abs(y - cy), hw;
        if (dy < step)
            hw = step * 3;
        else if (dy < step * 2)
            hw = step * 2;
        else if (dy < step * 3)
            hw = step;
        else
            hw = 0;
        sMM->lines[0][y] = (hw == 0) ? 0 : WIN_RANGE(max(cx - hw, 0), min(cx + hw, DISPLAY_WIDTH));
    }
}

// de berg: `off` pixels gezakt en `breath`/256 uitgerekt vanaf de voet; alles boven de top wijst naar een lege rij
static void Mamallpa_MountainLines(s32 off, s32 breath)
{
    s32 y, k = 65536 / (256 + breath);
    for (y = 0; y < DISPLAY_HEIGHT; y++)
    {
        s32 src = DISPLAY_HEIGHT - (((DISPLAY_HEIGHT - (y - off)) * k) >> 8);
        if (src < MAMALLPA_PEAK_Y)
            src = MM_BLANK_ROW;
        sMM->lines[0][y] = src - y;
    }
}

static void Mamallpa_TintColors(u32 first, u32 count, s32 k, u16 to)
{
    u32 i;
    if (k <= 0)
        return;
    for (i = first; i < first + count; i++)
        gPlttBufferFaded[i] = Tapu_Blend(gPlttBufferFaded[i], to, k);
}

// lichtpuls: snel op, langzaam uit
static s32 Mamallpa_Pulse(s32 t, s32 start, s32 peak, s32 decay)
{
    s32 a = t - start;
    if (a < 0 || a >= 6 + decay)
        return 0;
    if (a < 6)
        return peak * (a + 1) / 6;
    return peak * (decay - (a - 6)) / decay;
}

static void Mamallpa_Palettes(s32 t)
{
    static const u16 (*const sPals[MM_BG_COUNT])[16] = {sMamallpaPal_Sky, sMamallpaPal_Far, sMamallpaPal_Mountain, sMamallpaPal_Land};
    static const struct {u8 first, count;} sBands[] = {{13, 3}, {10, 3}, {8, 2}, {5, 3}, {1, 4}};   // van voet naar top
    u32 p, i, from = 0;
    s32 k = (t - MM_BEAT(8)) * 16 / 48, white;

    if (t >= MM_BEAT(10))
    {
        from = 1;
        k = (t - MM_BEAT(10)) * 16 / 50;
    }
    for (p = 0; p < MM_BG_COUNT; p++)
        for (i = 1; i < 16; i++)
            gPlttBufferFaded[BG_PLTT_ID(p) + i] = Tapu_Blend(sPals[p][from][i], sPals[p][from + 1][i], k);
    gPlttBufferFaded[0] = RGB_BLACK;

    // maat 2: de sterren komen op, en fonkelen om en om
    if (t < MM_BEAT(8))
    {
        for (i = 0; i < 3; i++)
            Mamallpa_TintColors(BG_PLTT_ID(MM_BG_SKY) + 13 + i, 1, (Sin((t * 5 + i * 85) & 0xFF, 5) + 5), sMamallpaPal_Sky[0][11]);
        Mamallpa_TintColors(BG_PLTT_ID(MM_BG_SKY) + 1, 15, 16 - (t - MM_BEAT(4)) / 2, RGB_BLACK);
        Mamallpa_TintColors(BG_PLTT_ID(MM_BG_FAR) + 1, 8, 16 - (t - MM_BEAT(4)) / 2, RGB_BLACK);
    }

    // maat 3: de gesteentebanden lichten van onder naar boven op
    for (p = 0; p < ARRAY_COUNT(sBands); p++)
    {
        k = Mamallpa_Pulse(t, MM_BEAT(8) + p * 15, 14, 34);
        if (k > 0)   // naar de eigen dagkleur, opgelicht
            for (i = sBands[p].first; i < sBands[p].first + sBands[p].count; i++)
                Mamallpa_TintColors(BG_PLTT_ID(MM_BG_MOUNTAIN) + i, 1, k, Tapu_Blend(sMamallpaPal_Mountain[2][i], RGB(31, 31, 20), 6));
    }

    // maat 4: de werelden: goud (boven), groen (hier), blauw (onder)
    k = Mamallpa_Pulse(t, MM_BEAT(12), 12, 34);
    Mamallpa_TintColors(BG_PLTT_ID(MM_BG_SKY) + 1, 15, k, RGB(31, 25, 6));
    Mamallpa_TintColors(BG_PLTT_ID(MM_BG_FAR) + 1, 8, k, RGB(31, 25, 6));
    Mamallpa_TintColors(BG_PLTT_ID(MM_BG_MOUNTAIN) + 1, 4, k, RGB(31, 25, 6));
    k = Mamallpa_Pulse(t, MM_BEAT(13), 12, 34);
    Mamallpa_TintColors(BG_PLTT_ID(MM_BG_SKY) + 1, 15, k * 3 / 4, RGB(10, 28, 12));
    Mamallpa_TintColors(BG_PLTT_ID(MM_BG_MOUNTAIN) + 1, 15, k * 3 / 4, RGB(12, 31, 12));
    Mamallpa_TintColors(BG_PLTT_ID(MM_BG_LAND) + 1, 15, k, RGB(16, 31, 12));
    k = Mamallpa_Pulse(t, MM_BEAT(14), 12, 34);
    Mamallpa_TintColors(BG_PLTT_ID(MM_BG_SKY) + 1, 15, k * 3 / 4, RGB(6, 12, 31));
    Mamallpa_TintColors(BG_PLTT_ID(MM_BG_MOUNTAIN) + 8, 8, k, RGB(8, 16, 31));
    Mamallpa_TintColors(BG_PLTT_ID(MM_BG_LAND) + 1, 15, k, RGB(8, 16, 31));

    CpuCopy16(sMamallpaPal_Sun, &gPlttBufferFaded[OBJ_PLTT_ID(MM_OBJPAL)], PLTT_SIZE_4BPP);
    if (t >= MM_BEAT(12))   // de zon gaat op in het licht (alleen BG3 zit in de blend, anders worden de bloemen mee wit)
        Mamallpa_TintColors(OBJ_PLTT_ID(MM_OBJPAL), 16, sMM->bldy / 2 + (t >= MM_BEAT(15) ? sMM->bldy / 2 : 0), RGB_WHITE);
    CpuCopy16(sMamallpaPal_Cantuta, &gPlttBufferFaded[OBJ_PLTT_ID(MM_OBJPAL + 1)], PLTT_SIZE_4BPP);
    CpuCopy16(sMamallpaPal_Lila, &gPlttBufferFaded[OBJ_PLTT_ID(MM_OBJPAL + 2)], PLTT_SIZE_4BPP);

    // tel 16: alles wit, daarna naar zwart voor het gevecht
    white = (t - (MM_BEAT(16) - 14)) * 16 / 14;
    if (white > 0)
    {
        u16 color = RGB_WHITE;
        if (t > MM_BEAT(16) + 2)
        {
            white = 16;
            color = Tapu_Blend(RGB_WHITE, RGB_BLACK, (t - MM_BEAT(16) - 2) * 16 / 12);
        }
        Mamallpa_TintColors(0, BG_PLTT_ID(MM_BG_COUNT), white, color);
        Mamallpa_TintColors(OBJ_PLTT_ID(MM_OBJPAL), 3 * 16, white, color);
    }
}

// ---------------------------------------------------------------- sprites
static const struct OamData sOam_MamallpaSun = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 3, .paletteNum = MM_OBJPAL};
static const struct OamData sOam_MamallpaFlower = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 0, .paletteNum = MM_OBJPAL + 1};
static const struct OamData sOam_MamallpaPetal = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 0, .paletteNum = MM_OBJPAL + 1};

static const union AnimCmd sAnim_MamallpaFlower[] =
{
    ANIMCMD_FRAME(0, 6),
    ANIMCMD_FRAME(4, 6),
    ANIMCMD_FRAME(8, 7),
    ANIMCMD_FRAME(12, 1),
    ANIMCMD_END
};
static const union AnimCmd *const sAnims_MamallpaFlower[] = {sAnim_MamallpaFlower};
static const union AnimCmd sAnim_MamallpaPetal[] =
{
    ANIMCMD_FRAME(0, 8),
    ANIMCMD_FRAME(1, 8),
    ANIMCMD_FRAME(0, 8, .hFlip = TRUE),
    ANIMCMD_FRAME(1, 8, .vFlip = TRUE),
    ANIMCMD_JUMP(0)
};
static const union AnimCmd *const sAnims_MamallpaPetal[] = {sAnim_MamallpaPetal};

static const struct SpriteTemplate sTemplate_MamallpaSun =
{
    .tileTag = MM_TAG_SUN, .paletteTag = TAG_NONE, .oam = &sOam_MamallpaSun, .anims = gDummySpriteAnimTable,
    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};
static const struct SpriteTemplate sTemplate_MamallpaFlower =
{
    .tileTag = MM_TAG_FLOWER, .paletteTag = TAG_NONE, .oam = &sOam_MamallpaFlower, .anims = sAnims_MamallpaFlower,
    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};
static const struct SpriteTemplate sTemplate_MamallpaPetal =
{
    .tileTag = MM_TAG_PETAL, .paletteTag = TAG_NONE, .oam = &sOam_MamallpaPetal, .anims = sAnims_MamallpaPetal,
    .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};
static const struct SpriteSheet sSheets_Mamallpa[] =
{
    {sMamallpa_SunGfx, sizeof(sMamallpa_SunGfx), MM_TAG_SUN},
    {sMamallpa_FlowerGfx, sizeof(sMamallpa_FlowerGfx), MM_TAG_FLOWER},
    {sMamallpa_PetalGfx, sizeof(sMamallpa_PetalGfx), MM_TAG_PETAL},
};

static u8 Mamallpa_CreateSprite(const struct SpriteTemplate *template, s32 x, s32 y, u32 subpriority)
{
    u32 id;
    if (GetSpriteTileStartByTag(template->tileTag) == 0xFFFF)   // geen OBJ-ruimte: dan zonder deze sprite
        return MAX_SPRITES;
    id = CreateSprite(template, x, y, subpriority);
    if (id < MAX_SPRITES)
        sMM->ours[id] = TRUE;
    return id;
}

static void Mamallpa_UpdateSprites(s32 t)
{
    u32 i;

    if (sMM->sun == MAX_SPRITES && t >= MM_BEAT(8))
        sMM->sun = Mamallpa_CreateSprite(&sTemplate_MamallpaSun, MAMALLPA_PEAK_X, 130, 20);
    if (sMM->sun < MAX_SPRITES)
        gSprites[sMM->sun].y = Mamallpa_Lerp(130, MM_SUN_Y, Mamallpa_EaseOut(t, MM_BEAT(8) + 6, MM_BEAT(12) - MM_BEAT(8) - 14));

    for (i = 0; i < ARRAY_COUNT(sMamallpaFlowers); i++)   // van het midden naar buiten
    {
        if (sMM->flowers[i] == MAX_SPRITES && t >= MM_BEAT(8) + 14 + (s32)i * 4)
        {
            u32 id = Mamallpa_CreateSprite(&sTemplate_MamallpaFlower, sMamallpaFlowers[i][0], sMamallpaFlowers[i][1] - 7, 10);
            sMM->flowers[i] = id;
            if (id < MAX_SPRITES)
            {
                gSprites[id].oam.paletteNum = MM_OBJPAL + 1 + (i % 3 == 1);
                gSprites[id].hFlip = i & 1;
            }
        }
        if (sMM->flowers[i] < MAX_SPRITES)
            gSprites[sMM->flowers[i]].y = sMamallpaFlowers[i][1] - 7 + sMM->landOff - sMM->shake;
    }
    for (i = 0; i < MM_PETALS; i++)   // blaadjes stijgen op naar het licht
    {
        s32 age = t - (MM_BEAT(12) + (s32)i * 5);
        const u8 *base = sMamallpaFlowers[(i * 7) % ARRAY_COUNT(sMamallpaFlowers)];
        if (age < 0)
            break;
        if (sMM->petals[i] == MAX_SPRITES)
        {
            sMM->petals[i] = Mamallpa_CreateSprite(&sTemplate_MamallpaPetal, base[0], base[1] - 10, 5);
            if (sMM->petals[i] < MAX_SPRITES)
                gSprites[sMM->petals[i]].oam.paletteNum = MM_OBJPAL + 1 + (i & 1);
        }
        if (sMM->petals[i] < MAX_SPRITES)
        {
            struct Sprite *sprite = &gSprites[sMM->petals[i]];
            sprite->x = base[0] + Sin((age * 4 + i * 40) & 0xFF, 7) + (MAMALLPA_PEAK_X - base[0]) * age / 200;
            sprite->y = base[1] - 10 + sMM->landOff - age * (10 + (i & 3)) / 9;
            sprite->invisible = (sprite->y < -8);
        }
    }
}

// alles wat niet van ons is blijft weg. Alleen de sprites: ObjectEvent.invisible blijft ongemoeid, dus na het gevecht
// staat iedereen er weer
static void Mamallpa_HideFieldSprites(void)
{
    u32 i;
    for (i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && !sMM->ours[i])
        {
            gSprites[i].invisible = TRUE;
            gSprites[i].callback = SpriteCallbackDummy;
        }
    }
}

// ---------------------------------------------------------------- de drie delen
static void Mamallpa_FieldScene(s32 t)
{
    static const s16 sRadius[] = {210, 129, 84, 48, 0};
    static const s8 sThud[] = {3, 5, 4, 1, -2, -3, -2, 0, 1, 2, 1, 0};
    s32 beat = min(max(t, 0) * 256 / 7645, 3), age = t - MM_BEAT(beat), radius, k;
    u32 i;

    radius = Mamallpa_Lerp(sRadius[beat], sRadius[beat + 1], Mamallpa_EaseOut(age, 0, 14));
    Mamallpa_ChakanaWindow(DISPLAY_WIDTH / 2, DISPLAY_HEIGHT / 2, radius);
    sMM->bldy = (beat == 0) ? min(age, 9) : 9 + min(beat * 2, 7);
    sMM->shake = (age < (s32)ARRAY_COUNT(sThud)) ? sThud[age] : 0;
    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse)
            gSprites[i].y2 = sMM->fieldY2[i] - sMM->shake;
    k = min(t / 12, 6);   // de wereld kleurt naar aarde
    if (k != min(sMM->last / 12, 6))
        for (i = 0; i < PLTT_SIZE / 2; i++)
            gPlttBufferFaded[i] = Tapu_Blend(sMM->field[i], RGB(20, 12, 5), k);
}

static bool32 Mamallpa_Load(void)
{
    u32 i;
    switch (sMM->loadStep++)
    {
    case 0:
        CpuFill16(RGB_BLACK, gPlttBufferFaded, PLTT_SIZE);
        sMM->lineMode = MM_LINES_NONE;
        sMM->bldcnt = 0;
        sMM->bldy = 0;
        sMM->shake = 0;
        break;
    case 1:   // pas nu is het beeld zeker zwart
        DecompressDataWithHeaderVram(sMamallpa_SkyTiles, (void *)BG_CHAR_ADDR(0));
        break;
    case 2:
        DecompressDataWithHeaderVram(sMamallpa_MountainTiles, (void *)BG_CHAR_ADDR(1));
        break;
    case 3:
        DecompressDataWithHeaderVram(sMamallpa_LandTiles, (void *)BG_CHAR_ADDR(2));
        break;
    case 4:
        DecompressDataWithHeaderVram(sMamallpa_SkyMap, (void *)BG_SCREEN_ADDR(28));
        DecompressDataWithHeaderVram(sMamallpa_FarMap, (void *)BG_SCREEN_ADDR(29));
        DecompressDataWithHeaderVram(sMamallpa_MountainMap, (void *)BG_SCREEN_ADDR(30));
        DecompressDataWithHeaderVram(sMamallpa_LandMap, (void *)BG_SCREEN_ADDR(31));
        for (i = 0; i < ARRAY_COUNT(sSheets_Mamallpa); i++)
            LoadSpriteSheet(&sSheets_Mamallpa[i]);
        break;
    default:
        SetGpuReg(REG_OFFSET_BG3CNT, BGCNT_PRIORITY(3) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(28) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(2) | BGCNT_SCREENBASE(29) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(1) | BGCNT_SCREENBASE(30) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(2) | BGCNT_SCREENBASE(31) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG_ALL_ON | DISPCNT_OBJ_ON);
        sMM->landscape = TRUE;
        return TRUE;
    }
    return FALSE;
}

static void Mamallpa_LandscapeScene(s32 t)
{
    if (t < MM_BEAT(12))
    {
        // maat 2: eerst de verre keten, dan zij, dan de akkers; maat 3: twee ademteugen
        s32 start = MM_BEAT(4) + 14, off = Mamallpa_Lerp(145, 0, Mamallpa_EaseOut(t, start, 92)), breath = 0;
        if (t >= MM_BEAT(8))
            breath = (256 - Cos(((t - MM_BEAT(8)) * 512 / (MM_BEAT(12) - MM_BEAT(8))) & 0xFF, 256)) * 9 / 512;
        sMM->farOff = Mamallpa_Lerp(86, 0, Mamallpa_EaseOut(t, MM_BEAT(4), 62));
        sMM->landOff = Mamallpa_Lerp(50, 0, Mamallpa_EaseOut(t, MM_BEAT(6), 54));
        sMM->shake = (t >= start && t < start + 78) ? (t >> 1) & 1 : 0;   // het grommen van de grond
        if (sMM->last < start && t >= start)
            PlaySE(SE_M_EARTHQUAKE);
        if (t > start && t < start + 100)   // onder de zampoña's blijven (256 = gewoon volume) en met de berg uitsterven
            m4aMPlayVolumeControl(&gMPlayInfo_SE2, TRACKS_ALL, max(72 - max(t - start - 50, 0) * 72 / 45, 0));
        // tegen het licht in omhoog kijken: alles zakt, dichtbij het minst (de akkers blijven zo in beeld)
        sMM->tilt = Mamallpa_Lerp(0, MM_TILT, (256 - Cos(min(max(t - MM_BEAT(10), 0) * 128 / (MM_BEAT(12) - MM_BEAT(10)), 128), 256)) / 2);
        sMM->farOff += sMM->tilt * 3 / 4;
        sMM->landOff += sMM->tilt / 2;
        Mamallpa_MountainLines(off + sMM->tilt - sMM->shake, breath);
        sMM->lineMode = MM_LINES_MOUNTAIN;
    }
    else
    {
        // maat 4: een trede per wereld; alleen de lucht en de zon lichten op, dus het kruis staat achter de berg
        static const s16 sRadius[] = {0, 36, 45, 51, 400};
        s32 beat = min((t * 256 / 7645) - 12, 3), age, radius, thud;

        beat = max(beat, 0);
        age = t - MM_BEAT(12 + beat);
        if (beat == 3)
            radius = Mamallpa_Lerp(sRadius[3], sRadius[4], min(age * age, 400) * 256 / 400);
        else
            radius = Mamallpa_Lerp(sRadius[beat], sRadius[beat + 1], Mamallpa_EaseOut(age, 0, 12));
        thud = (age < 6) ? (6 - age) / 2 : 0;
        sMM->shake = -thud;   // hartslag
        sMM->tilt = MM_TILT;
        sMM->farOff = MM_TILT * 3 / 4;
        sMM->landOff = MM_TILT / 2;
        sMM->mountainOff = MM_TILT + thud;
        Mamallpa_ChakanaWindow(MAMALLPA_PEAK_X, MM_SUN_Y, radius);
        sMM->lineMode = MM_LINES_WINDOW;
        sMM->bldcnt = (t < MM_BEAT(16)) ? (BLDCNT_TGT1_BG3 | BLDCNT_TGT1_BD | BLDCNT_EFFECT_LIGHTEN) : 0;
        sMM->bldy = (beat == 3) ? min(10 + age / 2, 16) : 7 + beat;
    }
}

static void Task_Mamallpa(u8 taskId)
{
    s32 t = Tapu_Elapsed();
    u32 i;

    switch (gTasks[taskId].tState)
    {
    case 0:
        InitTransitionData();
        ScanlineEffect_Clear();
        sMM = AllocZeroed(sizeof(*sMM));
        if (sMM == NULL)
        {
            FadeScreenBlack();
            DestroyTask(taskId);
            return;
        }
        CpuCopy16(gPlttBufferFaded, sMM->field, PLTT_SIZE);
        for (i = 0; i < MAX_SPRITES; i++)
            sMM->fieldY2[i] = gSprites[i].y2;
        memset(sMM->flowers, MAX_SPRITES, sizeof(sMM->flowers));
        memset(sMM->petals, MAX_SPRITES, sizeof(sMM->petals));
        sMM->sun = MAX_SPRITES;
        sMM->camX = sTransitionData->cameraX;
        sMM->camY = sTransitionData->cameraY;
        // buiten het venster donker, erbinnen gewoon
        SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG_ALL | WININ_WIN0_OBJ);
        SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_ALL);
        sMM->bldcnt = BLDCNT_TGT1_ALL | BLDCNT_EFFECT_DARKEN;
        sMM->lineMode = MM_LINES_WINDOW;
        sMM->last = -1;
        Mamallpa_FieldScene(t);
        SetVBlankCallback(VBlankCB_Mamallpa);
        gTasks[taskId].tState++;
        break;
    case 1:
        gPaletteFade.bufferTransferDisabled = TRUE;
        if (t < MM_CLOSED)
            Mamallpa_FieldScene(t);
        else
            gTasks[taskId].tState++;
        gPaletteFade.bufferTransferDisabled = FALSE;
        break;
    case 2:
        Mamallpa_HideFieldSprites();
        if (Mamallpa_Load())
        {
            // voortaan licht het venster juist op
            SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_ALL);
            SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG_ALL | WINOUT_WIN01_OBJ);
            Mamallpa_LandscapeScene(MM_BEAT(4));
            gTasks[taskId].tState++;
        }
        break;
    case 3:
        t = max(t, MM_BEAT(4));
        gPaletteFade.bufferTransferDisabled = TRUE;
        Mamallpa_HideFieldSprites();
        Mamallpa_LandscapeScene(t);
        Mamallpa_UpdateSprites(t);
        Mamallpa_Palettes(t);
        gPaletteFade.bufferTransferDisabled = FALSE;
        if (t >= MM_BEAT(16) + 16)
            gTasks[taskId].tState++;
        break;
    default:
        DmaStop(0);
        SetVBlankCallback(VBlankCB_BattleTransition);
        ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON | DISPCNT_WIN1_ON | DISPCNT_OBJWIN_ON);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
        for (i = 0; i < MAX_SPRITES; i++)
            if (sMM->ours[i])
                DestroySprite(&gSprites[i]);
        for (i = 0; i < ARRAY_COUNT(sSheets_Mamallpa); i++)
            FreeSpriteTilesByTag(sSheets_Mamallpa[i].tag);
        FREE_AND_SET_NULL(sMM);
        FadeScreenBlack();
        DestroyTask(taskId);
        return;
    }
    if (sMM != NULL)
        sMM->last = t;
}
