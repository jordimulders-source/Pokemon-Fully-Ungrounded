#include "global.h"
#include "bg.h"
#include "data.h"
#include "decompress.h"
#include "decoration.h"
#include "decoration_inventory.h"
#include "field_screen_effect.h"
#include "field_weather.h"
#include "fu_item_screen.h"
#include "fu_ui.h"
#include "gpu_regs.h"
#include "item.h"
#include "item_icon.h"
#include "item_menu.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "money.h"
#include "move.h"
#include "overworld.h"
#include "palette.h"
#include "party_menu.h"
#include "scanline_effect.h"
#include "script.h"
#include "shop.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "text_window.h"
#include "tv.h"
#include "shop_criteria.h"
#include "constants/decorations.h"
#include "constants/items.h"
#include "constants/rgb.h"
#include "constants/songs.h"

#define TAG_ICONS 9110 // 12 stuks

#define SHOP_COLS 6
#define SHOP_ROWS 2
#define SHOP_SHOWN (SHOP_COLS * SHOP_ROWS)
#define SHOP_CELL_H 46
#define SHOP_CELL_Y(i) (21 + (i) / SHOP_COLS * 47)

enum {
    MART_TYPE_NORMAL,
    MART_TYPE_DECOR,
    MART_TYPE_DECOR2,
};

enum { ACTION_BUY, ACTION_SELL, ACTION_QUIT };

struct MartInfo
{
    void (*callback)(void);
    const u16 *itemList;
    const u16 *fullList; // het hele assortiment; itemList mist in het koopscherm wat je al hebt
    const u16 *priceList; // Grounded: eigen prijzen per item (parallel aan fullList), of NULL
    u16 itemCount;
    u16 fullCount;
    u8 martType;
    bool8 bpShop; // Grounded: prijzen in Battle Points (Battle Frontier), alleen kopen
};

struct ShopData
{
    u32 icons[SHOP_SHOWN][FU_ICON_SIZE / 4];
    enum Item iconItems[SHOP_SHOWN];
    u8 spriteIds[SHOP_SHOWN];
    u16 objTile;
    u16 pos;
    u16 top; // altijd een heel aantal rijen
    u16 maxQuantity;
    bool8 uploadIcons;
};

static EWRAM_DATA struct MartInfo sMartInfo = {0};
static EWRAM_DATA struct ShopData *sShopData = NULL;
static EWRAM_DATA u8 sPurchaseHistoryId = 0;
EWRAM_DATA struct ItemSlot gMartPurchaseHistory[SMARTSHOPPER_NUM_ITEMS] = {0};

static void Task_ShopMenu(u8 taskId);
static void CB2_InitBuyMenu(void);
static void Task_GoToBuyOrSellMenu(u8 taskId);
static void MapPostLoadHook_ReturnToShopMenu(void);
static void Task_ReturnToShopMenu(u8 taskId);
static void Task_BuyMenu(u8 taskId);
static void Task_BuyHowMany(u8 taskId);
static void Task_ExitBuyMenu(u8 taskId);
static void RecordItemPurchase(u8 taskId);

static const u8 sViolet[3] = {152, 92, 204};
static const u8 sOrange[3] = {224, 144, 40};
static const u8 sGrey[3] = {72, 80, 112};

// Fully Ungrounded: knoppen in een balk onderaan, zoals het startmenu en de pc
static const struct WindowTemplate sWindowTemplate_ShopMenu =
{
    .bg = 0,
    .tilemapLeft = 0,
    .tilemapTop = 16,
    .width = 30,
    .height = 4,
    .paletteNum = 15,
    .baseBlock = 0x0008,
};

static const struct
{
    const u8 *text;
    const u8 *desc;
    const u8 *color;
} sShopActions[] =
{
    [ACTION_BUY]  = {COMPOUND_STRING("Buy"), COMPOUND_STRING("See what's for sale."), sViolet},
    [ACTION_SELL] = {COMPOUND_STRING("Sell"), COMPOUND_STRING("Sell items from your bag."), sOrange},
    [ACTION_QUIT] = {COMPOUND_STRING("See ya!"), COMPOUND_STRING("Leave the counter."), sGrey},
};

static const struct BgTemplate sShopBuyMenuBgTemplates[] =
{
    {.bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 2, .baseTile = 0},
};

