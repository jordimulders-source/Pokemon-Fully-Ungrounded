#include "global.h"
#include "main.h"
#include "battle.h"
#include "battle_anim.h"
#include "frontier_util.h"
#include "battle_message.h"
#include "battle_tent.h"
#include "battle_factory.h"
#include "bg.h"
#include "data.h"
#include "daycare.h"
#include "decompress.h"
#include "event_data.h"
#include "fu_ui.h"
#include "gpu_regs.h"
#include "graphics.h"
#include "international_string_util.h"
#include "item.h"
#include "item_icon.h"
#include "line_break.h"
#include "link.h"
#include "m4a.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "mon_markings.h"
#include "move_relearner.h"
#include "naming_screen.h"
#include "party_menu.h"
#include "palette.h"
#include "pokeball.h"
#include "pokemon.h"
#include "pokemon_sprite_visualizer.h"
#include "pokemon_storage_system.h"
#include "pokemon_summary_screen.h"
#include "pokerus.h"
#include "region_map.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "tv.h"
#include "window.h"
#include "constants/battle_move_effects.h"
#include "constants/items.h"
#include "constants/moves.h"
#include "constants/party_menu.h"
#include "constants/region_map_sections.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// Fully Ungrounded: het statusscherm in één beeld. Links de Pokémon, rechts een paneel met vier
// tabbladen (stats, IVs, EVs, info), onderin altijd de vier moves in hun typekleur.
// Alles is één venster op BG0; de paletten verschillen per strook:
//   0 = kop en paneel, 1 = de types rechts, 2 en 3 = moves links en rechts.

#define TAG_MON_STATUS 30001
#define TAG_MOVE_TYPES 30002
#define TAG_MON_MARKINGS 30003
#define TAG_CATEGORY_ICONS 30004
#define TAG_HELD_ITEM 30005

enum { C_NAVY = 1, C_STRIPE, C_WHITE, C_DARK, C_LABEL, C_BLUE, C_CELL, C_RIM, C_SHADE, C_VAR };
#define C_GOLD C_BLUE       // in palet 2 en 3
#define C_MOVE C_CELL       // in palet 2 en 3: drie keer drie kleuren
#define C_UP (C_VAR + 1)    // stat die door de nature stijgt
#define C_DOWN (C_VAR + 3)  // en daalt

#define WIN 0
#define PANEL_X 95
#define PANEL_RIGHT 236
#define PANEL_BOTTOM 87
#define ROW_Y(i) (19 + (i) * 11)
#define BAR_X 178
#define BAR_W 58
#define MOVE_W 115
#define MOVE_H 17
#define MOVE_X(i) ((i) & 1 ? 122 : 3)
#define MOVE_Y(i) (121 + (i) / 2 * 19)

enum { TAB_STATS, TAB_IVS, TAB_EVS, TAB_INFO, TAB_COUNT };
enum { STATE_VIEW, STATE_PICK, STATE_SWAP, STATE_REPLACE };
enum { SPRITE_MON, SPRITE_BALL, SPRITE_STATUS, SPRITE_ITEM, SPRITE_COUNT };

static EWRAM_DATA struct PokemonSummaryScreenData
{
    union {
        struct Pokemon *mons;
        struct BoxPokemon *boxMons;
    } monList;
    MainCallback callback;
    struct Sprite *markingsSprite;
    struct Pokemon currentMon;
    struct PokeSummary
    {
        enum Species species;
        enum Species species2;
        u8 isEgg:1;
        u8 isShiny:1;
        u8 padding:6;
        u8 level;
        u8 ribbonCount;
        u8 ailment;
        u8 abilityNum;
        metloc_u8_t metLocation;
        u8 metLevel;
        u8 metGame;
        u32 pid;
        u32 exp;
        enum Move moves[MAX_MON_MOVES];
        u8 pp[MAX_MON_MOVES];
        u16 currentHP;
        u16 maxHP;
        u16 atk;
        u16 def;
        u16 spatk;
        u16 spdef;
        u16 speed;
        enum Item item;
        u16 friendship;
        u8 OTGender;
        u8 nature;
        u8 ppBonuses;
        u8 sanity;
        u8 OTName[17];
        u32 OTID;
        enum Type teraType;
        u8 mintNature;
    } summary;
    u8 mode;
    u8 tab;
    u8 state;
    bool8 isBoxMon;
    u8 curMonIndex;
    u8 maxMonIndex;
    u16 newMove;
    u8 firstMoveIndex;
    u8 secondMoveIndex;
    bool8 lockMovesFlag; // This is used to prevent the player from changing position of moves in a battle or when trading.
    bool8 hasRelearnableMoves;
    bool8 cantForget;    // melding "HM moves can't be forgotten" staat er
    bool8 copy;          // venster naar VRAM in dit frame
    bool8 isWildMon;     // Project Grounded: wilde Pokémon bekeken met L in een gevecht
    u8 spriteIds[SPRITE_COUNT];
    s16 switchCounter;   // Used for various switch statement cases that decompress/load graphics or Pokémon data
} *sMonSummaryScreen = NULL;

EWRAM_DATA u8 gLastViewedMonIndex = 0;
static EWRAM_DATA u8 sMoveSlotToReplace = 0;
ALIGNED(4) static EWRAM_DATA u8 sAnimDelayTaskId = 0;
EWRAM_DATA MainCallback gInitialSummaryScreenCallback = NULL; // stores callback from the first time the screen is opened from the party or PC menu

static const u8 sNavy[3] = {32, 36, 56};
static const u8 sStripe[3] = {38, 43, 67};
static const u8 sLabel[3] = {168, 176, 208};
static const u8 sBlue[3] = {64, 112, 208};
static const u8 sCell[3] = {24, 27, 43};
static const u8 sRim[3] = {72, 80, 112};
static const u8 sGold[3] = {240, 184, 64};
static const u8 sStatColors[NUM_STATS][3] = {{88, 200, 112}, {232, 104, 72}, {224, 176, 48}, {104, 160, 240}, {152, 120, 216}, {232, 88, 136}};
static const u8 sStatOrder[NUM_STATS] = {STAT_HP, STAT_ATK, STAT_DEF, STAT_SPATK, STAT_SPDEF, STAT_SPEED};
static const u8 *const sStatNames[NUM_STATS] =
{
    COMPOUND_STRING("HP"), COMPOUND_STRING("Attack"), COMPOUND_STRING("Defense"),
    COMPOUND_STRING("Sp. Atk"), COMPOUND_STRING("Sp. Def"), COMPOUND_STRING("Speed"),
};
static const u8 *const sTabNames[TAB_COUNT] = {COMPOUND_STRING("Stats"), COMPOUND_STRING("IVs"), COMPOUND_STRING("EVs"), COMPOUND_STRING("Info")};
static const u8 sStar[7] = {0x08, 0x08, 0x7F, 0x3E, 0x1C, 0x36, 0x22};
static const s8 sMultiBattleOrder[] = {0, 2, 3, 1, 4, 5};

static const struct BgTemplate sBgTemplates[] =
{
    {
        .bg = 0,
        .charBaseIndex = 0,
        .mapBaseIndex = 31,
        .screenSize = 0,
        .paletteMode = 0,
        .priority = 3,
        .baseTile = 0,
    },
};

static const struct WindowTemplate sWindowTemplates[] =
{
    {
        .bg = 0,
        .tilemapLeft = 0,
        .tilemapTop = 0,
        .width = 30,
        .height = 20,
        .paletteNum = 0,
        .baseBlock = 1,
    },
    DUMMY_WIN_TEMPLATE,
};

static void CB2_InitSummaryScreen(void);
static void Task_HandleInput(u8);
static void Task_ChangeSummaryMon(u8);
static void CB2_PssChangePokemonNickname(void);
u32 GetAdjustedIvData(struct Pokemon *mon, u32 stat);

static const struct OamData sOamData_CategoryIcons =
{
    .size = SPRITE_SIZE(16x16),
    .shape = SPRITE_SHAPE(16x16),
    .priority = 0,
};

const struct CompressedSpriteSheet gSpriteSheet_CategoryIcons =
{
    .data = gCategoryIcons_Gfx,
    .size = 16*16*3/2,
    .tag = TAG_CATEGORY_ICONS,
};

const struct SpritePalette gSpritePal_CategoryIcons =
{
    .data = gCategoryIcons_Pal,
    .tag = TAG_CATEGORY_ICONS
};

static const union AnimCmd sSpriteAnim_CategoryIcon0[] =
{
    ANIMCMD_FRAME(0, 0),
    ANIMCMD_END
};

static const union AnimCmd sSpriteAnim_CategoryIcon1[] =
{
    ANIMCMD_FRAME(4, 0),
    ANIMCMD_END
};

static const union AnimCmd sSpriteAnim_CategoryIcon2[] =
{
    ANIMCMD_FRAME(8, 0),
    ANIMCMD_END
};

static const union AnimCmd *const sSpriteAnimTable_CategoryIcons[] =
{
    NULL,
    sSpriteAnim_CategoryIcon0,
    sSpriteAnim_CategoryIcon1,
    sSpriteAnim_CategoryIcon2,
};

const struct SpriteTemplate gSpriteTemplate_CategoryIcons =
{
    .tileTag = TAG_CATEGORY_ICONS,
    .paletteTag = TAG_CATEGORY_ICONS,
    .oam = &sOamData_CategoryIcons,
    .anims = sSpriteAnimTable_CategoryIcons,
};

