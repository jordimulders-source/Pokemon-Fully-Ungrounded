// Fully Ungrounded: de opening van de game, voor het titelscherm. Ingevoegd in src/battle_transition.c, na mamallpa_intro.h en
// realm_intro.h: hij gebruikt hun landschappen, schaduwen en hulpjes (geen dubbele graphics in de ROM).
// Jordi: "een opening cutscene mag je ook maken, verzin maar iets leuks, en laat daar ook een kleine rol voor de realm trio in".
//
// Eén bloemblaadje waait door de drie werelden van Sielo, op Altiplano (112 bpm: een maat = 128 beelden):
//   maat 1-4    dageraad op de akkers: de cantuta's gaan open op de gitaar, de wind neemt een blaadje mee omhoog
//   maat 5-8    boven de wolken: Kunturay schiet over de wolkenzee, zijn kielzog slingert het blaadje naar beneden
//   maat 9-12   het bos: het licht verschuift en Pumakay staat er even; dan is hij weg
//   maat 13-16  de diepte: waar het blaadje langs zakt gaan vlammen aan en Yakuray wordt zichtbaar in de poort; alles dooft,
//               de lichtjes stijgen op en worden de sterren van het titelscherm
// De drie blijven schaduwen (regel van Jordi voor hun intro's). A, B, Start en Select slaan over.
// Tijd = echte VBlanks sinds de start van de muziek, dus altijd gelijk met de maat.

static const u32 sOpening_PetalGfx[] = INCGFX_U32("graphics/title_screen/fu_petal.png", ".4bpp");

#define OP_BAR          128
#define OP_SCENE        (4 * OP_BAR)
#define OP_END          (4 * OP_SCENE)
#define OP_TILE_PETAL   992     // 8 standen van 4 tiles
#define OP_OBJPAL_PETAL 14      // = cantuta (MM_OBJPAL + 1)
#define OP_FLAMES_OUT   (3 * OP_BAR - 8)

enum { OP_FIELD, OP_CLOUDS, OP_FOREST, OP_DEEP, OP_SCENES };

struct Opening
{
    u32 start;
    u8 scene;
    u8 step;
    u8 petal;
    u8 sun;
    u8 flowers[ARRAY_COUNT(sMamallpaFlowers)];
    u8 small[MM_PETALS];
};

static EWRAM_DATA struct Opening sOpening = {0};

static void CB2_Opening(void);

// ---------------- hulpjes
static void Opening_Petal(s32 x, s32 y, s32 spin, bool32 show)
{
    Realm_PartFrame(sOpening.petal, OP_TILE_PETAL + ((spin >> 3) & 7) * 4);
    Realm_PlaceSprite(sOpening.petal, x, y, show);
}

static void Opening_PetalPalette(u16 to, s32 k)
{
    u32 i;
    for (i = 1; i < 16; i++)
        gPlttBufferFaded[OBJ_PLTT_ID(OP_OBJPAL_PETAL) + i] = Tapu_Blend(sMamallpaPal_Cantuta[i], to, k);
}

static void Opening_CreatePetal(void)
{
    CpuCopy16(sOpening_PetalGfx, (void *)(OBJ_VRAM0 + OP_TILE_PETAL * TILE_SIZE_4BPP), sizeof(sOpening_PetalGfx));
    sOpening.petal = Realm_Sprite(SPRITE_SHAPE(16x16), SPRITE_SIZE(16x16), OP_TILE_PETAL, OP_OBJPAL_PETAL, 0, 0);
}

// laden gebeurt onder een effen beeld: na het licht, de mist, het water
static u16 Opening_Cover(u32 scene)
{
    static const u16 sCovers[] = {RGB_BLACK, RGB(31, 31, 28), RGB(31, 31, 28), RGB(0, 1, 5)};
    return sCovers[scene];
}

