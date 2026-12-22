#include "global.h"
#include "naming_screen.h"
#include "battle.h"
#include "bg.h"
#include "data.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "fu_item_screen.h"
#include "fu_ui.h"
#include "gpu_regs.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "overworld.h"
#include "palette.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "pokemon_storage_system.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "walda_phrase.h"
#include "window.h"
#include "constants/event_objects.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// Fully Ungrounded: namen invoeren op één scherm. Letters, cijfers en tekens staan bij elkaar, dus er is
// geen paginawissel. Select = hoofd- of kleine letters, B = wissen, Start = klaar, L/R = door de naam lopen.
// De naam die je krijgt als je niets invult staat er in grijs.

#define WIN FU_ITEM_WIN
#define COLS 10
#define KEY_ROWS 5
#define ROW_BUTTONS KEY_ROWS
#define KEY_X(col) (6 + (col) * 23)
#define KEY_Y(row) (56 + (row) * 16)
#define KEY_W 21
#define KEY_H 14
#define BUTTON_X(i) (3 + (i) * 59)
#define BUTTON_Y 140
#define BUTTON_W 57
#define BUTTON_H 15
#define SLOT_X(i) (52 + (i) * 12)
#define SLOT_Y 26
#define SLOT_W 11
#define SLOT_H 20
#define ICON_X 26
#define MAX_CHARS 15
#define C_BLUE C_TYPE

enum { BUTTON_CASE, BUTTON_SPACE, BUTTON_DELETE, BUTTON_DONE, BUTTON_COUNT };

enum { ICON_PLAYER, ICON_BOX, ICON_MON, ICON_WALDA, ICON_CODE, ICON_RIVAL };

enum { DRAW_ENTRY = 1 << 0, DRAW_KEYS = 1 << 1, DRAW_BUTTONS = 1 << 2, DRAW_ALL = 7 };

enum { PALTAG_PC, PALTAG_RIVAL = 255 };
#define GFXTAG_RIVAL 255

struct NamingScreenTemplate
{
    u8 maxChars;
    u8 icon;
    bool8 startFilled; // begin met de tekst die er al was
    u8 accent[3];
    const u8 *title;
};

static EWRAM_DATA struct
{
    const struct NamingScreenTemplate *template;
    u8 *destBuffer;
    MainCallback returnCallback;
    u32 monPersonality;
    u16 monSpecies; // of het geslacht van de speler
    u16 monGender;
    u16 repeatDelay;
    u8 templateNum;
    u8 text[MAX_CHARS + 1];
    u8 fallback[MAX_CHARS + 1]; // wat het wordt als je niets invult
    u8 len;
    u8 caret;
    u8 col;
    u8 row;
    bool8 upper;
    bool8 autoCase; // hoofdletter vooraan een woord, daarna vanzelf klein
    bool8 touched;
} *sNaming = NULL;

static const u8 sPCIconOff_Gfx[] = INCGFX_U8("graphics/naming_screen/pc_icon_off.png", ".4bpp");
static const u8 sPCIconOn_Gfx[] = INCGFX_U8("graphics/naming_screen/pc_icon_on.png", ".4bpp");
static const u16 sPCIcon_Pal[] = INCGFX_U16("graphics/naming_screen/menu.pal", ".gbapal");
static const u16 sRival_Gfx[] = INCGFX_U16("graphics/naming_screen/rival.png", ".4bpp");
static const u16 sRival_Pal[] = INCGFX_U16("graphics/naming_screen/rival.pal", ".gbapal");

static const u8 sKeys[2][KEY_ROWS][COLS] =
{
    {
        __("abcdefghij"),
        __("klmnopqrst"),
        __("uvwxyzé.,-"),
        __("0123456789"),
        __("!?♂♀/…'‘“”"),
    },
    {
        __("ABCDEFGHIJ"),
        __("KLMNOPQRST"),
        __("UVWXYZÉ.,-"),
        __("0123456789"),
        __("!?♂♀/…'‘“”"),
    },
};

