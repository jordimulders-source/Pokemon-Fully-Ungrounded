#include "global.h"
#include "bg.h"
#include "event_data.h"
#include "fu_ui.h"
#include "fu_arrival.h"
#include "gpu_regs.h"
#include "item.h"
#include "main.h"
#include "malloc.h"
#include "map_name_popup.h"
#include "menu.h"
#include "overworld.h"
#include "palette.h"
#include "region_map.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/region_map_sections.h"
#include "constants/rgb.h"

// Fully Ungrounded: de naam van de plek waar je binnenkomt.
// Eerste bezoek: grote naam op een doorschijnende band over het hele beeld (schets 3 in
// docs/concept/interface/visueel_r1/). Daarna: klein bordje linksboven in dezelfde stijl.
// De speler kan gewoon doorlopen; HideMapNamePopUpWindow ruimt alles in één keer op.

#define POPUP_PAL        BG_PLTT_ID(14)
#define POPUP_BASE_BLOCK 0x107
#define FRAME_TILE       0x21D // drie losse tegels van de band

enum { C_NONE, C_BAND, C_TEXT, C_SHADOW, C_LINE };

// De band wordt opgeteld bij 6/16 van het beeld eronder: wit blijft wit, de rest wordt blauw getint.
#define BAND_BLEND       BLDALPHA_BLEND(16, 6)
static const u16 sBandPal[] = {0, RGB(2, 3, 8), RGB_WHITE, RGB(0, 3, 13), RGB(20, 24, 31)};
static const u16 sSignPal[] = {0, RGB(3, 3, 5), RGB_WHITE, RGB(1, 1, 3), RGB(24, 27, 31)};

// band: BG0 staat 4 pixels lager, dus tegelrij 2 begint op beeldlijn 20
#define BAND_TOP         20
#define BAND_H           48
#define BAND_ROW         2
#define BAND_VOFS        (BAND_ROW * 8 - BAND_TOP)
#define BAND_BLANK_VOFS  (8 * 8) // alleen lege rijen in beeld
#define BAND_OPEN_SPEED  2
#define BAND_HOLD        130

#define SIGN_H           18
#define SIGN_Y           4
#define SIGN_OFFSCREEN   24
#define SIGN_SPEED       2
#define SIGN_HOLD        120
#define SIGN_MAX_WIDTH   20 // in tegels

#define START_DELAY      30

enum {
    STATE_PRINT,
    STATE_BAND_OPEN,
    STATE_BAND_TEXT,
    STATE_BAND_WAIT,
    STATE_BAND_CLOSE,
    STATE_SIGN_IN,
    STATE_SIGN_WAIT,
    STATE_SIGN_OUT,
};

#define tState     data[0]
#define tTimer     data[1]
#define tPos       data[2] // hoogte van de band, of hoe ver het bordje nog buiten beeld staat
#define tNext      data[3] // er wacht al een volgende naam
#define tTextCol   data[4]
#define tTextWidth data[5]

EWRAM_DATA u8 gPopupTaskId = 0;

// gelezen in de H-blank, daarom in IWRAM
static u32 sBandCut;       // vanaf deze beeldlijn alleen nog de onderrand
static u32 sBandBlendEnd;  // laatste beeldlijn die gemengd wordt (0 = geen)
static u16 sBandCutVofs;
static bool8 sBandRegsActive;
static u16 sSavedRegs[3];

static void Task_MapNamePopUpWindow(u8 taskId);

STATIC_ASSERT(MAPSEC_COUNT <= sizeof(((struct SaveBlock1 *)0)->fuPlacesSeen) * 8, FuPlacesSeenTooSmall);

bool32 IsPlaceSeen(u32 mapSec)
{
    return (gSaveBlock1Ptr->fuPlacesSeen[mapSec / 8] >> (mapSec % 8)) & 1;
}

void SetPlaceSeen(u32 mapSec)
{
    gSaveBlock1Ptr->fuPlacesSeen[mapSec / 8] |= 1 << (mapSec % 8);
}

void ShowItemPickupPopup(void)
{
    // Zet de itemnaam (+ aantal) in gStringVar1; het script toont gText_QuickPickedUpItem in het tekstvak.
    u8 *end = StringCopy(gStringVar1, GetItemName(gSpecialVar_0x8006));
    if (gSpecialVar_0x8007 > 1)
    {
        end = StringCopy(end, COMPOUND_STRING(" x"));
        ConvertIntToDecimalStringN(end, gSpecialVar_0x8007, STR_CONV_MODE_LEFT_ALIGN, 3);
    }
}

bool8 IsItemObtainedBefore(void)
{
    return GetSetItemObtained(gSpecialVar_0x8006, FLAG_GET_ITEM_OBTAINED) != 0;
}