static bool32 Opening_LoadField(void)
{
    u32 i;
    switch (sOpening.step++)
    {
    case 0:
        CpuFill16(RGB_BLACK, gPlttBufferFaded, PLTT_SIZE);
        ResetSpriteData();
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP);
        break;
    case 1:
        DecompressDataWithHeaderVram(sMamallpa_SkyTiles, (void *)BG_CHAR_ADDR(0));
        DecompressDataWithHeaderVram(sMamallpa_FarTiles, (void *)BG_CHAR_ADDR(3));
        break;
    case 2:
        DecompressDataWithHeaderVram(sMamallpa_SkyMap, (void *)BG_SCREEN_ADDR(28));
        DecompressDataWithHeaderVram(sMamallpa_FarMap, (void *)BG_SCREEN_ADDR(29));
        DecompressDataWithHeaderVram(sMamallpa_LandMap, (void *)BG_SCREEN_ADDR(31));
        for (i = 0; i < ARRAY_COUNT(sSheets_Mamallpa); i++)
            if (sSheets_Mamallpa[i].tag == MM_TAG_SUN || sSheets_Mamallpa[i].tag == MM_TAG_FLOWER || sSheets_Mamallpa[i].tag == MM_TAG_PETAL)
                LoadSpriteSheet(&sSheets_Mamallpa[i]);
        break;
    default:
        SetGpuReg(REG_OFFSET_BG3CNT, BGCNT_PRIORITY(3) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(28) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(3) | BGCNT_SCREENBASE(29) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(31) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG3_ON | DISPCNT_BG2_ON | DISPCNT_OBJ_ON);
        sRI->bg0 = TRUE;
        memset(sOpening.flowers, MAX_SPRITES, sizeof(sOpening.flowers));
        memset(sOpening.small, MAX_SPRITES, sizeof(sOpening.small));
        sOpening.sun = Mamallpa_CreateSprite(&sTemplate_MamallpaSun, 172, 140, 20);
        Opening_CreatePetal();
        return TRUE;
    }
    return FALSE;
}

static bool32 Opening_LoadRealm(u32 scene)
{
    static const u8 sWho[] = {[OP_CLOUDS] = RI_KUNTURAY, [OP_FOREST] = RI_PUMAKAY, [OP_DEEP] = RI_YAKURAY};
    bool32 done;

    sRI->who = sWho[scene];
    if (sRI->loadStep == 7)   // het slotbeeld is alleen voor het gevecht
        sRI->loadStep++;
    done = Realm_Load();
    CpuFill16(Opening_Cover(scene), gPlttBufferFaded, PLTT_SIZE);
    if (done)
    {
        if (scene == OP_FOREST)   // het bos is er al: de kale mijn hoeft niet
            ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_BG2_ON);
        Opening_CreatePetal();
    }
    return done;
}

