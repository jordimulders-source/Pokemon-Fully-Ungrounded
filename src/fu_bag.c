#include "global.h"
#include "bg.h"
#include "decompress.h"
#include "event_data.h"
#include "fu_bag.h"
#include "fu_ui.h"
#include "item.h"
#include "item_icon.h"
#include "item_menu.h"
#include "party_menu.h"
#include "main.h"
#include "menu.h"
#include "move.h"
#include "palette.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "text.h"
#include "window.h"
#include "constants/items.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// Fully Ungrounded: Tas 2. Eén venster over het hele beeld (BG0, palet 0) met daarop 18 itemiconen.
// Elk icoon houdt zijn eigen palet: de bovenste twee rijen zijn sprites (12 OBJ-paletten),
// de onderste rij staat op BG2 (6 BG-paletten). BG1 is voor keuzevakjes en meldingen.

enum { C_NAVY = 1, C_STRIPE, C_WHITE, C_DARK, C_LABEL, C_ORANGE, C_CELL, C_LINE, C_ACTIVE, C_RIM, C_SHADE, C_TYPE };

#define WIN 0
#define SHOWN (FU_BAG_COLS * FU_BAG_ROWS)
#define OBJ_ICONS (SHOWN - FU_BAG_COLS)
#define CELL_X(i) (2 + (i) % FU_BAG_COLS * 40)
#define CELL_Y(i) (21 + (i) / FU_BAG_COLS * 32)
#define CELL_W 36
#define CELL_H 29
#define ICON_SIZE 0x120 // 3 bij 3 tegels
#define FOOTER_Y 118
#define TAB_X(i) (113 + (i) * 25)

#define TAG_ICONS 0x2F00
#define TAG_TABS 0x2F20
#define TAG_TABS_DIM 0x2F21
#define BG_ICON_TILE 0x110
#define BG_ICON_PAL 2

static const u8 sNavy[3] = {32, 36, 56};
static const u8 sStripe[3] = {38, 43, 67};
static const u8 sLabel[3] = {168, 176, 208};
static const u8 sOrange[3] = {224, 144, 40};
static const u8 sCell[3] = {24, 27, 43};
static const u8 sRim[3] = {72, 80, 112};

static const u32 sTabs_Gfx[] = INCGFX_U32("graphics/bag/fu_tabs.png", ".4bpp");
static const u16 sTabs_Pal[] = INCGFX_U16("graphics/bag/fu_tabs.png", ".gbapal");

// randtegels van de keuzevakjes: 1 = vulling, 2 = lichte lijn, 3 = donkere lijn
#define FRAME_SIDE(a, b, c, d, e, f, g, h) (a | (b << 4) | (c << 8) | (d << 12) | (e << 16) | (f << 20) | (g << 24) | ((u32)h << 28))
static const u32 sFrame_Gfx[9][8] =
{
    {0, 0, 0, FRAME_SIDE(0,0,0,0,0,3,3,3), FRAME_SIDE(0,0,0,0,3,2,2,2), FRAME_SIDE(0,0,0,3,2,1,1,1), FRAME_SIDE(0,0,0,3,2,1,1,1), FRAME_SIDE(0,0,0,3,2,1,1,1)},
    {0, 0, 0, 0x33333333, 0x22222222, 0x11111111, 0x11111111, 0x11111111},
    {0, 0, 0, FRAME_SIDE(3,3,3,0,0,0,0,0), FRAME_SIDE(2,2,2,3,0,0,0,0), FRAME_SIDE(1,1,1,2,3,0,0,0), FRAME_SIDE(1,1,1,2,3,0,0,0), FRAME_SIDE(1,1,1,2,3,0,0,0)},
    {[0 ... 7] = FRAME_SIDE(0,0,0,3,2,1,1,1)},
    {[0 ... 7] = 0x11111111},
    {[0 ... 7] = FRAME_SIDE(1,1,1,2,3,0,0,0)},
    {FRAME_SIDE(0,0,0,3,2,1,1,1), FRAME_SIDE(0,0,0,3,2,1,1,1), FRAME_SIDE(0,0,0,3,2,1,1,1), FRAME_SIDE(0,0,0,0,3,2,2,2), FRAME_SIDE(0,0,0,0,0,3,3,3), 0, 0, 0},
    {0x11111111, 0x11111111, 0x11111111, 0x22222222, 0x33333333, 0, 0, 0},
    {FRAME_SIDE(1,1,1,2,3,0,0,0), FRAME_SIDE(1,1,1,2,3,0,0,0), FRAME_SIDE(1,1,1,2,3,0,0,0), FRAME_SIDE(2,2,2,3,0,0,0,0), FRAME_SIDE(3,3,3,0,0,0,0,0), 0, 0, 0},
};

