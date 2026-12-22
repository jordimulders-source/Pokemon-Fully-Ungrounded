#include "global.h"
#include "bg.h"
#include "data.h"
#include "fu_pokedex.h"
#include "fu_ui.h"
#include "gpu_regs.h"
#include "international_string_util.h"
#include "item.h"
#include "main.h"
#include "rtc.h"
#include "malloc.h"
#include "menu.h"
#include "move.h"
#include "palette.h"
#include "pokedex.h"
#include "pokedex_common.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "text.h"
#include "trainer_pokemon_sprites.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "battle_main.h"
#include "data/fu_battle_ui_types.h"

// Fully Ungrounded: Pokédex 1. Elk scherm is één venster over het hele beeld (BG2), palet 0.
// De balkjes op het stats-tabblad gebruiken palet 1.

extern struct PokedexView *sPokedexView;

enum { D_NAVY = 1, D_STRIPE, D_WHITE, D_DARK, D_LABEL, D_RED, D_PANEL, D_LINE, D_TYPE1, D_TYPE2 = D_TYPE1 + 3, D_BOX = D_TYPE2 + 3 };
static const u8 sBarColor[6] = {6, 7, 9, 10, 11, 12}; // palet 1: de zes stats (8 = D_LINE blijft) en de lege balk
#define B_TRACK 13

#define WIN 0
#define HEADER_H 18
#define TABS_Y 146

#define ROWS 7
#define ROW_H 20
#define ROW_Y(i) (HEADER_H + 1 + (i) * ROW_H)
#define LIST_X 104 // deelbaar door 8

static const u8 sNavy[3] = {32, 36, 56};
static const u8 sStripe[3] = {38, 43, 67};
static const u8 sLabel[3] = {168, 176, 208};
static const u8 sRed[3] = {208, 64, 64};
static const u8 sBox[3] = {24, 27, 43};
static const u8 sTrack[3] = {72, 72, 88};
static const u8 sStatColors[6][3] = {{88, 200, 112}, {232, 104, 40}, {224, 176, 48}, {72, 136, 224}, {136, 104, 208}, {232, 88, 136}};

static const struct WindowTemplate sListWindow[] =
{
    {.bg = 2, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = 0, .baseBlock = 1},
    DUMMY_WIN_TEMPLATE
};

static EWRAM_DATA u16 sTop = 0;          // bovenste rij van de lijst
static EWRAM_DATA u16 sPicIndex = 0;     // welke regel de grote sprite toont
static EWRAM_DATA u8 sHoldTimer = 0;
static EWRAM_DATA u8 sHoldSteps = 0;
static EWRAM_DATA u8 sRowIcons[ROWS] = {0};
static EWRAM_DATA u8 sEvoIcons[4] = {0};
static EWRAM_DATA u8 sTab = 0;
static EWRAM_DATA u8 sContent = 0;

// ---------- tekenen ----------

