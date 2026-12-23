// Fully Ungrounded: gevechtsintro van La Banda, B_TRANSITION_LA_BANDA. Ingevoegd in src/battle_transition.c.
// Loopt gelijk met de intro van MUS_FU_VS_GANG_FINALE (112 bpm; LB_STEP(n) = de n-de zestiende). De slagen van het koper en de
// pauken staan in elke loop op 0, 6, 12 en 14, de roffel op 8 en 10-15.
//   loop 1  de wereld wordt rood en zwart; slag 6: alles zwart; op elke slag van de roffel gaan er meer ogen open in het donker
//   loop 2  het licht gaat aan: het zijn allemaal koppen. De rijen schuiven op de slagen langs elkaar, achter hen pulsen ringen
//   loop 3  de kleuren keren om en de groep wordt op elke slag groter
//   daarna  een grote kop slaat in beeld (stralen), knikt mee op 3 + 3 + 2 en slokt het beeld op: gevecht
// De koppen zijn een affiene laag die rondloopt (BG2, mode 1): een logo, elk formaat. Art: tools/grounded/labanda_intro.py.

static const u32 sLaBanda_LogoTiles[] = INCGFX_U32("graphics/battle_transitions/labanda_logo.png", ".8bpp.smol");
static const u32 sLaBanda_BgTiles[] = INCGFX_U32("graphics/battle_transitions/labanda_bg.png", ".4bpp.smol");
static const u16 sLaBanda_LogoMap[] = INCBIN_U16("graphics/battle_transitions/labanda_logo_map.bin");
static const u16 sLaBanda_GridMap[] = INCBIN_U16("graphics/battle_transitions/labanda_grid_map.bin");
static const u16 sLaBanda_RingsMap[] = INCBIN_U16("graphics/battle_transitions/labanda_rings_map.bin");
static const u16 sLaBanda_RaysMap[] = INCBIN_U16("graphics/battle_transitions/labanda_rays_map.bin");

#define LB_STEP(n)  (((n) * 8194) >> 10)   // zestiende bij 112 bpm = 8,0 beelden (59,73 per seconde)
#define LB_END      (LB_STEP(56) + 17)
#define LB_LATENCY  2                      // het geluid klinkt twee beelden na de start van een noot
#define LB_BLACK    RGB(1, 1, 2)
#define LB_RED      RGB(27, 3, 4)
#define LB_DARKRED  RGB(19, 1, 3)
#define LB_CELL     64

struct LaBandaIntro
{
    u16 lines[2][DISPLAY_HEIGHT + 1] ALIGNED(4);   // BG2X per beeldlijn: [0] opbouw, [1] wat de HBlank-DMA leest
    u16 duo[PLTT_SIZE / 2];                        // de kaart in rood en zwart
    u16 cover[32 * 20];
    s32 refX, refY;
    s16 scale;
    s16 camX, camY, shake;
    u8 state, loadStep;
    bool8 own;                                     // eigen lagen in beeld i.p.v. de kaart
    bool8 perLine;
    bool8 single;                                  // een grote kop i.p.v. het raster
    bool8 rays;
    bool8 coverDirty;
};

static EWRAM_DATA struct LaBandaIntro *sLB = NULL;