static const struct OamData sOam_Icon = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};
static const struct OamData sOam_Tab = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};

static EWRAM_DATA enum Item sIconItems[SHOWN] = {0};
static EWRAM_DATA u8 sIconSprites[OBJ_ICONS] = {0};
static EWRAM_DATA u8 sTabSprites[POCKETS_COUNT] = {0};
static EWRAM_DATA u16 sObjTile = 0;
static EWRAM_DATA s16 sGrabbed = 0;
static EWRAM_DATA bool8 sUploadIcons = FALSE;

static u32 Count(void)
{
    return gBagMenu->numItemStacks[gBagPosition.pocket];
}

static u32 Position(void)
{
    return GetItemListPosition(gBagPosition.pocket);
}

static u32 Top(void)
{
    return gBagPosition.scrollPosition[gBagPosition.pocket];
}

// ---------- laden ----------

void FuBag_LoadGraphics(void)
{
    u16 pal[16] = {0};
    u16 *map = (u16 *)gBagMenu->tilemapBuffer;

    sGrabbed = -1;
    sUploadIcons = FALSE;
    memset(sIconItems, 0, sizeof(sIconItems));
    pal[C_NAVY] = FuMix(sNavy, 256, FALSE);
    pal[C_STRIPE] = FuMix(sStripe, 256, FALSE);
    pal[C_WHITE] = RGB_WHITE;
    pal[C_DARK] = RGB2(1, 1, 3);
    pal[C_LABEL] = FuMix(sLabel, 256, FALSE);
    pal[C_ORANGE] = FuMix(sOrange, 256, FALSE);
    pal[C_CELL] = FuMix(sCell, 256, FALSE);
    pal[C_LINE] = FuMix(sOrange, 64, TRUE);
    pal[C_ACTIVE] = FuMix(sOrange, 154, FALSE);
    pal[C_RIM] = FuMix(sRim, 256, FALSE);
    pal[C_SHADE] = FuMix(sOrange, 80, FALSE);
    LoadPalette(pal, BG_PLTT_ID(0), PLTT_SIZE_4BPP);

    // keuzevakjes en meldingen: zelfde kleurnummers als het gewone menu, maar donker
    LoadPalette(&gStandardMenuPalette, BG_PLTT_ID(15), PLTT_SIZE_4BPP);
    pal[0] = 0;
    pal[1] = FuMix(sNavy, 256, FALSE);
    pal[2] = RGB_WHITE;
    pal[3] = RGB2(1, 1, 3);
    LoadPalette(pal, BG_PLTT_ID(15), 4 * sizeof(u16));
    pal[2] = FuMix(sOrange, 256, FALSE);
    LoadPalette(pal, BG_PLTT_ID(14), PLTT_SIZE_4BPP);
    LoadBgTiles(1, sFrame_Gfx, sizeof(sFrame_Gfx), 1);

    // onderste rij: iconen op de tegels van BG2, vier pixels naar links geschoven
    for (u32 i = 0; i < FU_BAG_COLS; i++)
        for (u32 t = 0; t < 9; t++)
            map[(11 + t / 3) * 32 + 1 + i * 5 + t % 3] = (BG_ICON_TILE + i * 9 + t) | ((BG_ICON_PAL + i) << 12);
    ChangeBgX(2, 4 << 8, BG_COORD_SET);
    ScheduleBgCopyTilemapToVram(2);
}