static void LoadDexPalettes(void)
{
    u16 pal[16] = {0};

    pal[D_NAVY] = FuMix(sNavy, 256, FALSE);
    pal[D_STRIPE] = FuMix(sStripe, 256, FALSE);
    pal[D_WHITE] = RGB_WHITE;
    pal[D_DARK] = RGB2(1, 1, 3);
    pal[D_LABEL] = FuMix(sLabel, 256, FALSE);
    pal[D_RED] = FuMix(sRed, 256, FALSE);
    pal[D_PANEL] = FuMix(sRed, 128, FALSE);
    pal[D_LINE] = FuMix(sRed, 64, TRUE);
    pal[D_BOX] = FuMix(sBox, 256, FALSE);
    LoadPalette(pal, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
    for (u32 i = 0; i < 6; i++)
        pal[sBarColor[i]] = FuMix(sStatColors[i], 256, FALSE);
    pal[B_TRACK] = FuMix(sTrack, 256, FALSE);
    LoadPalette(pal, BG_PLTT_ID(1), PLTT_SIZE_4BPP);
}

// Schuine banen, direct in de tegels van het venster; x en breedte in tegels.
static void Stripes(u32 left, u32 y0, u32 width, u32 h)
{
    u32 stride = gWindows[WIN].window.width;
    u32 *tiles = (u32 *)gWindows[WIN].tileData;
    u32 rows[6] = {0}; // het patroon herhaalt om de 48 pixels en schuift per regel één pixel op

    for (u32 x = 0; x < 48; x++)
        rows[x / 8] |= ((x + y0) % 48 < 24 ? D_NAVY : D_STRIPE) << (x % 8 * 4);

    for (u32 y = y0; y < y0 + h; y++)
    {
        u32 *row = tiles + (y / 8 * stride + left) * 8 + y % 8;
        u32 t = left % 6, first = rows[0];

        for (u32 i = 0; i < width; i++, row += 8)
        {
            *row = rows[t];
            if (++t == 6)
                t = 0;
        }
        for (t = 0; t < 5; t++)
            rows[t] = (rows[t] >> 4) | (rows[t + 1] << 28);
        rows[5] = (rows[5] >> 4) | (first << 28);
    }
}

// Rood vlak links met een schuine rechterkant.
static void Panel(u32 top, u32 bottom, u32 right0, u32 right1)
{
    for (u32 y = top; y < bottom; y++)
    {
        u32 w = right0 - (y - top) * (right0 - right1) / (bottom - top);
        FuPx(WIN, D_PANEL, 0, y, w, 1);
        FuPx(WIN, D_RED, w, y, 1, 1);
    }
}

static void Header(const u8 *title, const u8 *right)
{
    u32 w = GetStringWidth(FONT_NORMAL, title, 0) + 34;

    FuPx(WIN, D_DARK, 0, 0, DISPLAY_WIDTH, HEADER_H - 1);
    for (u32 y = 0; y < HEADER_H - 1; y++)
        FuPx(WIN, D_RED, 0, y, w - y, 1);
    FuPx(WIN, D_LINE, 0, HEADER_H - 1, DISPLAY_WIDTH, 1);
    FuPrint(WIN, FONT_NORMAL, 8, 1, D_WHITE, D_DARK, title);
    if (right != NULL)
        FuPrintRight(WIN, FONT_SMALL, 234, 2, D_LABEL, D_DARK, right);
}

static u8 *NumberText(u8 *dst, u32 number)
{
    dst = StringCopy(dst, COMPOUND_STRING("No. "));
    return ConvertIntToDecimalStringN(dst, number, STR_CONV_MODE_LEADING_ZEROS, 4);
}

#define CHIP_W 56
static void TypeChip(enum Type type, u32 x, u32 y, u32 color)
{
    u16 pal[3];

    pal[0] = FuMix(sTypeColors[type], 256, FALSE);
    pal[1] = FuMix(sTypeColors[type], 218, FALSE);
    pal[2] = FuMix(sTypeColors[type], 100, TRUE);
    LoadPalette(pal, BG_PLTT_ID(0) + color, sizeof(pal));
    FuButton(WIN, x, y, CHIP_W, 14, color, color + 1, color + 2, D_DARK);
    FuPx(WIN, D_DARK, x + 2, y + 1, 11, 12);
    for (u32 j = 0; j < 8; j++)
        for (u32 i = 0; i < 8; i++)
            if (sTypeSymbols[type][j] & (1 << i))
                FuPx(WIN, D_WHITE, x + 4 + i, y + 3 + j, 1, 1);
    FuPrint(WIN, GetFontIdToFit(gTypesInfo[type].name, FONT_SMALL, 0, CHIP_W - 19), x + 16, y, D_WHITE, D_DARK, gTypesInfo[type].name);
}

// dx/dy: afstand tussen twee types; geeft het aantal types
static u32 TypeChips(enum Species species, u32 x, u32 y, u32 dx, u32 dy)
{
    enum Type type1 = GetSpeciesType(species, 0), type2 = GetSpeciesType(species, 1);

    TypeChip(type1, x, y, D_TYPE1);
    if (type1 == type2)
        return 1;
    TypeChip(type2, x + dx, y + dy, D_TYPE2);
    return 2;
}

// ---------- lijst ----------

static const u8 sBall[10][10] =
{
    {0, 0, 0, 4, 4, 4, 4, 0, 0, 0},
    {0, 0, 4, 6, 6, 6, 6, 4, 0, 0},
    {0, 4, 6, 8, 6, 6, 6, 6, 4, 0},
    {4, 6, 8, 6, 6, 6, 6, 6, 6, 4},
    {4, 6, 6, 6, 4, 4, 6, 6, 6, 4},
    {4, 4, 4, 4, 3, 3, 4, 4, 4, 4},
    {4, 3, 3, 3, 4, 4, 3, 3, 3, 4},
    {0, 4, 3, 3, 3, 3, 3, 3, 4, 0},
    {0, 0, 4, 3, 3, 3, 3, 4, 0, 0},
    {0, 0, 0, 4, 4, 4, 4, 0, 0, 0},
};

static u32 DexNumberToShow(u32 dexNum)
{
    return sPokedexView->dexMode == DEX_MODE_HOENN ? NationalToRegionalOrder(dexNum) : dexNum;
}

static void SpriteCB_FuDexIcon(struct Sprite *sprite)
{
    if (sPokedexView->currentPage != PAGE_MAIN && sPokedexView->currentPage != PAGE_SEARCH_RESULTS)
        FreeAndDestroyMonIconSprite(sprite);
}

static void RemoveRowIcon(u32 row)
{
    if (sRowIcons[row] != SPRITE_NONE)
        FreeAndDestroyMonIconSprite(&gSprites[sRowIcons[row]]);
    sRowIcons[row] = SPRITE_NONE;
}

static void DrawRow(u32 row, u32 selected, bool32 newIcon)
{
    u32 index = sTop + row;
    u32 y = ROW_Y(row);
    u32 h = min(ROW_H, DISPLAY_HEIGHT - y);
    bool32 active = (index == selected);
    struct PokedexListItem *item = &sPokedexView->pokedexList[index];
    enum Species species;
    u8 text[8];

    Stripes(LIST_X / 8, y, 30 - LIST_X / 8, h);
    if (newIcon)
        RemoveRowIcon(row);
    if (index >= sPokedexView->pokemonListCount)
        return;

    if (active)
    {
        FuPx(WIN, D_WHITE, 108, y, 126, ROW_H - 1);
        FuPx(WIN, D_WHITE, 107, y + 1, 128, ROW_H - 3);
        FuPx(WIN, D_RED, 108, y + 1, 126, ROW_H - 3);
    }
    ConvertIntToDecimalStringN(text, DexNumberToShow(item->dexNum), STR_CONV_MODE_LEADING_ZEROS, 4);
    FuPrint(WIN, FONT_SMALL, 111, y + 2, active ? D_WHITE : D_LABEL, D_DARK, text);
    if (item->seen)
    {
        const u8 *name;

        species = NationalPokedexNumToSpeciesForm(item->dexNum);
        name = GetSpeciesName(species);
        FuPrint(WIN, GetFontIdToFit(name, FONT_NARROW, 0, 54), 168, y + 1, D_WHITE, D_DARK, name);
        if (newIcon)
        {
            sRowIcons[row] = CreateMonIcon(species, SpriteCB_FuDexIcon, 150, y + (row == ROWS - 1 ? 5 : 8), row, 0);
            gSprites[sRowIcons[row]].oam.priority = 1;
        }
        if (item->owned)
        {
            for (u32 j = 0; j < 10; j++)
                for (u32 i = 0; i < 10; i++)
                    if (sBall[j][i])
                        FuPx(WIN, sBall[j][i], 222 + i, y + 4 + j, 1, 1);
        }
    }
    else
    {
        FuPrint(WIN, FONT_NARROW, 168, y + 1, D_LABEL, D_DARK, COMPOUND_STRING("-----"));
    }
}

static void DrawScrollBar(u32 selected)
{
    u32 count = sPokedexView->pokemonListCount;

    if (count <= ROWS)
        return;
    FuPx(WIN, D_BOX, 237, HEADER_H + 2, 2, 138);
    FuPx(WIN, D_LINE, 237, HEADER_H + 2 + selected * (138 - 12) / (count - 1), 2, 12);
}

static void DrawRows(u32 selected, bool32 newIcons)
{
    for (u32 i = 0; i < ROWS; i++)
        DrawRow(i, selected, newIcons);
    DrawScrollBar(selected);
}

static void SetTop(u32 selected)
{
    s32 top = selected - ROWS / 2;

    top = min(top, sPokedexView->pokemonListCount - ROWS);
    sTop = max(top, 0);
}

static void CopyRowsToVram(void)
{
    CopyWindowToVram(WIN, COPYWIN_GFX);
}

// De grote sprite, het nummer en de types; pas laden als de speler even stilstaat.
static void DrawListPic(void)
{
    struct PokedexListItem *item = &sPokedexView->pokedexList[sPokedexView->selectedPokemon];
    u8 text[12];

    sPicIndex = sPokedexView->selectedPokemon;
    if (sPokedexView->monSpriteIds[0] != 0xFFFF)
        FreeAndDestroyMonPicSprite(sPokedexView->monSpriteIds[0]);
    sPokedexView->monSpriteIds[0] = CreateMonSpriteFromNationalDexNumber(item->seen ? item->dexNum : 0, MON_PAGE_X, MON_PAGE_Y, 0);
    gSprites[sPokedexView->monSpriteIds[0]].oam.priority = 0;

    FuPx(WIN, D_PANEL, 8, 90, 80, 46);
    if (item->seen)
    {
        NumberText(text, DexNumberToShow(item->dexNum));
        FuPrint(WIN, FONT_SMALL, 12, 90, D_WHITE, D_DARK, text);
        TypeChips(NationalPokedexNumToSpeciesForm(item->dexNum), 12, 104, 0, 16);
    }
}

void FuDex_UpdateListPic(void)
{
    if (sPicIndex != sPokedexView->selectedPokemon)
    {
        DrawListPic();
        CopyRowsToVram();
    }
}

bool32 FuDex_LoadList(u32 page)
{
    u8 text[40], *end;

    switch (gMain.state)
    {
    case 0:
    default:
        if (gPaletteFade.active)
            return FALSE;
        SetVBlankCallback(NULL);
        sPokedexView->currentPage = page;
        sPokedexView->isSearchResults = (page != PAGE_MAIN);
        sPokedexView->menuIsOpen = FALSE;
        sPokedexView->menuY = 0;
        sPokedexView->scrollTimer = 0;
        ResetOtherVideoRegisters(0);
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sPokedex_BgTemplate, NUM_POKEDEX_BG_TEMPLATES);
        SetBgTilemapBuffer(2, AllocZeroed(BG_SCREEN_SIZE));
        SetGpuReg(REG_OFFSET_BG2VOFS, 0);
        InitWindows(sListWindow);
        DeactivateAllTextPrinters();
        ResetPaletteFade();
        ResetSpriteData();
        FreeAllSpritePalettes();
        gReservedSpritePaletteCount = 8;
        LoadMonIconPalettes();
        LoadDexPalettes();
        if (page == PAGE_MAIN)
            CreatePokedexList(sPokedexView->dexMode, sPokedexView->dexOrder);
        for (u32 i = 0; i < MAX_MONS_ON_SCREEN; i++)
            sPokedexView->monSpriteIds[i] = 0xFFFF;
        for (u32 i = 0; i < ROWS; i++)
            sRowIcons[i] = SPRITE_NONE;
        gMain.state = 1;
        break;
    case 1:
        Stripes(0, HEADER_H, 30, DISPLAY_HEIGHT - HEADER_H);
        Panel(HEADER_H, DISPLAY_HEIGHT, LIST_X - 1, 90);
        end = StringCopy(text, COMPOUND_STRING("Seen "));
        end = ConvertIntToDecimalStringN(end, sPokedexView->seenCount, STR_CONV_MODE_LEFT_ALIGN, 4);
        end = StringCopy(end, COMPOUND_STRING("   Caught "));
        ConvertIntToDecimalStringN(end, sPokedexView->ownCount, STR_CONV_MODE_LEFT_ALIGN, 4);
        Header(page == PAGE_MAIN ? COMPOUND_STRING("Pokédex") : COMPOUND_STRING("Results"), text);
        FuPrint(WIN, FONT_SMALL, 6, 144, D_LINE, D_DARK, COMPOUND_STRING("Select: Search"));
        SetTop(sPokedexView->selectedPokemon);
        DrawRows(sPokedexView->selectedPokemon, TRUE);
        DrawListPic();
        gMain.state++;
        break;
    case 2:
        PutWindowTilemap(WIN);
        CopyWindowToVram(WIN, COPYWIN_FULL);
        gMain.state++;
        break;
    case 3:
        if (IsDma3ManagerBusyWithBgCopy())
            break;
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        SetVBlankCallback(VBlankCB_Pokedex);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        // geen sprites over de kop: hoge iconen in de bovenste rij verdwijnen erachter
        SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(0, DISPLAY_WIDTH));
        SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(0, HEADER_H));
        SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG_ALL | WININ_WIN0_CLR);
        SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_ALL);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_OBJ_ON | DISPCNT_WIN0_ON);
        ShowBg(2);
        gMain.state++;
        break;
    case 4:
        if (!gPaletteFade.active)
        {
            gMain.state = 0;
            return TRUE;
        }
        break;
    }
    return FALSE;
}