void ShowMapNamePopup(void)
{
    if (FlagGet(FLAG_HIDE_MAP_NAME_POPUP) == TRUE || FuArrival_IsArriving())
        return;

    if (!FuncIsActiveTask(Task_MapNamePopUpWindow))
    {
        gPopupTaskId = CreateTask(Task_MapNamePopUpWindow, 90); // data begint op nul: STATE_PRINT
    }
    else
    {
        // de vorige naam eerst weg laten schuiven
        struct Task *task = &gTasks[gPopupTaskId];

        task->tNext = TRUE;
        if (task->tState == STATE_BAND_OPEN || task->tState == STATE_BAND_TEXT || task->tState == STATE_BAND_WAIT)
            task->tState = STATE_BAND_CLOSE;
        else if (task->tState == STATE_SIGN_IN || task->tState == STATE_SIGN_WAIT)
            task->tState = STATE_SIGN_OUT;
        else if (task->tState == STATE_PRINT)
            task->tTimer = 0, task->tNext = FALSE;
    }
}

static void RestoreBandRegs(void)
{
    REG_BLDCNT = sSavedRegs[0];
    REG_BLDALPHA = sSavedRegs[1];
    REG_WININ = sSavedRegs[2];
    sBandRegsActive = FALSE;
}

// Alleen op de beeldlijnen van de band mengen, zodat schaduwen, wolken en weer eromheen hun eigen instelling houden.
// In IWRAM, want alles moet klaar zijn voordat de volgende beeldlijn begint.
IWRAM_INIT ARM_FUNC static void HBlankCB_MapNameBand(void)
{
    u32 line = REG_VCOUNT + 1;

    // één beeldlijn eerder, voor als een andere interrupt deze H-blank ophoudt
    if (line >= BAND_TOP - 1 && line <= sBandBlendEnd && !sBandRegsActive)
    {
        u32 cnt = REG_BLDCNT, alpha = REG_BLDALPHA, win = REG_WININ;

        REG_BLDCNT = BLDCNT_TGT1_BG0 | (BLDCNT_TGT2_ALL & ~BLDCNT_TGT2_BG0) | BLDCNT_EFFECT_BLEND;
        REG_BLDALPHA = BAND_BLEND;
        REG_WININ = win | WININ_WIN0_CLR;
        sSavedRegs[0] = cnt;
        sSavedRegs[1] = alpha;
        sSavedRegs[2] = win;
        sBandRegsActive = TRUE;
    }
    REG_BG0VOFS = (line >= sBandCut && line < DISPLAY_HEIGHT) ? sBandCutVofs : (u16)BAND_VOFS;
    if (line > sBandBlendEnd && sBandRegsActive)
    {
        REG_BLDCNT = sSavedRegs[0];
        REG_BLDALPHA = sSavedRegs[1];
        REG_WININ = sSavedRegs[2];
        sBandRegsActive = FALSE;
    }
}

static void SetBandHeight(u32 height)
{
    u32 effect = GetGpuReg(REG_OFFSET_BLDCNT) & BLDCNT_EFFECT_EFF_MASK;

    // tijdens een overgang van het hele beeld (BLDY) niet mengen
    sBandBlendEnd = (height != 0 && (effect == BLDCNT_EFFECT_BLEND || effect == BLDCNT_EFFECT_NONE)) ? BAND_TOP + height - 1 : 0;
    if (height == 0)
    {
        sBandCut = BAND_TOP;
        sBandCutVofs = BAND_BLANK_VOFS;
    }
    else
    {
        sBandCut = BAND_TOP + height - 1;
        sBandCutVofs = BAND_VOFS + BAND_H - height;
    }
}

static void StopBand(void)
{
    if (gMain.hblankCallback != HBlankCB_MapNameBand)
        return;
    DisableInterrupts(INTR_FLAG_HBLANK);
    SetHBlankCallback(NULL);
    if (sBandRegsActive)
        RestoreBandRegs();
}

static void ClearPopup(void)
{
    if (GetMapNamePopUpWindowId() != WINDOW_NONE)
    {
        // ook meteen in VRAM, anders staat de hele band er nog één beeldje als de H-blank al uit is
        CpuFill16(0, (void *)BG_SCREEN_ADDR(GetBgAttribute(0, BG_ATTR_MAPBASEINDEX)), (BAND_ROW + BAND_H / 8) * 32 * sizeof(u16));
        FillBgTilemapBufferRect_Palette0(0, 0, 0, 0, DISPLAY_TILE_WIDTH, BAND_ROW + BAND_H / 8);
        CopyBgTilemapBufferToVram(0);
        RemoveMapNamePopUpWindow();
    }
    StopBand();
    SetGpuReg(REG_OFFSET_BG0VOFS, 0);
}