// ---------------- maat 1-4: dageraad op de akkers
static void Opening_FieldScene(s32 t)
{
    static const u16 (*const sPals[])[16] = {sMamallpaPal_Sky, sMamallpaPal_Far, NULL, sMamallpaPal_Land};
    const s32 lift = 3 * OP_BAR + 8;
    struct RealmIntro *ri = sRI;
    s32 i, p, from = 0, k, black, white, pan, wind;

    // nacht wordt ochtend, met de rand al van de dag erin
    k = Realm_Ramp(t, 40, 2 * OP_BAR + 40) >> 4;
    if (t >= 2 * OP_BAR + 40)
    {
        from = 1;
        k = Realm_Ramp(t, 2 * OP_BAR + 40, 6 * OP_BAR) >> 4;
    }
    black = 16 - (Realm_Ramp(t, 0, 72) >> 4);
    white = Realm_Ramp(t, OP_SCENE - 44, OP_SCENE - 6) >> 4;
    for (p = 0; p < 4; p++)
        for (i = 1; i < 16 && sPals[p] != NULL; i++)
            gPlttBufferFaded[p * 16 + i] = Tapu_Blend(Tapu_Blend(Tapu_Blend(sPals[p][from][i], sPals[p][from + 1][i], k), RGB_BLACK, black),
                                                      Opening_Cover(OP_CLOUDS), white);
    for (i = 1; i < 16; i++)
    {
        s32 dark = max(black, 8 - (Realm_Ramp(t, 0, 2 * OP_BAR) >> 5));
        gPlttBufferFaded[OBJ_PLTT_ID(MM_OBJPAL) + i] = Tapu_Blend(sMamallpaPal_Sun[i], Opening_Cover(OP_CLOUDS), white);
        gPlttBufferFaded[OBJ_PLTT_ID(MM_OBJPAL + 1) + i] = Tapu_Blend(Tapu_Blend(sMamallpaPal_Cantuta[i], RGB(2, 2, 8), dark), Opening_Cover(OP_CLOUDS), white);
        gPlttBufferFaded[OBJ_PLTT_ID(MM_OBJPAL + 2) + i] = Tapu_Blend(Tapu_Blend(sMamallpaPal_Lila[i], RGB(2, 2, 8), dark), Opening_Cover(OP_CLOUDS), white);
    }
    gPlttBufferFaded[0] = gPlttBufferFaded[10];

    // de camera kijkt het blaadje na, omhoog
    pan = Realm_Ramp(t, lift, OP_SCENE);
    pan = (pan * pan) >> 8;
    ri->lineMode = RI_LINES_NONE;
    ri->bg1 = FALSE;
    ri->hofs[0] = Realm_Ramp(t, 0, OP_SCENE) >> 5;
    ri->hofs[2] = Realm_Ramp(t, 0, OP_SCENE) >> 7;
    ri->hofs[3] = 0;
    ri->vofs[0] = -Realm_Lerp(0, 88, pan);
    ri->vofs[2] = -Realm_Lerp(0, 66, pan);
    ri->vofs[3] = 0;

    if (sOpening.sun < MAX_SPRITES)
        gSprites[sOpening.sun].y = Realm_Lerp(146, 72, Realm_Ease(t, OP_BAR + 40, 4 * OP_BAR)) - ri->vofs[2];

    // cantuta's gaan open, twee per tel, van het midden naar buiten
    wind = 1 + (Realm_Ramp(t, lift - 60, lift) >> 7);
    for (i = 0; i < (s32)ARRAY_COUNT(sMamallpaFlowers); i++)
    {
        if (sOpening.flowers[i] == MAX_SPRITES && t >= OP_BAR / 2 + i * 14)
        {
            sOpening.flowers[i] = Mamallpa_CreateSprite(&sTemplate_MamallpaFlower, 0, 0, 10);
            if (sOpening.flowers[i] < MAX_SPRITES)
            {
                gSprites[sOpening.flowers[i]].oam.paletteNum = MM_OBJPAL + 1 + (i % 3 == 1);
                gSprites[sOpening.flowers[i]].hFlip = i & 1;
            }
        }
        if (sOpening.flowers[i] < MAX_SPRITES)
        {
            struct Sprite *sprite = &gSprites[sOpening.flowers[i]];
            sprite->x = sMamallpaFlowers[i][0] - ri->hofs[0] - (Sin((t * 3 + sMamallpaFlowers[i][0]) & 0xFF, wind) + wind) / 2;
            sprite->y = sMamallpaFlowers[i][1] - 7 - ri->vofs[0];
        }
    }
    // de vlaag neemt losse blaadjes mee, en het ene waar het om gaat
    for (i = 0; i < MM_PETALS; i++)
    {
        const u8 *base = sMamallpaFlowers[(i * 7) % ARRAY_COUNT(sMamallpaFlowers)];
        s32 age = t - lift - i * 4;
        if (age < 0)
            break;
        if (sOpening.small[i] == MAX_SPRITES)
        {
            sOpening.small[i] = Mamallpa_CreateSprite(&sTemplate_MamallpaPetal, 0, 0, 5);
            if (sOpening.small[i] < MAX_SPRITES)
                gSprites[sOpening.small[i]].oam.paletteNum = MM_OBJPAL + 1 + (i & 1);
        }
        if (sOpening.small[i] < MAX_SPRITES)
        {
            gSprites[sOpening.small[i]].x = base[0] - age * (5 + (i & 3)) / 4 + Sin((age * 5 + i * 40) & 0xFF, 6);
            gSprites[sOpening.small[i]].y = base[1] - 10 - age * (3 + (i % 5)) / 5 - ri->vofs[0] / 2;
            gSprites[sOpening.small[i]].invisible = gSprites[sOpening.small[i]].x < -8;
        }
    }
    k = t - lift + 24;
    Opening_Petal(122 - ri->hofs[0] + Sin((k * 3) & 0xFF, min(max(k, 0), 60) * 2 / 3),
                  122 - (max(k, 0) * 3 / 4) + Sin((k * 5) & 0xFF, 3), k * 2, k >= 0);
}