static u32 MoveSelection(u32 selected, s32 step)
{
    s32 count = sPokedexView->pokemonListCount;
    s32 target = (s32)selected + step;
    u32 oldTop = sTop;

    target = max(0, min(target, count - 1));
    if (target == selected)
        return selected;

    if (step == 1 || step == -1)
    {
        // de cursor loopt mee tot twee regels van de rand, daarna schuift de lijst
        if (step > 0 && target - (s32)sTop > ROWS - 3)
            sTop = max(0, min((s32)sTop + 1, count - ROWS));
        else if (step < 0 && target - (s32)sTop < 2 && sTop > 0)
            sTop--;
    }
    else
    {
        SetTop(target);
    }

    if (sTop == oldTop)
    {
        DrawRow(selected - sTop, target, FALSE);
        DrawRow(target - sTop, target, FALSE);
        DrawScrollBar(target);
    }
    else
    {
        DrawRows(target, TRUE);
    }
    CopyRowsToVram();
    return target;
}

u32 FuDex_ListInput(u32 selected)
{
    u32 old = selected;

    if (JOY_NEW(DPAD_ANY))
    {
        sHoldTimer = 14;
        sHoldSteps = 0;
    }
    else if (JOY_HELD(DPAD_ANY))
    {
        if (sHoldTimer != 0)
        {
            sHoldTimer--;
            return selected;
        }
        sHoldTimer = JOY_HELD(DPAD_LEFT | DPAD_RIGHT) ? 8 : (sHoldSteps < 6 ? 4 : 1);
        if (sHoldSteps < 6)
            sHoldSteps++;
    }
    else
    {
        FuDex_UpdateListPic();
        return selected;
    }

    if (JOY_HELD(DPAD_UP))
        selected = MoveSelection(selected, -1);
    else if (JOY_HELD(DPAD_DOWN))
        selected = MoveSelection(selected, 1);
    else if (JOY_HELD(DPAD_LEFT))
        selected = MoveSelection(selected, -ROWS);
    else
        selected = MoveSelection(selected, ROWS);

    if (selected != old)
        PlaySE(JOY_HELD(DPAD_LEFT | DPAD_RIGHT) ? SE_DEX_PAGE : SE_DEX_SCROLL);
    return selected;
}