static const struct WindowTemplate sShopBuyMenuWindowTemplates[] =
{
    [FU_ITEM_WIN] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = 0, .baseBlock = 1},
    DUMMY_WIN_TEMPLATE
};

static const enum Item sShopItemsListDummy[] = { ITEM_NONE };

// ---------- Buy / Sell / See ya! ----------

#define tPos    data[0]
#define tWindow data[1]

static bool32 CanSell(void)
{
    return sMartInfo.martType == MART_TYPE_NORMAL && !sMartInfo.bpShop;
}

static void DrawShopButton(u32 win, u32 action, bool32 selected)
{
    u32 count = CanSell() ? 3 : 2;
    u32 i = (action == ACTION_QUIT) ? count - 1 : action;
    u32 w = (DISPLAY_WIDTH - 4) / count - 4, x = 4 + i * (w + 4), base = 4 + action * 3;

    FuButton(win, x, 16, w, 15, base, base + 1, base + 2, selected ? 3 : 2);
    FuPrint(win, FONT_NORMAL, x + (w - GetStringWidth(FONT_NORMAL, sShopActions[action].text, 0)) / 2, 16, 3, 2, sShopActions[action].text);
}

static void PrintShopText(u32 win, u32 action)
{
    FuPx(win, 1, 0, 1, DISPLAY_WIDTH, 14);
    FuPrint(win, FONT_SMALL, 6, 1, 3, 2, sShopActions[action].desc);
}

static void CreateShopMenu(u8 martType)
{
    static const u8 sNavy[3] = {32, 36, 56};
    u16 pal[13] = {0, FuMix(sNavy, 256, FALSE), RGB2(1, 1, 3), RGB_WHITE};
    u32 taskId = CreateTask(Task_ShopMenu, 8);
    u32 win = AddWindow(&sWindowTemplate_ShopMenu);

    LockPlayerFieldControls();
    sMartInfo.martType = martType;
    for (u32 i = 0; i < ARRAY_COUNT(sShopActions); i++)
    {
        pal[4 + i * 3] = FuMix(sShopActions[i].color, 256, FALSE);
        pal[5 + i * 3] = FuMix(sShopActions[i].color, 218, FALSE);
        pal[6 + i * 3] = FuMix(sShopActions[i].color, 100, TRUE);
    }
    ClearDialogWindowAndFrame(0, TRUE);
    LoadPalette(pal, BG_PLTT_ID(15), sizeof(pal));
    FillWindowPixelBuffer(win, PIXEL_FILL(1));
    FuPx(win, 2, 0, 0, DISPLAY_WIDTH, 1);
    for (u32 i = 0; i < ARRAY_COUNT(sShopActions); i++)
        if (i != ACTION_SELL || CanSell())
            DrawShopButton(win, i, i == ACTION_BUY);
    PrintShopText(win, ACTION_BUY);
    PutWindowTilemap(win);
    CopyWindowToVram(win, COPYWIN_FULL);
    gTasks[taskId].tWindow = win;
    gTasks[taskId].tPos = ACTION_BUY;
}

// Grounded: koopprijs, met eigen prijzen van een winkel (drijvende markt) vóór de algemene itemprijs
static u32 ShopBuyPrice(u16 itemId)
{
    u32 i;

    if (sMartInfo.priceList != NULL)
    {
        for (i = 0; i < sMartInfo.fullCount; i++)
        {
            if (sMartInfo.fullList[i] == itemId && sMartInfo.priceList[i] != 0)
                return sMartInfo.priceList[i];
        }
    }
    return GetItemPrice(itemId) >> IsPokeNewsActive(POKENEWS_SLATEPORT);
}

// Grounded: BP-winkels (Battle Frontier) betalen met Battle Points i.p.v. geld
static u32 ShopFunds(void)
{
    if (sMartInfo.bpShop)
        return gSaveBlock2Ptr->frontier.battlePoints;
    return GetMoney(&gSaveBlock1Ptr->money);
}

static void ShopRemoveFunds(u32 cost)
{
    if (sMartInfo.bpShop)
    {
        if (gSaveBlock2Ptr->frontier.battlePoints < cost)
            gSaveBlock2Ptr->frontier.battlePoints = 0;
        else
            gSaveBlock2Ptr->frontier.battlePoints -= cost;
    }
    else
    {
        RemoveMoney(&gSaveBlock1Ptr->money, cost);
    }
}

