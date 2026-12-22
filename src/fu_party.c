#include "global.h"
#include "battle.h"
#include "battle_interface.h"
#include "bg.h"
#include "decompress.h"
#include "fu_party.h"
#include "fu_ui.h"
#include "item.h"
#include "item_icon.h"
#include "international_string_util.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "palette.h"
#include "pokemon.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "text.h"
#include "window.h"
#include "constants/rgb.h"

// Fully Ungrounded: Team 2. Eén venster over het hele beeld (BG0, palet 0): links zes schuine balken,
// rechts de gekozen Pokémon in het groot. BG2 is voor keuzevakjes en meldingen.

enum { C_NAVY = 1, C_STRIPE, C_WHITE, C_DARK, C_LABEL, C_GREEN, C_CELL, C_RIM, C_SHADE, C_HP_GREEN, C_HP_YELLOW, C_HP_RED, C_FAINT, C_PARTNER, C_GOLD };

#define WIN 0
#define C_TYPE 10       // alleen in palet 1, de twee tegelrijen met de typeblokjes
#define SLOT_Y(i) (20 + (i) * 23)
#define SLOT_H 21
#define SLOT_W 108
#define SLOT_W_SELECTED 116
#define HP_X 37
#define HP_W 42
#define RIGHT 15        // eerste tegel van het rechterdeel
#define DETAIL_HP_X 123
#define DETAIL_HP_W 66
#define CONFIRM_X 184

#define TAG_PIC 0x2F40
#define TAG_ITEM 0x2F41
#define PIC_BUFFER (MON_PIC_SIZE * MAX_MON_PIC_FRAMES)
#define ITEM_BUFFER 0x200

static const u8 sNavy[3] = {32, 36, 56};
static const u8 sStripe[3] = {38, 43, 67};
static const u8 sLabel[3] = {168, 176, 208};
static const u8 sGreen[3] = {56, 144, 88};
static const u8 sCell[3] = {24, 27, 43};
static const u8 sRim[3] = {72, 80, 112};
static const u8 sHpGreen[3] = {88, 208, 112};
static const u8 sHpYellow[3] = {240, 200, 64};
static const u8 sHpRed[3] = {240, 96, 80};
static const u8 sFaint[3] = {72, 32, 48};
static const u8 sPartner[3] = {32, 56, 104};
static const u8 sGold[3] = {240, 184, 64};

static const struct OamData sOam_Pic = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
static const struct OamData sOam_Item = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};

EWRAM_DATA struct FuPartySlot gFuParty[PARTY_SIZE] = {0};
static EWRAM_DATA u8 *sBuffer = NULL; // grote sprite, daarna het itemicoon
static EWRAM_DATA u8 sPicSprite = 0;
static EWRAM_DATA u8 sItemSprite = 0;
static EWRAM_DATA u8 sShown = 0;      // plek waarvan rechts de gegevens staan
static EWRAM_DATA bool8 sPicDirty = FALSE;
static EWRAM_DATA bool8 sCopy = FALSE;
static EWRAM_DATA bool8 sHasConfirm = FALSE;

