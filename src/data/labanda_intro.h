// Fully Ungrounded: gevechtsintro van La Banda, B_TRANSITION_LA_BANDA. Ingevoegd in src/battle_transition.c.
// Beschrijving van Jordi (23 dec): "de achtergrond wordt zwart en het coathief logo komt 3 keer op de maat in en en out faden
// heel snel in het midden, telkens groter, dan gaat het scherm trillen en wordt die als een soort wanted papier
// doormiddengescheurd en dan begint het gevecht".
// Loopt gelijk met MUS_FU_VS_GANG_FINALE (112 bpm; LB_STEP(n) = de n-de zestiende; koper en pauken slaan in elke loop van 16
// op 0, 6, 12 en 14). Art: tools/grounded/labanda_intro.py.

static const u32 sLaBanda_LogoTiles[] = INCGFX_U32("graphics/battle_transitions/labanda_logo.png", ".8bpp.smol");
static const u32 sLaBanda_TearTiles[] = INCGFX_U32("graphics/battle_transitions/labanda_tear.png", ".4bpp.smol");
static const u16 sLaBanda_Map1[] = INCBIN_U16("graphics/battle_transitions/labanda_map1.bin");
static const u16 sLaBanda_Map2[] = INCBIN_U16("graphics/battle_transitions/labanda_map2.bin");
static const u16 sLaBanda_Map3[] = INCBIN_U16("graphics/battle_transitions/labanda_map3.bin");
static const u16 sLaBanda_LeftMap[] = INCBIN_U16("graphics/battle_transitions/labanda_left_map.bin");
static const u16 sLaBanda_WholeMap[] = INCBIN_U16("graphics/battle_transitions/labanda_whole_map.bin");
static const u16 sLaBanda_RightMap[] = INCBIN_U16("graphics/battle_transitions/labanda_right_map.bin");

static const u32 sLaBanda_RingTiles[] = INCGFX_U32("graphics/battle_transitions/labanda_ring.png", ".8bpp.smol");
static const u32 sLaBanda_ScrapTiles[] = INCGFX_U32("graphics/battle_transitions/labanda_scraps.png", ".4bpp");
static const u16 sLaBanda_RingMap[] = INCBIN_U16("graphics/battle_transitions/labanda_ring_map.bin");
static const u8 sLaBanda_TearLine[] = INCBIN_U8("graphics/battle_transitions/labanda_tear_line.bin");

#define LB_STEP(n)  (((n) * 8194) >> 10)   // zestiende bij 112 bpm = 8,0 beelden (59,73 per seconde)
#define LB_LATENCY  2                      // het geluid klinkt twee beelden na de start van een noot
#ifndef LB_LONG
#define LB_LONG     FALSE                  // TRUE: een logo per loop van de muziek (7 s) i.p.v. per slag (4,3 s)
#endif
#ifndef LB_POSTER
#define LB_POSTER   FALSE                  // TRUE: bij het trillen wordt het logo een licht affiche en dat scheurt
#endif
#define LB_TEAR_LEN 34
#define LB_LOGOS    3
#define LB_FADE     3                      // zoveel beelden eerder beginnen: op de slag zelf staat hij er helemaal

static const u8 sLaBanda_LogoSteps[LB_LOGOS] = {6, LB_LONG ? 22 : 12, LB_LONG ? 38 : 16};   // alles op een harde slag
static const u8 sLaBanda_LogoHeights[LB_LOGOS] = {56, 96, 146};
#define LB_SHAKE    LB_STEP(LB_LONG ? 41 : 22)
#define LB_RIP      (LB_LONG ? 48 : 28)    // 28 = de hardste slag van de intro
#define LB_CRACK1   LB_STEP(LB_RIP - 4)    // het papier scheurt eerst twee keer een stukje in
#define LB_CRACK2   LB_STEP(LB_RIP - 1)
#define LB_TEAR     LB_STEP(LB_RIP)
#define LB_END      (LB_TEAR + LB_TEAR_LEN)
#define LB_SCRAPS   22

#define LB_DMA(n)   ((((DMA_ENABLE | DMA_START_HBLANK | DMA_REPEAT | DMA_SRC_INC | DMA_DEST_RELOAD | DMA_16BIT) << 16) | (n)))

enum { LB_MODE_WORLD, LB_MODE_NONE, LB_MODE_LOGO, LB_MODE_TEAR };