void FuBag_CreateSprites(void)
{
    struct SpriteSheet sheet = {.data = sTabs_Gfx, .size = sizeof(sTabs_Gfx), .tag = TAG_TABS};
    struct SpritePalette palette = {.data = sTabs_Pal, .tag = TAG_TABS};
    struct SpriteTemplate template = gDummySpriteTemplate;
    u16 dim[16];

    LoadSpriteSheet(&sheet);
    LoadSpritePalette(&palette);
    for (u32 i = 0; i < 16; i++)
        dim[i] = ((sTabs_Pal[i] >> 1) & 0x3DEF) + ((sTabs_Pal[i] >> 3) & 0x0C63); // 5/8 van de helderheid
    palette.data = dim;
    palette.tag = TAG_TABS_DIM;
    LoadSpritePalette(&palette);

    template.tileTag = TAG_TABS;
    template.paletteTag = TAG_TABS;
    template.oam = &sOam_Tab;
    for (u32 i = 0; i < POCKETS_COUNT; i++)
    {
        sTabSprites[i] = CreateSprite(&template, TAB_X(i) + 12, 8, 0);
        gSprites[sTabSprites[i]].oam.tileNum += i * 4;
    }

    template.oam = &sOam_Icon;
    sObjTile = AllocSpriteTiles(OBJ_ICONS * 16);
    for (u32 i = 0; i < OBJ_ICONS; i++)
    {
        struct Sprite *sprite;

        sIconSprites[i] = CreateSprite(&template, CELL_X(i) + 2 + 16, CELL_Y(i) + 3 + 16, 1);
        sprite = &gSprites[sIconSprites[i]];
        sprite->oam.tileNum = sObjTile + i * 16;
        sprite->oam.paletteNum = AllocSpritePalette(TAG_ICONS + i);
        sprite->invisible = TRUE;
    }
}

// Alleen wat veranderde wordt uitgepakt; bij één rij scrollen schuift de rest mee.
static void LoadIcons(void)
{
    static EWRAM_DATA u16 sOldTop = 0;
    u32 (*icons)[ICON_SIZE / 4] = gBagMenu->fuIcons;
    u32 top = Top(), count = Count();

    if (top == sOldTop + FU_BAG_COLS)
    {
        memmove(icons[0], icons[FU_BAG_COLS], OBJ_ICONS * ICON_SIZE);
        memmove(&sIconItems[0], &sIconItems[FU_BAG_COLS], OBJ_ICONS * sizeof(sIconItems[0]));
    }
    else if (top + FU_BAG_COLS == sOldTop)
    {
        memmove(icons[FU_BAG_COLS], icons[0], OBJ_ICONS * ICON_SIZE);
        memmove(&sIconItems[FU_BAG_COLS], &sIconItems[0], OBJ_ICONS * sizeof(sIconItems[0]));
    }
    sOldTop = top;

    for (u32 i = 0; i < SHOWN; i++)
    {
        enum Item item = top + i < count ? GetBagItemId(gBagPosition.pocket, top + i) : ITEM_NONE;

        if (item != ITEM_NONE)
        {
            u32 pal = i < OBJ_ICONS ? OBJ_PLTT_ID(gSprites[sIconSprites[i]].oam.paletteNum) : BG_PLTT_ID(BG_ICON_PAL + i - OBJ_ICONS);

            if (item != sIconItems[i])
                DecompressDataWithHeaderWram(GetItemIconPic(item), icons[i]);
            LoadPalette(GetItemIconPalette(item), pal, PLTT_SIZE_4BPP);
        }
        else
        {
            memset(icons[i], 0, ICON_SIZE);
        }
        sIconItems[i] = item;
        if (i < OBJ_ICONS)
            gSprites[sIconSprites[i]].invisible = (item == ITEM_NONE);
    }
    sUploadIcons = TRUE;
}