// Start: naar het einde van de lijst, en daar weer naar het begin.
u32 FuDex_JumpToEnd(u32 selected)
{
    u32 last = sPokedexView->pokemonListCount - 1;

    PlaySE(SE_DEX_PAGE);
    return MoveSelection(selected, selected == last ? -(s32)last : (s32)last);
}

// ---------- info en stats ----------

void FuDex_ResetTabs(void)
{
    sTab = sContent = 0;
    for (u32 i = 0; i < ARRAY_COUNT(sEvoIcons); i++)
        sEvoIcons[i] = SPRITE_NONE;
}

s32 FuDex_SelectedScreen(void)
{
    return (s32)sTab - FU_DEX_TAB_SCREENS;
}

static void RemoveEvoIcons(void)
{
    for (u32 i = 0; i < ARRAY_COUNT(sEvoIcons); i++)
    {
        if (sEvoIcons[i] != SPRITE_NONE)
            FreeAndDestroyMonIconSprite(&gSprites[sEvoIcons[i]]);
        sEvoIcons[i] = SPRITE_NONE;
    }
}

void FuDex_LeaveInfoScreen(void)
{
    RemoveEvoIcons();
    FreeMonIconPalettes();
}

static void DrawTabs(bool32 owned)
{
    static const u8 *const sNames[FU_DEX_TAB_COUNT] =
    {
        [FU_DEX_TAB_INFO] = COMPOUND_STRING("Info"),
        [FU_DEX_TAB_STATS] = COMPOUND_STRING("Stats"),
        [FU_DEX_TAB_SCREENS + AREA_SCREEN] = COMPOUND_STRING("Area"),
        [FU_DEX_TAB_SCREENS + CRY_SCREEN] = COMPOUND_STRING("Cry"),
        [FU_DEX_TAB_SCREENS + SIZE_SCREEN] = COMPOUND_STRING("Size"),
        [FU_DEX_TAB_SCREENS + COLORS_SCREEN] = COMPOUND_STRING("Colors"),
    };

    FuPx(WIN, D_DARK, 0, TABS_Y, DISPLAY_WIDTH, DISPLAY_HEIGHT - TABS_Y);
    FuPx(WIN, D_LINE, 0, TABS_Y, DISPLAY_WIDTH, 1);
    for (u32 i = 0; i < FU_DEX_TAB_COUNT; i++)
    {
        u32 w = GetStringWidth(FONT_SMALL, sNames[i], 0);
        bool32 off = (i == FU_DEX_TAB_SCREENS + SIZE_SCREEN && !owned);

        if (i == sTab)
            FuPx(WIN, D_RED, i * 40, TABS_Y + 1, 40, DISPLAY_HEIGHT - TABS_Y - 1);
        FuPrint(WIN, FONT_SMALL, i * 40 + (40 - w + 1) / 2, TABS_Y + 1, i == sTab ? D_WHITE : off ? D_STRIPE : D_LABEL, D_DARK, sNames[i]);
    }
}