static void SetShopMenuCallback(void (*callback)(void))
{
    sMartInfo.callback = callback;
}

static void SetShopItemsForSale(const u16 *items)
{
    u16 i = 0;

    sMartInfo.itemList = items;
    sMartInfo.priceList = NULL;
    sMartInfo.itemCount = 0;

    assertf(items != NULL, "Shop items list should never be set as NULL")
    {
        sMartInfo.itemList = sMartInfo.fullList = sShopItemsListDummy;
        sMartInfo.fullCount = 0;
        return;
    }

    // Read items until ITEM_NONE / DECOR_NONE is reached
    while (sMartInfo.itemList[i])
    {
        sMartInfo.itemCount++;
        i++;
    }
    sMartInfo.fullList = sMartInfo.itemList;
    sMartInfo.fullCount = sMartInfo.itemCount;
}

static void QuitShopMenu(u8 taskId)
{
    u32 win = gTasks[taskId].tWindow;

    ClearWindowTilemap(win);
    CopyWindowToVram(win, COPYWIN_MAP);
    RemoveWindow(win);
    LoadMessageBoxAndBorderGfx(); // palet 15 terug
    TryPutSmartShopperOnAir();
    UnlockPlayerFieldControls();
    DestroyTask(taskId);

    if (sMartInfo.callback)
        sMartInfo.callback();
}

static void Task_ShopMenu(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    s32 pos = tPos;

    if (JOY_NEW(B_BUTTON) || (JOY_NEW(A_BUTTON) && pos == ACTION_QUIT))
    {
        PlaySE(SE_RG_BALL_CLICK);
        QuitShopMenu(taskId);
        return;
    }
    if (JOY_NEW(A_BUTTON))
    {
        PlaySE(SE_RG_BALL_CLICK);
        FadeScreen(FADE_TO_BLACK, 0);
        gTasks[taskId].func = Task_GoToBuyOrSellMenu;
        return;
    }

    if (JOY_NEW(DPAD_LEFT))
        pos = pos == ACTION_BUY ? ACTION_QUIT : pos - 1;
    else if (JOY_NEW(DPAD_RIGHT))
        pos = pos == ACTION_QUIT ? ACTION_BUY : pos + 1;
    if (pos == ACTION_SELL && !CanSell())
        pos = tPos == ACTION_BUY ? ACTION_QUIT : ACTION_BUY;
    if (pos != tPos)
    {
        PlaySE(SE_RG_BALL_CLICK);
        DrawShopButton(tWindow, tPos, FALSE);
        DrawShopButton(tWindow, pos, TRUE);
        PrintShopText(tWindow, pos);
        CopyWindowToVram(tWindow, COPYWIN_GFX);
        tPos = pos;
    }
}

static void Task_GoToBuyOrSellMenu(u8 taskId)
{
    bool32 sell = (gTasks[taskId].tPos == ACTION_SELL);

    if (gPaletteFade.active)
        return;
    CleanupOverworldWindowsAndTilemaps();
    DestroyTask(taskId);
    SetMainCallback2(sell ? CB2_GoToSellMenu : CB2_InitBuyMenu);
}

void CB2_ExitSellMenu(void)
{
    gFieldCallback = MapPostLoadHook_ReturnToShopMenu;
    SetMainCallback2(CB2_ReturnToField);
}

static void MapPostLoadHook_ReturnToShopMenu(void)
{
    FadeInFromBlack();
    CreateShopMenu(sMartInfo.martType);
    CreateTask(Task_ReturnToShopMenu, 7);
}

// de knoppen staan er al tijdens het infaden, maar doen het pas daarna
static void Task_ReturnToShopMenu(u8 taskId)
{
    u32 menu = FindTaskIdByFunc(Task_ShopMenu);

    if (menu != TASK_NONE)
        gTasks[menu].func = TaskDummy;
    if (IsWeatherNotFadingIn() == TRUE)
    {
        menu = FindTaskIdByFunc(TaskDummy);
        gTasks[menu].func = Task_ShopMenu;
        DestroyTask(taskId);
    }
}

#undef tPos
#undef tWindow

// ---------- koopscherm ----------

#define tItemCount data[1]
#define tItemId    data[5]

static enum Item CurrentItem(void)
{
    return sMartInfo.itemList[sShopData->pos];
}