struct LaBandaIntro
{
    u16 lines[2][(DISPLAY_HEIGHT + 1) * 6] ALIGNED(4);   // per beeldlijn: wereld BG1-3 HOFS/VOFS, logo BG2X, scheur BG0-1 HOFS/VOFS
    u16 field[PLTT_SIZE / 2];
    struct OamData oam[LB_SCRAPS];
    s16 scroll[6];
    s16 scale, ringScale, shakeX, shakeY, front;
    u8 loadStep, size, mode;
    bool8 grey;
};

static EWRAM_DATA struct LaBandaIntro *sLB = NULL;

static void VBlankCB_LaBanda(void)
{
    static const u8 sWords[] = {[LB_MODE_WORLD] = 6, [LB_MODE_NONE] = 0, [LB_MODE_LOGO] = 2, [LB_MODE_TEAR] = 4};
    struct LaBandaIntro *lb = sLB;
    vu16 *dest;
    u32 n;

    DmaStop(0);
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    if (lb == NULL || lb->mode == LB_MODE_NONE)
        return;

    n = sWords[lb->mode];
    DmaCopy16(3, lb->lines[0], lb->lines[1], (DISPLAY_HEIGHT + 1) * n * 2);
    if (lb->mode == LB_MODE_WORLD)
    {
        dest = &REG_BG1HOFS;
    }
    else if (lb->mode == LB_MODE_LOGO)
    {
        dest = (vu16 *)&REG_BG2X;
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(24 + lb->size) | BGCNT_256COLOR | BGCNT_AFF256x256);
        REG_BG2PA = REG_BG2PD = lb->scale;
        REG_BG2PB = REG_BG2PC = 0;
        REG_BG2Y = 128 * 256 - (DISPLAY_HEIGHT / 2 + lb->shakeY) * lb->scale;
        REG_BG3PA = REG_BG3PD = lb->ringScale;
        REG_BG3PB = REG_BG3PC = 0;
        REG_BG3X = 128 * 256 - DISPLAY_WIDTH / 2 * lb->ringScale;
        REG_BG3Y = 128 * 256 - DISPLAY_HEIGHT / 2 * lb->ringScale;
    }
    else
    {
        dest = &REG_BG0HOFS;
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG0_ON | DISPCNT_BG1_ON | DISPCNT_BG2_ON | DISPCNT_OBJ_ON | DISPCNT_WIN0_ON);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(1) | BGCNT_SCREENBASE(27) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG2HOFS, -lb->shakeX);
        SetGpuReg(REG_OFFSET_BG2VOFS, 0);
        SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG2 | WININ_WIN0_OBJ);   // onder de scheur het hele papier, erboven de twee helften
        SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG0 | WINOUT_WIN01_BG1 | WINOUT_WIN01_OBJ);
        SetGpuReg(REG_OFFSET_WIN0H, lb->front < DISPLAY_HEIGHT ? WIN_RANGE(0, DISPLAY_WIDTH) : 0);
        SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(min(lb->front, DISPLAY_HEIGHT), DISPLAY_HEIGHT));
        CpuCopy16(lb->oam, (void *)OAM, sizeof(lb->oam));
    }
    CpuCopy16(lb->lines[1], (void *)dest, n * 2);
    DmaSet(0, &lb->lines[1][n], dest, LB_DMA(n));
}

static u32 LaBanda_Hash(u32 n)
{
    n = n * 0x9E3779B1 + 0x7F4A7C15;
    n ^= n >> 15;
    n *= 0x85EBCA6B;
    return n ^ (n >> 13);
}

// storing: banden van het beeld verspringen opzij, elke twee beelden anders
static s32 LaBanda_Glitch(s32 y, s32 t, s32 amp)
{
    u32 h;

    if (amp <= 0)
        return 0;
    h = LaBanda_Hash((y >> ((LaBanda_Hash(t >> 1) & 1) + 2)) + (t >> 1) * 64);
    if ((h & 3) != 0)
        return 0;
    return (s32)((h >> 8) % (2 * amp + 1)) - amp;
}