static void FuDrawFootprint(enum Species species, u32 x, u32 y)
{
#if P_FOOTPRINTS
    const u8 *gfx = gSpeciesInfo[species].footprint;

    if (gfx == NULL)
        return;
    for (u32 i = 0; i < 32; i++)
        for (u32 b = 0; b < 8; b++)
            if (gfx[i] & (1 << b))
                FuPx(WIN, D_LABEL, x + (i / 8 % 2) * 8 + b, y + (i / 16) * 8 + i % 8, 1, 1);
#endif
}

static void PrintLines(const u8 *str, u32 x, u32 y, u32 step)
{
    u8 line[64];
    u32 font = GetFontIdToFit(str, FONT_NORMAL, 0, 222);

    while (TRUE)
    {
        u32 i;
        for (i = 0; i < ARRAY_COUNT(line) - 1 && *str != EOS && *str != CHAR_NEWLINE; i++)
            line[i] = *str++;
        line[i] = EOS;
        FuPrint(WIN, font, x, y, D_WHITE, D_DARK, line);
        if (*str == EOS)
            break;
        str++;
        y += step;
    }
}

static void DrawInfoContent(enum Species species, u32 number, bool32 owned)
{
    u8 text[64];

    Panel(HEADER_H, 90, 98, 88);
    NumberText(text, number);
    Header(GetSpeciesName(species), text);

    StringAppend(StringCopy(text, owned ? GetSpeciesCategory(species) : COMPOUND_STRING("?????")), COMPOUND_STRING(" Pokémon"));
    FuPrint(WIN, GetFontIdToFit(text, FONT_NORMAL, 0, 130), 104, 21, D_WHITE, D_DARK, text);
    TypeChips(species, 104, 39, CHIP_W + 6, 0);
    FuPrint(WIN, FONT_SMALL, 104, 57, D_LABEL, D_DARK, COMPOUND_STRING("Height"));
    FuPrint(WIN, FONT_SMALL, 104, 71, D_LABEL, D_DARK, COMPOUND_STRING("Weight"));
    if (owned)
    {
        u8 *str = ConvertMonHeightToString(GetSpeciesHeight(species));
        FuPrintRight(WIN, FONT_SMALL, 192, 57, D_WHITE, D_DARK, str);
        Free(str);
        str = ConvertMonWeightToString(GetSpeciesWeight(species));
        FuPrintRight(WIN, FONT_SMALL, 192, 71, D_WHITE, D_DARK, str);
        Free(str);
    }
    else
    {
        FuPrintRight(WIN, FONT_SMALL, 192, 57, D_WHITE, D_DARK, COMPOUND_STRING("???"));
        FuPrintRight(WIN, FONT_SMALL, 192, 71, D_WHITE, D_DARK, COMPOUND_STRING("???"));
    }
    FuDrawFootprint(species, 212, 62);

    FuPx(WIN, D_LABEL, 4, 91, 232, 53);
    FuPx(WIN, D_BOX, 5, 92, 230, 51);
    if (owned)
    {
        const u8 *str = GetSpeciesPokedexDescription(species);
        u32 lines = 1;

        for (u32 i = 0; str[i] != EOS; i++)
            lines += (str[i] == CHAR_NEWLINE);
        PrintLines(str, 11, lines > 3 ? 91 : 94, lines > 3 ? 12 : 15);
    }
    else
    {
        FuPrint(WIN, FONT_NORMAL, 11, 94, D_LABEL, D_DARK, COMPOUND_STRING("Catch one to learn more about it."));
    }
}

static const u8 *EvolutionText(const struct Evolution *evo, u8 *buffer)
{
    const struct EvolutionParam *param = evo->params;

    if (evo->method == EVO_ITEM)
        return GetItemName(evo->param);
    if (evo->method == EVO_TRADE)
        return COMPOUND_STRING("Trade");
    if ((evo->method == EVO_LEVEL || evo->method == EVO_LEVEL_BATTLE_ONLY) && evo->param > 1)
    {
        u8 *end = ConvertIntToDecimalStringN(StringCopy(buffer, COMPOUND_STRING("Lv")), evo->param, STR_CONV_MODE_LEFT_ALIGN, 3);

        for (u32 i = 0; param != NULL && param[i].condition != CONDITIONS_END; i++)
        {
            if (param[i].condition == IF_TIME || param[i].condition == IF_NOT_TIME)
            {
                bool32 night = (param[i].condition == IF_TIME) == (param[i].arg1 == TIME_NIGHT);
                StringCopy(end, night ? COMPOUND_STRING(" night") : COMPOUND_STRING(" day"));
            }
        }
        return buffer;
    }
    for (u32 i = 0; param != NULL && param[i].condition != CONDITIONS_END; i++)
    {
        if (param[i].condition == IF_KNOWS_MOVE)
            return GetMoveName(param[i].arg1);
        if (param[i].condition == IF_MIN_FRIENDSHIP)
            return COMPOUND_STRING("Friendship");
        if (param[i].condition == IF_HOLD_ITEM)
            return GetItemName(param[i].arg1);
    }
    return COMPOUND_STRING("Special");
}