void FuBag_VBlank(void)
{
    if (!sUploadIcons)
        return;
    sUploadIcons = FALSE;
    for (u32 i = 0; i < OBJ_ICONS; i++)
        for (u32 row = 0; row < 3; row++)
            CpuFastCopy(gBagMenu->fuIcons[i] + row * 24, (void *)(OBJ_VRAM0 + (sObjTile + i * 16 + row * 4) * TILE_SIZE_4BPP), 0x60);
    CpuFastCopy(gBagMenu->fuIcons[OBJ_ICONS], (void *)(BG_CHAR_ADDR(2) + BG_ICON_TILE * TILE_SIZE_4BPP), FU_BAG_COLS * ICON_SIZE);
}

// ---------- tekenen ----------

static void DrawCell(u32 i)
{
    u32 pos = Top() + i, x = CELL_X(i), y = CELL_Y(i);
    bool32 active = (pos == Position());
    u32 fill = active ? C_ACTIVE : C_CELL;
    struct ItemSlot slot;
    u8 text[12];

    FuPx(WIN, active ? C_WHITE : C_RIM, x + 1, y, CELL_W - 2, CELL_H);
    FuPx(WIN, active ? C_WHITE : C_RIM, x, y + 1, CELL_W, CELL_H - 2);
    FuPx(WIN, fill, x + 1, y + 1, CELL_W - 2, CELL_H - 2);
    if (pos == sGrabbed)
    {
        FuPx(WIN, C_ORANGE, x + 1, y + 1, CELL_W - 2, CELL_H - 2);
        FuPx(WIN, fill, x + 3, y + 3, CELL_W - 6, CELL_H - 6);
    }
    if (pos >= Count())
        return;

    slot = GetBagItemIdAndQuantity(gBagPosition.pocket, pos);
    if (gBagPosition.pocket != POCKET_KEY_ITEMS && !GetItemImportance(slot.itemId))
        ConvertIntToDecimalStringN(text, slot.quantity, STR_CONV_MODE_LEFT_ALIGN, 3);
    else if (gSaveBlock1Ptr->registeredItem == slot.itemId)
        StringCopy(text, COMPOUND_STRING("S"));
    else if (VarGet(VAR_REGISTERED_ITEM_L) == slot.itemId)
        StringCopy(text, COMPOUND_STRING("L"));
    else
        return;
    FuPrintRight(WIN, FONT_SMALL_NARROWER, x + 35, y + 15, C_WHITE, active ? C_SHADE : C_DARK, text);
}

static void DrawArrows(void)
{
    u32 top = Top();

    FuStripes(WIN, C_NAVY, C_STRIPE, 14, FU_HEADER_H, 2, 3);
    FuStripes(WIN, C_NAVY, C_STRIPE, 14, 114, 2, 3);
    for (u32 i = 0; i < 3; i++)
    {
        if (top != 0)
            FuPx(WIN, C_WHITE, 119 - i, FU_HEADER_H + i, 2 + 2 * i, 1);
        if (top + SHOWN < Count())
            FuPx(WIN, C_WHITE, 119 - i, 116 - i, 2 + 2 * i, 1);
    }
}

static void DrawFooterBox(void)
{
    FuPx(WIN, C_LINE, 0, FOOTER_Y - 1, DISPLAY_WIDTH, 1);
    FuPx(WIN, C_DARK, 0, FOOTER_Y, DISPLAY_WIDTH, DISPLAY_HEIGHT - FOOTER_Y);
}

// drukt regels af met 13 pixels ertussen, zodat er drie in de strook passen
static void PrintLines(u32 font, u32 x, u32 color, const u8 *str)
{
    u8 line[100];

    for (u32 y = FOOTER_Y; y < DISPLAY_HEIGHT - 12; y += 13)
    {
        u32 n = 0;

        while (*str != EOS && *str != CHAR_NEWLINE && n < sizeof(line) - 1)
            line[n++] = *str++;
        line[n] = EOS;
        FuPrint(WIN, font, x, y, color, C_DARK, line);
        if (*str++ == EOS)
            return;
    }
}

static u8 *Number(u8 *dst, const u8 *label, u32 value)
{
    dst = StringCopy(dst, label);
    if (value == 0)
        return StringCopy(dst, COMPOUND_STRING("-"));
    return ConvertIntToDecimalStringN(dst, value, STR_CONV_MODE_LEFT_ALIGN, 3);
}