static void VBlankCB_LaBanda(void)
{
    struct LaBandaIntro *lb = sLB;

    DmaStop(0);
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    if (lb == NULL)
        return;
    if (!lb->own)
    {
        SetGpuReg(REG_OFFSET_BG1VOFS, lb->camY + lb->shake);
        SetGpuReg(REG_OFFSET_BG2VOFS, lb->camY + lb->shake);
        SetGpuReg(REG_OFFSET_BG3VOFS, lb->camY + lb->shake);
        return;
    }
    if (lb->coverDirty)
    {
        DmaCopy16(3, lb->cover, BG_SCREEN_ADDR(28), sizeof(lb->cover));
        lb->coverDirty = FALSE;
    }
    SetGpuReg(REG_OFFSET_BG0HOFS, 0);
    SetGpuReg(REG_OFFSET_BG0VOFS, 0);
    SetGpuReg(REG_OFFSET_BG1HOFS, 0);
    SetGpuReg(REG_OFFSET_BG1VOFS, 0);
    SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(2) | BGCNT_CHARBASE(1) | BGCNT_SCREENBASE(lb->rays ? 27 : 26) | BGCNT_16COLOR | BGCNT_TXT256x256);
    if (lb->single)
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(24) | BGCNT_256COLOR | BGCNT_AFF128x128);
    else
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(25) | BGCNT_256COLOR | BGCNT_AFF128x128 | BGCNT_WRAP);
    REG_BG2PA = lb->scale;
    REG_BG2PB = 0;
    REG_BG2PC = 0;
    REG_BG2PD = lb->scale;
    REG_BG2Y = lb->refY;
    REG_BG2X = lb->perLine ? 0 : lb->refX;
    if (lb->perLine)
    {
        DmaCopy16(3, lb->lines[0], lb->lines[1], sizeof(lb->lines[1]));
        REG_BG2X_L = lb->lines[1][0];
        DmaSet(0, &lb->lines[1][1], &REG_BG2X_L, B_TRANS_DMA_FLAGS);
    }
}

// de laatste slag voor of op stap `step`, uit de vier slagen per loop; geeft hoeveel beelden geleden
static s32 LaBanda_SinceHit(s32 t, s32 *count)
{
    static const u8 sHits[] = {0, 6, 12, 14, 16, 22, 28, 30, 32, 38, 44, 46, 48, 51, 54, 56};
    s32 i;
    for (i = ARRAY_COUNT(sHits) - 1; i > 0; i--)
        if (t >= LB_STEP(sHits[i]))
            break;
    *count = i;
    return t - LB_STEP(sHits[i]);
}

// raster: het midden van het scherm = het midden van een kop; schaal 256 = koppen van 64; oneven rijen een halve kop opzij,
// en de rijen schuiven om en om `slide` pixels de andere kant op
static void LaBanda_Grid(s32 scale, s32 slide)
{
    s32 y, v = 3 * LB_CELL * 256 / 2 - DISPLAY_HEIGHT / 2 * scale + 4 * LB_CELL * 256;
    s32 left = LB_CELL * 256 / 2 - DISPLAY_WIDTH / 2 * scale;

    sLB->scale = scale;
    sLB->refY = v & (2 * LB_CELL * 256 - 1);
    for (y = 0; y <= DISPLAY_HEIGHT; y++, v += scale)
    {
        u32 row = v / (LB_CELL * 256);
        // rij 5 is die in het midden (v telt vanaf 4 rijen boven nul)
        sLB->lines[0][y] = (row & 1) ? left + slide * 256 : left + LB_CELL * 128 - slide * 256;
    }
    sLB->perLine = TRUE;
    sLB->single = FALSE;
}

static void LaBanda_Single(s32 scale, s32 focusY)   // focusY: punt van het logo (0-127) dat midden op het scherm staat
{
    sLB->scale = scale;
    sLB->refX = 64 * 256 - DISPLAY_WIDTH / 2 * scale;
    sLB->refY = focusY * 256 - DISPLAY_HEIGHT / 2 * scale;
    sLB->perLine = FALSE;
    sLB->single = TRUE;
}

static void LaBanda_OpenEyes(u32 count)
{
    // linkerkolom en rij (in tegels) van elke kop die in beeld is, in de volgorde waarin de ogen opengaan
    static const s8 sCells[][2] = {{11, 6}, {3, 6}, {19, 6}, {15, -2}, {7, 14}, {7, -2}, {15, 14}, {-1, -2}, {23, 14}, {23, -2}, {-1, 14}, {-5, 6}, {27, 6}};
    s32 x, y;
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sLB->cover); i++)
        sLB->cover[i] = 1 | (1 << 12);
    for (i = 0; i < min(count, ARRAY_COUNT(sCells)); i++)
        for (y = max(sCells[i][1], 0); y < min(sCells[i][1] + 8, 20); y++)
            for (x = max(sCells[i][0], 0); x < min(sCells[i][0] + 8, 30); x++)
                sLB->cover[y * 32 + x] = 0;
    sLB->coverDirty = TRUE;
}