static void DrawEvolutions(enum Species species)
{
    struct { enum Species species; const struct Evolution *evo; } list[ARRAY_COUNT(sEvoIcons)];
    enum Species pre = GetSpeciesPreEvolution(species);
    const struct Evolution *evos;
    u32 count = 0, width;

    if (pre != SPECIES_NONE)
    {
        evos = GetSpeciesEvolutions(pre);
        for (u32 i = 0; evos != NULL && evos[i].method != EVOLUTIONS_END; i++)
        {
            if (evos[i].targetSpecies == species)
            {
                list[count].species = pre;
                list[count++].evo = &evos[i];
                break;
            }
        }
    }
    evos = GetSpeciesEvolutions(species);
    for (u32 i = 0; evos != NULL && evos[i].method != EVOLUTIONS_END && count < ARRAY_COUNT(list); i++)
    {
        bool32 known = evos[i].method == EVO_NONE || !IsSpeciesEnabled(evos[i].targetSpecies);
        for (u32 j = 0; j < count; j++)
            known |= (list[j].species == evos[i].targetSpecies);
        if (known)
            continue;
        list[count].species = evos[i].targetSpecies;
        list[count++].evo = &evos[i];
    }

    if (count == 0)
    {
        FuPrint(WIN, FONT_SMALL, 104, 124, D_LABEL, D_DARK, COMPOUND_STRING("Does not evolve"));
        return;
    }
    LoadMonIconPalettes();
    width = min(140 / count, 64);
    for (u32 i = 0; i < count; i++)
    {
        u32 mid = 98 + i * width + width / 2;
        u8 buffer[16];
        const u8 *text = EvolutionText(list[i].evo, buffer);
        u32 font = GetFontIdToFit(text, FONT_SMALL, 0, width - 2);

        if (GetSetPokedexFlag(SpeciesToNationalPokedexNum(list[i].species), FLAG_GET_SEEN))
        {
            sEvoIcons[i] = CreateMonIcon(list[i].species, SpriteCallbackDummy, mid, 117, 0, 0);
            gSprites[sEvoIcons[i]].oam.priority = 0;
        }
        else
        {
            FuPrint(WIN, FONT_NORMAL, mid - 3, 114, D_LABEL, D_DARK, COMPOUND_STRING("?"));
        }
        FuPrint(WIN, font, mid - (s32)GetStringWidth(font, text, 0) / 2, 131, D_WHITE, D_DARK, text);
    }
}

static void DrawStatsContent(enum Species species)
{
    static const u8 *const sNames[] =
    {
        COMPOUND_STRING("HP"), COMPOUND_STRING("Attack"), COMPOUND_STRING("Defense"),
        COMPOUND_STRING("Sp. Atk"), COMPOUND_STRING("Sp. Def"), COMPOUND_STRING("Speed"),
    };
    const struct SpeciesInfo *info = &gSpeciesInfo[species];
    const u8 stats[] = {info->baseHP, info->baseAttack, info->baseDefense, info->baseSpAttack, info->baseSpDefense, info->baseSpeed};
    enum Ability shown[NUM_ABILITY_SLOTS];
    u32 count = 0, total = 0;
    u8 text[8];

    Panel(HEADER_H, TABS_Y, 98, 82);
    Header(GetSpeciesName(species), NULL);
    if (GetSpeciesType(species, 0) == GetSpeciesType(species, 1))
        TypeChips(species, 236 - CHIP_W, 2, 0, 0);
    else
        TypeChips(species, 236 - 2 * CHIP_W - 3, 2, CHIP_W + 3, 0);

    for (u32 i = 0; i < ARRAY_COUNT(stats); i++)
    {
        u32 y = 19 + i * 13;

        total += stats[i];
        FuPrint(WIN, FONT_SMALL, 104, y, D_LABEL, D_DARK, sNames[i]);
        ConvertIntToDecimalStringN(text, stats[i], STR_CONV_MODE_LEFT_ALIGN, 3);
        FuPrintRight(WIN, FONT_SMALL, 164, y, D_WHITE, D_DARK, text);
        FuPx(WIN, D_DARK, 168, y + 4, 66, 7);
        FuPx(WIN, B_TRACK, 169, y + 5, 64, 5);
        FuPx(WIN, sBarColor[i], 169, y + 5, max(1, min(64, stats[i] * 64 / 200)), 5);
    }
    PutWindowRectTilemapOverridePalette(WIN, 21, 2, 9, 11, 1);

    FuPrint(WIN, FONT_SMALL, 8, 89, D_LINE, D_DARK, COMPOUND_STRING("Total"));
    ConvertIntToDecimalStringN(text, total, STR_CONV_MODE_LEFT_ALIGN, 4);
    FuPrint(WIN, FONT_SMALL, 38, 89, D_WHITE, D_DARK, text);
    for (u32 i = 0; i < NUM_ABILITY_SLOTS; i++)
    {
        enum Ability ability = GetSpeciesAbility(species, i);
        bool32 dupe = (ability == ABILITY_NONE);

        for (u32 j = 0; j < count; j++)
            dupe |= (shown[j] == ability);
        if (dupe)
            continue;
        shown[count] = ability;
        FuPrint(WIN, GetFontIdToFit(gAbilitiesInfo[ability].name, FONT_SMALL, 0, 76), 8, 104 + count * 13, D_WHITE, D_DARK, gAbilitiesInfo[ability].name);
        count++;
    }
    DrawEvolutions(species);
}