static const struct NamingScreenTemplate sTemplates[] =
{
    [NAMING_SCREEN_PLAYER]     = {PLAYER_NAME_LENGTH, ICON_PLAYER, FALSE, {72, 128, 216}, COMPOUND_STRING("Your name")},
    [NAMING_SCREEN_BOX]        = {BOX_NAME_LENGTH, ICON_BOX, FALSE, {48, 152, 152}, COMPOUND_STRING("Box name")},
    [NAMING_SCREEN_CAUGHT_MON] = {POKEMON_NAME_LENGTH, ICON_MON, FALSE, {0}, COMPOUND_STRING("Nickname")},
    [NAMING_SCREEN_NICKNAME]   = {POKEMON_NAME_LENGTH, ICON_MON, FALSE, {0}, COMPOUND_STRING("Nickname")},
    [NAMING_SCREEN_WALDA]      = {WALDA_PHRASE_LENGTH, ICON_WALDA, TRUE, {136, 88, 200}, COMPOUND_STRING("Tell him the words")},
    [NAMING_SCREEN_CODE]       = {CODE_NAME_LENGTH, ICON_CODE, FALSE, {136, 88, 200}, COMPOUND_STRING("Enter code")},
    [NAMING_SCREEN_RIVAL]      = {PLAYER_NAME_LENGTH, ICON_RIVAL, FALSE, {216, 80, 64}, COMPOUND_STRING("Rival's name")},
};

STATIC_ASSERT(POKEMON_NAME_LENGTH <= MAX_CHARS && WALDA_PHRASE_LENGTH <= MAX_CHARS && CODE_NAME_LENGTH <= MAX_CHARS, NamingScreenMaxChars);

static const struct BgTemplate sBgTemplates[] =
{
    {.bg = 0, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 2, .baseTile = 0},
};

static const struct WindowTemplate sWindowTemplates[] =
{
    [WIN] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 20, .paletteNum = 0, .baseBlock = 1},
    DUMMY_WIN_TEMPLATE
};

static void CB2_InitNamingScreen(void);

void DoNamingScreen(u8 templateNum, u8 *destBuffer, u16 monSpeciesOrPlayerGender, u16 monGender, u32 monPersonality, MainCallback returnCallback)
{
    sNaming = AllocZeroed(sizeof(*sNaming));
    if (sNaming == NULL)
    {
        SetMainCallback2(returnCallback);
        return;
    }
    sNaming->template = &sTemplates[templateNum];
    sNaming->templateNum = templateNum;
    sNaming->destBuffer = destBuffer;
    sNaming->monSpecies = monSpeciesOrPlayerGender;
    sNaming->monGender = monGender;
    sNaming->monPersonality = monPersonality;
    sNaming->returnCallback = returnCallback;
    if (templateNum == NAMING_SCREEN_PLAYER)
        StartTimer1();
    SetMainCallback2(CB2_InitNamingScreen);
}

// ---------- tekenen ----------

static void PrintChar(u32 centerX, u32 y, u32 color, u8 c)
{
    u8 str[2] = {c, EOS};

    FuPrint(WIN, FONT_NORMAL, centerX - GetStringWidth(FONT_NORMAL, str, 0) / 2, y, color, C_DARK, str);
}