void HideMapNamePopUpWindow(void)
{
    if (FuncIsActiveTask(Task_MapNamePopUpWindow))
    {
        ClearPopup();
        SetGpuReg_ForcedBlank(REG_OFFSET_BG0VOFS, 0);
        DestroyTask(gPopupTaskId);
    }
}

static void MapNamePopupAppendFloorNum(u8 *map_name, s8 floorNum)
{
    if (floorNum == 0)
        return;
    u8 *dest = map_name;
    while (*dest != EOS)
        dest++;
    *dest++ = CHAR_SPACE;
    if (floorNum == FLOOR_ROOFTOP)
    {
        StringCopy(dest, gText_Rooftop);
        return;
    }
    if (floorNum < 0)
    {
        *dest++ = CHAR_B;
        floorNum *= -1;
    }
    dest = ConvertIntToDecimalStringN(dest, floorNum, STR_CONV_MODE_LEFT_ALIGN, 2);
    *dest++ = CHAR_F;
    *dest = EOS;
}

u8 *GetPopUpMapName(u8 *dest, const struct MapHeader *mapHeader)
{
    GetMapName(dest, mapHeader->regionMapSectionId, 0);
    MapNamePopupAppendFloorNum(dest, mapHeader->floorNumber);
    return dest;
}

static void PrintName(u32 win, u32 font, u32 x, u32 y, const u8 *name)
{
    FuPrint(win, font, x, y, C_TEXT, C_SHADOW, name);
}

// Tekent de naam op gewone grootte en verdubbelt hem daarna in het venster.
static void ShowBand(struct Task *task)
{
    static const u32 sEdges[3][8] =
    {
        {0x44444444, 0x11111111, 0x11111111, 0x11111111, 0x11111111, 0x11111111, 0x11111111, 0x11111111},
        {[0 ... 7] = 0x11111111},
        {0x11111111, 0x11111111, 0x11111111, 0x11111111, 0x11111111, 0x11111111, 0x11111111, 0x44444444},
    };
    u8 name[MAP_POPUP_STRING_BUFFER_LENGTH];
    u32 win = AddMapNamePopUpWindow(1, BAND_ROW + 1, MAP_NAME_BAND_WIDTH, 4, POPUP_BASE_BLOCK);
    u32 *tiles = (u32 *)gWindows[win].tileData;
    u32 *small = Alloc(MAP_NAME_BAND_WIDTH / 2 * 2 * TILE_SIZE_4BPP);
    u32 font, width;

    GetMapName(name, gMapHeader.regionMapSectionId, 0);
    font = GetFontIdToFit(name, FONT_NORMAL, 0, MAP_NAME_BAND_WIDTH * 4 - 2);
    width = min(GetStringWidth(font, name, 0) + 1, MAP_NAME_BAND_WIDTH * 4);
    FillWindowPixelBuffer(win, PIXEL_FILL(C_BAND));
    if (small != NULL)
    {
        PrintName(win, font, (MAP_NAME_BAND_WIDTH * 4 - width) / 2, 0, name);
        for (u32 row = 0; row < 2; row++)
            CpuCopy32(&tiles[row * MAP_NAME_BAND_WIDTH * 8], &small[row * MAP_NAME_BAND_WIDTH / 2 * 8], MAP_NAME_BAND_WIDTH / 2 * TILE_SIZE_4BPP);
        for (u32 y = 0; y < 32; y++)
        {
            for (u32 col = 0; col < MAP_NAME_BAND_WIDTH; col++)
            {
                u32 src = small[(y / 16 * (MAP_NAME_BAND_WIDTH / 2) + col / 2) * 8 + y / 2 % 8] >> (col % 2 * 16);
                u32 dst = 0;

                for (u32 x = 0; x < 4; x++)
                    dst |= ((src >> (x * 4)) & 0xF) * 0x11 << (x * 8);
                tiles[(y / 8 * MAP_NAME_BAND_WIDTH + col) * 8 + y % 8] = dst;
            }
        }
        Free(small);
    }
    else
    {
        PrintName(win, font, (MAP_NAME_BAND_WIDTH * 8 - width) / 2, 8, name);
    }
    task->tTextCol = (MAP_NAME_BAND_WIDTH * 4 - width) / 8;
    task->tTextWidth = (MAP_NAME_BAND_WIDTH * 4 + width + 7) / 8 - task->tTextCol;

    LoadPalette(sBandPal, POPUP_PAL, sizeof(sBandPal));
    LoadBgTiles(0, sEdges, sizeof(sEdges), FRAME_TILE);
    FillBgTilemapBufferRect(0, FRAME_TILE, 0, BAND_ROW, DISPLAY_TILE_WIDTH, 1, 14);
    FillBgTilemapBufferRect(0, FRAME_TILE + 1, 0, BAND_ROW + 1, DISPLAY_TILE_WIDTH, 4, 14);
    FillBgTilemapBufferRect(0, FRAME_TILE + 2, 0, BAND_ROW + 5, DISPLAY_TILE_WIDTH, 1, 14);
    CopyWindowToVram(win, COPYWIN_FULL);

    SetBandHeight(0);
    SetHBlankCallback(HBlankCB_MapNameBand);
    EnableInterrupts(INTR_FLAG_HBLANK);
}