void FuBag_DrawFooter(bool32 description)
{
    struct ItemSlot slot;
    u8 text[40];
    const u8 *name;

    DrawFooterBox();
    if (Count() == 0)
    {
        PrintLines(FONT_NORMAL, 8, C_LABEL, COMPOUND_STRING("Nothing in here yet."));
        CopyWindowToVram(WIN, COPYWIN_GFX);
        return;
    }
    slot = GetBagItemIdAndQuantity(gBagPosition.pocket, Position());
    if (gBagPosition.pocket == POCKET_TM_HM)
    {
        enum Move move = ItemIdToBattleMoveId(slot.itemId);
        u32 power = GetMovePower(move), index = GetItemTMHMIndex(slot.itemId);
        u8 *end;

        name = GetMoveName(move);
        FuRim(WIN, 7, FOOTER_Y + 15, FU_CHIP_W, 14, C_RIM);
        FuTypeChip(WIN, GetMoveType(move), 7, FOOTER_Y + 15, 0, C_TYPE, C_WHITE, C_DARK);
        if (index > NUM_TECHNICAL_MACHINES)
            Number(text, COMPOUND_STRING("HM"), index - NUM_TECHNICAL_MACHINES);
        else
            Number(text, COMPOUND_STRING("TM"), index);
        FuPrint(WIN, FONT_SMALL_NARROWER, 65, FOOTER_Y + 15, C_LABEL, C_DARK, text);
        end = Number(text, COMPOUND_STRING("Pow "), power <= 1 ? 0 : power);
        end = Number(end, COMPOUND_STRING("  Acc "), GetMoveAccuracy(move));
        Number(end, COMPOUND_STRING("  PP "), GetMovePP(move));
        FuPrint(WIN, FONT_SMALL_NARROWER, 8, FOOTER_Y + 28, C_LABEL, C_DARK, text);
    }
    else
    {
        name = GetItemName(slot.itemId);
        if (gBagPosition.pocket != POCKET_KEY_ITEMS && !GetItemImportance(slot.itemId))
        {
            Number(text, COMPOUND_STRING("x"), slot.quantity);
            FuPrint(WIN, FONT_SMALL, 8, FOOTER_Y + 15, C_LABEL, C_DARK, text);
        }
        else if (gSaveBlock1Ptr->registeredItem == slot.itemId)
        {
            FuPrint(WIN, FONT_SMALL, 8, FOOTER_Y + 15, C_LABEL, C_DARK, COMPOUND_STRING("On SELECT"));
        }
        else if (VarGet(VAR_REGISTERED_ITEM_L) == slot.itemId)
        {
            FuPrint(WIN, FONT_SMALL, 8, FOOTER_Y + 15, C_LABEL, C_DARK, COMPOUND_STRING("On L"));
        }
    }
    FuPrint(WIN, GetFontIdToFit(name, FONT_NORMAL, 0, 78), 8, FOOTER_Y, C_WHITE, C_SHADE, name);
    if (description)
        PrintLines(FONT_NARROW, 92, C_WHITE, GetItemDescription(slot.itemId));
    CopyWindowToVram(WIN, COPYWIN_GFX);
}

// vraag of melding in de strook onderin
void FuBag_Message(const u8 *str)
{
    DrawFooterBox();
    PrintLines(FONT_NORMAL, 8, C_WHITE, str);
    CopyWindowToVram(WIN, COPYWIN_GFX);
}

static void DrawCells(void)
{
    LoadIcons();
    for (u32 i = 0; i < SHOWN; i++)
        DrawCell(i);
    DrawArrows();
}