static void LaBanda_Colors(u16 head, u16 spots, u16 eyes, u16 backA, u16 backB, u32 phase)
{
    u32 i;
    gPlttBufferFaded[1] = head;
    gPlttBufferFaded[2] = spots;
    gPlttBufferFaded[3] = eyes;
    for (i = 0; i < 8; i++)
        gPlttBufferFaded[BG_PLTT_ID(1) + 1 + i] = ((i + phase) & 7) < 4 ? backA : backB;
    gPlttBufferFaded[BG_PLTT_ID(1) + 9] = LB_BLACK;
    gPlttBufferFaded[0] = backB;
}

static void LaBanda_Flash(s32 age, s32 length, u16 color)
{
    u32 i;
    if (age < 0 || age >= length)
        return;
    for (i = 0; i < BG_PLTT_ID(2); i++)
        gPlttBufferFaded[i] = Tapu_Blend(gPlttBufferFaded[i], color, 16 - age * 16 / length);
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
        DecompressDataWithHeaderVram(sLaBanda_BgTiles, (void *)BG_CHAR_ADDR(1));
        break;
    default:
        CpuCopy16(sLaBanda_LogoMap, (void *)BG_SCREEN_ADDR(24), sizeof(sLaBanda_LogoMap));
        CpuCopy16(sLaBanda_GridMap, (void *)BG_SCREEN_ADDR(25), sizeof(sLaBanda_GridMap));
        CpuCopy16(sLaBanda_RingsMap, (void *)BG_SCREEN_ADDR(26), sizeof(sLaBanda_RingsMap));
        CpuCopy16(sLaBanda_RaysMap, (void *)BG_SCREEN_ADDR(27), sizeof(sLaBanda_RaysMap));
        LaBanda_OpenEyes(0);
        CpuCopy16(sLB->cover, (void *)BG_SCREEN_ADDR(28), sizeof(sLB->cover));
        SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(1) | BGCNT_SCREENBASE(28) | BGCNT_16COLOR | BGCNT_TXT256x256);
        LaBanda_Grid(256, 0);
        LaBanda_Colors(LB_BLACK, LB_BLACK, LB_BLACK, LB_BLACK, LB_BLACK, 0);
        sLB->own = TRUE;
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_1 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG0_ON | DISPCNT_BG1_ON | DISPCNT_BG2_ON);
        return TRUE;
    }
    return FALSE;
}