static void DrawEntry(void)
{
    u32 max = sNaming->template->maxChars;

    FuHeader(WIN, C_ACCENT, C_LINE, C_WHITE, C_DARK, sNaming->template->title);
    if (sNaming->len != 0)
        FuPrintRight(WIN, FONT_SMALL, 236, 1, C_LABEL, C_DARK, COMPOUND_STRING("L/R: Move cursor"));
    FuStripes(WIN, C_NAVY, C_STRIPE, 0, FU_HEADER_H, 30, KEY_Y(0) - FU_HEADER_H);
    for (u32 i = 0, ended = FALSE; i < max; i++)
    {
        bool32 active = i == sNaming->caret;
        u8 c = CHAR_SPACE;

        FuPx(WIN, active ? C_ACTIVE : C_DARK, SLOT_X(i), SLOT_Y, SLOT_W, SLOT_H);
        FuPx(WIN, active ? C_WHITE : C_LINE, SLOT_X(i), SLOT_Y + SLOT_H - 2, SLOT_W, 2);
        if (sNaming->len != 0)
        {
            if (i < sNaming->len)
                c = sNaming->text[i];
        }
        else if (!ended)
        {
            c = sNaming->fallback[i];
            ended = c == EOS;
        }
        if (c != CHAR_SPACE && c != EOS)
            PrintChar(SLOT_X(i) + SLOT_W / 2 + 1, SLOT_Y + 2, sNaming->len != 0 ? C_WHITE : C_LABEL, c);
    }
    if (sNaming->template->icon == ICON_MON && sNaming->monGender != MON_GENDERLESS)
    {
        bool32 male = sNaming->monGender == MON_MALE;

        FuPrint(WIN, FONT_NORMAL, SLOT_X(max) + 6, SLOT_Y + 2, male ? C_BLUE : C_RED, C_DARK, male ? gText_MaleSymbol : gText_FemaleSymbol);
    }
}

static void DrawKeys(void)
{
    FuStripes(WIN, C_NAVY, C_STRIPE, 0, KEY_Y(0) - 1, 30, BUTTON_Y - 2 - KEY_Y(0));
    for (u32 row = 0; row < KEY_ROWS; row++)
    {
        for (u32 col = 0; col < COLS; col++)
        {
            bool32 active = row == sNaming->row && col == sNaming->col;
            u32 fill = active ? C_ACCENT : C_CELL;

            FuPx(WIN, fill, KEY_X(col) + 1, KEY_Y(row), KEY_W - 2, KEY_H);
            FuPx(WIN, fill, KEY_X(col), KEY_Y(row) + 1, KEY_W, KEY_H - 2);
            if (active)
                FuRim(WIN, KEY_X(col), KEY_Y(row), KEY_W, KEY_H, C_WHITE);
            PrintChar(KEY_X(col) + KEY_W / 2 + 1, KEY_Y(row) - 1, C_WHITE, sKeys[sNaming->upper][row][col]);
        }
    }
}

static bool32 CanGoBack(void)
{
    return !sNaming->touched && sNaming->len == 0;
}

static u32 SelectedButton(void)
{
    return sNaming->col * BUTTON_COUNT / COLS;
}

static void DrawButtons(void)
{
    const u8 *labels[BUTTON_COUNT] =
    {
        [BUTTON_CASE] = sNaming->upper ? COMPOUND_STRING("Select: abc") : COMPOUND_STRING("Select: ABC"),
        [BUTTON_SPACE] = COMPOUND_STRING("Space"),
        [BUTTON_DELETE] = CanGoBack() ? COMPOUND_STRING("B: Back") : COMPOUND_STRING("B: Delete"),
        [BUTTON_DONE] = COMPOUND_STRING("Start: Done"),
    };

    FuPx(WIN, C_DARK, 0, BUTTON_Y - 3, DISPLAY_WIDTH, DISPLAY_HEIGHT - BUTTON_Y + 3);
    FuPx(WIN, C_LINE, 0, BUTTON_Y - 4, DISPLAY_WIDTH, 1);
    for (u32 i = 0; i < BUTTON_COUNT; i++)
    {
        bool32 active = sNaming->row == ROW_BUTTONS && i == SelectedButton();
        u32 fill = active ? C_ACCENT : i == BUTTON_DONE ? C_ACTIVE : C_CELL;
        u32 font = GetFontIdToFit(labels[i], FONT_SMALL, 0, BUTTON_W - 1);

        FuPx(WIN, fill, BUTTON_X(i) + 1, BUTTON_Y, BUTTON_W - 2, BUTTON_H);
        FuPx(WIN, fill, BUTTON_X(i), BUTTON_Y + 1, BUTTON_W, BUTTON_H - 2);
        if (active)
            FuRim(WIN, BUTTON_X(i), BUTTON_Y, BUTTON_W, BUTTON_H, C_WHITE);
        FuPrint(WIN, font, BUTTON_X(i) + (BUTTON_W - GetStringWidth(font, labels[i], 0)) / 2, BUTTON_Y, C_WHITE, C_DARK, labels[i]);
    }
}