// ---------------- maat 5-8: Hanan Pacha, boven de wolken
static void Opening_CloudScene(s32 t)
{
    const s32 pass = OP_BAR + OP_BAR / 2, gone = 3 * OP_BAR;   // Kunturay in beeld
    struct RealmIntro *ri = sRI;
    s32 i, white, rays, off, dive, wake = 0, sy = 0, px, py, spin;

    white = max(16 - (Realm_Ramp(t, 0, 40) >> 4), Realm_Ramp(t, OP_SCENE - 36, OP_SCENE - 6) >> 4);
    rays = (Realm_Ramp(t, pass, pass + 30) - Realm_Ramp(t, gone, gone + 60)) >> 5;
    for (i = 0; i < 4; i++)
        Realm_BgPal(i, 0, 2, rays, Opening_Cover(OP_CLOUDS), white);
    gPlttBufferFaded[0] = gPlttBufferFaded[8];
    gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_SIL) + 1] = RGB(9, 5, 13);
    Opening_PetalPalette(Opening_Cover(OP_CLOUDS), white);

    // opstijgen uit de wolken, eroverheen vliegen, en aan het eind er weer in duiken
    off = Realm_Lerp(64, 0, Realm_Ease(t, 0, OP_BAR + 40));
    dive = Realm_Ramp(t, gone + 60, OP_SCENE);
    off += (dive * dive >> 8) * 72 >> 8;
    ri->vofs[2] = off;
    ri->vofs[0] = off + off / 8 - 4;
    ri->vofs[3] = -(off >> 3);
    ri->hofs[2] = -t * 3 / 4;
    ri->hofs[0] = -t * 2;
    ri->bg1 = FALSE;
    ri->bg0 = TRUE;

    if (t >= pass && t < gone)
    {
        // een echte klap wind: van achter de camera naar de horizon
        s32 k = Realm_Ease(t, pass, gone - 16), zoom = Realm_Lerp(256, 26, k), fade = Realm_Ramp(t, gone - 40, gone);
        sy = Realm_Lerp(200, 93, k);
        Realm_PlaceShadow(0, RI_FLAT, Realm_Lerp(230, 124, k) - Sin((k / 2) & 0xFF, 34), sy, zoom, TRUE);
        Realm_ShadowDepth(9 - (fade * 9 >> 8));
        wake = zoom >> 5;
    }
    else
    {
        Realm_PlaceShadow(0, RI_FLAT, 0, 0, 256, FALSE);
    }
    Realm_PlaceShadow(RI_FLAT, ARRAY_COUNT(sRealmBlocks_KunUp), 0, 0, 256, FALSE);
    ri->lineMode = RI_LINES_WAVE;
    for (i = 0; i < DISPLAY_HEIGHT; i++)
    {
        u16 *line = &ri->lines[0][i * 6];
        s32 d = abs(i - sy);
        line[0] = line[1] = 0;
        line[2] = ri->hofs[2] + ((wake != 0 && d < 40) ? Sin((i * 9 - t * 10) & 0xFF, wake * (40 - d) / 40) : 0);
        line[3] = ri->vofs[2];
        line[4] = 0;
        line[5] = ri->vofs[3];
    }

    // het blaadje drijft op de wind; zijn kielzog trekt het mee, een lus door, en laat het vallen
    px = Realm_Lerp(-20, 116, Realm_Ease(t, 16, pass)) + Sin((t * 2) & 0xFF, 8);
    py = Realm_Lerp(120, 66, Realm_Ease(t, 0, pass)) + Sin((t * 3) & 0xFF, 6);
    spin = t;
    if (t >= pass + 20)
    {
        s32 age = t - pass - 20, loop = min(age * 2, 256);
        px += Sin(loop & 0xFF, 46) + Realm_Ramp(t, pass + 20, OP_SCENE) / 9;
        py -= (256 - Cos(loop & 0xFF, 256)) * 22 >> 8;
        py += (dive * dive >> 8) * 76 >> 8;
        spin += min(age, 128) * 3;
    }
    Opening_Petal(px, py, spin, TRUE);

    for (i = 0; i < RI_PARTS; i++)
        Realm_PlaceSprite(ri->parts[i], 0, 0, FALSE);
}