static void DrawContent(enum Species species, u32 number, bool32 owned)
{
    RemoveEvoIcons();
    Stripes(0, HEADER_H, 30, DISPLAY_HEIGHT - HEADER_H);
    PutWindowTilemap(WIN);
    if (sContent == FU_DEX_TAB_STATS)
        DrawStatsContent(species);
    else
        DrawInfoContent(species, number, owned);
    DrawTabs(owned);
}

void FuDex_DrawInfoScreen(enum Species species, u32 number, bool32 owned)
{
    if (sTab >= FU_DEX_TAB_SCREENS)
        sTab = FU_DEX_TAB_SCREENS + min(sPokedexView->selectedScreen, SCREEN_COUNT - 1);
    LoadDexPalettes();
    DrawContent(species, number, owned);
    CopyWindowToVram(WIN, COPYWIN_FULL);
}

bool32 FuDex_HandleTabs(enum Species species, u32 number, bool32 owned)
{
    bool32 lr = (gSaveBlock2Ptr->optionsButtonMode == OPTIONS_BUTTON_MODE_LR);
    u32 tab = sTab;

    if ((JOY_NEW(DPAD_LEFT) || (lr && JOY_NEW(L_BUTTON))) && tab > 0)
        tab--;
    else if ((JOY_NEW(DPAD_RIGHT) || (lr && JOY_NEW(R_BUTTON))) && tab < FU_DEX_TAB_COUNT - 1)
        tab++;
    else
        return FALSE;

    PlaySE(SE_DEX_PAGE);
    sTab = tab;
    if (tab < FU_DEX_TAB_SCREENS && tab != sContent)
    {
        sContent = tab;
        DrawContent(species, number, owned);
        CopyWindowToVram(WIN, COPYWIN_FULL);
    }
    else
    {
        DrawTabs(owned);
        CopyWindowToVram(WIN, COPYWIN_GFX);
    }
    return TRUE;
}

// Net gevangen, in het gevecht: dezelfde infopagina, met een melding op de plek van de tabbladen.
void FuDex_DrawCaughtMon(enum Species species, u32 number)
{
    const u8 *text = COMPOUND_STRING("Added to the Pokédex!");

    LoadDexPalettes();
    Stripes(0, HEADER_H, 30, DISPLAY_HEIGHT - HEADER_H);
    DrawInfoContent(species, number, TRUE);
    FuPx(WIN, D_RED, 0, TABS_Y, DISPLAY_WIDTH, DISPLAY_HEIGHT - TABS_Y);
    FuPx(WIN, D_LINE, 0, TABS_Y, DISPLAY_WIDTH, 1);
    FuPrint(WIN, FONT_SMALL, (DISPLAY_WIDTH - GetStringWidth(FONT_SMALL, text, 0)) / 2, TABS_Y + 1, D_WHITE, D_DARK, text);
    PutWindowTilemap(WIN);
    CopyWindowToVram(WIN, COPYWIN_FULL);
}

// ---------- Area, Cry, Size en Colors ----------

static void DrawSubScreen(enum Species species, u32 number, bool32 owned, u32 screen)
{
    u8 text[12];

    sTab = FU_DEX_TAB_SCREENS + screen;
    LoadDexPalettes();
    Stripes(0, HEADER_H, 30, DISPLAY_HEIGHT - HEADER_H);
    NumberText(text, number);
    Header(GetSpeciesName(species), text);
    DrawTabs(owned);
    PutWindowTilemap(WIN);
}

static void PrintCentered(u32 font, u32 mid, u32 y, u32 color, const u8 *str)
{
    FuPrint(WIN, font, mid - GetStringWidth(font, str, 0) / 2, y, color, D_DARK, str);
}

void FuDex_DrawCryScreen(enum Species species, u32 number, bool32 owned)
{
    DrawSubScreen(species, number, owned, CRY_SCREEN);
    Panel(HEADER_H, 92, 98, 88);
    FuPrint(WIN, FONT_SMALL, 102, 70, D_LABEL, D_DARK, COMPOUND_STRING("A: Play"));
    FuPx(WIN, D_LINE, 0, 93, DISPLAY_WIDTH, 1);
    FuPx(WIN, 0, 0, 94, DISPLAY_WIDTH, TABS_Y - 94); // hier schijnt de golf (BG0) doorheen
}

void FuDex_DrawSizeScreen(enum Species species, u32 number, bool32 owned)
{
    u8 text[40];

    DrawSubScreen(species, number, owned, SIZE_SCREEN);
    FuPx(WIN, D_PANEL, 0, 92, DISPLAY_WIDTH, 24);
    FuPx(WIN, D_RED, 0, 92, DISPLAY_WIDTH, 1);
    StringAppend(StringCopy(text, COMPOUND_STRING("Size compared to ")), gSaveBlock2Ptr->playerName);
    PrintCentered(FONT_NORMAL, 120, 122, D_WHITE, text);
}

