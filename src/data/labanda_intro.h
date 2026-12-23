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

#define LB_STEP(n)  (((n) * 8194) >> 10)   // zestiende bij 112 bpm = 8,0 beelden (59,73 per seconde)
#define LB_LATENCY  2                      // het geluid klinkt twee beelden na de start van een noot
#ifndef LB_LONG
#define LB_LONG     FALSE                  // TRUE: een logo per loop van de muziek (7 s) i.p.v. per slag (4,3 s)
#endif
#define LB_TEAR_LEN 30
#define LB_LOGOS    3

static const u8 sLaBanda_LogoSteps[LB_LOGOS] = {6, LB_LONG ? 22 : 12, LB_LONG ? 38 : 16};   // alles op een harde slag
#define LB_FADE     3                      // zoveel beelden eerder beginnen: op de slag zelf staat hij er helemaal
#define LB_SHAKE    LB_STEP(LB_LONG ? 44 : 22)
#define LB_TEAR     LB_STEP(LB_LONG ? 48 : 28)   // 28 = de hardste slag van de intro
#define LB_END      (LB_TEAR + LB_TEAR_LEN)
#define LB_LINE_DMA ((((DMA_ENABLE | DMA_START_HBLANK | DMA_REPEAT | DMA_SRC_INC | DMA_DEST_RELOAD | DMA_16BIT) << 16) | 4))

struct LaBandaIntro
{
    u16 lines[2][(DISPLAY_HEIGHT + 1) * 4] ALIGNED(4);   // BG0HOFS, BG0VOFS, BG1HOFS, BG1VOFS per beeldlijn
    u16 field[PLTT_SIZE / 2];
    s16 scale, shakeX, shakeY, front;
    u8 loadStep, size;
    bool8 own, tearing;
};

static EWRAM_DATA struct LaBandaIntro *sLB = NULL;

static void VBlankCB_LaBanda(void)
{
    struct LaBandaIntro *lb = sLB;

    DmaStop(0);
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    if (lb == NULL || !lb->own)
        return;
    if (lb->tearing)
    {
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG0_ON | DISPCNT_BG1_ON | DISPCNT_BG2_ON | DISPCNT_WIN0_ON);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(1) | BGCNT_SCREENBASE(27) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG2HOFS, 0);
        SetGpuReg(REG_OFFSET_BG2VOFS, 0);
        SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG2);   // onder de scheur het hele papier, erboven de twee helften
        SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG0 | WINOUT_WIN01_BG1);
        SetGpuReg(REG_OFFSET_WIN0H, lb->front < DISPLAY_HEIGHT ? WIN_RANGE(0, DISPLAY_WIDTH) : 0);
        SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(min(lb->front, DISPLAY_HEIGHT), DISPLAY_HEIGHT));
        DmaCopy16(3, lb->lines[0], lb->lines[1], sizeof(lb->lines[1]));
        CpuCopy16(lb->lines[1], (void *)&REG_BG0HOFS, 8);
        DmaSet(0, &lb->lines[1][4], &REG_BG0HOFS, LB_LINE_DMA);
        return;
    }
    SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(24 + lb->size) | BGCNT_256COLOR | BGCNT_AFF256x256);
    REG_BG2PA = lb->scale;
    REG_BG2PB = 0;
    REG_BG2PC = 0;
    REG_BG2PD = lb->scale;
    REG_BG2X = 128 * 256 - (DISPLAY_WIDTH / 2 + lb->shakeX) * lb->scale;
    REG_BG2Y = 128 * 256 - (DISPLAY_HEIGHT / 2 + lb->shakeY) * lb->scale;
}

static void LaBanda_Colors(s32 k)   // k: 0 = zwart, 16 = helemaal in beeld
{
    static const u16 sColors[] = {RGB_BLACK, RGB(1, 1, 2), RGB_WHITE, RGB(27, 3, 4), RGB_WHITE, RGB_BLACK, RGB(30, 29, 27), RGB(17, 16, 16)};
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sColors); i++)
        gPlttBufferFaded[i] = Tapu_Blend(RGB_BLACK, sColors[i], k);
}