// eyes en body apart: de ogen gloeien na. flash = wit beeld met een zwarte kop
static void LaBanda_Colors(s32 body, s32 eyes, s32 glow, s32 ring, s32 flash, u32 paper)
{
    u16 red = Tapu_Blend(RGB(27, 3, 4), RGB(31, 20, 17), glow);

    paper = Tapu_Blend(paper, RGB(31, 30, 28), flash);
    gPlttBufferFaded[0] = paper;
    gPlttBufferFaded[1] = Tapu_Blend(paper, RGB(1, 1, 2), flash ? 16 : body);
    gPlttBufferFaded[2] = Tapu_Blend(paper, RGB_WHITE, body);
    gPlttBufferFaded[3] = Tapu_Blend(paper, red, eyes);
    gPlttBufferFaded[4] = Tapu_Blend(paper, RGB_WHITE, body);
    gPlttBufferFaded[5] = paper;
    gPlttBufferFaded[6] = RGB(30, 29, 27);
    gPlttBufferFaded[7] = RGB(17, 16, 16);
    gPlttBufferFaded[8] = Tapu_Blend(paper, RGB(22, 22, 24), ring);
}

static u32 LaBanda_Paper(s32 t)
{
    return (LB_POSTER && t >= LB_SHAKE) ? RGB(27, 25, 20) : RGB_BLACK;
}

// de wereld: flits op de eerste slag, dan grijs en steeds erger gestoord tot alles zwart is
static void LaBanda_World(s32 t)
{
    s32 i, y, amp;
    u16 *line = sLB->lines[0];

    if (t >= 3 && !sLB->grey)
    {
        for (i = 0; i < PLTT_SIZE / 2; i++)
        {
            u32 c = sLB->field[i], g = (GET_R(c) * 5 + GET_G(c) * 9 + GET_B(c) * 2) >> 4;
            sLB->field[i] = RGB(g, g, g);
        }
        sLB->grey = TRUE;
    }
    for (i = 0; i < PLTT_SIZE / 2; i++)
        gPlttBufferFaded[i] = t < 3 ? Tapu_Blend(sLB->field[i], RGB_WHITE, 12) : Tapu_Blend(sLB->field[i], RGB_BLACK, min((t - 3) / 2 + (i >= 256 ? t / 4 : 0), 16));
    amp = t < 8 ? 14 - t : t;
    for (y = 0; y <= DISPLAY_HEIGHT; y++, line += 6)
    {
        s32 g = LaBanda_Glitch(y, t, amp);
        for (i = 0; i < 6; i += 2)
        {
            line[i] = sLB->scroll[i] + g;
            line[i + 1] = sLB->scroll[i + 1];
        }
    }
}

static bool32 LaBanda_Load(void)
{
    switch (sLB->loadStep++)
    {
    case 0:
        CpuFill16(RGB_BLACK, gPlttBufferFaded, PLTT_SIZE);
        sLB->mode = LB_MODE_NONE;
        ResetSpriteData();   // zie Mamallpa_Load: ObjectEvent blijft staan, na het gevecht is iedereen er weer
        break;
    case 1:   // pas nu is het beeld zeker zwart
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_2 | DISPCNT_OBJ_1D_MAP);
        DecompressDataWithHeaderVram(sLaBanda_LogoTiles, (void *)BG_CHAR_ADDR(0));
        break;
    case 2:
        DecompressDataWithHeaderVram(sLaBanda_TearTiles, (void *)BG_CHAR_ADDR(1));
        break;
    case 3:
        DecompressDataWithHeaderVram(sLaBanda_RingTiles, (void *)BG_CHAR_ADDR(2));
        break;
    default:
        CpuCopy16(sLaBanda_Map1, (void *)BG_SCREEN_ADDR(24), sizeof(sLaBanda_Map1));
        CpuCopy16(sLaBanda_Map2, (void *)BG_SCREEN_ADDR(25), sizeof(sLaBanda_Map2));
        CpuCopy16(sLaBanda_Map3, (void *)BG_SCREEN_ADDR(26), sizeof(sLaBanda_Map3));
        CpuCopy16(sLaBanda_RingMap, (void *)BG_SCREEN_ADDR(14), sizeof(sLaBanda_RingMap));
        CpuCopy16(sLaBanda_WholeMap, (void *)BG_SCREEN_ADDR(27), sizeof(sLaBanda_WholeMap));
        CpuCopy16(sLaBanda_LeftMap, (void *)BG_SCREEN_ADDR(28), sizeof(sLaBanda_LeftMap));
        CpuCopy16(sLaBanda_RightMap, (void *)BG_SCREEN_ADDR(30), sizeof(sLaBanda_RightMap));
        CpuCopy16(sLaBanda_ScrapTiles, (void *)OBJ_VRAM0, sizeof(sLaBanda_ScrapTiles));
        SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(1) | BGCNT_SCREENBASE(28) | BGCNT_16COLOR | BGCNT_TXT512x256);
        SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(1) | BGCNT_SCREENBASE(30) | BGCNT_16COLOR | BGCNT_TXT512x256);
        SetGpuReg(REG_OFFSET_BG3CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(2) | BGCNT_SCREENBASE(14) | BGCNT_256COLOR | BGCNT_AFF256x256);
        sLB->scale = sLB->ringScale = 256;
        sLB->mode = LB_MODE_LOGO;
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_2 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG2_ON | DISPCNT_BG3_ON);
        return TRUE;
    }
    return FALSE;
}