void FuDex_DrawColorsScreen(enum Species species, u32 number, bool32 owned, const struct FuDexColors *colors)
{
    u32 x = 120 - colors->count * 7;

    DrawSubScreen(species, number, owned, COLORS_SCREEN);
    FuPx(WIN, D_LABEL, 83, 21, 74, 70);
    FuPx(WIN, D_BOX, 84, 22, 72, 68);
    if (colors->slot > 0)
        FuPrint(WIN, FONT_NORMAL, 66, 48, D_WHITE, D_DARK, COMPOUND_STRING("{LEFT_ARROW}"));
    if (colors->slot + 1 < colors->count)
        FuPrint(WIN, FONT_NORMAL, 166, 48, D_WHITE, D_DARK, COMPOUND_STRING("{RIGHT_ARROW}"));
    if (colors->up)
        FuPrint(WIN, FONT_NORMAL, 190, 32, D_LABEL, D_DARK, COMPOUND_STRING("{UP_ARROW}"));
    if (colors->up || colors->down)
        PrintCentered(FONT_SMALL, 194, 48, D_LABEL, COMPOUND_STRING("Form"));
    if (colors->down)
        FuPrint(WIN, FONT_NORMAL, 190, 62, D_LABEL, D_DARK, COMPOUND_STRING("{DOWN_ARROW}"));

    // een vakje per kleur: leeg = nog niet gezien, licht = gezien, balletje = gevangen
    for (u32 i = 0; i < colors->count; i++, x += 14)
    {
        if (colors->caught & (1 << i))
        {
            for (u32 b = 0; b < 100; b++)
                if (sBall[b / 10][b % 10])
                    FuPx(WIN, sBall[b / 10][b % 10], x + 2 + b % 10, 96 + b / 10, 1, 1);
        }
        else
        {
            FuPx(WIN, D_LABEL, x + 3, 97, 8, 8);
            if (!(colors->seen & (1 << i)))
                FuPx(WIN, D_BOX, x + 4, 98, 6, 6);
        }
        if (i == colors->slot)
            FuPx(WIN, D_WHITE, x + 2, 108, 10, 1);
    }
    PrintCentered(FONT_NORMAL, 120, 111, D_WHITE, colors->name);
    PrintCentered(GetFontIdToFit(colors->line, FONT_SMALL, 0, 232), 120, 128, D_LABEL, colors->line);
    CopyWindowToVram(WIN, COPYWIN_FULL);
}

// Op de kaart is BG2 voor de gloed; kop en tabbladen gaan daarom met palet 14 naar BG1.
void FuDex_DrawAreaBars(enum Species species, bool32 unknown)
{
    u16 *map = GetBgTilemapBuffer(1);
    u32 stride = gWindows[WIN].window.width;
    u16 saved[2 * 16];

    CpuCopy16(&gPlttBufferUnfaded[BG_PLTT_ID(0)], saved, sizeof(saved));
    LoadDexPalettes();
    CpuCopy16(&gPlttBufferUnfaded[BG_PLTT_ID(0)], &gPlttBufferUnfaded[BG_PLTT_ID(14)], PLTT_SIZE_4BPP);
    CpuFill16(0, &gPlttBufferFaded[BG_PLTT_ID(14)], PLTT_SIZE_4BPP);
    LoadPalette(saved, BG_PLTT_ID(0), sizeof(saved));

    sTab = FU_DEX_TAB_SCREENS + AREA_SCREEN;
    FillWindowPixelBuffer(WIN, PIXEL_FILL(0));
    Header(GetSpeciesName(species), unknown ? COMPOUND_STRING("Area unknown") : NULL);
    DrawTabs(GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT));
    LoadBgTiles(1, gWindows[WIN].tileData, stride * 20 * TILE_SIZE_4BPP, 1);
    for (u32 i = 0; i < 32 * 20; i++)
        map[i] = (i % 32 < stride) ? (14 << 12) | (1 + i / 32 * stride + i % 32) : 0;
    CopyBgTilemapBufferToVram(1);
    ShowBg(1);
}

// De meter en de golf van het Cry-scherm in de kleuren van de Pokédex.
void FuDex_LoadCryPalettes(void)
{
    static const u8 sWave[2][3] = {{208, 64, 64}, {255, 220, 220}};
    u16 pal[16] = {0};

    pal[1] = FuMix(sBox, 256, FALSE);
    pal[2] = FuMix(sNavy, 256, FALSE);
    for (u32 i = 0; i < 8; i++)
    {
        u8 c[3];
        for (u32 j = 0; j < 3; j++)
            c[j] = (sWave[0][j] * (7 - i) + sWave[1][j] * i) / 7;
        pal[8 + i] = FuMix(c, 256, FALSE);
    }
    LoadPalette(pal, BG_PLTT_ID(8), PLTT_SIZE_4BPP);

    // donkere wijzerplaat met lichte lijnen: de grijstinten omgekeerd
    for (u32 i = 2; i < 16; i++)
    {
        u8 c[3];
        for (u32 j = 0; j < 3; j++)
            c[j] = (sLabel[j] * (15 - i) + sBox[j] * (i - 2)) / 13;
        pal[i] = FuMix(c, 256, FALSE);
    }
    pal[1] = pal[4] = FuMix(sRed, 256, FALSE);
    pal[10] = FuMix(sNavy, 256, FALSE); // het vlak om de wijzerplaat
    LoadPalette(pal, BG_PLTT_ID(9), PLTT_SIZE_4BPP);

    // de letters VU zijn kleur 0 (doorzichtig, dus zwart): lichte kleur geven
    for (u32 i = 0; i < 10 * 8 * TILE_SIZE_4BPP; i++)
    {
        u8 *px = &gWindows[WIN_VU_METER].tileData[i];
        if (!(*px & 0x0F))
            *px |= 2;
        if (!(*px & 0xF0))
            *px |= 2 << 4;
    }
}