static const struct OamData sOamData_MoveTypes =
{
    .y = 0,
    .affineMode = ST_OAM_AFFINE_OFF,
    .objMode = ST_OAM_OBJ_NORMAL,
    .mosaic = FALSE,
    .bpp = ST_OAM_4BPP,
    .shape = SPRITE_SHAPE(32x16),
    .x = 0,
    .matrixNum = 0,
    .size = SPRITE_SIZE(32x16),
    .tileNum = 0,
    .priority = 1,
    .paletteNum = 0,
    .affineParam = 0,
};
static const union AnimCmd sSpriteAnim_TypeNone[] = {
    ANIMCMD_FRAME(TYPE_NONE * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeNormal[] = {
    ANIMCMD_FRAME(TYPE_NORMAL * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeFighting[] = {
    ANIMCMD_FRAME(TYPE_FIGHTING * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeFlying[] = {
    ANIMCMD_FRAME(TYPE_FLYING * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypePoison[] = {
    ANIMCMD_FRAME(TYPE_POISON * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeGround[] = {
    ANIMCMD_FRAME(TYPE_GROUND * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeRock[] = {
    ANIMCMD_FRAME(TYPE_ROCK * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeBug[] = {
    ANIMCMD_FRAME(TYPE_BUG * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeGhost[] = {
    ANIMCMD_FRAME(TYPE_GHOST * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeSteel[] = {
    ANIMCMD_FRAME(TYPE_STEEL * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeMystery[] = {
    ANIMCMD_FRAME(TYPE_MYSTERY * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeFire[] = {
    ANIMCMD_FRAME(TYPE_FIRE * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeWater[] = {
    ANIMCMD_FRAME(TYPE_WATER * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeGrass[] = {
    ANIMCMD_FRAME(TYPE_GRASS * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeElectric[] = {
    ANIMCMD_FRAME(TYPE_ELECTRIC * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypePsychic[] = {
    ANIMCMD_FRAME(TYPE_PSYCHIC * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeIce[] = {
    ANIMCMD_FRAME(TYPE_ICE * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeDragon[] = {
    ANIMCMD_FRAME(TYPE_DRAGON * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeDark[] = {
    ANIMCMD_FRAME(TYPE_DARK * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeFairy[] = {
    ANIMCMD_FRAME(TYPE_FAIRY * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeCosmic[] = {
    ANIMCMD_FRAME(TYPE_COSMIC * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_TypeStellar[] = {
    ANIMCMD_FRAME(TYPE_STELLAR * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_CategoryCool[] = {
    ANIMCMD_FRAME((CONTEST_CATEGORY_COOL + NUMBER_OF_MON_TYPES) * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_CategoryBeauty[] = {
    ANIMCMD_FRAME((CONTEST_CATEGORY_BEAUTY + NUMBER_OF_MON_TYPES) * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_CategoryCute[] = {
    ANIMCMD_FRAME((CONTEST_CATEGORY_CUTE + NUMBER_OF_MON_TYPES) * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_CategorySmart[] = {
    ANIMCMD_FRAME((CONTEST_CATEGORY_SMART + NUMBER_OF_MON_TYPES) * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_CategoryTough[] = {
    ANIMCMD_FRAME((CONTEST_CATEGORY_TOUGH + NUMBER_OF_MON_TYPES) * 8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd *const sSpriteAnimTable_MoveTypes[NUMBER_OF_MON_TYPES + CONTEST_CATEGORIES_COUNT] = {
    [TYPE_NONE] = sSpriteAnim_TypeNone,
    [TYPE_NORMAL] = sSpriteAnim_TypeNormal,
    [TYPE_FIGHTING] = sSpriteAnim_TypeFighting,
    [TYPE_FLYING] = sSpriteAnim_TypeFlying,
    [TYPE_POISON] = sSpriteAnim_TypePoison,
    [TYPE_GROUND] = sSpriteAnim_TypeGround,
    [TYPE_ROCK] = sSpriteAnim_TypeRock,
    [TYPE_BUG] = sSpriteAnim_TypeBug,
    [TYPE_GHOST] = sSpriteAnim_TypeGhost,
    [TYPE_STEEL] = sSpriteAnim_TypeSteel,
    [TYPE_MYSTERY] = sSpriteAnim_TypeMystery,
    [TYPE_FIRE] = sSpriteAnim_TypeFire,
    [TYPE_WATER] = sSpriteAnim_TypeWater,
    [TYPE_GRASS] = sSpriteAnim_TypeGrass,
    [TYPE_ELECTRIC] = sSpriteAnim_TypeElectric,
    [TYPE_PSYCHIC] = sSpriteAnim_TypePsychic,
    [TYPE_ICE] = sSpriteAnim_TypeIce,
    [TYPE_DRAGON] = sSpriteAnim_TypeDragon,
    [TYPE_DARK] = sSpriteAnim_TypeDark,
    [TYPE_FAIRY] = sSpriteAnim_TypeFairy,
    [TYPE_COSMIC] = sSpriteAnim_TypeCosmic,
    [TYPE_STELLAR] = sSpriteAnim_TypeStellar,
    [NUMBER_OF_MON_TYPES + CONTEST_CATEGORY_COOL] = sSpriteAnim_CategoryCool,
    [NUMBER_OF_MON_TYPES + CONTEST_CATEGORY_BEAUTY] = sSpriteAnim_CategoryBeauty,
    [NUMBER_OF_MON_TYPES + CONTEST_CATEGORY_CUTE] = sSpriteAnim_CategoryCute,
    [NUMBER_OF_MON_TYPES + CONTEST_CATEGORY_SMART] = sSpriteAnim_CategorySmart,
    [NUMBER_OF_MON_TYPES + CONTEST_CATEGORY_TOUGH] = sSpriteAnim_CategoryTough,
};

const struct CompressedSpriteSheet gSpriteSheet_MoveTypes =
{
    .data = gMoveTypes_Gfx,
    .size = (NUMBER_OF_MON_TYPES + CONTEST_CATEGORIES_COUNT) * 0x100,
    .tag = TAG_MOVE_TYPES
};
const struct SpriteTemplate gSpriteTemplate_MoveTypes =
{
    .tileTag = TAG_MOVE_TYPES,
    .paletteTag = TAG_MOVE_TYPES,
    .oam = &sOamData_MoveTypes,
    .anims = sSpriteAnimTable_MoveTypes,
};

static const struct OamData sOamData_StatusCondition =
{
    .y = 0,
    .affineMode = ST_OAM_AFFINE_OFF,
    .objMode = ST_OAM_OBJ_NORMAL,
    .mosaic = FALSE,
    .bpp = ST_OAM_4BPP,
    .shape = SPRITE_SHAPE(32x8),
    .x = 0,
    .matrixNum = 0,
    .size = SPRITE_SIZE(32x8),
    .tileNum = 0,
    .priority = 3,
    .paletteNum = 0,
    .affineParam = 0,
};
static const union AnimCmd sSpriteAnim_StatusPoison[] = {
    ANIMCMD_FRAME(0, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_StatusParalyzed[] = {
    ANIMCMD_FRAME(4, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_StatusSleep[] = {
    ANIMCMD_FRAME(8, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_StatusFrozen[] = {
    ANIMCMD_FRAME(12, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_StatusBurn[] = {
    ANIMCMD_FRAME(16, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_StatusPokerus[] = {
    ANIMCMD_FRAME(20, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_StatusFaint[] = {
    ANIMCMD_FRAME(24, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd sSpriteAnim_StatusFrostbite[] = {
    ANIMCMD_FRAME(28, 0, FALSE, FALSE),
    ANIMCMD_END
};
static const union AnimCmd *const sSpriteAnimTable_StatusCondition[] = {
    sSpriteAnim_StatusPoison,
    sSpriteAnim_StatusParalyzed,
    sSpriteAnim_StatusSleep,
    sSpriteAnim_StatusFrozen,
    sSpriteAnim_StatusBurn,
    sSpriteAnim_StatusPokerus,
    sSpriteAnim_StatusFaint,
    sSpriteAnim_StatusFrostbite,
};
static const struct CompressedSpriteSheet sStatusIconsSpriteSheet =
{
    .data = gStatusGfx_Icons,
    .size = 0x400,
    .tag = TAG_MON_STATUS
};
static const struct SpritePalette sStatusIconsSpritePalette =
{
    .data = gStatusPal_Icons,
    .tag = TAG_MON_STATUS
};
static const struct SpriteTemplate sSpriteTemplate_StatusCondition =
{
    .tileTag = TAG_MON_STATUS,
    .paletteTag = TAG_MON_STATUS,
    .oam = &sOamData_StatusCondition,
    .anims = sSpriteAnimTable_StatusCondition,
};
static const u16 sMarkings_Pal[] = INCGFX_U16("graphics/summary_screen/markings.pal", ".gbapal");

u32 GetAdjustedIvData(struct Pokemon *mon, u32 stat)
{
    if (P_SUMMARY_SCREEN_IV_HYPERTRAIN && GetMonData(mon, MON_DATA_HYPER_TRAINED_HP + stat))
        return MAX_PER_STAT_IVS;
    return GetMonData(mon, MON_DATA_HP_IV + stat);
}

void ShowPokemonSummaryScreen(u8 mode, void *mons, u8 monIndex, u8 maxMonIndex, void (*callback)(void))
{
    sMonSummaryScreen = AllocZeroed(sizeof(*sMonSummaryScreen));
    sMonSummaryScreen->mode = mode;
    if (monIndex == PC_MON_CHOSEN)
    {
        sMonSummaryScreen->monList.boxMons = GetBoxedMonPtr(gSpecialVar_MonBoxId, 0);
        sMonSummaryScreen->curMonIndex = gSpecialVar_MonBoxPos;
        sMonSummaryScreen->maxMonIndex = IN_BOX_COUNT - 1;
    }
    else
    {
        sMonSummaryScreen->monList.mons = mons;
        sMonSummaryScreen->curMonIndex = monIndex;
        sMonSummaryScreen->maxMonIndex = maxMonIndex;
    }
    sMonSummaryScreen->callback = callback;
    if (gInitialSummaryScreenCallback == NULL)
        gInitialSummaryScreenCallback = callback;

    sMonSummaryScreen->isBoxMon = (mode == SUMMARY_MODE_BOX || monIndex == PC_MON_CHOSEN);
    sMonSummaryScreen->lockMovesFlag = (mode == SUMMARY_MODE_LOCK_MOVES);
    if (mode == SUMMARY_MODE_SELECT_MOVE)
        sMonSummaryScreen->state = STATE_REPLACE;

    sAnimDelayTaskId = TASK_NONE;

    if (gMonSpritesGfxPtr == NULL)
        CreateMonSpritesGfxManager(MON_SPR_GFX_MANAGER_A, MON_SPR_GFX_MODE_NORMAL);

    if (mode != SUMMARY_MODE_SELECT_MOVE && mode != SUMMARY_MODE_RELEARNER_BATTLE && mode != SUMMARY_MODE_RELEARNER_CONTEST)
        gMoveRelearnerState = MOVE_RELEARNER_LEVEL_UP_MOVES;

    SetMainCallback2(CB2_InitSummaryScreen);
}

void ShowSelectMovePokemonSummaryScreen(struct Pokemon *mons, u8 monIndex, void (*callback)(void), u16 newMove)
{
    ShowPokemonSummaryScreen(SUMMARY_MODE_SELECT_MOVE, mons, monIndex, gPartiesCount[B_TRAINER_PLAYER] - 1, callback);
    sMonSummaryScreen->newMove = newMove;
}

// Project Grounded: summary van een wilde Pokémon (L in een wild gevecht); geen OT en geen "met at"
void ShowWildPokemonSummaryScreen(struct Pokemon *mon, void (*callback)(void))
{
    ShowPokemonSummaryScreen(SUMMARY_MODE_LOCK_MOVES, mon, 0, 0, callback);
    sMonSummaryScreen->isWildMon = TRUE;
}

static struct BoxPokemon *GetCurrentBoxmon(void)
{
    if (sMonSummaryScreen->isBoxMon)
        return &sMonSummaryScreen->monList.boxMons[sMonSummaryScreen->curMonIndex];
    return &sMonSummaryScreen->monList.mons[sMonSummaryScreen->curMonIndex].box;
}

static void CopyMonToSummaryStruct(struct Pokemon *mon)
{
    if (!sMonSummaryScreen->isBoxMon)
    {
        struct Pokemon *partyMon = sMonSummaryScreen->monList.mons;
        *mon = partyMon[sMonSummaryScreen->curMonIndex];
    }
    else
    {
        struct BoxPokemon *boxMon = sMonSummaryScreen->monList.boxMons;
        BoxMonToMon(&boxMon[sMonSummaryScreen->curMonIndex], mon);
    }
}

static void ExtractMonSkillStatsData(struct Pokemon *mon, struct PokeSummary *sum)
{
    sum->nature = GetNature(mon);
    sum->mintNature = GetMonData(mon, MON_DATA_HIDDEN_NATURE);
    sum->currentHP = GetMonData(mon, MON_DATA_HP);
    sum->maxHP = GetMonData(mon, MON_DATA_MAX_HP);
    sum->atk = GetMonData(mon, MON_DATA_ATK);
    sum->def = GetMonData(mon, MON_DATA_DEF);
    sum->spatk = GetMonData(mon, MON_DATA_SPATK);
    sum->spdef = GetMonData(mon, MON_DATA_SPDEF);
    sum->speed = GetMonData(mon, MON_DATA_SPEED);
}

static bool8 ExtractMonDataToSummaryStruct(struct Pokemon *mon)
{
    u32 i;
    struct PokeSummary *sum = &sMonSummaryScreen->summary;
    // Spread the data extraction over multiple frames.
    switch (sMonSummaryScreen->switchCounter)
    {
    case 0:
        sum->species = GetMonData(mon, MON_DATA_SPECIES);
        sum->species2 = GetMonData(mon, MON_DATA_SPECIES_OR_EGG);
        sum->exp = GetMonData(mon, MON_DATA_EXP);
        sum->level = GetMonData(mon, MON_DATA_LEVEL);
        sum->abilityNum = GetMonData(mon, MON_DATA_ABILITY_NUM);
        sum->item = GetMonData(mon, MON_DATA_HELD_ITEM);
        sum->pid = GetMonData(mon, MON_DATA_PERSONALITY);
        sum->sanity = GetMonData(mon, MON_DATA_SANITY_IS_BAD_EGG);

        if (sum->sanity)
            sum->isEgg = TRUE;
        else
            sum->isEgg = GetMonData(mon, MON_DATA_IS_EGG);

        break;
    case 1:
        for (i = 0; i < MAX_MON_MOVES; i++)
        {
            sum->moves[i] = GetMonData(mon, MON_DATA_MOVE1+i);
            sum->pp[i] = GetMonData(mon, MON_DATA_PP1+i);
        }
        sum->ppBonuses = GetMonData(mon, MON_DATA_PP_BONUSES);
        break;
    case 2:
        ExtractMonSkillStatsData(mon, sum);
        break;
    case 3:
        GetMonData(mon, MON_DATA_OT_NAME, sum->OTName);
        ConvertInternationalString(sum->OTName, GetMonData(mon, MON_DATA_LANGUAGE));
        sum->ailment = GetMonAilment(mon);
        sum->OTGender = GetMonData(mon, MON_DATA_OT_GENDER);
        sum->OTID = GetMonData(mon, MON_DATA_OT_ID);
        sum->metLocation = GetMonData(mon, MON_DATA_MET_LOCATION);
        sum->metLevel = GetMonData(mon, MON_DATA_MET_LEVEL);
        sum->metGame = GetMonData(mon, MON_DATA_MET_GAME);
        sum->friendship = GetMonData(mon, MON_DATA_FRIENDSHIP);
        break;
    default:
        sum->ribbonCount = GetMonData(mon, MON_DATA_RIBBON_COUNT);
        sum->teraType = GetMonData(mon, MON_DATA_TERA_TYPE);
        sum->isShiny = GetMonData(mon, MON_DATA_IS_SHINY);
        return TRUE;
    }
    sMonSummaryScreen->switchCounter++;
    return FALSE;
}

static bool8 DoesMonOTMatchOwner(void)
{
    struct PokeSummary *sum = &sMonSummaryScreen->summary;
    u32 trainerId;
    u8 gender;

    if (sMonSummaryScreen->monList.mons == gParties[B_TRAINER_OPPONENT_A])
    {
        u8 multiID = GetMultiplayerId() ^ 1;
        trainerId = gLinkPlayers[multiID].trainerId & 0xFFFF;
        gender = gLinkPlayers[multiID].gender;
        StringCopy(gStringVar1, gLinkPlayers[multiID].name);
    }
    else
    {
        trainerId = GetPlayerIDAsU32() & 0xFFFF;
        gender = gSaveBlock2Ptr->playerGender;
        StringCopy(gStringVar1, gSaveBlock2Ptr->playerName);
    }

    if (gender != sum->OTGender || trainerId != (sum->OTID & 0xFFFF) || StringCompareWithoutExtCtrlCodes(gStringVar1, sum->OTName))
        return FALSE;
    else
        return TRUE;
}

static bool8 DidMonComeFromGBAGames(void)
{
    struct PokeSummary *sum = &sMonSummaryScreen->summary;
    if (sum->metGame > 0 && sum->metGame <= VERSION_LEAF_GREEN)
        return TRUE;
    return FALSE;
}

static bool8 DidMonComeFromRSE(void)
{
    struct PokeSummary *sum = &sMonSummaryScreen->summary;
    if (sum->metGame > 0 && sum->metGame <= VERSION_EMERALD)
        return TRUE;
    return FALSE;
}

static bool8 IsInGamePartnerMon(void)
{
    if (gPartyMenu.layout == PARTY_LAYOUT_MULTI_FULL)
    {
        return FALSE;
    }
    else if (gPartyMenu.layout == PARTY_LAYOUT_MULTI_FULL_PARTNER)
    {
        return TRUE;
    }
    else if ((gBattleTypeFlags & BATTLE_TYPE_INGAME_PARTNER) && gMain.inBattle)
    {
        if (sMonSummaryScreen->curMonIndex == 1 || sMonSummaryScreen->curMonIndex == 4 || sMonSummaryScreen->curMonIndex == 5)
            return TRUE;
    }
    return FALSE;
}

static const u8 *GetLetterGrade(u32 stat)
{
    static const u8 gText_GradeF[] = _("F");
    static const u8 gText_GradeD[] = _("D");
    static const u8 gText_GradeC[] = _("C");
    static const u8 gText_GradeB[] = _("B");
    static const u8 gText_GradeA[] = _("A");
    static const u8 gText_GradeS[] = _("S");

    if (stat <= 0)
        return gText_GradeF;
    else if (stat <= 15)
        return gText_GradeD;
    else if (stat <= 25)
        return gText_GradeC;
    else if (stat <= 29)
        return gText_GradeB;
    else if (stat <= 30)
        return gText_GradeA;
    else
        return gText_GradeS;
}

static enum BattlerId GetCurrentBattlerFromSumIndex(u32 sumIndex)
{
    for (u32 battler = B_BATTLER_0; battler < gBattlersCount; battler++)
    {
        if (!IsOnPlayerSide(battler))
            continue;

        if (gBattlerPartyIndexes[battler] == sumIndex)
            return battler;
    }

    return B_BATTLER_0;
}

static enum Type SummaryScreen_GetDynamicMoveType(struct Pokemon *mon, enum Move move, enum Type type)
{
    if (!P_SHOW_DYNAMIC_TYPES)
        return type;

    if (gBattleStruct == NULL)
        return CheckDynamicMoveType(mon, move, 0, MON_OUTSIDE_BATTLE);

    u32 partyIndex = sMonSummaryScreen->curMonIndex;
    bool32 isDouble = IsDoubleBattle();

    if ((isDouble && partyIndex > 1) || (!isDouble && partyIndex > 0))
        return CheckDynamicMoveType(mon, move, 0, MON_OUTSIDE_BATTLE);

    return CheckDynamicMoveType(mon, move, GetCurrentBattlerFromSumIndex(sMonSummaryScreen->curMonIndex), MON_IN_BATTLE);
}

static inline bool32 ShouldShowMoveRelearner(void)
{
    return (P_SUMMARY_SCREEN_MOVE_RELEARNER
         && !sMonSummaryScreen->lockMovesFlag
         && sMonSummaryScreen->mode != SUMMARY_MODE_BOX_CURSOR
         && sMonSummaryScreen->mode != SUMMARY_MODE_SELECT_MOVE // Project Grounded: niet bij "welke move vergeten?" (zwart na evolutie)
         && sMonSummaryScreen->hasRelearnableMoves
         && !InBattleFactory()
         && !InSlateportBattleTent());
}

static inline bool32 ShouldShowRename(void)
{
    return (P_SUMMARY_SCREEN_RENAME
         && !sMonSummaryScreen->lockMovesFlag
         && !sMonSummaryScreen->summary.isEgg
         && sMonSummaryScreen->mode != SUMMARY_MODE_BOX_CURSOR
         && !InBattleFactory()
         && !InSlateportBattleTent()
         && GetPlayerIDAsU32() == sMonSummaryScreen->summary.OTID);
}

static bool32 HasAnyRelearnableMoves(enum MoveRelearnerStates state)
{
    return CanBoxMonRelearnMoves(GetCurrentBoxmon(), state);
}

static void UpdateMoveRelearnerState(void)
{
    u32 state;
    sMonSummaryScreen->hasRelearnableMoves = FALSE;
    for (u32 i = 0; i < MOVE_RELEARNER_COUNT; i++)
    {
        state = (gMoveRelearnerState + i) % MOVE_RELEARNER_COUNT;
        if (HasAnyRelearnableMoves(state))
        {
            sMonSummaryScreen->hasRelearnableMoves = TRUE;
            gMoveRelearnerState = state;
            break;
        }
    }
}

// ---------- tekenen ----------

static void LoadPalettes(void)
{
    u16 pal[16] = {0};

    pal[C_NAVY] = FuMix(sNavy, 256, FALSE);
    pal[C_STRIPE] = FuMix(sStripe, 256, FALSE);
    pal[C_WHITE] = RGB_WHITE;
    pal[C_DARK] = RGB2(1, 1, 3);
    pal[C_LABEL] = FuMix(sLabel, 256, FALSE);
    pal[C_GOLD] = FuMix(sGold, 256, FALSE);
    LoadPalette(pal, BG_PLTT_ID(2), PLTT_SIZE_4BPP);
    LoadPalette(pal, BG_PLTT_ID(3), PLTT_SIZE_4BPP);
    pal[C_BLUE] = FuMix(sBlue, 256, FALSE);
    pal[C_CELL] = FuMix(sCell, 256, FALSE);
    pal[C_RIM] = FuMix(sRim, 256, FALSE);
    pal[C_SHADE] = FuMix(sBlue, 90, FALSE);
    LoadPalette(pal, BG_PLTT_ID(1), PLTT_SIZE_4BPP);
    for (u32 i = 0; i < NUM_STATS; i++)
        pal[C_VAR + i] = FuMix(sStatColors[i], 256, FALSE);
    LoadPalette(pal, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
}

static void PrintFit(s32 x, s32 y, u32 width, u32 color, const u8 *str)
{
    FuPrint(WIN, GetFontIdToFit(str, FONT_SMALL, 0, width), x, y, color, C_DARK, str);
}

static u8 *AppendNumber(u8 *dst, u32 number)
{
    return ConvertIntToDecimalStringN(dst, number, STR_CONV_MODE_LEFT_ALIGN, 7);
}

static void GetNicknameText(u8 *dst)
{
    if (sMonSummaryScreen->summary.isEgg)
        StringCopy(dst, COMPOUND_STRING("Egg"));
    else
        GetMonNickname(&sMonSummaryScreen->currentMon, dst);
}

static void DrawHeader(void)
{
    struct PokeSummary *sum = &sMonSummaryScreen->summary;
    u8 name[POKEMON_NAME_BUFFER_SIZE + 4];
    u32 x = PANEL_RIGHT, gender = GetMonGender(&sMonSummaryScreen->currentMon);
    const u8 *hint = NULL;

    GetNicknameText(name);
    if (!sum->isEgg && gender != MON_GENDERLESS && sum->species != SPECIES_NIDORAN_M && sum->species != SPECIES_NIDORAN_F)
        StringAppend(name, gender == MON_MALE ? gText_MaleSymbol : gText_FemaleSymbol);
    FuHeader(WIN, C_BLUE, C_BLUE, C_WHITE, C_DARK, name);
    sMonSummaryScreen->copy = TRUE;

    switch (sMonSummaryScreen->state)
    {
    case STATE_PICK:
        hint = ShouldShowMoveRelearner() ? COMPOUND_STRING("Start: Relearn moves") : gText_EmptyString2;
        break;
    case STATE_SWAP:
        hint = COMPOUND_STRING("Swap with which move?");
        break;
    case STATE_REPLACE:
        hint = COMPOUND_STRING("Forget which move?");
        break;
    }
    if (hint != NULL)
    {
        FuPrintRight(WIN, FONT_SMALL, x, 1, C_LABEL, C_DARK, hint);
        return;
    }
    if (sum->isEgg)
        return;
    for (s32 i = TAB_COUNT - 1; i >= 0; i--)
    {
        u32 w = GetStringWidth(FONT_SMALL, sTabNames[i], 0) + 6;

        x -= w;
        if (i == sMonSummaryScreen->tab)
            FuPx(WIN, C_BLUE, x, 2, w, 13);
        FuPrint(WIN, FONT_SMALL, x + 3, 1, i == sMonSummaryScreen->tab ? C_WHITE : C_LABEL, i == sMonSummaryScreen->tab ? C_SHADE : C_DARK, sTabNames[i]);
        x -= 2;
    }
}

// het vlak achter de Pokémon, met level, EXP-balk en types eronder
static void DrawLeft(void)
{
    struct PokeSummary *sum = &sMonSummaryScreen->summary;
    u8 text[8];

    FuStripes(WIN, C_NAVY, C_STRIPE, 0, FU_HEADER_H, 11, PANEL_BOTTOM + 1 - FU_HEADER_H);
    for (u32 y = FU_HEADER_H; y < PANEL_BOTTOM; y++)
    {
        u32 x = 86 - (y - FU_HEADER_H) / 8;

        FuPx(WIN, C_CELL, 0, y, x, 1);
        FuPx(WIN, C_BLUE, x, y, 1, 1);
    }
    FuPx(WIN, C_BLUE, 0, PANEL_BOTTOM, 78, 1);
    if (sum->isShiny && !sum->isEgg)
    {
        for (u32 j = 0; j < 7; j++)
            for (u32 i = 0; i < 7; i++)
                if (sStar[j] & (1 << i))
                    FuPx(WIN, C_VAR + 2, 4 + i, 22 + j, 1, 1);
    }
    if (ShouldPokemonShowCuredPokerus(&sMonSummaryScreen->currentMon))
        FuPx(WIN, C_VAR + 5, 6, 32, 3, 3);

    FuStripes(WIN, C_NAVY, C_STRIPE, 0, 88, 30, 16);
    if (sum->isEgg)
        return;
    StringCopy(text, COMPOUND_STRING("Lv"));
    AppendNumber(text + 2, sum->level);
    FuPrint(WIN, FONT_SMALL, 20, 88, C_WHITE, C_DARK, text);
    FuPx(WIN, C_DARK, 19, 100, 62, 3);
    if (sum->level < MAX_LEVEL)
    {
        const u32 *table = gExperienceTables[gSpeciesInfo[sum->species].growthRate];
        u32 filled = (sum->exp - table[sum->level]) * 60 / (table[sum->level + 1] - table[sum->level]);

        if (filled != 0)
            FuPx(WIN, C_BLUE, 20, 101, min(filled, 60), 1);
    }
    for (u32 i = 0; i < 2; i++)
    {
        enum Type type = GetSpeciesType(sum->species, i);

        if (i == 1 && type == GetSpeciesType(sum->species, 0))
            break;
        FuTypeChip(WIN, type, 122 + i * 59, 88, 1, C_VAR + i * 3, C_WHITE, C_DARK);
        FuRim(WIN, 122 + i * 59, 88, FU_CHIP_W, 14, C_RIM);
    }
}

static void DrawStatRows(void)
{
    struct PokeSummary *sum = &sMonSummaryScreen->summary;
    struct Pokemon *mon = &sMonSummaryScreen->currentMon;
    const struct NatureInfo *nature = &gNaturesInfo[sum->mintNature];
    u16 stats[NUM_STATS] = {sum->maxHP, sum->atk, sum->def, sum->spatk, sum->spdef, sum->speed};

    for (u32 i = 0; i < NUM_STATS; i++)
    {
        enum Stat stat = sStatOrder[i];
        u32 color = C_LABEL, value, bar, y = ROW_Y(i);
        u8 text[12];
        const u8 *str = text;

        if (P_SUMMARY_SCREEN_NATURE_COLORS && nature->statUp != nature->statDown && stat != STAT_HP)
        {
            if (stat == nature->statUp)
                color = C_UP;
            else if (stat == nature->statDown)
                color = C_DOWN;
        }
        switch (sMonSummaryScreen->tab)
        {
        case TAB_IVS:
            value = GetAdjustedIvData(mon, stat);
            bar = value * BAR_W / MAX_PER_STAT_IVS;
            if (P_SUMMARY_SCREEN_IV_EV_VALUES)
                AppendNumber(text, value);
            else
                str = GetLetterGrade(value);
            break;
        case TAB_EVS:
            value = GetMonData(mon, MON_DATA_HP_EV + stat);
            bar = value * BAR_W / MAX_PER_STAT_EVS;
            AppendNumber(text, value);
            break;
        default:
            // volle balk = een base stat van 180 op dit level
            value = stats[i];
            bar = value * BAR_W / (391 * sum->level / 100 + (stat == STAT_HP ? 10 + sum->level : 5));
            if (stat == STAT_HP)
            {
                u8 *end = AppendNumber(text, sum->currentHP);
                *end++ = CHAR_SLASH;
                AppendNumber(end, value);
            }
            else
            {
                AppendNumber(text, value);
            }
            break;
        }
        FuPrint(WIN, FONT_SMALL, PANEL_X, y, color, C_DARK, sStatNames[i]);
        FuPrintRight(WIN, FONT_SMALL, BAR_X - 6, y, C_WHITE, C_DARK, str);
        FuPx(WIN, C_DARK, BAR_X - 1, y + 4, BAR_W + 2, 6);
        if (value != 0)
            FuPx(WIN, C_VAR + i, BAR_X, y + 5, max(1, min(bar, BAR_W)), 4);
    }
}

static u8 *GetMetText(u8 *dst)
{
    struct PokeSummary *sum = &sMonSummaryScreen->summary;
    bool32 own = DoesMonOTMatchOwner();

    if (sMonSummaryScreen->isWildMon)
        return StringCopy(dst, COMPOUND_STRING("Wild. Not yours. Yet."));
    if (sum->metLocation == METLOC_FATEFUL_ENCOUNTER)
        return StringCopy(dst, COMPOUND_STRING("A fateful encounter"));
    if (!own && (sum->metLocation == METLOC_IN_GAME_TRADE || !DidMonComeFromGBAGames() || sum->metLocation >= MAPSEC_NONE))
        return StringCopy(dst, COMPOUND_STRING("From a trade"));
    if (sum->metLevel == 0)
    {
        dst = StringCopy(dst, COMPOUND_STRING("Hatched"));
    }
    else
    {
        dst = StringCopy(dst, COMPOUND_STRING("Met at Lv"));
        dst = AppendNumber(dst, sum->metLevel);
    }
    if (sum->metLocation >= MAPSEC_NONE)
        return StringCopy(dst, COMPOUND_STRING(", somewhere"));
    dst = StringCopy(dst, COMPOUND_STRING(", "));
    return GetMapNameHandleAquaHideout(dst, sum->metLocation);
}

static void DrawInfoRows(void)
{
    struct PokeSummary *sum = &sMonSummaryScreen->summary;
    const struct NatureInfo *nature = &gNaturesInfo[sum->nature];
    u32 width = PANEL_RIGHT - PANEL_X, dexNum = SpeciesToPokedexNum(sum->species);
    u8 *text = Alloc(128), *end;

    if (text == NULL)
        return;
    end = text;
    if (dexNum != 0xFFFF)
    {
        end = StringCopy(end, COMPOUND_STRING("No. "));
        end = AppendNumber(end, dexNum);
        *end++ = CHAR_SPACE;
    }
    StringCopy(end, GetSpeciesName(sum->species));
    PrintFit(PANEL_X, ROW_Y(0), width, C_WHITE, text);

    end = StringCopy(text, nature->name);
    if (nature->statUp != nature->statDown)
    {
        end = StringCopy(end, COMPOUND_STRING(": +"));
        for (u32 i = 0; i < NUM_STATS; i++)
            if (sStatOrder[i] == nature->statUp)
                end = StringCopy(end, sStatNames[i]);
        end = StringCopy(end, COMPOUND_STRING(", -"));
        for (u32 i = 0; i < NUM_STATS; i++)
            if (sStatOrder[i] == nature->statDown)
                end = StringCopy(end, sStatNames[i]);
    }
    else
    {
        StringCopy(end, COMPOUND_STRING(" nature"));
    }
    PrintFit(PANEL_X, ROW_Y(1), width, C_WHITE, text);

    if (!InBattleFactory() && !InSlateportBattleTent())
    {
        if (!IsInGamePartnerMon())
        {
            GetMetText(text);
            PrintFit(PANEL_X, ROW_Y(2), width, C_LABEL, text);
        }
        if (!sMonSummaryScreen->isWildMon)
        {
            end = StringCopy(text, COMPOUND_STRING("OT "));
            end = StringCopy(end, sum->OTName);
            end = StringCopy(end, COMPOUND_STRING("  ID "));
            ConvertIntToDecimalStringN(end, (u16)sum->OTID, STR_CONV_MODE_LEADING_ZEROS, 5);
            PrintFit(PANEL_X, ROW_Y(3), width, C_LABEL, text);
        }
    }

    if (sum->level < MAX_LEVEL)
    {
        end = StringCopy(text, COMPOUND_STRING("Next Lv: "));
        AppendNumber(end, gExperienceTables[gSpeciesInfo[sum->species].growthRate][sum->level + 1] - sum->exp);
        PrintFit(PANEL_X, ROW_Y(4), 72, C_LABEL, text);
    }
    if (ShouldShowRename())
        FuPrintRight(WIN, FONT_SMALL, PANEL_RIGHT, ROW_Y(4), C_WHITE, C_DARK, COMPOUND_STRING("Select: Rename"));

    StringCopy(text, gAbilitiesInfo[GetAbilityBySpecies(sum->species, sum->abilityNum)].description);
    StripLineBreaks(text);
    PrintFit(PANEL_X, ROW_Y(5), width, C_WHITE, text);
    Free(text);
}

static void PrintBlock(s32 y, u32 color, const u8 *src, u32 lines)
{
    u8 *text = Alloc(256);

    if (text == NULL)
        return;
    StringCopy(text, src);
    StripLineBreaks(text);
    BreakStringAutomatic(text, PANEL_RIGHT - PANEL_X, lines, FONT_SMALL, HIDE_SCROLL_PROMPT);
    FuPrint(WIN, FONT_SMALL, PANEL_X, y, color, C_DARK, text);
    Free(text);
}

static void DrawEggPanel(void)
{
    struct PokeSummary *sum = &sMonSummaryScreen->summary;
    const u8 *state, *memo;

    if (sum->sanity == TRUE || sum->friendship > 40)
        state = gText_EggWillTakeALongTime;
    else if (sum->friendship <= 5)
        state = gText_EggAboutToHatch;
    else if (sum->friendship <= 10)
        state = gText_EggWillHatchSoon;
    else
        state = gText_EggWillTakeSomeTime;

    if (sum->sanity == TRUE)
        memo = gText_OddEggFoundByCouple;
    else if (sum->metLocation == METLOC_FATEFUL_ENCOUNTER)
        memo = gText_PeculiarEggNicePlace;
    else if (DidMonComeFromGBAGames() == FALSE || DoesMonOTMatchOwner() == FALSE)
        memo = gText_PeculiarEggTrade;
    else if (sum->metLocation == METLOC_SPECIAL_EGG)
        memo = (DidMonComeFromRSE() == TRUE) ? gText_EggFromHotSprings : gText_EggFromTraveler;
    else
        memo = gText_OddEggFoundByCouple;
    PrintBlock(ROW_Y(0), C_WHITE, state, 2);
    PrintBlock(ROW_Y(3), C_LABEL, memo, 2);
}

static enum Move GetShownMove(u32 index)
{
    return index == MAX_MON_MOVES ? sMonSummaryScreen->newMove : sMonSummaryScreen->summary.moves[index];
}

static u32 PrintLabelValue(u32 x, u32 y, const u8 *label, u32 value)
{
    u8 text[8];

    if (value == 0)
        StringCopy(text, COMPOUND_STRING("-"));
    else
        AppendNumber(text, value);
    FuPrint(WIN, FONT_SMALL, x, y, C_LABEL, C_DARK, label);
    x += GetStringWidth(FONT_SMALL, label, 0) + 4;
    FuPrint(WIN, FONT_SMALL, x, y, C_WHITE, C_DARK, text);
    return x;
}

static void DrawMovePanel(void)
{
    static const u8 *const sCategories[] =
    {
        [DAMAGE_CATEGORY_PHYSICAL] = COMPOUND_STRING("Physical"),
        [DAMAGE_CATEGORY_SPECIAL] = COMPOUND_STRING("Special"),
        [DAMAGE_CATEGORY_STATUS] = COMPOUND_STRING("Status"),
    };
    enum Move move = GetShownMove(sMonSummaryScreen->state == STATE_SWAP ? sMonSummaryScreen->secondMoveIndex : sMonSummaryScreen->firstMoveIndex);
    u32 power;

    if (sMonSummaryScreen->cantForget)
    {
        PrintBlock(ROW_Y(0), C_WHITE, COMPOUND_STRING("HM moves can't be forgotten now."), 2);
        return;
    }
    if (move == MOVE_NONE)
        return;
    power = GetMovePower(move);
    PrintLabelValue(PANEL_X, ROW_Y(0), COMPOUND_STRING("Power"), power < 2 ? 0 : power);
    PrintLabelValue(PANEL_X + 53, ROW_Y(0), COMPOUND_STRING("Acc."), GetMoveAccuracy(move));
    FuPrintRight(WIN, FONT_SMALL, PANEL_RIGHT, ROW_Y(0), C_WHITE, C_DARK, sCategories[GetBattleMoveCategory(move)]);
    PrintBlock(ROW_Y(1) + 2, C_WHITE, GetMoveDescription(move), 4);
}

static void DrawPanel(void)
{
    FuStripes(WIN, C_NAVY, C_STRIPE, 11, FU_HEADER_H, 19, PANEL_BOTTOM + 1 - FU_HEADER_H);
    sMonSummaryScreen->copy = TRUE;
    if (sMonSummaryScreen->summary.isEgg)
        DrawEggPanel();
    else if (sMonSummaryScreen->state != STATE_VIEW)
        DrawMovePanel();
    else if (sMonSummaryScreen->tab == TAB_INFO)
        DrawInfoRows();
    else
        DrawStatRows();
}

static void DrawMoveButton(u32 index, u32 x, u32 y, u32 h, u32 pal, u32 color)
{
    struct PokeSummary *sum = &sMonSummaryScreen->summary;
    enum Move move = GetShownMove(index);
    u8 text[8], *end;
    u32 maxPP, left;
    bool32 cursor = sMonSummaryScreen->state != STATE_VIEW && index == (sMonSummaryScreen->state == STATE_SWAP ? sMonSummaryScreen->secondMoveIndex : sMonSummaryScreen->firstMoveIndex);

    if (move == MOVE_NONE)
    {
        FuButton(WIN, x, y, MOVE_W, h, C_DARK, C_DARK, C_DARK, C_DARK);
        return;
    }
    FuTypeButton(WIN, SummaryScreen_GetDynamicMoveType(&sMonSummaryScreen->currentMon, move, GetMoveType(move)), x, y, MOVE_W, h, pal, color, C_WHITE, C_DARK);
    maxPP = index == MAX_MON_MOVES ? GetMovePP(move) : CalculatePPWithBonus(move, sum->ppBonuses, index);
    end = AppendNumber(text, index == MAX_MON_MOVES ? maxPP : sum->pp[index]);
    *end++ = CHAR_SLASH;
    AppendNumber(end, maxPP);
    left = FuPrintRight(WIN, FONT_SMALL, x + MOVE_W - 4, y + (h - 15) / 2, C_WHITE, C_DARK, text);
    FuPrint(WIN, GetFontIdToFit(GetMoveName(move), FONT_SMALL, 0, left - x - 21), x + 18, y + (h - 15) / 2, C_WHITE, C_DARK, GetMoveName(move));
    if (cursor)
        FuRim(WIN, x, y, MOVE_W, h, C_WHITE);
    else if (sMonSummaryScreen->state == STATE_SWAP && index == sMonSummaryScreen->firstMoveIndex)
        FuRim(WIN, x, y, MOVE_W, h, C_GOLD);
}

// de strook met ability en item (of de nieuwe move) en de vier moves
static void DrawBottom(void)
{
    struct PokeSummary *sum = &sMonSummaryScreen->summary;

    FuStripes(WIN, C_NAVY, C_STRIPE, 0, 104, 30, DISPLAY_HEIGHT - 104);
    sMonSummaryScreen->copy = TRUE;
    if (sum->isEgg)
        return;
    if (sMonSummaryScreen->state == STATE_REPLACE)
    {
        if (sMonSummaryScreen->newMove != MOVE_NONE)
        {
            DrawMoveButton(MAX_MON_MOVES, 3, 105, 15, 2, C_MOVE + 6);
            FuPrint(WIN, FONT_SMALL, 124, 104, C_LABEL, C_DARK, COMPOUND_STRING("New move"));
        }
    }
    else
    {
        PrintFit(5, 104, 110, C_WHITE, gAbilitiesInfo[GetAbilityBySpecies(sum->species, sum->abilityNum)].name);
        if (sum->item != ITEM_NONE)
            PrintFit(150, 104, 86, C_LABEL, GetItemName(sum->item));
        else
            PrintFit(124, 104, 86, C_LABEL, COMPOUND_STRING("No item"));
    }
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
        DrawMoveButton(i, MOVE_X(i), MOVE_Y(i), MOVE_H, 2 + (i & 1), C_MOVE + i / 2 * 3);
}

static void DrawAll(void)
{
    DrawHeader();
    DrawLeft();
    DrawPanel();
    DrawBottom();
}

static void DrawFrame(void)
{
    PutWindowTilemap(WIN);
    PutWindowRectTilemapOverridePalette(WIN, 15, 11, 15, 2, 1);
    PutWindowRectTilemapOverridePalette(WIN, 0, 13, 15, 7, 2);
    PutWindowRectTilemapOverridePalette(WIN, 15, 13, 15, 7, 3);
    CopyWindowToVram(WIN, COPYWIN_MAP);
}

// ---------- sprites ----------

static u8 CreateMonSprite(struct Pokemon *);

static u8 LoadMonGfxAndSprite(struct Pokemon *mon, s16 *state)
{
    struct PokeSummary *summary = &sMonSummaryScreen->summary;

    switch (*state)
    {
    default:
        return CreateMonSprite(mon);
    case 0:
        if (gMain.inBattle)
        {
            HandleLoadSpecialPokePicIsEgg(TRUE,
                                     gMonSpritesGfxPtr->spritesGfx[B_POSITION_OPPONENT_LEFT],
                                     summary->species,
                                     summary->pid,
                                     summary->isEgg);
        }
        else
        {
            if (gMonSpritesGfxPtr != NULL)
            {
                HandleLoadSpecialPokePicIsEgg(TRUE,
                                         gMonSpritesGfxPtr->spritesGfx[B_POSITION_OPPONENT_LEFT],
                                         summary->species,
                                         summary->pid,
                                         summary->isEgg);
            }
            else
            {
                HandleLoadSpecialPokePicIsEgg(TRUE,
                                         MonSpritesGfxManager_GetSpritePtr(MON_SPR_GFX_MANAGER_A, B_POSITION_OPPONENT_LEFT),
                                         summary->species,
                                         summary->pid,
                                         summary->isEgg);
            }
        }
        (*state)++;
        return SPRITE_NONE;
    case 1:
        LoadSpritePaletteWithTag(GetMonSpritePalFromSpeciesAndPersonalityIsEgg(summary->species, summary->isShiny, summary->pid, summary->isEgg), summary->species2);
        SetMultiuseSpriteTemplateToPokemon(summary->species2, B_POSITION_OPPONENT_LEFT);
        (*state)++;
        return SPRITE_NONE;
    }
}

static void PlayMonCry(void)
{
    struct PokeSummary *summary = &sMonSummaryScreen->summary;
    if (!summary->isEgg)
    {
        if (ShouldPlayNormalMonCry(&sMonSummaryScreen->currentMon) == TRUE)
            PlayCry_ByMode(summary->species2, 0, CRY_MODE_NORMAL);
        else
            PlayCry_ByMode(summary->species2, 0, CRY_MODE_WEAK);
    }
}

static void SpriteCB_Pokemon(struct Sprite *sprite)
{
    struct PokeSummary *summary = &sMonSummaryScreen->summary;

    if (!gPaletteFade.active && sprite->data[2] != 1)
    {
        sprite->data[1] = IsMonSpriteNotFlipped(sprite->data[0]);
        PlayMonCry();
        PokemonSummaryDoMonAnimation(sprite, sprite->data[0], summary->isEgg);
    }
}

static u8 CreateMonSprite(struct Pokemon *unused)
{
    struct PokeSummary *summary = &sMonSummaryScreen->summary;
    u8 spriteId = CreateSprite(&gMultiuseSpriteTemplate, 40, 52, 5);

    FreeSpriteOamMatrix(&gSprites[spriteId]);
    gSprites[spriteId].data[0] = summary->species2;
    gSprites[spriteId].data[2] = 0;
    gSprites[spriteId].callback = SpriteCB_Pokemon;
    gSprites[spriteId].oam.priority = 1;

    if (!IsMonSpriteNotFlipped(summary->species2))
        gSprites[spriteId].hFlip = TRUE;
    else
        gSprites[spriteId].hFlip = FALSE;

    return spriteId;
}

// Track and then destroy Task_PokemonSummaryAnimateAfterDelay
// Normally destroys itself but it can be interrupted before the animation starts
void SummaryScreen_SetAnimDelayTaskId(u8 taskId)
{
    sAnimDelayTaskId = taskId;
}

static void SummaryScreen_DestroyAnimDelayTask(void)
{
    if (sAnimDelayTaskId != TASK_NONE)
    {
        DestroyTask(sAnimDelayTaskId);
        sAnimDelayTaskId = TASK_NONE;
    }
}

static void StopPokemonAnimations(void)  // A subtle effect, this function stops Pokémon animations when leaving the PSS
{
    u16 i;
    u16 paletteIndex;

    gSprites[sMonSummaryScreen->spriteIds[SPRITE_MON]].animPaused = TRUE;
    gSprites[sMonSummaryScreen->spriteIds[SPRITE_MON]].callback = SpriteCallbackDummy;
    StopPokemonAnimationDelayTask();

    paletteIndex = OBJ_PLTT_ID(gSprites[sMonSummaryScreen->spriteIds[SPRITE_MON]].oam.paletteNum);

    for (i = 0; i < 16; i++)
    {
        u16 id = i + paletteIndex;
        gPlttBufferUnfaded[id] = gPlttBufferFaded[id];
    }
}

static void CreateMonMarkingsSprite(struct Pokemon *mon)
{
    struct Sprite *sprite = CreateMonMarkingAllCombosSprite(TAG_MON_MARKINGS, TAG_MON_MARKINGS, sMarkings_Pal);

    sMonSummaryScreen->markingsSprite = sprite;
    if (sprite != NULL)
    {
        StartSpriteAnim(sprite, GetMonData(mon, MON_DATA_MARKINGS));
        sMonSummaryScreen->markingsSprite->x = 100;
        sMonSummaryScreen->markingsSprite->y = 95;
        sMonSummaryScreen->markingsSprite->oam.priority = 1;
        sMonSummaryScreen->markingsSprite->invisible = GetMonData(mon, MON_DATA_MARKINGS) == 0;
    }
}

static void CreateBallSprite(void)
{
    enum PokeBall ball = GetMonData(&sMonSummaryScreen->currentMon, MON_DATA_POKEBALL);
    u8 spriteId;

    LoadBallGfx(ball);
    spriteId = CreateSprite(&gPokeBalls[ball].spriteTemplate, 9, 96, 0);
    gSprites[spriteId].callback = SpriteCallbackDummy;
    gSprites[spriteId].oam.priority = 1;
    sMonSummaryScreen->spriteIds[SPRITE_BALL] = spriteId;
}

static void CreateStatusSprite(void)
{
    u32 ailment = GetMonAilment(&sMonSummaryScreen->currentMon);
    u8 spriteId = CreateSprite(&sSpriteTemplate_StatusCondition, 70, 95, 0);

    sMonSummaryScreen->spriteIds[SPRITE_STATUS] = spriteId;
    if (ailment != AILMENT_NONE && !sMonSummaryScreen->summary.isEgg)
        StartSpriteAnim(&gSprites[spriteId], ailment - 1);
    else
        gSprites[spriteId].invisible = TRUE;
}

static void CreateItemSprite(void)
{
    sMonSummaryScreen->spriteIds[SPRITE_ITEM] = SPRITE_NONE;
    if (sMonSummaryScreen->summary.item != ITEM_NONE && !sMonSummaryScreen->summary.isEgg && sMonSummaryScreen->state != STATE_REPLACE)
    {
        u8 spriteId = AddItemIconSprite(TAG_HELD_ITEM, TAG_HELD_ITEM, sMonSummaryScreen->summary.item);

        if (spriteId == MAX_SPRITES)
            return;
        gSprites[spriteId].x = 123 + 16;
        gSprites[spriteId].y = 101 + 16;
        gSprites[spriteId].oam.priority = 1;
        sMonSummaryScreen->spriteIds[SPRITE_ITEM] = spriteId;
    }
}

static void CreateSmallSprites(void)
{
    CreateMonMarkingsSprite(&sMonSummaryScreen->currentMon);
    CreateBallSprite();
    CreateStatusSprite();
    CreateItemSprite();
}

static void DestroySmallSprites(void)
{
    if (sMonSummaryScreen->markingsSprite != NULL)
        DestroySprite(sMonSummaryScreen->markingsSprite);
    FreeSpriteTilesByTag(TAG_MON_MARKINGS);
    DestroySpriteAndFreeResources(&gSprites[sMonSummaryScreen->spriteIds[SPRITE_BALL]]);
    DestroySprite(&gSprites[sMonSummaryScreen->spriteIds[SPRITE_STATUS]]);
    if (sMonSummaryScreen->spriteIds[SPRITE_ITEM] != SPRITE_NONE)
        DestroySpriteAndFreeResources(&gSprites[sMonSummaryScreen->spriteIds[SPRITE_ITEM]]);
}

// ---------- openen en sluiten ----------

static void MainCB2(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    if (sMonSummaryScreen != NULL && sMonSummaryScreen->copy)
    {
        sMonSummaryScreen->copy = FALSE;
        CopyWindowToVram(WIN, COPYWIN_GFX);
    }
    UpdatePaletteFade();
}

static void VBlank(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static bool8 LoadGraphics(void)
{
    switch (gMain.state)
    {
    case 0:
        SetVBlankHBlankCallbacksToNull();
        ResetVramOamAndBgCntRegs();
        ClearScheduledBgCopiesToVram();
        ScanlineEffect_Stop();
        ResetPaletteFade();
        gPaletteFade.bufferTransferDisabled = 1;
        ResetSpriteData();
        FreeAllSpritePalettes();
        gMain.state++;
        break;
    case 1:
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
        ResetAllBgsCoordinates();
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        InitWindows(sWindowTemplates);
        DeactivateAllTextPrinters();
        LoadPalettes();
        LoadCompressedSpriteSheet(&sStatusIconsSpriteSheet);
        LoadSpritePalette(&sStatusIconsSpritePalette);
        CopyMonToSummaryStruct(&sMonSummaryScreen->currentMon);
        sMonSummaryScreen->switchCounter = 0;
        gMain.state++;
        break;
    case 2:
        if (ExtractMonDataToSummaryStruct(&sMonSummaryScreen->currentMon) != 0)
        {
            sMonSummaryScreen->switchCounter = 0;
            gMain.state++;
        }
        break;
    case 3:
        UpdateMoveRelearnerState();
        DrawFrame();
        DrawAll();
        gMain.state++;
        break;
    case 4:
        sMonSummaryScreen->spriteIds[SPRITE_MON] = LoadMonGfxAndSprite(&sMonSummaryScreen->currentMon, &sMonSummaryScreen->switchCounter);
        if (sMonSummaryScreen->spriteIds[SPRITE_MON] != SPRITE_NONE)
            gMain.state++;
        break;
    case 5:
        CreateSmallSprites();
        CreateTask(Task_HandleInput, 0);
        ShowBg(0);
        HideBg(1);
        HideBg(2);
        HideBg(3);
        BlendPalettes(PALETTES_ALL, 16, 0);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        gPaletteFade.bufferTransferDisabled = 0;
        gMain.state++;
        break;
    default:
        SetVBlankCallback(VBlank);
        SetMainCallback2(MainCB2);
        return TRUE;
    }
    return FALSE;
}

static void CB2_InitSummaryScreen(void)
{
    while (MenuHelpers_ShouldWaitForLinkRecv() != TRUE && LoadGraphics() != TRUE && MenuHelpers_IsLinkActive() != TRUE);
}

static void FreeSummaryScreen(void)
{
    FreeAllWindowBuffers();
    FREE_AND_SET_NULL(sMonSummaryScreen);
}

static void CloseSummaryScreen(u8 taskId)
{
    if (MenuHelpers_ShouldWaitForLinkRecv() != TRUE && !gPaletteFade.active)
    {
        if (sMonSummaryScreen->callback == gInitialSummaryScreenCallback)
            gInitialSummaryScreenCallback = NULL;
        SetMainCallback2(sMonSummaryScreen->callback);
        gLastViewedMonIndex = sMonSummaryScreen->curMonIndex;
        SummaryScreen_DestroyAnimDelayTask();
        ResetSpriteData();
        FreeAllSpritePalettes();
        StopCryAndClearCrySongs();
        m4aMPlayVolumeControl(&gMPlayInfo_BGM, TRACKS_ALL, 0x100);
        if (gMonSpritesGfxPtr == NULL)
            DestroyMonSpritesGfxManager(MON_SPR_GFX_MANAGER_A);
        FreeSummaryScreen();
        DestroyTask(taskId);
    }
}

static void BeginCloseSummaryScreen(u8 taskId)
{
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    gTasks[taskId].func = CloseSummaryScreen;
}

// ---------- besturing ----------

static bool8 IsValidToViewInMulti(struct Pokemon *mon)
{
    if (GetMonData(mon, MON_DATA_SPECIES) == SPECIES_NONE)
        return FALSE;
    else if (sMonSummaryScreen->curMonIndex != 0 || !GetMonData(mon, MON_DATA_IS_EGG))
        return TRUE;
    else
        return FALSE;
}

static s8 AdvanceMultiBattleMonIndex(s8 delta)
{
    struct Pokemon *mons = sMonSummaryScreen->monList.mons;
    s8 index, arrId = 0;
    u8 i;

    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (sMultiBattleOrder[i] == sMonSummaryScreen->curMonIndex)
        {
            arrId = i;
            break;
        }
    }

    while (TRUE)
    {
        const s8 *order = sMultiBattleOrder;

        arrId += delta;
        if (arrId < 0 || arrId >= PARTY_SIZE)
            return -1;
        index = order[arrId];
        if (IsValidToViewInMulti(&mons[index]) == TRUE)
            return index;
    }
}

static void ChangeSummaryPokemon(u8 taskId, s8 delta)
{
    s8 monId;

    if (sMonSummaryScreen->isBoxMon == TRUE)
        monId = AdvanceStorageMonIndex(sMonSummaryScreen->monList.boxMons, sMonSummaryScreen->curMonIndex, sMonSummaryScreen->maxMonIndex, delta == 1 ? 1 : 3);
    else if (IsMultiBattle() == TRUE && !AreMultiPartiesFullTeams())
        monId = AdvanceMultiBattleMonIndex(delta);
    else
        monId = sMonSummaryScreen->curMonIndex + delta;

    if (monId < 0 || (!sMonSummaryScreen->isBoxMon && monId > sMonSummaryScreen->maxMonIndex))
        return;
    PlaySE(SE_RG_BALL_CLICK);
    sMonSummaryScreen->curMonIndex = monId;
    gTasks[taskId].data[0] = 0;
    gTasks[taskId].func = Task_ChangeSummaryMon;
}

static void Task_ChangeSummaryMon(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    switch (data[0])
    {
    case 0:
        StopCryAndClearCrySongs();
        SummaryScreen_DestroyAnimDelayTask();
        DestroySpriteAndFreeResources(&gSprites[sMonSummaryScreen->spriteIds[SPRITE_MON]]);
        DestroySmallSprites();
        CopyMonToSummaryStruct(&sMonSummaryScreen->currentMon);
        sMonSummaryScreen->switchCounter = 0;
        break;
    case 1:
        while (ExtractMonDataToSummaryStruct(&sMonSummaryScreen->currentMon) == FALSE);
        gMoveRelearnerState = MOVE_RELEARNER_LEVEL_UP_MOVES;
        UpdateMoveRelearnerState();
        DrawAll();
        CreateSmallSprites();
        data[1] = 0;
        break;
    case 2:
        sMonSummaryScreen->spriteIds[SPRITE_MON] = LoadMonGfxAndSprite(&sMonSummaryScreen->currentMon, &data[1]);
        if (sMonSummaryScreen->spriteIds[SPRITE_MON] == SPRITE_NONE)
            return;
        break;
    default:
        if (!MenuHelpers_ShouldWaitForLinkRecv())
        {
            data[0] = 0;
            gTasks[taskId].func = Task_HandleInput;
        }
        return;
    }
    data[0]++;
}

static void SetState(u32 state)
{
    sMonSummaryScreen->state = state;
    sMonSummaryScreen->cantForget = FALSE;
    DrawHeader();
    DrawPanel();
    DrawBottom();
}

static void ChangeTab(s32 delta)
{
    if (sMonSummaryScreen->summary.isEgg)
        return;
    PlaySE(SE_RG_BALL_CLICK);
    sMonSummaryScreen->tab = (sMonSummaryScreen->tab + delta + TAB_COUNT) % TAB_COUNT;
    DrawHeader();
    DrawPanel();
}

static void RememberMonForScript(void)
{
    if (sMonSummaryScreen->isBoxMon)
    {
        gSpecialVar_0x8004 = PC_MON_CHOSEN;
        gSpecialVar_MonBoxPos = sMonSummaryScreen->curMonIndex;
        gSpecialVar_MonBoxId = StorageGetCurrentBox();
    }
    else
    {
        gSpecialVar_0x8004 = sMonSummaryScreen->curMonIndex;
    }
}

static void Close(u8 taskId)
{
    StopPokemonAnimations();
    PlaySE(SE_RG_BALL_CLICK);
    BeginCloseSummaryScreen(taskId);
}

static bool32 TryOpenMoveRelearner(u8 taskId)
{
    if (!JOY_NEW(START_BUTTON) || !ShouldShowMoveRelearner())
        return FALSE;
    sMonSummaryScreen->callback = CB2_InitLearnMove;
    gRelearnMode = RELEARN_MODE_PSS_PAGE_BATTLE_MOVES;
    RememberMonForScript();
    Close(taskId);
    return TRUE;
}

static void HandleViewInput(u8 taskId)
{
    s32 lr = GetLRKeysPressed();

    if (JOY_NEW(DPAD_UP))
    {
        ChangeSummaryPokemon(taskId, -1);
    }
    else if (JOY_NEW(DPAD_DOWN))
    {
        ChangeSummaryPokemon(taskId, 1);
    }
    else if (JOY_NEW(DPAD_LEFT) || lr == MENU_L_PRESSED)
    {
        ChangeTab(-1);
    }
    else if (JOY_NEW(DPAD_RIGHT) || lr == MENU_R_PRESSED)
    {
        ChangeTab(1);
    }
    else if (JOY_NEW(A_BUTTON))
    {
        if (!sMonSummaryScreen->summary.isEgg && sMonSummaryScreen->summary.moves[0] != MOVE_NONE)
        {
            PlaySE(SE_RG_BALL_CLICK);
            sMonSummaryScreen->firstMoveIndex = 0;
            SetState(STATE_PICK);
        }
    }
    else if (JOY_NEW(B_BUTTON))
    {
        Close(taskId);
    }
    else if (JOY_NEW(SELECT_BUTTON) && sMonSummaryScreen->tab == TAB_INFO)
    {
        if (ShouldShowRename())
        {
            RememberMonForScript();
            sMonSummaryScreen->callback = CB2_PssChangePokemonNickname;
            Close(taskId);
        }
    }
    else if (DEBUG_POKEMON_SPRITE_VISUALIZER && JOY_NEW(SELECT_BUTTON) && !gMain.inBattle)
    {
        sMonSummaryScreen->callback = CB2_Pokemon_Sprite_Visualizer;
        StopPokemonAnimations();
        PlaySE(SE_RG_BALL_CLICK);
        CloseSummaryScreen(taskId);
    }
    else if (!sMonSummaryScreen->summary.isEgg)
    {
        TryOpenMoveRelearner(taskId);
    }
}

static bool8 HasMoreThanOneMove(void)
{
    u8 i;
    for (i = 1; i < MAX_MON_MOVES; i++)
    {
        if (sMonSummaryScreen->summary.moves[i] != 0)
            return TRUE;
    }
    return FALSE;
}

static void SwapMonMoves(struct Pokemon *mon, u8 moveIndex1, u8 moveIndex2)
{
    struct PokeSummary *summary = &sMonSummaryScreen->summary;

    enum Move move1 = summary->moves[moveIndex1];
    enum Move move2 = summary->moves[moveIndex2];
    u8 move1pp = summary->pp[moveIndex1];
    u8 move2pp = summary->pp[moveIndex2];
    u8 ppBonuses = summary->ppBonuses;

    // Calculate PP bonuses
    u8 ppUpMask1 = gPPUpGetMask[moveIndex1];
    u8 ppBonusMove1 = (ppBonuses & ppUpMask1) >> (moveIndex1 * 2);
    u8 ppUpMask2 = gPPUpGetMask[moveIndex2];
    u8 ppBonusMove2 = (ppBonuses & ppUpMask2) >> (moveIndex2 * 2);
    ppBonuses &= ~ppUpMask1;
    ppBonuses &= ~ppUpMask2;
    ppBonuses |= (ppBonusMove1 << (moveIndex2 * 2)) + (ppBonusMove2 << (moveIndex1 * 2));

    // Swap the moves
    SetMonData(mon, MON_DATA_MOVE1 + moveIndex1, &move2);
    SetMonData(mon, MON_DATA_MOVE1 + moveIndex2, &move1);
    SetMonData(mon, MON_DATA_PP1 + moveIndex1, &move2pp);
    SetMonData(mon, MON_DATA_PP1 + moveIndex2, &move1pp);
    SetMonData(mon, MON_DATA_PP_BONUSES, &ppBonuses);

    summary->moves[moveIndex1] = move2;
    summary->moves[moveIndex2] = move1;

    summary->pp[moveIndex1] = move2pp;
    summary->pp[moveIndex2] = move1pp;

    summary->ppBonuses = ppBonuses;
}

static void SwapBoxMonMoves(struct BoxPokemon *mon, u8 moveIndex1, u8 moveIndex2)
{
    struct PokeSummary *summary = &sMonSummaryScreen->summary;

    enum Move move1 = summary->moves[moveIndex1];
    enum Move move2 = summary->moves[moveIndex2];
    u8 move1pp = summary->pp[moveIndex1];
    u8 move2pp = summary->pp[moveIndex2];
    u8 ppBonuses = summary->ppBonuses;

    // Calculate PP bonuses
    u8 ppUpMask1 = gPPUpGetMask[moveIndex1];
    u8 ppBonusMove1 = (ppBonuses & ppUpMask1) >> (moveIndex1 * 2);
    u8 ppUpMask2 = gPPUpGetMask[moveIndex2];
    u8 ppBonusMove2 = (ppBonuses & ppUpMask2) >> (moveIndex2 * 2);
    ppBonuses &= ~ppUpMask1;
    ppBonuses &= ~ppUpMask2;
    ppBonuses |= (ppBonusMove1 << (moveIndex2 * 2)) + (ppBonusMove2 << (moveIndex1 * 2));

    // Swap the moves
    SetBoxMonData(mon, MON_DATA_MOVE1 + moveIndex1, &move2);
    SetBoxMonData(mon, MON_DATA_MOVE1 + moveIndex2, &move1);
    SetBoxMonData(mon, MON_DATA_PP1 + moveIndex1, &move2pp);
    SetBoxMonData(mon, MON_DATA_PP1 + moveIndex2, &move1pp);
    SetBoxMonData(mon, MON_DATA_PP_BONUSES, &ppBonuses);

    summary->moves[moveIndex1] = move2;
    summary->moves[moveIndex2] = move1;

    summary->pp[moveIndex1] = move2pp;
    summary->pp[moveIndex2] = move1pp;

    summary->ppBonuses = ppBonuses;
}

static bool8 CanReplaceMove(void)
{
    if (sMonSummaryScreen->firstMoveIndex == MAX_MON_MOVES
        || sMonSummaryScreen->newMove == MOVE_NONE
        || !CannotForgetMove(sMonSummaryScreen->summary.moves[sMonSummaryScreen->firstMoveIndex]))
        return TRUE;
    else
        return FALSE;
}

// De moves staan in een raster van 2 x 2; bij het vervangen staat de nieuwe move erboven.
static bool32 TryMoveCursor(u8 *index)
{
    bool32 hasNew = sMonSummaryScreen->state == STATE_REPLACE && sMonSummaryScreen->newMove != MOVE_NONE;
    s32 target = *index;

    if (*index == MAX_MON_MOVES)
    {
        if (JOY_NEW(DPAD_DOWN | DPAD_LEFT))
            target = 0;
        else if (JOY_NEW(DPAD_RIGHT))
            target = 1;
        else if (JOY_NEW(DPAD_UP))
            target = 2;
    }
    else if (JOY_NEW(DPAD_LEFT | DPAD_RIGHT))
    {
        target ^= 1;
    }
    else if (JOY_NEW(DPAD_UP))
    {
        target = (target < 2 && hasNew) ? MAX_MON_MOVES : target ^ 2;
    }
    else if (JOY_NEW(DPAD_DOWN))
    {
        target = (target >= 2 && hasNew) ? MAX_MON_MOVES : target ^ 2;
    }
    if (target == *index || GetShownMove(target) == MOVE_NONE)
        return FALSE;
    PlaySE(SE_RG_BALL_CLICK);
    *index = target;
    sMonSummaryScreen->cantForget = FALSE;
    DrawPanel();
    DrawBottom();
    return TRUE;
}

static void HandlePickInput(u8 taskId)
{
    if (TryMoveCursor(&sMonSummaryScreen->firstMoveIndex))
        return;
    if (JOY_NEW(A_BUTTON))
    {
        if (sMonSummaryScreen->lockMovesFlag)
        {
            PlaySE(SE_RG_BALL_CLICK);
            SetState(STATE_VIEW);
        }
        else if (HasMoreThanOneMove())
        {
            PlaySE(SE_RG_BALL_CLICK);
            sMonSummaryScreen->secondMoveIndex = sMonSummaryScreen->firstMoveIndex;
            SetState(STATE_SWAP);
        }
        else
        {
            PlaySE(SE_FAILURE);
        }
    }
    else if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_RG_BALL_CLICK);
        SetState(STATE_VIEW);
    }
    else
    {
        TryOpenMoveRelearner(taskId);
    }
}

static void HandleSwapInput(void)
{
    u32 first = sMonSummaryScreen->firstMoveIndex, second;

    if (TryMoveCursor(&sMonSummaryScreen->secondMoveIndex))
        return;
    if (!JOY_NEW(A_BUTTON | B_BUTTON))
        return;
    PlaySE(SE_RG_BALL_CLICK);
    second = sMonSummaryScreen->secondMoveIndex;
    if (JOY_NEW(A_BUTTON) && first != second)
    {
        if (!sMonSummaryScreen->isBoxMon)
            SwapMonMoves(&sMonSummaryScreen->monList.mons[sMonSummaryScreen->curMonIndex], first, second);
        else
            SwapBoxMonMoves(&sMonSummaryScreen->monList.boxMons[sMonSummaryScreen->curMonIndex], first, second);
        CopyMonToSummaryStruct(&sMonSummaryScreen->currentMon);
        sMonSummaryScreen->firstMoveIndex = second;
    }
    SetState(STATE_PICK);
}

static void HandleReplaceInput(u8 taskId)
{
    if (TryMoveCursor(&sMonSummaryScreen->firstMoveIndex))
        return;
    if (JOY_NEW(A_BUTTON))
    {
        if (CanReplaceMove() == TRUE)
        {
            sMoveSlotToReplace = sMonSummaryScreen->firstMoveIndex;
            gSpecialVar_0x8005 = sMoveSlotToReplace;
            gSpecialVar_Result = TRUE;
            Close(taskId);
        }
        else
        {
            PlaySE(SE_FAILURE);
            sMonSummaryScreen->cantForget = TRUE;
            DrawPanel();
        }
    }
    else if (JOY_NEW(B_BUTTON))
    {
        sMoveSlotToReplace = MAX_MON_MOVES;
        gSpecialVar_0x8005 = MAX_MON_MOVES;
        gSpecialVar_Result = FALSE;
        Close(taskId);
    }
}

static void Task_HandleInput(u8 taskId)
{
    if (MenuHelpers_ShouldWaitForLinkRecv() == TRUE || gPaletteFade.active)
        return;
    switch (sMonSummaryScreen->state)
    {
    case STATE_VIEW:
        HandleViewInput(taskId);
        break;
    case STATE_PICK:
        HandlePickInput(taskId);
        break;
    case STATE_SWAP:
        HandleSwapInput();
        break;
    case STATE_REPLACE:
        HandleReplaceInput(taskId);
        break;
    }
}

u8 GetMoveSlotToReplace(void)
{
    return sMoveSlotToReplace;
}

static void CB2_ReturnToSummaryScreenFromNamingScreen(void)
{
    SetBoxMonData(GetSelectedBoxMonFromPcOrParty(), MON_DATA_NICKNAME, gStringVar2);
    ShowPokemonSummaryScreen(SUMMARY_MODE_NORMAL, gParties[B_TRAINER_PLAYER], gSpecialVar_0x8004, gPartiesCount[B_TRAINER_PLAYER] - 1, gInitialSummaryScreenCallback);
}

static void CB2_PssChangePokemonNickname(void)
{
    ChangePokemonNicknameWithCallback(CB2_ReturnToSummaryScreenFromNamingScreen);
}