static s32 LaBanda_Shake(s32 t)
{
    static const s8 sJitter[] = {2, -2, 1, -1, 2, -2, -1, 1};
    s32 force = 2 + (t - LB_SHAKE) * 3 / (LB_TEAR - LB_SHAKE);
    return sJitter[(t >> 1) & 7] * force;
}

static void LaBanda_Logos(s32 t)
{
    s32 i, y, age, hit, k, eyes, amp;
    u32 *line = (u32 *)sLB->lines[0];

    for (i = LB_LOGOS - 1; i > 0; i--)
        if (t >= LB_STEP(sLaBanda_LogoSteps[i]) - LB_FADE)
            break;
    age = t - LB_STEP(sLaBanda_LogoSteps[i]);
    if (age < 0)
        k = eyes = max(age + LB_FADE + 1, 0) * 4;
    else if (i == LB_LOGOS - 1)   // de derde blijft staan: die wordt verscheurd
        k = eyes = 16;
    else
    {
        k = max(16 - max(age - 10, 0) * 16 / 12, 0);
        eyes = max(16 - max(age - 18, 0) * 16 / 10, 0);
    }
    hit = age;
    if (t >= LB_SHAKE)   // het trillen begint ook met een klap
        hit = t - LB_SHAKE;

    sLB->size = i;
    sLB->scale = 256 - min(max(8 - hit, 0), 8) * 5;   // op de slag het grootst, dan veert hij terug
    if (hit >= 0)
        sLB->ringScale = 256 * 146 * 16 / (sLaBanda_LogoHeights[i] * (17 + hit * 5 / 4));
    LaBanda_Colors(k, eyes, max(12 - max(hit, 0), 0) + (t >= LB_SHAKE ? (t & 4) : 0), hit >= 0 ? max(16 - hit * 16 / 20, 0) : 0,
                   (hit == 0 || hit == 1) ? 16 : hit == 2 ? 8 : 0, LaBanda_Paper(t));

    sLB->shakeX = sLB->shakeY = 0;
    if (t >= LB_SHAKE)
    {
        sLB->shakeX = LaBanda_Shake(t);
        sLB->shakeY = LaBanda_Shake(t + 6) / 2;
    }
    amp = age < 0 ? 24 : hit < 7 ? 14 - hit * 2 : 0;   // storing bij het opkomen, na de klap en bij het verdwijnen
    if (i < LB_LOGOS - 1 && age > 10)
        amp = (age - 8) * 2;
    for (y = 0; y <= DISPLAY_HEIGHT; y++)
        *line++ = 128 * 256 - (DISPLAY_WIDTH / 2 + sLB->shakeX + LaBanda_Glitch(y, t, amp)) * sLB->scale;
}

static void LaBanda_Scraps(s32 age)
{
    s32 i, a, x, y;

    for (i = 0; i < LB_SCRAPS; i++)
    {
        u32 h = LaBanda_Hash(i + 900);
        s32 y0 = i * DISPLAY_HEIGHT / LB_SCRAPS;

        a = age - max(y0 / 16 - 4, 0);   // elke snipper springt los als de scheur er is
        x = sLaBanda_TearLine[y0] - 8 + (((s32)(h & 63) - 32) * 3 * a >> 5);
        y = y0 - 8 - (((h >> 6) & 31) + 8) * a / 10 + a * a / 8;
        sLB->oam[i] = gDummyOamData;
        if (a < 0 || x < -16 || x >= DISPLAY_WIDTH || y < -16 || y >= DISPLAY_HEIGHT)
            continue;
        sLB->oam[i].x = x;
        sLB->oam[i].y = y;
        sLB->oam[i].affineMode = ST_OAM_AFFINE_OFF;
        sLB->oam[i].shape = SPRITE_SHAPE(16x16);
        sLB->oam[i].size = SPRITE_SIZE(16x16);
        sLB->oam[i].tileNum = ((i + a / 4) & 3) * 4;   // dwarrelt
        sLB->oam[i].matrixNum = ((a / 4 + i) & 3) << 3;
        sLB->oam[i].priority = 0;
        sLB->oam[i].paletteNum = 0;
    }
    gPlttBufferFaded[256 + 1] = LB_POSTER ? RGB(27, 25, 20) : RGB(1, 1, 2);
    gPlttBufferFaded[256 + 2] = LB_POSTER ? RGB(17, 16, 14) : RGB(30, 29, 27);
}