static void Draw(u32 what)
{
    // het vlak van de toetsen loopt door tot onder de knoppenbalk
    if (what & DRAW_KEYS)
        what |= DRAW_BUTTONS;
    if (what & DRAW_ENTRY)
        DrawEntry();
    if (what & DRAW_KEYS)
        DrawKeys();
    if (what & DRAW_BUTTONS)
        DrawButtons();
    if (what & DRAW_ENTRY)
        CopyWindowRectToVram(WIN, COPYWIN_GFX, 0, 0, 30, 7);
    if (what & DRAW_KEYS)
        CopyWindowRectToVram(WIN, COPYWIN_GFX, 0, 6, 30, 11);
    if (what & DRAW_BUTTONS)
        CopyWindowRectToVram(WIN, COPYWIN_GFX, 0, 17, 30, 3);
}

// ---------- bediening ----------

static bool32 IsLetter(u8 c)
{
    return (c >= CHAR_A && c <= CHAR_z) || c == CHAR_E_ACUTE || c == sKeys[FALSE][2][6];
}

static void AddChar(u8 c)
{
    u32 what = DRAW_ENTRY | DRAW_BUTTONS;

    if (sNaming->len == sNaming->template->maxChars)
    {
        PlaySE(SE_FAILURE);
        return;
    }
    PlaySE(SE_RG_BALL_CLICK);
    for (u32 i = sNaming->len; i > sNaming->caret; i--)
        sNaming->text[i] = sNaming->text[i - 1];
    sNaming->text[sNaming->caret++] = c;
    sNaming->text[++sNaming->len] = EOS;
    sNaming->touched = TRUE;
    if (AUTO_LOWERCASE_KEYBOARD >= GEN_6)
    {
        if (sNaming->autoCase && sNaming->upper && IsLetter(c))
        {
            sNaming->upper = FALSE;
            what |= DRAW_KEYS;
        }
        else if (sNaming->autoCase && !sNaming->upper && c == CHAR_SPACE)
        {
            sNaming->upper = TRUE;
            what |= DRAW_KEYS;
        }
    }
    if (sNaming->len == sNaming->template->maxChars) // vol: klaar ligt onder de cursor
    {
        sNaming->row = ROW_BUTTONS;
        sNaming->col = COLS - 1;
        what |= DRAW_KEYS;
    }
    Draw(what);
}

static void DeleteChar(void)
{
    u32 what = DRAW_ENTRY | DRAW_BUTTONS;

    if (sNaming->caret == 0)
        return;
    PlaySE(SE_BALL);
    sNaming->caret--;
    for (u32 i = sNaming->caret; i < sNaming->len; i++)
        sNaming->text[i] = sNaming->text[i + 1];
    sNaming->len--;
    sNaming->touched = TRUE;
    if (sNaming->len == 0 && !sNaming->upper)
    {
        sNaming->upper = TRUE;
        sNaming->autoCase = TRUE;
        what |= DRAW_KEYS;
    }
    Draw(what);
}

static void SwitchCase(void)
{
    PlaySE(SE_RG_BALL_CLICK);
    sNaming->upper ^= TRUE;
    sNaming->autoCase = FALSE; // zelf gekozen, dus zo laten
    Draw(DRAW_KEYS);
}