// ---------------- maat 9-12: Kay Pacha, het bos
static void Opening_ForestScene(s32 t)
{
    const s32 come = OP_BAR + 32, stay = 2 * OP_BAR + 32, gone = 3 * OP_BAR + 8;
    struct RealmIntro *ri = sRI;
    s32 i, cover, cam, depth, sink, light;

    cover = Realm_Ramp(t, OP_SCENE - 40, OP_SCENE - 6) >> 4;
    // het wordt even stil en donkerder als hij er is
    depth = min(Realm_Ramp(t, come, stay), 256 - Realm_Ramp(t, stay + 40, gone));
    light = depth >> 6;
    for (i = 0; i < 4; i++)
    {
        if (i == 1)
            continue;
        Realm_BgPal(i, 1, 0, light, (t < OP_BAR) ? Opening_Cover(OP_FOREST) : Opening_Cover(OP_DEEP),
                    (t < OP_BAR) ? 16 - (Realm_Ramp(t, 0, 48) >> 4) : cover);
    }
    gPlttBufferFaded[0] = gPlttBufferFaded[1];
    for (i = 1; i < 16; i++)
        gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_PART) + i] = Tapu_Blend(sRealmArt[RI_PUMAKAY].partPal[i], Opening_Cover(OP_DEEP), cover);
    gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_SIL) + 1] = RGB(0, 2, 3);
    if (t < OP_BAR)
        Opening_PetalPalette(Opening_Cover(OP_FOREST), 16 - (Realm_Ramp(t, 0, 48) >> 4));
    else
        Opening_PetalPalette(Opening_Cover(OP_DEEP), cover / 2);

    cam = t / 6;
    sink = Realm_Ramp(t, OP_SCENE - 100, OP_SCENE);
    ri->lineMode = RI_LINES_NONE;
    ri->bg0 = ri->bg1 = TRUE;
    ri->bldcnt = BLDCNT_TGT2_ALL;
    ri->hofs[3] = cam / 5;
    ri->hofs[1] = cam;
    ri->hofs[0] = cam * 2 + Sin((t * 2) & 0xFF, 2);
    ri->vofs[3] = 0;
    ri->vofs[1] = 0;
    ri->vofs[0] = -Realm_Lerp(80, 0, Realm_Ease(t, 0, OP_BAR)) + (sink * 6 >> 8);

    // Pumakay: alleen zijn schaduw tussen de bomen, en weer weg
    Realm_PlaceShadow(0, ARRAY_COUNT(sRealmBlocks_Pumakay), 206 - cam, 96, 200, depth > 0);
    Realm_ShadowDepth(depth * 13 >> 8);

    // het blaadje dwarrelt van tak naar tak omlaag, blijft voor hem hangen en zakt dan door
    {
        s32 fall = Realm_Lerp(-14, 74, Realm_Ease(t, 0, stay)) + Realm_Lerp(0, 100, sink * sink >> 8);
        s32 swing = 40 - (Realm_Ramp(t, come, stay) * 26 >> 8);
        Opening_Petal(108 + Sin((t * 2) & 0xFF, swing), fall + Cos((t * 4) & 0xFF, 5), t, TRUE);
    }
    for (i = 0; i < RI_PARTS; i++)   // bladeren; waar hij stond waaien er meer op
    {
        s32 fall = (t + i * 23) % 170, burst = t - (stay + 44);
        s32 x = (i * 53 + 17) % 240 + Sin((fall * 3 + i * 40) & 0xFF, 12), y = fall - 6;
        bool32 show = (i < 8);
        if (i >= 8 && burst > 0)
        {
            x = 206 - cam + Cos((i * 21) & 0xFF, 14 + burst / 2);
            y = 112 + Sin((i * 21) & 0xFF, 22) - burst / 2 + burst * burst / 260;
            show = (burst < 90);
        }
        Realm_PartFrame(ri->parts[i], RI_TILE_PART + ((i % 5 == 4) ? 3 : (t / 5 + i) % 3));
        Realm_PlaceSprite(ri->parts[i], x, y, show);
    }
}