static bool32 LaBanda_Load(void)
{
    switch (sLB->loadStep++)
    {
    case 0:
        CpuFill16(RGB_BLACK, gPlttBufferFaded, PLTT_SIZE);
        ResetSpriteData();   // zie Mamallpa_Load: ObjectEvent blijft staan, na het gevecht is iedereen er weer
        break;
    case 1:   // pas nu is het beeld zeker zwart
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_1 | DISPCNT_OBJ_1D_MAP);
        DecompressDataWithHeaderVram(sLaBanda_LogoTiles, (void *)BG_CHAR_ADDR(0));
        break;
    case 2:
        DecompressDataWithHeaderVram(sLaBanda_TearTiles, (void *)BG_CHAR_ADDR(1));
        break;
    default:
        CpuCopy16(sLaBanda_Map1, (void *)BG_SCREEN_ADDR(24), sizeof(sLaBanda_Map1));
        CpuCopy16(sLaBanda_Map2, (void *)BG_SCREEN_ADDR(25), sizeof(sLaBanda_Map2));
        CpuCopy16(sLaBanda_Map3, (void *)BG_SCREEN_ADDR(26), sizeof(sLaBanda_Map3));
        CpuCopy16(sLaBanda_WholeMap, (void *)BG_SCREEN_ADDR(27), sizeof(sLaBanda_WholeMap));
        CpuCopy16(sLaBanda_LeftMap, (void *)BG_SCREEN_ADDR(28), sizeof(sLaBanda_LeftMap));
        CpuCopy16(sLaBanda_RightMap, (void *)BG_SCREEN_ADDR(30), sizeof(sLaBanda_RightMap));
        SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(1) | BGCNT_SCREENBASE(28) | BGCNT_16COLOR | BGCNT_TXT512x256);
        SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(1) | BGCNT_SCREENBASE(30) | BGCNT_16COLOR | BGCNT_TXT512x256);
        sLB->scale = 256;
        sLB->own = TRUE;
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_1 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG2_ON);
        return TRUE;
    }
    return FALSE;
}

static void LaBanda_Logos(s32 t)
{
    s32 i, age, k, force;

    for (i = LB_LOGOS - 1; i > 0; i--)
        if (t >= LB_STEP(sLaBanda_LogoSteps[i]) - LB_FADE)
            break;
    age = t - LB_STEP(sLaBanda_LogoSteps[i]);
    if (age < 0)
        k = max(age + LB_FADE + 1, 0) * 4;
    else if (i == LB_LOGOS - 1)   // de derde blijft staan: die wordt verscheurd
        k = 16;
    else
        k = max(16 - max(age - 10, 0) * 16 / 14, 0);
    sLB->size = i;
    sLB->scale = 256 - min(max(8 - age, 0), 8) * 3;   // op de slag het grootst, dan veert hij terug
    LaBanda_Colors(k);

    sLB->shakeX = sLB->shakeY = 0;
    if (t >= LB_SHAKE)   // steeds harder
    {
        static const s8 sJitter[][2] = {{2, -1}, {-2, 1}, {1, 2}, {-1, -2}, {2, 1}, {-2, -1}, {-1, 2}, {1, -2}};
        force = 2 + (t - LB_SHAKE) * 3 / (LB_TEAR - LB_SHAKE);
        i = (t >> 1) & 7;
        sLB->shakeX = sJitter[i][0] * force;
        sLB->shakeY = sJitter[i][1] * force / 2;
    }
}

// de scheur loopt van boven naar beneden; elke lijn gaat open zodra de scheur hem voorbij is, en de helften vallen
static void LaBanda_Tear(s32 t)
{
    s32 y, age = t - LB_TEAR;
    u16 *line = sLB->lines[0];

    for (y = 0; y <= DISPLAY_HEIGHT; y++, line += 4)
    {
        s32 a = age * 8 - y * 8 / 16, gap = 0, fall = 0;   // achtste beelden; de scheur doet 16 lijnen per beeld
        if (a > 0)
            gap = 1 + a / 8 + a * a / 200;
        gap = min(gap, 150);
        if (age > 8)
            fall = (age - 8) * (age - 8) / 8;
        line[0] = gap;
        line[1] = -fall;
        line[2] = -gap;
        line[3] = -(fall * 3 / 4);
        if (y < fall)          // boven de vallende helften: lege rijen (de tilemap is 256 hoog, 160 gevuld)
            line[1] = 170 - y;
        if (y < fall * 3 / 4)
            line[3] = 170 - y;
    }
    sLB->front = 16 + age * 16;
    sLB->tearing = TRUE;
    LaBanda_Colors(16);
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
        SetVBlankCallback(VBlankCB_LaBanda);
        gTasks[taskId].tState++;
        // fallthrough
    case 1:   // de wereld wordt zwart
        gPaletteFade.bufferTransferDisabled = TRUE;
        for (i = 0; i < PLTT_SIZE / 2; i++)
            gPlttBufferFaded[i] = Tapu_Blend(sLB->field[i], RGB_BLACK, min(t * 16 / 32, 16));
        gPaletteFade.bufferTransferDisabled = FALSE;
        if (t >= 34)
            gTasks[taskId].tState++;
        break;
    case 2:
        if (LaBanda_Load())
            gTasks[taskId].tState++;
        break;
    case 3:
        gPaletteFade.bufferTransferDisabled = TRUE;
        if (t < LB_TEAR)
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