static u32 PriceOf(enum Item item)
{
    return sMartInfo.martType == MART_TYPE_NORMAL ? ShopBuyPrice(item) : gDecorations[item].price;
}

// belangrijke items (ook TM's) koop je maar één keer: daarna zijn ze weg uit het assortiment (Jordi)
static bool32 IsOwned(enum Item item)
{
    return sMartInfo.martType == MART_TYPE_NORMAL && GetItemImportance(item) && (CheckBagHasItem(item, 1) || CheckPCHasItem(item, 1));
}

static bool32 IsTechnical(enum Item item)
{
    return sMartInfo.martType == MART_TYPE_NORMAL && GetItemPocket(item) == POCKET_TM_HM;
}

static const u8 *NameOf(enum Item item)
{
    if (sMartInfo.martType != MART_TYPE_NORMAL)
        return gDecorations[item].name;
    if (IsTechnical(item))
        return GetMoveName(ItemIdToBattleMoveId(item));
    return GetItemName(item);
}

static void RemoveDecorationIcon(u32 i)
{
    if (sShopData->spriteIds[i] == SPRITE_NONE)
        return;
    FreeSpriteTilesByTag(TAG_ICONS + i);
    FreeSpritePaletteByTag(TAG_ICONS + i);
    DestroySprite(&gSprites[sShopData->spriteIds[i]]);
    sShopData->spriteIds[i] = SPRITE_NONE;
}

static void CreateIconSprites(void)
{
    static const struct OamData sOam_Icon = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};
    struct SpriteTemplate template = gDummySpriteTemplate;

    template.oam = &sOam_Icon;
    if (sMartInfo.martType == MART_TYPE_NORMAL)
    {
        sShopData->objTile = AllocSpriteTiles(SHOP_SHOWN * 16);
        CpuFastFill(0, (void *)(OBJ_VRAM0 + sShopData->objTile * TILE_SIZE_4BPP), SHOP_SHOWN * 16 * TILE_SIZE_4BPP);
    }
    for (u32 i = 0; i < SHOP_SHOWN; i++)
    {
        struct Sprite *sprite;

        sShopData->spriteIds[i] = SPRITE_NONE;
        if (sMartInfo.martType != MART_TYPE_NORMAL)
            continue; // decoraties hebben elk hun eigen soort sprite
        sShopData->spriteIds[i] = CreateSprite(&template, FU_CELL_X(i % SHOP_COLS) + 6 + 16, SHOP_CELL_Y(i) + 4 + 16, 1);
        sprite = &gSprites[sShopData->spriteIds[i]];
        sprite->oam.tileNum = sShopData->objTile + i * 16;
        sprite->oam.paletteNum = AllocSpritePalette(TAG_ICONS + i);
        sprite->invisible = TRUE;
    }
}

static void LoadIcons(void)
{
    for (u32 i = 0; i < SHOP_SHOWN; i++)
    {
        u32 pos = sShopData->top + i;
        enum Item item = pos < sMartInfo.itemCount ? sMartInfo.itemList[pos] : ITEM_NONE;

        if (item == sShopData->iconItems[i])
            continue;
        sShopData->iconItems[i] = item;
        if (sMartInfo.martType != MART_TYPE_NORMAL)
        {
            RemoveDecorationIcon(i);
            if (item != ITEM_NONE)
            {
                u32 spriteId = AddDecorationIconObject(item, FU_CELL_X(i % SHOP_COLS) + 18, SHOP_CELL_Y(i) + 16, 1, TAG_ICONS + i, TAG_ICONS + i);

                if (spriteId != MAX_SPRITES)
                    sShopData->spriteIds[i] = spriteId;
            }
            continue;
        }
        gSprites[sShopData->spriteIds[i]].invisible = (item == ITEM_NONE);
        if (item != ITEM_NONE)
        {
            DecompressDataWithHeaderWram(GetItemIconPic(item), sShopData->icons[i]);
            LoadPalette(GetItemIconPalette(item), OBJ_PLTT_ID(gSprites[sShopData->spriteIds[i]].oam.paletteNum), PLTT_SIZE_4BPP);
        }
        sShopData->uploadIcons = TRUE;
    }
}

static void VBlankCB_BuyMenu(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    if (!sShopData->uploadIcons)
        return;
    sShopData->uploadIcons = FALSE;
    for (u32 i = 0; i < SHOP_SHOWN; i++)
        FuItem_CopyIconToSprite(sShopData->icons[i], sShopData->objTile + i * 16);
}