// ---------------- maat 13-16: Uku Pacha, de diepte
static void Opening_DeepScene(s32 t)
{
    // per vlam: plek en wanneer het blaadje hem aansteekt (in tellen van 32 beelden)
    static const struct { u8 x, y, beat; } sFlames[RI_FLAMES] =
    {
        {24, 138, 3}, {216, 136, 3}, {46, 144, 4}, {198, 144, 4}, {64, 146, 5}, {182, 146, 5}, {82, 148, 6}, {164, 148, 6},
    };
    struct RealmIntro *ri = sRI;
    s32 i, black, deep, gate = 0, sink, flicker, out, night;
    u16 dark = Opening_Cover(OP_DEEP);

    black = 16 - (Realm_Ramp(t, 0, 36) >> 4);
    night = Realm_Ramp(t, OP_FLAMES_OUT + 20, OP_SCENE - 24) >> 4;
    deep = Realm_Ramp(t, 32, OP_BAR) >> 4;
    out = Realm_Ramp(t, OP_FLAMES_OUT, OP_FLAMES_OUT + 48);
    flicker = (Sin((t * 23) & 0xFF, 5) + Sin((t * 37 + 50) & 0xFF, 4)) >> 3;
    for (i = 0; i < RI_FLAMES; i++)
        gate += Realm_Ramp(t, sFlames[i].beat * 32, sFlames[i].beat * 32 + 12) * 7 / 4;
    gate = min(gate >> 8, 14);
    if (gate > 4)
        gate = min(max(gate + flicker, 0), 16);
    gate = gate * (256 - out) >> 8;
    for (i = 0; i < 4; i++)
    {
        if (i == 2)
            continue;
        if (gate == 0 && t < 3 * OP_BAR / 2)
            Realm_BgPal(i, 0, 1, deep, dark, black);
        else
            Realm_BgPal(i, 1, 2, gate, RGB_BLACK, night);
    }
    gPlttBufferFaded[0] = gPlttBufferFaded[5];
    for (i = 1; i < 16; i++)
    {
        gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_PART) + i] = Tapu_Blend(sRealmArt[RI_YAKURAY].partPal[i], dark, (t < OP_BAR) ? max(black, 8) : 0);
        gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_FLAME) + i] = Tapu_Blend(sRealmPal_Flame[0][i], dark, out >> 4);
    }
    gPlttBufferFaded[OBJ_PLTT_ID(RI_OBJPAL_SIL) + 1] = RGB(0, 1, 3);
    Opening_PetalPalette(dark, max(max(black / 2, 5 - gate / 3), night));

    sink = Realm_Ease(t, 0, OP_BAR + 32);
    ri->vofs[2] = Realm_Lerp(0, 300, sink) & 0xFF;
    ri->vofs[0] = -Realm_Lerp(90, 0, sink);
    ri->hofs[0] = Sin((t * 2) & 0xFF, 1);
    ri->bg0 = TRUE;
    ri->bg1 = FALSE;
    ri->lineMode = RI_LINES_WAVE;
    for (i = 0; i < DISPLAY_HEIGHT; i++)
    {
        u16 *line = &ri->lines[0][i * 6];
        s32 phase = i * 4 + t * 3;
        line[0] = line[1] = 0;
        line[2] = Sin((phase + 60) & 0xFF, 1);
        line[3] = ri->vofs[2];
        line[4] = Sin((phase + 128) & 0xFF, 2);
        line[5] = 0;
    }

    for (i = 0; i < RI_FLAMES; i++)
    {
        s32 age = t - sFlames[i].beat * 32;
        Realm_PartFrame(ri->flames[i], RI_TILE_FLAME + ((t / 4 + i * 3) & 7) * 32);
        Realm_PlaceSprite(ri->flames[i], sFlames[i].x, sFlames[i].y - 26 + max(0, 24 - age * 2) + (out * 40 >> 8), age >= 0 && out < 256);
        if (ri->flames[i] != MAX_SPRITES)
            gSprites[ri->flames[i]].oam.priority = 1;
    }

    // Yakuray: de vlammen werpen zijn schaduw in de poort
    {
        s32 k = Realm_Ease(t, OP_BAR + 32, 2 * OP_BAR + 64), zoom = min(Realm_Lerp(150, 250, k) + flicker * 3, 256);
        s32 depth = min(Realm_Ramp(t, OP_BAR + 32, 2 * OP_BAR), 256 - out);
        Realm_PlaceShadow(0, ARRAY_COUNT(sRealmBlocks_Yakuray), 122 + Sin((t * 3) & 0xFF, 2), 138 - (zoom * 62 >> 8), zoom, t >= OP_BAR + 32 && depth > 0);
        Realm_ShadowDepth(depth * 13 >> 8);
    }

    // het blaadje zakt, en gaat aan het eind met de lichtjes mee omhoog
    {
        s32 up = Realm_Ramp(t, OP_FLAMES_OUT, OP_SCENE - 20);
        Opening_Petal(120 + Sin((t * 2) & 0xFF, 20 - (Realm_Ramp(t, 0, 2 * OP_BAR) >> 4)),
                      Realm_Lerp(-12, 118, Realm_Ease(t, 0, 2 * OP_BAR + 64)) - (up * up >> 8) * 140 / 256, t * 2 / 3, TRUE);
    }
    for (i = 0; i < RI_PARTS / 2; i++)   // zielenlichtjes: eerst los van de vlammen, dan samen naar boven
    {
        s32 from = i % RI_FLAMES, age = (t + i * 31) % 96, rise = t - OP_FLAMES_OUT;
        s32 x = sFlames[from].x, y = sFlames[from].y - 40 - age;
        bool32 show = t >= sFlames[from].beat * 32 + 20 && age < 80;
        if (rise >= 0)
        {
            x = 14 + i * 23;
            y = 150 - rise * (10 + (i * 7) % 9) / 9 + (i * 13) % 24;
            show = TRUE;
        }
        Realm_PartFrame(ri->parts[i], RI_TILE_SOUL + ((t / 6 + i) & 3) * 4);
        Realm_PlaceSprite(ri->parts[i], x + Sin((t * 3 + i * 60) & 0xFF, 6), y, show);
    }
    for (; i < RI_PARTS; i++)
    {
        s32 age = (t * (4 + i % 3) / 2 + i * 43) % 190;
        Realm_PartFrame(ri->parts[i], RI_TILE_PART + (i & 1));
        Realm_PlaceSprite(ri->parts[i], (i * 83 + 11) % 232 + Sin((age * 4 + i * 30) & 0xFF, 5), 170 - age, night < 8);
    }
}