// de scheur loopt van boven naar beneden: eerst twee keer een stukje, dan in een ruk; elke lijn gaat open zodra de scheur hem
// voorbij is, er schijnt licht doorheen en de helften vallen
static void LaBanda_Tear(s32 t)
{
    s32 y, open, light, hit, age = t - LB_TEAR, shake = 0;
    u16 *line = sLB->lines[0];

    if (age >= 0)
        open = age + 4, light = min(16, (LB_TEAR_LEN - 6 - age)), hit = age;
    else if (t >= LB_CRACK2)
        open = 3, light = 12, hit = t - LB_CRACK2;
    else
        open = 1, light = 8, hit = t - LB_CRACK1;
    if (age < 0)
        shake = LaBanda_Shake(t);

    for (y = 0; y <= DISPLAY_HEIGHT; y++, line += 4)
    {
        s32 a = open * 8 - y / 2, gap = 0, fall = 0;
        if (a > 0)
            gap = min(1 + a / 8 + a * a / 200, 150);
        if (open > 12)
            fall = (open - 12) * (open - 12) / 8;
        line[0] = gap - shake;
        line[1] = -fall;
        line[2] = -gap - shake;
        line[3] = -(fall * 3 / 4);
        if (y < fall)          // boven de vallende helften: lege rijen (de tilemap is 256 hoog, 160 gevuld)
            line[1] = 170 - y;
        if (y < fall * 3 / 4)
            line[3] = 170 - y;
    }
    sLB->shakeX = shake;
    sLB->front = 16 + open * 16;
    LaBanda_Colors(16, 16, max(12 - hit, 0) + (t & 4), 0, age >= 0 && hit < 2 ? 16 : hit == 0 ? 8 : 0, LaBanda_Paper(t));
    gPlttBufferFaded[0] = Tapu_Blend(RGB_BLACK, RGB(31, 30, 28), LB_POSTER ? 0 : max(light, 0));   // alleen te zien door de scheur
    LaBanda_Scraps(age);
    sLB->mode = LB_MODE_TEAR;
}

static void Task_LaBanda(u8 taskId)
{
    s32 t = max((s32)Tapu_Elapsed() - LB_LATENCY, 0);
    u32 i;

    switch (gTasks[taskId].tState)
    {
    case 0:
        InitTransitionData();
        ScanlineEffect_Clear();
        sLB = AllocZeroed(sizeof(*sLB));
        if (sLB == NULL)
        {
            FadeScreenBlack();
            DestroyTask(taskId);
            return;
        }
        CpuCopy16(gPlttBufferFaded, sLB->field, PLTT_SIZE);
        for (i = 0; i < 6; i++)
            sLB->scroll[i] = GetGpuReg(REG_OFFSET_BG1HOFS + i * 2);
        LaBanda_World(0);
        SetVBlankCallback(VBlankCB_LaBanda);
        gTasks[taskId].tState++;
        return;
    case 1:   // de wereld wordt zwart
        gPaletteFade.bufferTransferDisabled = TRUE;
        LaBanda_World(t);
        gPaletteFade.bufferTransferDisabled = FALSE;
        if (t >= 36)
            gTasks[taskId].tState++;
        break;
    case 2:
        if (LaBanda_Load())
            gTasks[taskId].tState++;
        break;
    case 3:
        gPaletteFade.bufferTransferDisabled = TRUE;
        if (t < LB_CRACK1)
            LaBanda_Logos(t);
        else
            LaBanda_Tear(t);
        gPaletteFade.bufferTransferDisabled = FALSE;
        if (t >= LB_END)
            gTasks[taskId].tState++;
        break;
    default:
        DmaStop(0);
        SetVBlankCallback(VBlankCB_BattleTransition);
        CpuFill16(RGB_BLACK, gPlttBufferFaded, PLTT_SIZE);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP);
        SetGpuReg(REG_OFFSET_WIN0H, 0);
        SetGpuReg(REG_OFFSET_WIN0V, 0);
        ResetSpriteData();
        FREE_AND_SET_NULL(sLB);
        FadeScreenBlack();
        DestroyTask(taskId);
        return;
    }
}