static void LaBanda_Scene(s32 t)
{
    static const u8 sOpen[] = {1, 1, 3, 5, 7, 9, 11, 13};       // ogenparen op stap 8 t/m 15
    static const s16 sCrowd[] = {256, 320, 400, 512};           // loop 3: steeds kleiner = steeds meer koppen
    s32 count, age = LaBanda_SinceHit(t, &count), k = Mamallpa_EaseOut(age, 0, 12);
    s32 thump = (age < 10) ? (10 - age) : 0;

    if (t < LB_STEP(16))   // donker: alleen de vlekken en de ogen
    {
        s32 step = 8;
        while (step < 15 && t >= LB_STEP(step + 1))
            step++;
        LaBanda_OpenEyes(t < LB_STEP(8) ? 0 : sOpen[step - 8]);
        LaBanda_Grid(256, 0);
        LaBanda_Colors(LB_BLACK, RGB_WHITE, LB_RED, LB_BLACK, LB_BLACK, 0);
        k = t - LB_STEP(step);
        if (t >= LB_STEP(8) && k < 5)
            gPlttBufferFaded[3] = Tapu_Blend(LB_RED, RGB(31, 22, 18), 16 - k * 3);
    }
    else if (t < LB_STEP(32))   // het licht aan
    {
        s32 slide = Mamallpa_Lerp((count - 4) * LB_CELL, (count - 3) * LB_CELL, k);
        CpuFill16(0, sLB->cover, sizeof(sLB->cover));
        sLB->coverDirty = TRUE;
        if (count == 4)
            slide = 0;
        else
            slide -= LB_CELL;
        LaBanda_Grid(256 - thump * 3, slide);
        LaBanda_Colors(LB_BLACK, RGB_WHITE, LB_RED, LB_RED, LB_DARKRED, -(t / 3));
        LaBanda_Flash(t - LB_STEP(16), 8, RGB_WHITE);
    }
    else if (t < LB_STEP(48))   // omgekeerde kleuren, de groep groeit
    {
        s32 i = count - 8, from = (i == 0) ? 256 : sCrowd[i - 1];
        LaBanda_Grid(Mamallpa_Lerp(from, sCrowd[i], k), (t - LB_STEP(32)) * (i + 1) / 2);
        if (i == 3)   // de laatste slag: weer terug naar rood
            LaBanda_Colors(LB_BLACK, RGB_WHITE, LB_RED, LB_RED, LB_DARKRED, -(t / 2));
        else
            LaBanda_Colors(LB_RED, RGB_WHITE, LB_BLACK, LB_BLACK, RGB(5, 1, 2), -(t / 2));
        LaBanda_Flash(age, 5, (i == 3) ? RGB_WHITE : LB_RED);
    }
    else   // de grote kop
    {
        s32 scale, focus = 64;
        if (count == 12)
            scale = Mamallpa_Lerp(64, 256, Mamallpa_EaseOut(age, 0, 9));
        else
            scale = 256 - thump * 4;
        if (t >= LB_STEP(56))   // tussen de ogen door naar binnen
        {
            s32 a = t - LB_STEP(56);
            scale = max(256 - a * a * 2, 6);
            focus = Mamallpa_Lerp(64, 34, min(a * 24, 256));
        }
        sLB->rays = TRUE;
        LaBanda_Single(scale, focus);
        LaBanda_Colors(LB_BLACK, RGB_WHITE, LB_RED, LB_RED, LB_DARKRED, t / 3);
        LaBanda_Flash(t - LB_STEP(48), 10, RGB_WHITE);
        if (t >= LB_STEP(56) + 12)   // het beeld is dan al helemaal zwart van zijn voorhoofd
            LaBanda_Colors(LB_BLACK, LB_BLACK, LB_BLACK, LB_BLACK, LB_BLACK, 0);
    }
}

static void Task_LaBanda(u8 taskId)
{
    static const s8 sThud[] = {4, 6, 4, 0, -3, -4, -2, 1, 2, 1, 0, -1};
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
        for (i = 0; i < PLTT_SIZE / 2; i++)   // mensen worden zwarte silhouetten, de kaart rood en zwart
        {
            s32 lum = (i < BG_PLTT_SIZE / 2) ? TI_Lum(gPlttBufferFaded[i]) : 0;
            sLB->duo[i] = Tapu_Blend(LB_BLACK, LB_RED, min(max(lum - 6, 0) * 16 / 18, 16));
        }
        sLB->camX = sTransitionData->cameraX;
        sLB->camY = sTransitionData->cameraY;
        SetVBlankCallback(VBlankCB_LaBanda);
        gTasks[taskId].tState++;
        // fallthrough
    case 1:
        gPaletteFade.bufferTransferDisabled = TRUE;
        CpuCopy16(sLB->duo, gPlttBufferFaded, PLTT_SIZE);
        gPaletteFade.bufferTransferDisabled = FALSE;
        sLB->shake = (t >= 0 && t < (s32)ARRAY_COUNT(sThud)) ? sThud[t] : 0;
        for (i = 0; i < MAX_SPRITES; i++)
            if (gSprites[i].inUse)
                gSprites[i].y2 = -sLB->shake;
        if (t >= LB_STEP(6))
            gTasks[taskId].tState++;
        break;
    case 2:
        if (LaBanda_Load())
            gTasks[taskId].tState++;
        break;
    case 3:
        gPaletteFade.bufferTransferDisabled = TRUE;
        LaBanda_Scene(t);
        gPaletteFade.bufferTransferDisabled = FALSE;
        if (t >= LB_END)
            gTasks[taskId].tState++;
        break;
    default:
        DmaStop(0);
        SetVBlankCallback(VBlankCB_BattleTransition);
        CpuFill16(RGB_BLACK, gPlttBufferFaded, PLTT_SIZE);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP);
        ResetSpriteData();
        FREE_AND_SET_NULL(sLB);
        FadeScreenBlack();
        DestroyTask(taskId);
        return;
    }
}