// zet kolom voor kolom de tegels van de naam in de band
static void RevealBandColumn(struct Task *task, u32 col)
{
    for (u32 row = 0; row < 4; row++)
        FillBgTilemapBufferRect(0, POPUP_BASE_BLOCK + row * MAP_NAME_BAND_WIDTH + task->tTextCol + col, 1 + task->tTextCol + col, BAND_ROW + 1 + row, 1, 1, 14);
}

static void ShowSign(void)
{
    u8 name[MAP_POPUP_STRING_BUFFER_LENGTH];
    u32 font, textWidth, win;

    GetPopUpMapName(name, &gMapHeader);
    font = GetFontIdToFit(name, FONT_NORMAL, 0, SIGN_MAX_WIDTH * 8 - 8 - SIGN_H - 4);
    textWidth = GetStringWidth(font, name, 0);
    win = AddMapNamePopUpWindow(0, 0, (8 + textWidth + 4 + SIGN_H + 7) / 8, 3, POPUP_BASE_BLOCK);
    FillWindowPixelBuffer(win, PIXEL_FILL(C_NONE));
    for (u32 y = 0; y < SIGN_H; y++)
        FuPx(win, (y == 0 || y == SIGN_H - 1) ? C_LINE : C_BAND, 0, SIGN_Y + y, 8 + textWidth + 4 + SIGN_H - y, 1);
    PrintName(win, font, 8, SIGN_Y + 1, name);
    LoadPalette(sSignPal, POPUP_PAL, sizeof(sSignPal));
    PutWindowTilemap(win);
    CopyWindowToVram(win, COPYWIN_FULL);
}

static void EndPopup(struct Task *task)
{
    if (task->tNext)
    {
        ClearPopup();
        task->tNext = FALSE;
        task->tTimer = 0;
        task->tState = STATE_PRINT;
    }
    else
    {
        HideMapNamePopUpWindow();
    }
}

static void Task_MapNamePopUpWindow(u8 taskId)
{
    struct Task *task = &gTasks[taskId];

    switch (task->tState)
    {
    case STATE_PRINT:
        if (++task->tTimer <= START_DELAY)
            return;
        task->tTimer = 0;
        if (IsPlaceSeen(gMapHeader.regionMapSectionId))
        {
            ShowSign();
            task->tPos = SIGN_OFFSCREEN;
            task->tState = STATE_SIGN_IN;
        }
        else
        {
            SetPlaceSeen(gMapHeader.regionMapSectionId);
            ShowBand(task);
            task->tPos = 0;
            task->tState = STATE_BAND_OPEN;
        }
        break;
    case STATE_BAND_OPEN:
        task->tPos += BAND_OPEN_SPEED;
        if (task->tPos >= BAND_H)
        {
            task->tPos = BAND_H;
            task->tState = STATE_BAND_TEXT;
        }
        break;
    case STATE_BAND_TEXT:
        // drie kolommen per vier beeldjes
        if (++task->tTimer % 4 != 0)
        {
            RevealBandColumn(task, task->tTimer - task->tTimer / 4 - 1);
            CopyBgTilemapBufferToVram(0);
            if (task->tTimer - task->tTimer / 4 >= task->tTextWidth)
            {
                task->tTimer = 0;
                task->tState = STATE_BAND_WAIT;
            }
        }
        break;
    case STATE_BAND_WAIT:
        if (++task->tTimer > BAND_HOLD)
            task->tState = STATE_BAND_CLOSE;
        break;
    case STATE_BAND_CLOSE:
        task->tPos -= BAND_OPEN_SPEED;
        if (task->tPos <= 0)
        {
            EndPopup(task);
            return;
        }
        break;
    case STATE_SIGN_IN:
        task->tPos -= SIGN_SPEED;
        if (task->tPos <= 0)
        {
            task->tPos = 0;
            task->tState = STATE_SIGN_WAIT;
        }
        break;
    case STATE_SIGN_WAIT:
        if (++task->tTimer > SIGN_HOLD)
            task->tState = STATE_SIGN_OUT;
        break;
    case STATE_SIGN_OUT:
        task->tPos += SIGN_SPEED;
        if (task->tPos >= SIGN_OFFSCREEN)
        {
            EndPopup(task);
            return;
        }
        break;
    }

    if (task->tState < STATE_SIGN_IN)
        SetBandHeight(task->tPos);
    else
        SetGpuReg(REG_OFFSET_BG0VOFS, task->tPos);
}