static void CB2_BuyMenu(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void DrawCell(u32 i)
{
    u32 pos = sShopData->top + i, x = FU_CELL_X(i % SHOP_COLS), y = SHOP_CELL_Y(i);
    bool32 active = (pos == sShopData->pos);
    u32 color = C_WHITE, price;
    u8 text[12];

    FuItem_DrawCell(x, y, SHOP_CELL_H, active);
    if (pos >= sMartInfo.itemCount)
        return;
    price = PriceOf(sMartInfo.itemList[pos]);
    if (price > ShopFunds())
        color = C_RED;
    if (price == 0)
        StringCopy(text, COMPOUND_STRING("Free"));
    else
        FuItem_Price(text, price, sMartInfo.bpShop);
    FuPrint(FU_ITEM_WIN, FONT_SMALL_NARROWER, x + (FU_CELL_W + 1 - GetStringWidth(FONT_SMALL_NARROWER, text, 0)) / 2, y + 31, color, active ? C_SHADE : C_DARK, text);
}

static void DrawCells(void)
{
    LoadIcons();
    for (u32 i = 0; i < SHOP_SHOWN; i++)
        DrawCell(i);
    FuStripes(FU_ITEM_WIN, C_NAVY, C_STRIPE, 14, FU_HEADER_H, 2, 3);
    FuStripes(FU_ITEM_WIN, C_NAVY, C_STRIPE, 14, 114, 2, 3);
    for (u32 i = 0; i < 3; i++)
    {
        if (sShopData->top != 0)
            FuPx(FU_ITEM_WIN, C_WHITE, 119 - i, FU_HEADER_H + i, 2 + 2 * i, 1);
        if (sShopData->top + SHOP_SHOWN < sMartInfo.itemCount)
            FuPx(FU_ITEM_WIN, C_WHITE, 119 - i, 116 - i, 2 + 2 * i, 1);
    }
}

static void DrawFooter(void)
{
    enum Item item = CurrentItem();
    u8 text[20];

    FuItem_DrawFooterBox();
    if (item == ITEM_NONE)
    {
        FuItem_PrintLines(FONT_NORMAL, 8, C_LABEL, COMPOUND_STRING("Sold out!"));
        CopyWindowToVram(FU_ITEM_WIN, COPYWIN_GFX);
        return;
    }
    FuItem_PrintName(NameOf(item));
    if (IsTechnical(item))
    {
        FuItem_PrintMoveInfo(item);
    }
    else if (sMartInfo.martType == MART_TYPE_NORMAL)
    {
        ConvertIntToDecimalStringN(StringCopy(text, COMPOUND_STRING("In bag ")), CountTotalItemQuantityInBag(item), STR_CONV_MODE_LEFT_ALIGN, 3);
        FuPrint(FU_ITEM_WIN, FONT_SMALL, 8, FU_FOOTER_Y + 15, C_LABEL, C_DARK, text);
    }
    FuItem_PrintLines(FONT_NARROW, 92, C_WHITE, sMartInfo.martType == MART_TYPE_NORMAL ? GetItemDescription(item) : gDecorations[item].description);
    CopyWindowToVram(FU_ITEM_WIN, COPYWIN_GFX);
}

static void DrawBuyMenu(void)
{
    static const u8 *const sTitles[] = {COMPOUND_STRING("Shop"), COMPOUND_STRING("Decorations"), COMPOUND_STRING("Decorations")};
    u8 text[20];

    FuStripes(FU_ITEM_WIN, C_NAVY, C_STRIPE, 0, FU_HEADER_H, 30, FU_FOOTER_Y - 1 - FU_HEADER_H);
    FuHeader(FU_ITEM_WIN, C_ACCENT, C_LINE, C_WHITE, C_DARK, sMartInfo.bpShop ? COMPOUND_STRING("BP shop") : sTitles[sMartInfo.martType]);
    FuItem_Price(text, ShopFunds(), sMartInfo.bpShop);
    FuPrintRight(FU_ITEM_WIN, FONT_NORMAL, 234, 1, C_WHITE, C_SHADE, text);
    DrawCells();
}

// itemList is hier de kopie van TryBuildDynamicShopItemList
static void RemoveOwnedItems(void)
{
    u16 *list = (u16 *)sMartInfo.itemList;
    u32 count = 0, lastRow;

    for (u32 i = 0; i < sMartInfo.itemCount; i++)
        if (!IsOwned(list[i]))
            list[count++] = list[i];
    list[count] = ITEM_NONE;
    sMartInfo.itemCount = count;

    if (sShopData->pos >= count)
        sShopData->pos = count == 0 ? 0 : count - 1;
    lastRow = count == 0 ? 0 : (count - 1) / SHOP_COLS;
    if (sShopData->top / SHOP_COLS + SHOP_ROWS - 1 > lastRow)
        sShopData->top = lastRow < SHOP_ROWS ? 0 : (lastRow - (SHOP_ROWS - 1)) * SHOP_COLS;
}

static void CB2_InitBuyMenu(void)
{
    SetVBlankHBlankCallbacksToNull();
    ScanlineEffect_Stop();
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    CpuFastFill(0, (void *)OAM, OAM_SIZE);
    ResetTempTileDataBuffers();
    FreeAllSpritePalettes();
    ResetPaletteFade();
    ResetSpriteData();
    ResetTasks();
    ClearScheduledBgCopiesToVram();

    sShopData = AllocZeroed(sizeof(struct ShopData));
    if (sMartInfo.martType == MART_TYPE_NORMAL)
    {
        TryBuildDynamicShopItemList(&sMartInfo.itemList, &sMartInfo.itemCount);
        RemoveOwnedItems();
    }

    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sShopBuyMenuBgTemplates, ARRAY_COUNT(sShopBuyMenuBgTemplates));
    SetGpuReg(REG_OFFSET_BG0HOFS, 0);
    SetGpuReg(REG_OFFSET_BG0VOFS, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    InitWindows(sShopBuyMenuWindowTemplates);
    DeactivateAllTextPrinters();
    FuItem_LoadPalette(sViolet);
    CreateIconSprites();
    DrawBuyMenu();
    DrawFooter();
    PutWindowTilemap(FU_ITEM_WIN);
    CopyWindowToVram(FU_ITEM_WIN, COPYWIN_FULL);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);

    CreateTask(Task_BuyMenu, 8);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetVBlankCallback(VBlankCB_BuyMenu);
    SetMainCallback2(CB2_BuyMenu);
}