// alles opnieuw: bij openen, van vak wisselen en na elke verandering in het vak
void FuBag_Draw(void)
{
    FuStripes(WIN, C_NAVY, C_STRIPE, 0, FU_HEADER_H, 30, FOOTER_Y - 1 - FU_HEADER_H);
    FuHeader(WIN, C_ORANGE, C_LINE, C_WHITE, C_DARK, gPocketNamesStringsTable[gBagPosition.pocket]);
    for (u32 i = 0; i < POCKETS_COUNT; i++)
    {
        bool32 active = (i == gBagPosition.pocket);

        if (active)
            FuPx(WIN, C_ORANGE, TAB_X(i), 0, 24, FU_HEADER_H - 1);
        gSprites[sTabSprites[i]].oam.paletteNum = IndexOfSpritePaletteTag(active ? TAG_TABS : TAG_TABS_DIM);
        gSprites[sTabSprites[i]].y = active ? 8 : 9;
    }
    DrawCells();
    if (sGrabbed < 0)
        FuBag_DrawFooter(TRUE);
}

void FuBag_SetGrabbed(s32 pos)
{
    sGrabbed = pos;
}

// ---------- bediening ----------

// scrollPosition is altijd een heel aantal rijen, cursorPosition het vakje op het scherm
static void SetPosition(u32 pocket, u32 pos, u32 count)
{
    u32 row = pos / FU_BAG_COLS, top = gBagPosition.scrollPosition[pocket] / FU_BAG_COLS;
    u32 lastRow = count == 0 ? 0 : (count - 1) / FU_BAG_COLS;

    if (row < top)
        top = row;
    if (row > top + FU_BAG_ROWS - 1)
        top = row - (FU_BAG_ROWS - 1);
    if (top + FU_BAG_ROWS - 1 > lastRow)
        top = lastRow < FU_BAG_ROWS ? 0 : lastRow - (FU_BAG_ROWS - 1);
    gBagPosition.scrollPosition[pocket] = top * FU_BAG_COLS;
    gBagPosition.cursorPosition[pocket] = pos - top * FU_BAG_COLS;
}

void FuBag_FixPosition(u32 pocket, u32 count)
{
    u32 pos = GetItemListPosition(pocket);

    if (pos >= count)
        pos = count == 0 ? 0 : count - 1;
    SetPosition(pocket, pos, count);
}

u32 FuBag_Input(bool32 canSwitchPocket)
{
    u32 pos = Position(), count = Count(), oldTop = Top(), oldCell = pos - oldTop;
    u32 last = count == 0 ? 0 : count - 1;
    u32 col = pos % FU_BAG_COLS, newPos = pos;
    bool32 isNew = (gMain.newKeys & DPAD_ANY) != 0;

    if (canSwitchPocket)
    {
        if (JOY_NEW(L_BUTTON) || (JOY_NEW(DPAD_LEFT) && col == 0))
            return FU_BAG_PREV_POCKET;
        if (JOY_NEW(R_BUTTON) || (JOY_NEW(DPAD_RIGHT) && (col == FU_BAG_COLS - 1 || pos == last)))
            return FU_BAG_NEXT_POCKET;
    }
    if (JOY_REPEAT(DPAD_LEFT) && (canSwitchPocket ? col != 0 : pos != 0))
        newPos--;
    else if (JOY_REPEAT(DPAD_RIGHT) && pos != last && (!canSwitchPocket || col != FU_BAG_COLS - 1))
        newPos++;
    else if (JOY_REPEAT(DPAD_UP) && (pos >= FU_BAG_COLS || isNew))
        newPos = pos >= FU_BAG_COLS ? pos - FU_BAG_COLS : min(last - last % FU_BAG_COLS + col, last);
    else if (JOY_REPEAT(DPAD_DOWN) && pos / FU_BAG_COLS != last / FU_BAG_COLS)
        newPos = min(pos + FU_BAG_COLS, last);
    else if (JOY_NEW(DPAD_DOWN))
        newPos = col;
    if (newPos == pos)
        return FU_BAG_NOTHING;

    PlaySE(SE_RG_BALL_CLICK);
    SetPosition(gBagPosition.pocket, newPos, count);
    if (Top() != oldTop)
    {
        DrawCells();
    }
    else
    {
        DrawCell(oldCell);
        DrawCell(newPos - oldTop);
    }
    if (sGrabbed < 0)
        FuBag_DrawFooter(TRUE);
    else
        CopyWindowToVram(WIN, COPYWIN_GFX);
    return FU_BAG_MOVED;
}