static void MoveCaret(s32 delta)
{
    s32 caret = sNaming->caret + delta;

    if (caret < 0 || caret > sNaming->len)
        return;
    PlaySE(SE_RG_BALL_CLICK);
    sNaming->caret = caret;
    Draw(DRAW_ENTRY);
}

static void MoveSelection(s32 dx, s32 dy)
{
    PlaySE(SE_RG_BALL_CLICK);
    sNaming->row = (sNaming->row + ROW_BUTTONS + 1 + dy) % (ROW_BUTTONS + 1);
    if (dx != 0)
    {
        if (sNaming->row == ROW_BUTTONS)
            sNaming->col = ((SelectedButton() + BUTTON_COUNT + dx) % BUTTON_COUNT) * COLS / BUTTON_COUNT + 1;
        else
            sNaming->col = (sNaming->col + COLS + dx) % COLS;
    }
    Draw(DRAW_KEYS);
}

static void SaveText(void)
{
    for (u32 i = 0; i < sNaming->len; i++)
    {
        if (sNaming->text[i] != CHAR_SPACE)
        {
            StringCopy(sNaming->destBuffer, sNaming->text);
            return;
        }
    }
    // leeg: een Pokémon krijgt zijn soortnaam terug, de rest houdt wat er stond
    if (sNaming->template->icon == ICON_MON)
        StringCopy(sNaming->destBuffer, sNaming->fallback);
}

static void Task_Close(u8 taskId)
{
    MainCallback callback;

    if (gPaletteFade.active)
        return;
    callback = sNaming->returnCallback;
    if (sNaming->templateNum == NAMING_SCREEN_PLAYER)
        SeedRngAndSetTrainerId();
    if (sNaming->templateNum == NAMING_SCREEN_CAUGHT_MON && CalculatePlayerPartyCount() < PARTY_SIZE)
        callback = BattleMainCB2;
    gKeyRepeatStartDelay = sNaming->repeatDelay;
    SetMainCallback2(callback);
    DestroyTask(taskId);
    FreeAllWindowBuffers();
    FREE_AND_SET_NULL(sNaming);
}