static void MoveCursor(u32 newPos)
{
    u32 row = newPos / SHOP_COLS, top = sShopData->top / SHOP_COLS;
    u32 oldCell = sShopData->pos - sShopData->top;

    if (row < top)
        top = row;
    else if (row > top + SHOP_ROWS - 1)
        top = row - (SHOP_ROWS - 1);
    sShopData->pos = newPos;
    if (top * SHOP_COLS != sShopData->top)
    {
        sShopData->top = top * SHOP_COLS;
        DrawCells();
    }
    else
    {
        DrawCell(oldCell);
        DrawCell(newPos - sShopData->top);
    }
    DrawFooter();
}

static void DrawBuyFooter(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    u32 total = PriceOf(tItemId) * tItemCount;
    s32 owned = sMartInfo.martType == MART_TYPE_NORMAL ? CountTotalItemQuantityInBag(tItemId) : -1;

    FuItem_DrawQuantity(NameOf(tItemId), owned, tItemCount, total, ShopFunds() - total, sMartInfo.bpShop, COMPOUND_STRING("A Buy   B Back"));
}

static void TryChooseItem(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    enum Item item = CurrentItem();
    const u8 *problem = NULL;
    u32 price;

    if (item == ITEM_NONE)
        return;
    price = PriceOf(item);
    sShopData->maxQuantity = 1;
    if (sMartInfo.martType == MART_TYPE_NORMAL && !GetItemImportance(item))
        sShopData->maxQuantity = min(GetFreeSpaceForItemInBag(item), MAX_BAG_ITEM_CAPACITY);
    if (price != 0)
        sShopData->maxQuantity = min(sShopData->maxQuantity, ShopFunds() / price);

    if (ShopFunds() < price)
        problem = sMartInfo.bpShop ? COMPOUND_STRING("You don't have\nenough BP.") : COMPOUND_STRING("You don't have\nenough money.");
    else if (sShopData->maxQuantity == 0)
        problem = COMPOUND_STRING("No more room for this.");
    if (problem != NULL)
    {
        PlaySE(SE_FAILURE);
        FuItem_Note(problem);
        return;
    }
    PlaySE(SE_RG_BALL_CLICK);
    tItemId = item;
    tItemCount = 1;
    DrawBuyFooter(taskId);
    gTasks[taskId].func = Task_BuyHowMany;
}