void FuParty_LoadGraphics(void)
{
    u16 pal[16] = {0};

    memset(gFuParty, 0, sizeof(gFuParty));
    sShown = PARTY_SIZE;
    sPicDirty = FALSE;
    sHasConfirm = FALSE;
    pal[C_NAVY] = FuMix(sNavy, 256, FALSE);
    pal[C_STRIPE] = FuMix(sStripe, 256, FALSE);
    pal[C_WHITE] = RGB_WHITE;
    pal[C_DARK] = RGB2(1, 1, 3);
    pal[C_LABEL] = FuMix(sLabel, 256, FALSE);
    pal[C_GREEN] = FuMix(sGreen, 256, FALSE);
    pal[C_CELL] = FuMix(sCell, 256, FALSE);
    pal[C_RIM] = FuMix(sRim, 256, FALSE);
    pal[C_SHADE] = FuMix(sGreen, 90, FALSE);
    LoadPalette(pal, BG_PLTT_ID(1), PLTT_SIZE_4BPP);
    pal[C_HP_GREEN] = FuMix(sHpGreen, 256, FALSE);
    pal[C_HP_YELLOW] = FuMix(sHpYellow, 256, FALSE);
    pal[C_HP_RED] = FuMix(sHpRed, 256, FALSE);
    pal[C_FAINT] = FuMix(sFaint, 256, FALSE);
    pal[C_PARTNER] = FuMix(sPartner, 256, FALSE);
    pal[C_GOLD] = FuMix(sGold, 256, FALSE);
    LoadPalette(pal, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
    FuLoadMenuFrame(2, 1, 13, 14, pal[C_HP_GREEN]);
    LoadPalette(&gPlttBufferUnfaded[BG_PLTT_ID(14)], BG_PLTT_ID(15), PLTT_SIZE_4BPP);
}

void FuParty_CreateSprites(void)
{
    struct SpriteTemplate template = gDummySpriteTemplate;

    if (sBuffer == NULL)
        sBuffer = AllocZeroed(PIC_BUFFER + ITEM_BUFFER);
    template.oam = &sOam_Pic;
    sPicSprite = CreateSprite(&template, 182, 56, 20);
    gSprites[sPicSprite].oam.tileNum = AllocSpriteTiles(MON_PIC_SIZE / TILE_SIZE_4BPP);
    gSprites[sPicSprite].oam.paletteNum = AllocSpritePalette(TAG_PIC);
    gSprites[sPicSprite].invisible = TRUE;
    template.oam = &sOam_Item;
    sItemSprite = CreateSprite(&template, 119 + 16, 136 + 16, 20);
    gSprites[sItemSprite].oam.tileNum = AllocSpriteTiles(ITEM_BUFFER / TILE_SIZE_4BPP);
    gSprites[sItemSprite].oam.paletteNum = AllocSpritePalette(TAG_ITEM);
    gSprites[sItemSprite].invisible = TRUE;
}

void FuParty_Free(void)
{
    TRY_FREE_AND_SET_NULL(sBuffer);
}

// ---------- tekenen ----------

void FuParty_DrawFrame(void)
{
    FuStripes(WIN, C_NAVY, C_STRIPE, 0, FU_HEADER_H, 30, DISPLAY_HEIGHT - FU_HEADER_H);
    FuHeader(WIN, C_GREEN, C_GREEN, C_WHITE, C_DARK, COMPOUND_STRING("Pokémon"));
    for (u32 y = 0; y < 74; y++)
    {
        u32 x = 132 - y * 10 / 61;

        FuPx(WIN, C_CELL, x, FU_HEADER_H + y, DISPLAY_WIDTH - x, 1);
        FuPx(WIN, C_GREEN, x, FU_HEADER_H + y, 1, 1);
    }
    FuPx(WIN, C_GREEN, 120, FU_HEADER_H + 74, DISPLAY_WIDTH - 120, 1);
    PutWindowTilemap(WIN);
    PutWindowRectTilemapOverridePalette(WIN, RIGHT, 15, 30 - RIGHT, 2, 1);
    ScheduleBgCopyTilemapToVram(0);
    sCopy = TRUE;
}

// korte vraag rechts in de kop
void FuParty_SetMessage(const u8 *str)
{
    u32 right = sHasConfirm ? CONFIRM_X - 6 : 234, left = 86;
    u8 line[80];
    u32 n;

    for (n = 0; n < sizeof(line) - 1 && str[n] != EOS; n++)
        line[n] = str[n] == CHAR_NEWLINE ? CHAR_SPACE : str[n];
    line[n] = EOS;
    FuPx(WIN, C_DARK, left, 0, right - left + 1, FU_HEADER_H - 1);
    FuPrintRight(WIN, GetFontIdToFit(line, FONT_SMALL, 0, right - left), right, 1, C_LABEL, C_DARK, line);
    sCopy = TRUE;
}

void FuParty_DrawConfirm(bool32 selected)
{
    sHasConfirm = TRUE;
    FuPx(WIN, C_DARK, CONFIRM_X, 0, DISPLAY_WIDTH - CONFIRM_X, FU_HEADER_H - 1);
    FuPx(WIN, selected ? C_WHITE : C_RIM, CONFIRM_X, 1, 53, 15);
    FuPx(WIN, selected ? C_GREEN : C_CELL, CONFIRM_X + 1, 2, 51, 13);
    FuPrint(WIN, FONT_SMALL, CONFIRM_X + 1 + GetStringCenterAlignXOffset(FONT_SMALL, gMenuText_Confirm, 51), 1, C_WHITE, selected ? C_SHADE : C_DARK, gMenuText_Confirm);
    sCopy = TRUE;
}

static void DrawHpBar(struct FuPartySlot *mon, u32 x, u32 y, u32 w, u32 h)
{
    u32 filled = GetScaledHPFraction(mon->hp, mon->maxHp, w), color = C_HP_GREEN;

    switch (GetHPBarLevel(mon->hp, mon->maxHp))
    {
    case HP_BAR_YELLOW:
        color = C_HP_YELLOW;
        break;
    case HP_BAR_RED:
        color = C_HP_RED;
        break;
    }
    FuPx(WIN, C_DARK, x - 1, y - 1, w + 2, h + 2);
    if (filled != 0)
        FuPx(WIN, color, x, y, filled, h);
}

static u32 SlotColor(struct FuPartySlot *mon)
{
    if (mon->isSelected)
        return C_GREEN;
    if (!mon->isEgg && mon->hp == 0)
        return C_FAINT;
    return mon->isPartner ? C_PARTNER : C_CELL;
}

static void AddGender(u32 font, s32 x, s32 y, struct FuPartySlot *mon, bool32 onGreen)
{
    u32 shadow = onGreen ? C_SHADE : C_DARK;

    if (mon->isEgg)
        return;
    if (mon->gender == MON_MALE)
        FuPrint(WIN, font, x, y, onGreen ? C_WHITE : C_LABEL, shadow, gText_MaleSymbol);
    else if (mon->gender == MON_FEMALE)
        FuPrint(WIN, font, x, y, onGreen ? C_WHITE : C_HP_RED, shadow, gText_FemaleSymbol);
}

void FuParty_DrawSlot(u32 slot)
{
    struct FuPartySlot *mon = &gFuParty[slot];
    u32 y = SLOT_Y(slot), w = mon->isSelected ? SLOT_W_SELECTED : SLOT_W;
    u32 fill = SlotColor(mon), edge = mon->isSelected ? C_WHITE : C_RIM, font, nameY, shadow;

    FuStripes(WIN, C_NAVY, C_STRIPE, 0, y, RIGHT, SLOT_H);
    sCopy = TRUE;
    if (mon->species == SPECIES_NONE)
        return;
    if (mon->isOrigin)
        edge = C_GOLD;
    for (u32 r = 0; r < SLOT_H; r++)
    {
        FuPx(WIN, edge, 0, y + r, w - r / 2, 1);
        if (r != 0 && r != SLOT_H - 1)
            FuPx(WIN, fill, 0, y + r, w - r / 2 - (mon->isOrigin ? 2 : 1), 1);
    }

    shadow = mon->isSelected ? C_SHADE : C_DARK;
    nameY = mon->isEgg && mon->desc == NULL ? y + 4 : (mon->desc != NULL ? y - 1 : y);
    font = GetFontIdToFit(mon->name, FONT_SMALL, 0, 56);
    FuPrint(WIN, font, 36, nameY, C_WHITE, shadow, mon->name);
    AddGender(FONT_SMALL, 37 + GetStringWidth(font, mon->name, 0), nameY, mon, mon->isSelected);
    if (mon->desc != NULL)
        FuPrint(WIN, FONT_SMALL, 36, y + 8, mon->isSelected ? C_WHITE : C_LABEL, shadow, mon->desc);
    else if (!mon->isEgg)
        DrawHpBar(mon, HP_X, y + 16, HP_W, 2);
}

static void DrawDetailHp(struct FuPartySlot *mon)
{
    u8 text[12];
    u8 *end;

    FuStripes(WIN, C_NAVY, C_STRIPE, 24, 106, 6, 10);
    DrawHpBar(mon, DETAIL_HP_X, 109, DETAIL_HP_W, 4);
    end = ConvertIntToDecimalStringN(text, mon->hp, STR_CONV_MODE_LEFT_ALIGN, 3);
    *end++ = CHAR_SLASH;
    ConvertIntToDecimalStringN(end, mon->maxHp, STR_CONV_MODE_LEFT_ALIGN, 3);
    FuPrintRight(WIN, FONT_SMALL, 235, 103, C_WHITE, C_DARK, text);
}

void FuParty_DrawHp(u32 slot)
{
    struct FuPartySlot *mon = &gFuParty[slot];

    if (mon->desc == NULL && !mon->isEgg)
        DrawHpBar(mon, HP_X, SLOT_Y(slot) + 16, HP_W, 2);
    if (sShown == slot && !mon->isEgg)
        DrawDetailHp(mon);
    sCopy = TRUE;
}

// rechterhelft: naam, level, HP, types en item van deze plek
void FuParty_ShowDetail(u32 slot)
{
    struct FuPartySlot *mon = &gFuParty[slot];
    u8 text[8];
    u32 font;

    sShown = slot;
    sPicDirty = TRUE;
    sCopy = TRUE;
    gSprites[sPicSprite].invisible = TRUE;
    gSprites[sItemSprite].invisible = TRUE;
    FuStripes(WIN, C_NAVY, C_STRIPE, RIGHT, FU_HEADER_H + 75, 30 - RIGHT, DISPLAY_HEIGHT - FU_HEADER_H - 75);
    if (mon->species == SPECIES_NONE)
        return;

    font = GetFontIdToFit(mon->name, FONT_NORMAL, 0, 72);
    FuPrint(WIN, font, 122, 93, C_WHITE, C_DARK, mon->name);
    if (mon->isEgg)
        return;
    AddGender(FONT_NORMAL, 123 + GetStringWidth(font, mon->name, 0), 93, mon, FALSE);
    StringCopy(text, COMPOUND_STRING("Lv"));
    ConvertIntToDecimalStringN(text + 2, mon->level, STR_CONV_MODE_LEFT_ALIGN, 3);
    FuPrintRight(WIN, FONT_SMALL, 235, 93, C_WHITE, C_DARK, text);
    DrawDetailHp(mon);

    for (u32 i = 0; i < 2; i++)
    {
        enum Type type = GetSpeciesType(mon->species, i);

        if (i == 1 && type == GetSpeciesType(mon->species, 0))
            break;
        FuTypeChip(WIN, type, 122 + i * 59, 120, 1, C_TYPE + i * 3, C_WHITE, C_DARK);
        FuRim(WIN, 122 + i * 59, 120, FU_CHIP_W, 14, C_RIM);
    }
    if (mon->item != ITEM_NONE)
    {
        const u8 *name = GetItemName(mon->item);
        FuPrint(WIN, GetFontIdToFit(name, FONT_SMALL, 0, 90), 146, 141, C_LABEL, C_DARK, name);
    }
}

// ---------- grote sprite en itemicoon ----------

void FuParty_LoadPics(void)
{
    struct FuPartySlot *mon = &gFuParty[sShown];

    sPicDirty = FALSE;
    if (sShown >= PARTY_SIZE || mon->species == SPECIES_NONE || sBuffer == NULL)
        return;
    LoadSpecialPokePicIsEgg(sBuffer, mon->species, mon->personality, TRUE, mon->isEgg);
    LoadPalette(GetMonSpritePalFromSpeciesAndPersonalityIsEgg(mon->species, mon->isShiny, mon->personality, mon->isEgg), OBJ_PLTT_ID(gSprites[sPicSprite].oam.paletteNum), PLTT_SIZE_4BPP);
    RequestSpriteCopy(sBuffer, (u8 *)OBJ_VRAM0 + gSprites[sPicSprite].oam.tileNum * TILE_SIZE_4BPP, MON_PIC_SIZE);
    gSprites[sPicSprite].invisible = FALSE;
    if (mon->item != ITEM_NONE && !mon->isEgg)
    {
        u8 *icon = Alloc(ITEM_BUFFER);

        if (icon == NULL)
            return;
        DecompressDataWithHeaderWram(GetItemIconPic(mon->item), icon);
        CopyItemIconPicTo4x4Buffer(icon, sBuffer + PIC_BUFFER);
        Free(icon);
        LoadPalette(GetItemIconPalette(mon->item), OBJ_PLTT_ID(gSprites[sItemSprite].oam.paletteNum), PLTT_SIZE_4BPP);
        RequestSpriteCopy(sBuffer + PIC_BUFFER, (u8 *)OBJ_VRAM0 + gSprites[sItemSprite].oam.tileNum * TILE_SIZE_4BPP, ITEM_BUFFER);
        gSprites[sItemSprite].invisible = FALSE;
    }
}

// elk frame: één keer kopiëren wat er getekend is; de grote sprite pas in het frame daarna
void FuParty_Frame(void)
{
    if (sCopy)
    {
        sCopy = FALSE;
        CopyWindowToVram(WIN, COPYWIN_GFX);
    }
    else if (sPicDirty && !gPaletteFade.active)
    {
        FuParty_LoadPics();
    }
}