// ---------------- besturing
static void Opening_End(void)
{
    SetVBlankCallback(NULL);
    DmaStop(0);
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDY, 0);
    ResetSpriteData();
    gPaletteFade.bufferTransferDisabled = FALSE;
    TRY_FREE_AND_SET_NULL(sRI);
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
    TRY_FREE_AND_SET_NULL(sRI);
    sRI = AllocZeroed(sizeof(*sRI));
    if (sRI == NULL)
    {
        SetMainCallback2(CB2_InitTitleScreen);
        return;
    }
    sOpening.scene = OP_SCENES;   // nog niets geladen
    CpuFill16(RGB_BLACK, gPlttBufferFaded, PLTT_SIZE);
    m4aSongNumStart(MUS_FU_ALTIPLANO);
    sOpening.start = gMain.vblankCounter1;
    EnableInterrupts(INTR_FLAG_VBLANK);
    SetVBlankCallback(VBlankCB_Realm);
    SetMainCallback2(CB2_Opening);
}

static void CB2_Opening(void)
{
    static void (*const sScenes[])(s32) =
    {
        [OP_FIELD] = Opening_FieldScene,
        [OP_CLOUDS] = Opening_CloudScene,
        [OP_FOREST] = Opening_ForestScene,
        [OP_DEEP] = Opening_DeepScene,
    };
    s32 t = gMain.vblankCounter1 - sOpening.start;
    u32 scene = t / OP_SCENE;

    if (JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON | SELECT_BUTTON) || t >= OP_END)
    {
        m4aMPlayAllStop();
        Opening_End();
        return;
    }
    if (t >= OP_END - 90 && t - OP_END + 90 < 4)
        FadeOutBGM(4);
    gPaletteFade.bufferTransferDisabled = TRUE;
    if (scene != sOpening.scene)
    {
        // step loopt door zolang deze wereld nog laadt; bit 7 = bezig
        if (!(sOpening.scene & 0x80))
        {
            sOpening.scene |= 0x80;
            sOpening.step = 0;
            sRI->loadStep = 0;
        }
        if ((scene == OP_FIELD) ? Opening_LoadField() : Opening_LoadRealm(scene))
            sOpening.scene = scene;
    }
    if (scene == sOpening.scene)
        sScenes[scene](t - scene * OP_SCENE);
    AnimateSprites();
    BuildOamBuffer();
    gPaletteFade.bufferTransferDisabled = FALSE;
}