static void Task_BuyMenu(u8 taskId)
{
    u32 pos = sShopData->pos, newPos = pos, col = pos % SHOP_COLS;
    u32 last = sMartInfo.itemCount == 0 ? 0 : sMartInfo.itemCount - 1;

    if (gPaletteFade.active)
        return;
    if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_RG_BALL_CLICK);
        gFieldCallback = MapPostLoadHook_ReturnToShopMenu;
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        gTasks[taskId].func = Task_ExitBuyMenu;
        return;
    }
    if (JOY_NEW(A_BUTTON))
    {
        TryChooseItem(taskId);
        return;
    }

    if (JOY_REPEAT(DPAD_LEFT) && (pos != 0 || JOY_NEW(DPAD_LEFT)))
        newPos = pos == 0 ? last : pos - 1;
    else if (JOY_REPEAT(DPAD_RIGHT) && (pos != last || JOY_NEW(DPAD_RIGHT)))
        newPos = pos == last ? 0 : pos + 1;
    else if (JOY_REPEAT(DPAD_UP) && (pos >= SHOP_COLS || JOY_NEW(DPAD_UP)))
        newPos = pos >= SHOP_COLS ? pos - SHOP_COLS : min(last - last % SHOP_COLS + col, last);
    else if (JOY_REPEAT(DPAD_DOWN) && pos / SHOP_COLS != last / SHOP_COLS)
        newPos = min(pos + SHOP_COLS, last);
    else if (JOY_NEW(DPAD_DOWN))
        newPos = col;
    else if (JOY_REPEAT(L_BUTTON))
        newPos = pos >= SHOP_SHOWN ? pos - SHOP_SHOWN : col;
    else if (JOY_REPEAT(R_BUTTON))
        newPos = min(pos + SHOP_SHOWN, last);
    if (newPos != pos)
    {
        PlaySE(SE_RG_BALL_CLICK);
        MoveCursor(newPos);
    }
}

// Premier Balls bij elke tien ballen
static u32 AddPremierBalls(enum Item item, u32 count)
{
    u32 premierBalls = count / 10;

    if (premierBalls == 0)
        return 0;
    if (I_PREMIER_BALL_BONUS <= GEN_7 ? item != ITEM_POKE_BALL : GetItemPocket(item) != POCKET_POKE_BALLS)
        return 0;
    premierBalls = min(premierBalls, GetFreeSpaceForItemInBag(ITEM_PREMIER_BALL));
    if (premierBalls != 0)
        AddBagItem(ITEM_PREMIER_BALL, premierBalls);
    return premierBalls;
}

// Betalen, inpakken en meteen terug in het raster; de melding blijft staan tot de cursor beweegt.
static void BuyItem(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    u32 total = PriceOf(tItemId) * tItemCount, premierBalls = 0;
    u8 text[60], *end;

    gTasks[taskId].func = Task_BuyMenu;
    if (sMartInfo.martType == MART_TYPE_NORMAL ? !AddBagItem(tItemId, tItemCount) : !DecorationAdd(tItemId))
    {
        PlaySE(SE_FAILURE);
        DrawFooter();
        FuItem_Note(COMPOUND_STRING("No more room for this."));
        return;
    }
    PlaySE(SE_SHOP);
    IncrementGameStat(GAME_STAT_SHOPPED);
    ShopRemoveFunds(total);
    if (sMartInfo.martType == MART_TYPE_NORMAL)
    {
        GetSetItemObtained(tItemId, FLAG_SET_ITEM_OBTAINED);
        RecordItemPurchase(taskId);
        premierBalls = AddPremierBalls(tItemId, tItemCount);
        end = StringCopy(text, COMPOUND_STRING("Here you go!"));
        if (IsOwned(tItemId))
        {
            // de cursor staat straks op een ander item, dus de naam erbij
            end = StringCopy(StringCopy(text, COMPOUND_STRING("You got\n")), NameOf(tItemId));
            StringCopy(end, COMPOUND_STRING("!"));
            RemoveOwnedItems();
        }
    }
    else
    {
        end = StringCopy(text, COMPOUND_STRING("Thank you! I'll send\nit to your home PC."));
    }
    if (premierBalls != 0)
    {
        end = ConvertIntToDecimalStringN(StringCopy(end, COMPOUND_STRING("\nPlus ")), premierBalls, STR_CONV_MODE_LEFT_ALIGN, 3);
        StringCopy(end, premierBalls == 1 ? COMPOUND_STRING(" Premier Ball.") : COMPOUND_STRING(" Premier Balls."));
    }
    DrawBuyMenu(); // nieuw saldo, en welke prijzen nu te hoog zijn
    DrawFooter();
    FuItem_Note(text);
}