static void Close(u8 taskId)
{
    PlaySE(SE_RG_BALL_CLICK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    gTasks[taskId].func = Task_Close;
}

static void Finish(u8 taskId)
{
    SaveText();
    Close(taskId);
}

static void Task_NamingScreen(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    if (JOY_NEW(START_BUTTON))
    {
        Finish(taskId);
    }
    else if (JOY_NEW(A_BUTTON))
    {
        if (sNaming->row < KEY_ROWS)
        {
            AddChar(sKeys[sNaming->upper][sNaming->row][sNaming->col]);
            return;
        }
        switch (SelectedButton())
        {
        case BUTTON_CASE:
            SwitchCase();
            break;
        case BUTTON_SPACE:
            AddChar(CHAR_SPACE);
            break;
        case BUTTON_DELETE:
            if (CanGoBack())
                Close(taskId);
            else
                DeleteChar();
            break;
        case BUTTON_DONE:
            Finish(taskId);
            break;
        }
    }
    else if (JOY_NEW(B_BUTTON) && CanGoBack())
        Close(taskId);
    else if (JOY_REPEAT(B_BUTTON))
        DeleteChar();
    else if (JOY_NEW(SELECT_BUTTON))
        SwitchCase();
    else if (JOY_REPEAT(L_BUTTON))
        MoveCaret(-1);
    else if (JOY_REPEAT(R_BUTTON))
        MoveCaret(1);
    else if (JOY_REPEAT(DPAD_UP))
        MoveSelection(0, -1);
    else if (JOY_REPEAT(DPAD_DOWN))
        MoveSelection(0, 1);
    else if (JOY_REPEAT(DPAD_LEFT))
        MoveSelection(-1, 0);
    else if (JOY_REPEAT(DPAD_RIGHT))
        MoveSelection(1, 0);
}

// ---------- icoon van wat je een naam geeft ----------

static const struct Subsprite sSubsprites_PCIcon[] =
{
    {
        .x = -8,
        .y = -12,
        .shape = SPRITE_SHAPE(16x8),
        .size = SPRITE_SIZE(16x8),
        .tileOffset = 0,
        .priority = 0
    },
    {
        .x = -8,
        .y = -4,
        .shape = SPRITE_SHAPE(16x8),
        .size = SPRITE_SIZE(16x8),
        .tileOffset = 2,
        .priority = 0
    },
    {
        .x = -8,
        .y =  4,
        .shape = SPRITE_SHAPE(16x8),
        .size = SPRITE_SIZE(16x8),
        .tileOffset = 4,
        .priority = 0
    }
};

static const struct SubspriteTable sSubspriteTable_PCIcon[] =
{
    {ARRAY_COUNT(sSubsprites_PCIcon), sSubsprites_PCIcon}
};

static const struct SpriteFrameImage sImageTable_PCIcon[] =
{
    {sPCIconOff_Gfx, sizeof(sPCIconOff_Gfx)},
    {sPCIconOn_Gfx, sizeof(sPCIconOn_Gfx)},
};

static const union AnimCmd sAnim_PCIcon[] =
{
    ANIMCMD_FRAME(0, 30),
    ANIMCMD_FRAME(1, 30),
    ANIMCMD_JUMP(0)
};

static const union AnimCmd *const sAnims_PCIcon[] =
{
    sAnim_PCIcon
};

static const struct SpriteTemplate sSpriteTemplate_PCIcon =
{
    .tileTag = TAG_NONE,
    .paletteTag = PALTAG_PC,
    .oam = &gDummyOamData,
    .anims = sAnims_PCIcon,
    .images = sImageTable_PCIcon,
};

static const union AnimCmd sAnim_Rival[] =
{
    ANIMCMD_FRAME( 0, 10),
    ANIMCMD_FRAME(24, 10),
    ANIMCMD_FRAME( 0, 10),
    ANIMCMD_FRAME(32, 10),
    ANIMCMD_JUMP(0)
};

static const union AnimCmd *const sAnims_Rival[] =
{
    sAnim_Rival
};

static void CreateRivalIcon(void)
{
    const struct SpriteSheet sheet = {
        sRival_Gfx, 0x900, GFXTAG_RIVAL
    };
    const struct SpritePalette palette = {
        sRival_Pal, PALTAG_RIVAL
    };
    struct SpriteTemplate template;
    const struct SubspriteTable * tables_p;
    u8 spriteId;

    CopyObjectGraphicsInfoToSpriteTemplate(OBJ_EVENT_GFX_RED_NORMAL, SpriteCallbackDummy, &template, &tables_p);

    template.tileTag = sheet.tag;
    template.paletteTag = palette.tag;
    template.anims = sAnims_Rival;
    LoadSpriteSheet(&sheet);
    LoadSpritePalette(&palette);
    spriteId = CreateSprite(&template, ICON_X, 36, 0);
    gSprites[spriteId].oam.priority = 3;
}

static void CreateTargetIcon(void)
{
    static const struct SpritePalette sPCPalette = {sPCIcon_Pal, PALTAG_PC};
    u32 spriteId;

    switch (sNaming->template->icon)
    {
    case ICON_PLAYER:
        spriteId = CreateObjectGraphicsSprite(GetRivalAvatarGraphicsIdByStateIdAndGender(PLAYER_AVATAR_STATE_NORMAL, (enum Gender)sNaming->monSpecies), SpriteCallbackDummy, ICON_X, 36, 0);
        StartSpriteAnim(&gSprites[spriteId], ANIM_STD_GO_SOUTH);
        break;
    case ICON_BOX:
        LoadSpritePalette(&sPCPalette);
        spriteId = CreateSprite(&sSpriteTemplate_PCIcon, ICON_X, 37, 0);
        SetSubspriteTables(&gSprites[spriteId], sSubspriteTable_PCIcon);
        break;
    case ICON_MON:
        LoadMonIconPalettes();
        CreateMonIcon(sNaming->monSpecies, SpriteCB_MonIcon, ICON_X, 34, 0, sNaming->monPersonality);
        break;
    case ICON_WALDA:
        spriteId = CreateObjectGraphicsSprite(OBJ_EVENT_GFX_MAN_1, SpriteCallbackDummy, ICON_X, 36, 0);
        StartSpriteAnim(&gSprites[spriteId], ANIM_STD_GO_SOUTH);
        break;
    case ICON_CODE:
        CreateObjectGraphicsSprite(OBJ_EVENT_GFX_MYSTERY_GIFT_MAN, SpriteCallbackDummy, ICON_X, 36, 0);
        break;
    case ICON_RIVAL:
        CreateRivalIcon();
        break;
    }
}

// ---------- openen ----------

static void VBlankCB_NamingScreen(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void CB2_NamingScreen(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static void InitText(void)
{
    u32 max = sNaming->template->maxChars;
    bool32 fill = sNaming->template->startFilled;

    if (sNaming->template->icon == ICON_MON)
    {
        // heeft hij al een bijnaam, dan kun je die aanpassen; leeg = weer gewoon zijn soortnaam
        const u8 *species = GetSpeciesName(sNaming->monSpecies);

        StringCopyN(sNaming->fallback, species, max);
        sNaming->fallback[max] = EOS;
        fill = StringCompare(sNaming->destBuffer, sNaming->fallback) != 0;
    }
    else if (!fill)
    {
        StringCopyN(sNaming->fallback, sNaming->destBuffer, max);
        sNaming->fallback[max] = EOS;
    }
    sNaming->text[0] = EOS;
    if (fill)
    {
        StringCopyN(sNaming->text, sNaming->destBuffer, max);
        sNaming->text[max] = EOS;
        sNaming->len = StringLength(sNaming->text);
        sNaming->caret = sNaming->len;
    }
    sNaming->autoCase = TRUE;
    sNaming->upper = sNaming->len == 0;
}

static void CB2_InitNamingScreen(void)
{
    SetVBlankHBlankCallbacksToNull();
    ScanlineEffect_Stop();
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    DmaClearLarge16(3, (void *)(VRAM), VRAM_SIZE, 0x1000);
    DmaClear32(3, OAM, OAM_SIZE);
    FreeAllSpritePalettes();
    ResetPaletteFade();
    ResetSpriteData();
    ResetTasks();
    ClearScheduledBgCopiesToVram();
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    ChangeBgX(0, 0, BG_COORD_SET);
    ChangeBgY(0, 0, BG_COORD_SET);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    InitWindows(sWindowTemplates);
    DeactivateAllTextPrinters();

    sNaming->repeatDelay = gKeyRepeatStartDelay;
    gKeyRepeatStartDelay = 16;
    InitText();
    {
        static const u8 sBlue[3] = {128, 184, 255};
        u16 blue = FuMix(sBlue, 256, FALSE);

        FuItem_LoadPalette(sNaming->template->icon == ICON_MON ? FuTypeColor(GetSpeciesType(sNaming->monSpecies, 0)) : sNaming->template->accent);
        LoadPalette(&blue, BG_PLTT_ID(0) + C_BLUE, sizeof(blue));
    }
    CreateTargetIcon();
    PutWindowTilemap(WIN);
    CopyBgTilemapBufferToVram(0);
    Draw(DRAW_ALL);

    CreateTask(Task_NamingScreen, 0);
    BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    SetVBlankCallback(VBlankCB_NamingScreen);
    SetMainCallback2(CB2_NamingScreen);
}