static void Task_BuyHowMany(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    if (AdjustQuantityAccordingToDPadInput(&tItemCount, sShopData->maxQuantity) == TRUE)
    {
        DrawBuyFooter(taskId);
    }
    else if (JOY_NEW(A_BUTTON))
    {
        BuyItem(taskId);
    }
    else if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_RG_BALL_CLICK);
        DrawFooter();
        gTasks[taskId].func = Task_BuyMenu;
    }
}

static void Task_ExitBuyMenu(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    SetVBlankCallback(NULL);
    if (sMartInfo.martType == MART_TYPE_NORMAL)
        TryFreeDynamicShopItemList(&sMartInfo.itemList);
    sMartInfo.itemCount = sMartInfo.fullCount;
    TRY_FREE_AND_SET_NULL(sShopData);
    FreeAllWindowBuffers();
    SetMainCallback2(CB2_ReturnToField);
    DestroyTask(taskId);
}

static void ClearItemPurchases(void)
{
    sPurchaseHistoryId = 0;
    memset(gMartPurchaseHistory, 0, sizeof(gMartPurchaseHistory));
}

static void RecordItemPurchase(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    u16 i;

    for (i = 0; i < ARRAY_COUNT(gMartPurchaseHistory); i++)
    {
        if (gMartPurchaseHistory[i].itemId == tItemId && gMartPurchaseHistory[i].quantity != 0)
        {
            if (gMartPurchaseHistory[i].quantity + tItemCount > 255)
                gMartPurchaseHistory[i].quantity = 255;
            else
                gMartPurchaseHistory[i].quantity += tItemCount;
            return;
        }
    }

    if (sPurchaseHistoryId < ARRAY_COUNT(gMartPurchaseHistory))
    {
        gMartPurchaseHistory[sPurchaseHistoryId].itemId = tItemId;
        gMartPurchaseHistory[sPurchaseHistoryId].quantity = tItemCount;
        sPurchaseHistoryId++;
    }
}

#undef tItemCount
#undef tItemId

void CreatePokemartMenu(const u16 *itemsForSale)
{
    sMartInfo.bpShop = FALSE;
    CreateShopMenu(MART_TYPE_NORMAL);
    SetShopItemsForSale(itemsForSale);
    ClearItemPurchases();
    SetShopMenuCallback(ScriptContext_Enable);
}

void CreatePokemartMenuWithPrices(const u16 *itemsForSale, const u16 *prices)
{
    CreatePokemartMenu(itemsForSale);
    sMartInfo.priceList = prices;
}

// Grounded: winkel met prijzen in Battle Points (src/bp_shop.c); alleen kopen
void CreateBpMartMenu(const u16 *itemsForSale, const u16 *prices)
{
    sMartInfo.bpShop = TRUE;
    CreateShopMenu(MART_TYPE_NORMAL);
    SetShopItemsForSale(itemsForSale);
    sMartInfo.priceList = prices;
    ClearItemPurchases();
    SetShopMenuCallback(ScriptContext_Enable);
}

void CreateDecorationShop1Menu(const u16 *itemsForSale)
{
    sMartInfo.bpShop = FALSE;
    CreateShopMenu(MART_TYPE_DECOR);
    SetShopItemsForSale(itemsForSale);
    SetShopMenuCallback(ScriptContext_Enable);
}

void CreateDecorationShop2Menu(const u16 *itemsForSale)
{
    sMartInfo.bpShop = FALSE;
    CreateShopMenu(MART_TYPE_DECOR2);
    SetShopItemsForSale(itemsForSale);
    SetShopMenuCallback(ScriptContext_Enable);
}
