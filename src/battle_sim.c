// Fully Ungrounded: battle sim (raamwerk).
// Aparte ROM uit dezelfde bron: `make battlesim` -> pokeemerald-sim.gba. Soorten, moves, abilities,
// items en de hele gevechtsmotor zijn dus altijd gelijk aan de hoofdgame. Dit bestand bevat alleen het
// sim-menu (hoofdmenu, teambouwer, random teams) en start gewone engine-gevechten.
// Uitleg en plan: docs/battle_sim/BATTLE_SIM.md
#include "global.h"
#include "battle_sim.h"

#if BATTLE_SIM

#include "battle.h"
#include "battle_main.h"
#include "battle_setup.h"
#include "bg.h"
#include "data.h"
#include "decompress.h"
#include "debug.h"
#include "event_data.h"
#include "gpu_regs.h"
#include "item.h"
#include "list_menu.h"
#include "mail.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "move.h"
#include "new_game.h"
#include "palette.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "pokemon_summary_screen.h"
#include "graphics.h"
#include "random.h"
#include "save.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "text_window.h"
#include "trainer_pokemon_sprites.h"
#include "window.h"
#include "constants/battle_ai.h"
#include "constants/items.h"
#include "constants/moves.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "constants/trainers.h"

// ---------------------------------------------------------------------------
// Instellingen
// ---------------------------------------------------------------------------

#define SIM_NUM_TEAMS   6   // team n staat in pc-box n (de pc is in de sim verder ongebruikt)
#define SIM_LIST_ROWS   7
#define SIM_MAX_LIST    1600
#define SIM_MOVE_BUF    600

enum SimLevelMode
{
    SIM_LEVEL_AS_BUILT,
    SIM_LEVEL_50,
    SIM_LEVEL_100,
    SIM_LEVEL_MODES,
};

enum SimAiMode
{
    SIM_AI_SMART,
    SIM_AI_PREDICT,
    SIM_AI_BASIC,
    SIM_AI_MODES,
};

enum SimPage
{
    PAGE_MAIN,
    PAGE_TEAMS,         // teamlijst (bouwer of teamkeuze voor een gevecht)
    PAGE_OPPONENT,      // tegenstander kiezen
    PAGE_SHOWCASE,      // showcase-team in een plek van de bouwer laden
    PAGE_TEAM,          // 6 plekken van een team
    PAGE_EDIT,          // één Pokémon bewerken
    PAGE_STATS,         // EV's of IV's
    PAGE_PICK_SPECIES,
    PAGE_PICK_MOVE,
    PAGE_PICK_ITEM,
    PAGE_COUNT,
};

enum
{
    MAIN_RANDOM_SINGLES,
    MAIN_RANDOM_DOUBLES,
    MAIN_TEAM_SINGLES,
    MAIN_TEAM_DOUBLES,
    MAIN_AGAIN,
    MAIN_BUILDER,
    MAIN_LEVEL,
    MAIN_AI,
    MAIN_SAVE,
    MAIN_COUNT,
};

enum
{
    EDIT_SPECIES,
    EDIT_LEVEL,
    EDIT_ITEM,
    EDIT_ABILITY,
    EDIT_NATURE,
    EDIT_MOVE1,
    EDIT_MOVE2,
    EDIT_MOVE3,
    EDIT_MOVE4,
    EDIT_EVS,
    EDIT_IVS,
    EDIT_SHINY,
    EDIT_REMOVE,
    EDIT_COUNT,
};

enum
{
    WIN_TITLE,
    WIN_LIST,
    WIN_INFO,
};

#define OPPONENT_RANDOM             0xFF
#define OPPONENT_RANDOM_UNGROUNDED  0xFE
#define OPPONENT_RANDOM_SHOWCASE    0xFD    // (ook als eigen team)
#define OPPONENT_UNGROUNDED         0x100   // + index in sSimUngroundedTrainers
#define OPPONENT_SHOWCASE           0x200   // + index in sSimShowcaseTrainers (ook als eigen team)
#define TEAM_LOAD_SHOWCASE          PARTY_SIZE // extra regel onder de zes plekken van een team

// Eén Pokémon zoals de bouwer hem kent (de sim-versie van een Showdown-set)
struct SimSet
{
    u16 species;
    u16 item;
    u16 moves[MAX_MON_MOVES];
    u8 level;
    u8 nature;
    u8 abilityNum;
    u8 shiny;
    u8 evs[NUM_STATS];
    u8 ivs[NUM_STATS];
};

struct SimState
{
    u8 page;
    u8 listTaskId;
    u8 battleKind;      // MAIN_RANDOM_* of MAIN_TEAM_* van het laatste gevecht
    u16 playerTeam;     // eigen team, OPPONENT_RANDOM_SHOWCASE of OPPONENT_SHOWCASE + n
    u16 opponentTeam;   // eigen team, OPPONENT_RANDOM(_UNGROUNDED/_SHOWCASE), OPPONENT_UNGROUNDED + n of OPPONENT_SHOWCASE + n
    u8 team;            // team in de bouwer
    u8 slot;            // plek in de bouwer
    u8 moveSlot;
    u8 statsIv;         // PAGE_STATS: FALSE = EV's, TRUE = IV's
    u8 pickForBattle;   // PAGE_TEAMS: TRUE = team kiezen voor een gevecht
    u8 levelMode;
    u8 aiMode;
    u8 hasLastBattle:1;
    u8 initDone:1;
    u8 newSlot:1;       // nieuwe Pokémon: na de soortkeuze naar de editor
    u8 lastOutcome;
    u8 typeSpriteIds[2];  // typeblokjes in het infovak (zoals in de game-menu's)
    u16 picSpriteId;
    u16 picSpecies;
    u8 picShiny;
    u16 scroll[PAGE_COUNT];
    u16 row[PAGE_COUNT];
    struct SimSet edit;
};

static EWRAM_DATA struct SimState sSim = {0};
EWRAM_DATA u8 gBattleSimAutoplay = FALSE; // testscripts: de AI speelt ook de spelerskant
static EWRAM_DATA struct Trainer sSimOpponent = {0};
static EWRAM_DATA struct ListMenuItem *sListItems = NULL;
static EWRAM_DATA u16 *sPickIds = NULL;          // soort/move/item per regel in de kieslijsten
static EWRAM_DATA u8 (*sRowText)[40] = NULL;     // tekst van de regels die we zelf opbouwen
static EWRAM_DATA u16 sSpeciesPool[SIM_MAX_LIST] = {0};   // alle soorten in de ROM (bouwer)
static EWRAM_DATA u16 sRandomPool[SIM_MAX_LIST] = {0};    // eindvormen voor random teams
static EWRAM_DATA u16 sSpeciesPoolCount = 0;
static EWRAM_DATA u16 sSpeciesPoolBst[SIM_MAX_LIST] = {0};      // BST per soort in sSpeciesPool (snel vervangen)
static EWRAM_DATA u8 sSpeciesPoolTypes[SIM_MAX_LIST][2] = {0};  // types; bit 7 van [0] = geen eindvorm
static EWRAM_DATA u8 sTilemap[BG_SCREEN_SIZE] = {0};
static EWRAM_DATA u16 sRandomPoolCount = 0;

static void Task_SimMenu(u8 taskId);
static void SimOpenPage(u8 page);
static void SimClosePage(void);
static void SimDrawInfo(s32 id);
static void SimHidePic(void);
static void CB2_BattleSim_AfterBattle(void);

// ---------------------------------------------------------------------------
// Teksten (in de ROM Engels, zoals de rest van de game)
// ---------------------------------------------------------------------------

static const u8 sText_Title[] = _("Battle Sim");
static const u8 sText_OpponentLost[] = _("Good battle!");
static const u8 sText_Teams[] = _("Team Builder");
static const u8 sText_ChooseTeam[] = _("Choose your team");
static const u8 sText_Opponent[] = _("Choose the opponent");
static const u8 sText_Team[] = _("Team {STR_VAR_1}");
static const u8 sText_Edit[] = _("Edit Pokémon");
static const u8 sText_Evs[] = _("EVs  (L/R: 0 or max)");
static const u8 sText_Ivs[] = _("IVs  (L/R: 0 or max)");
static const u8 sText_PickSpecies[] = _("Species  (L/R: page)");
static const u8 sText_PickMove[] = _("Move  (L/R: page)");
static const u8 sText_PickItem[] = _("Item  (L/R: page)");
static const u8 sText_Empty[] = _("- empty -");
static const u8 sText_None[] = _("(none)");
static const u8 sText_RandomTeam[] = _("Random team");
static const u8 sText_Saved[] = _("Saved.");
static const u8 sText_Won[] = _("Last battle:\nwon");
static const u8 sText_Lost[] = _("Last battle:\nlost");
static const u8 sText_Draw[] = _("Last battle:\ndraw");
static const u8 sText_Forfeited[] = _("Last battle:\nforfeited");
static const u8 sText_SaveFailed[] = _("Saving failed!");
static const u8 sText_RandomShowcase[] = _("Random showcase");
static const u8 sText_LoadShowcase[] = _("Load showcase team");
static const u8 sText_ReplaceTeam[] = _("Replace Team {STR_VAR_1} with");

static const u8 *const sMainNames[MAIN_COUNT] =
{
    [MAIN_RANDOM_SINGLES] = COMPOUND_STRING("Random Singles"),
    [MAIN_RANDOM_DOUBLES] = COMPOUND_STRING("Random Doubles"),
    [MAIN_TEAM_SINGLES]   = COMPOUND_STRING("Team Singles"),
    [MAIN_TEAM_DOUBLES]   = COMPOUND_STRING("Team Doubles"),
    [MAIN_AGAIN]          = COMPOUND_STRING("Play again"),
    [MAIN_BUILDER]        = COMPOUND_STRING("Team Builder"),
    [MAIN_LEVEL]          = NULL, // opgebouwd
    [MAIN_AI]             = NULL, // opgebouwd
    [MAIN_SAVE]           = COMPOUND_STRING("Save"),
};

static const u8 *const sMainInfo[MAIN_COUNT] =
{
    [MAIN_RANDOM_SINGLES] = COMPOUND_STRING("Two random\nteams of six.\nSingles."),
    [MAIN_RANDOM_DOUBLES] = COMPOUND_STRING("Two random\nteams of six.\nDoubles."),
    [MAIN_TEAM_SINGLES]   = COMPOUND_STRING("Your team or\na showcase\nvs. any foe.\nSingles."),
    [MAIN_TEAM_DOUBLES]   = COMPOUND_STRING("Your team or\na showcase\nvs. any foe.\nDoubles."),
    [MAIN_AGAIN]          = COMPOUND_STRING("Repeat last\nbattle setup.\nRandom teams\nare new."),
    [MAIN_BUILDER]        = COMPOUND_STRING("Build up to\nsix teams.\nThey live in\nthe PC boxes."),
    [MAIN_LEVEL]          = COMPOUND_STRING("{LEFT_ARROW}{RIGHT_ARROW}: level.\nAs built:\nrandom teams\nare Lv 100."),
    [MAIN_AI]             = COMPOUND_STRING("{LEFT_ARROW}{RIGHT_ARROW}: how the\nfoe thinks."),
    [MAIN_SAVE]           = COMPOUND_STRING("Save teams."),
};

static const u8 *const sLevelModeNames[SIM_LEVEL_MODES] =
{
    [SIM_LEVEL_AS_BUILT] = COMPOUND_STRING("As built"),
    [SIM_LEVEL_50]       = COMPOUND_STRING("50"),
    [SIM_LEVEL_100]      = COMPOUND_STRING("100"),
};

static const u8 *const sAiModeNames[SIM_AI_MODES] =
{
    [SIM_AI_SMART]   = COMPOUND_STRING("Smart"),
    [SIM_AI_PREDICT] = COMPOUND_STRING("Smart+Predict"),
    [SIM_AI_BASIC]   = COMPOUND_STRING("Basic"),
};

static const u64 sAiModeFlags[SIM_AI_MODES] =
{
    [SIM_AI_SMART]   = AI_FLAG_SMART_TRAINER,
    [SIM_AI_PREDICT] = AI_FLAG_SMART_TRAINER | AI_FLAG_PREDICTION,
    [SIM_AI_BASIC]   = AI_FLAG_BASIC_TRAINER,
};

static const u8 *const sStatNames[NUM_STATS] =
{
    COMPOUND_STRING("HP"),
    COMPOUND_STRING("Atk"),
    COMPOUND_STRING("Def"),
    COMPOUND_STRING("Spe"),
    COMPOUND_STRING("SpA"),
    COMPOUND_STRING("SpD"),
};

static const u8 *const sOpponentNames[] =
{
    COMPOUND_STRING("Alex"),
    COMPOUND_STRING("Robin"),
    COMPOUND_STRING("Sam"),
    COMPOUND_STRING("Noa"),
    COMPOUND_STRING("Kai"),
    COMPOUND_STRING("Luca"),
    COMPOUND_STRING("Mila"),
    COMPOUND_STRING("Yara"),
};

// Items voor random teams (gangbare competitieve items)
static const u16 sRandomItems[] =
{
    ITEM_LEFTOVERS,
    ITEM_LIFE_ORB,
    ITEM_CHOICE_BAND,
    ITEM_CHOICE_SPECS,
    ITEM_CHOICE_SCARF,
    ITEM_FOCUS_SASH,
    ITEM_SITRUS_BERRY,
    ITEM_LUM_BERRY,
    ITEM_ASSAULT_VEST,
    ITEM_HEAVY_DUTY_BOOTS,
    ITEM_ROCKY_HELMET,
    ITEM_EXPERT_BELT,
};

static const u8 sEnvironments[] =
{
    BATTLE_ENVIRONMENT_GRASS,
    BATTLE_ENVIRONMENT_LONG_GRASS,
    BATTLE_ENVIRONMENT_SAND,
    BATTLE_ENVIRONMENT_MOUNTAIN,
    BATTLE_ENVIRONMENT_CAVE,
    BATTLE_ENVIRONMENT_BUILDING,
    BATTLE_ENVIRONMENT_PLAIN,
};

// ---------------------------------------------------------------------------
// Scherm
// ---------------------------------------------------------------------------

#define FRAME_TILE  1
#define FRAME_PAL   14
#define TEXT_PAL    15

static const struct BgTemplate sSimBgTemplates[] =
{
    {
        .bg = 0,
        .charBaseIndex = 0,
        .mapBaseIndex = 31,
        .screenSize = 0,
        .paletteMode = 0,
        .priority = 1,
        .baseTile = 0,
    },
};

static const struct WindowTemplate sSimWindowTemplates[] =
{
    [WIN_TITLE] = {
        .bg = 0,
        .tilemapLeft = 1,
        .tilemapTop = 1,
        .width = 28,
        .height = 2,
        .paletteNum = TEXT_PAL,
        .baseBlock = 10,
    },
    [WIN_LIST] = {
        .bg = 0,
        .tilemapLeft = 1,
        .tilemapTop = 5,
        .width = 17,
        .height = 14,
        .paletteNum = TEXT_PAL,
        .baseBlock = 10 + 28 * 2,
    },
    [WIN_INFO] = {
        .bg = 0,
        .tilemapLeft = 20,
        .tilemapTop = 5,
        .width = 9,
        .height = 14,
        .paletteNum = TEXT_PAL,
        .baseBlock = 10 + 28 * 2 + 17 * 14,
    },
    DUMMY_WIN_TEMPLATE
};

#define PIC_X   (20 * 8 + 36)
#define PIC_Y   (5 * 8 + 32)
#define PIC_NONE 0xFFFF

static const u16 sSimBgColor[] = {RGB(5, 7, 12)};

static void VBlankCB_Sim(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void MainCB2_Sim(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void SimPrint(u8 windowId, const u8 *text, u8 x, u8 y)
{
    AddTextPrinterParameterized(windowId, FONT_NORMAL, text, x, y, TEXT_SKIP_DRAW, NULL);
}

static void SimSetTitle(const u8 *text)
{
    FillWindowPixelBuffer(WIN_TITLE, PIXEL_FILL(1));
    StringExpandPlaceholders(gStringVar4, text);
    SimPrint(WIN_TITLE, gStringVar4, 2, 1);
    CopyWindowToVram(WIN_TITLE, COPYWIN_FULL);
}

// ---------------------------------------------------------------------------
// Soortenlijsten
// ---------------------------------------------------------------------------

static bool32 SimIsFullyEvolved(u32 species)
{
    const struct Evolution *evos = GetSpeciesEvolutions(species);
    u32 i;

    // evolueren pas als hun gebied er is, dus nog zonder evolutie in de data
    if (species == SPECIES_PURRPILLAR || species == SPECIES_GNOMAD)
        return FALSE;
    for (i = 0; evos != NULL && evos[i].method != EVOLUTIONS_END; i++)
        if (IsSpeciesEnabled(evos[i].targetSpecies)) // evolutie die uit de ROM is telt niet
            return FALSE;
    return TRUE;
}

// Blijvende vormen met eigen stats, types, abilities of moves (dus geen gevechts- of kleurvormen)
static bool32 SimIsPermanentForm(u32 species)
{
    switch (species)
    {
    case SPECIES_ORICORIO_POM_POM:
    case SPECIES_ORICORIO_PAU:
    case SPECIES_ORICORIO_SENSU:
    case SPECIES_ORICORIO_SAMBA:
    case SPECIES_ORICORIO_TANGO:
    case SPECIES_ORICORIO_CUMBIA:
    case SPECIES_ROTOM_HEAT:
    case SPECIES_ROTOM_WASH:
    case SPECIES_ROTOM_FROST:
    case SPECIES_ROTOM_FAN:
    case SPECIES_ROTOM_MOW:
    case SPECIES_ROTOM_DJ:
    case SPECIES_DEOXYS_ATTACK:
    case SPECIES_DEOXYS_DEFENSE:
    case SPECIES_DEOXYS_SPEED:
    case SPECIES_URSALUNA_BLOODMOON:
    case SPECIES_BASCULIN_BLUE_STRIPED:
    case SPECIES_BASCULIN_WHITE_STRIPED:
    case SPECIES_BASCULEGION_F:
    case SPECIES_TOXTRICITY_LOW_KEY:
    case SPECIES_SQUAWKABILLY_YELLOW:
    case SPECIES_SQUAWKABILLY_WHITE:
        return TRUE;
    default:
        return FALSE;
    }
}

// Soorten die je in de bouwer kunt kiezen: alles wat in de ROM aanstaat, zonder vormen die alleen in
// een gevecht bestaan (Mega, Gmax, Totem enz.). Regionale vormen mogen wel.
static bool32 SimIsBuildableSpecies(u32 species)
{
    const struct SpeciesInfo *info;
    const u16 *forms;

    if (species == SPECIES_NONE || species == SPECIES_EGG || !IsSpeciesEnabled(species))
        return FALSE;
    info = &gSpeciesInfo[species];
    if (info->isTotem || info->isMegaEvolution || info->isPrimalReversion || info->isUltraBurst
     || info->isGigantamax || info->isTeraForm)
        return FALSE;
    forms = info->formSpeciesIdTable;
    if (forms != NULL && forms[0] != species
     && !SimIsPermanentForm(species)
     && !info->isAlolanForm && !info->isGalarianForm && !info->isHisuianForm && !info->isPaldeanForm)
        return FALSE;
    return TRUE;
}

static void SimBuildPools(void)
{
    u32 species;

    if (sSpeciesPoolCount != 0)
        return;
    for (species = 1; species < NUM_SPECIES && sSpeciesPoolCount < SIM_MAX_LIST; species++)
    {
        if (!SimIsBuildableSpecies(species))
            continue;
        sSpeciesPoolBst[sSpeciesPoolCount] = GetSpeciesBaseStatTotal(species);
        sSpeciesPoolTypes[sSpeciesPoolCount][0] = GetSpeciesType(species, 0) | (SimIsFullyEvolved(species) ? 0 : 0x80);
        sSpeciesPoolTypes[sSpeciesPoolCount][1] = GetSpeciesType(species, 1);
        sSpeciesPool[sSpeciesPoolCount++] = species;
        if (SimIsFullyEvolved(species)
         && !gSpeciesInfo[species].isRestrictedLegendary
         && !gSpeciesInfo[species].isMythical)
            sRandomPool[sRandomPoolCount++] = species;
    }
}

// Alle moves die een soort kan leren (level-up, tutor/TM en egg, ook via zijn voorevoluties), zonder
// dubbele. Geeft het aantal.
static u32 SimGetLearnableMoves(u32 species, u16 *out, u32 max)
{
    static EWRAM_DATA u8 seen[(MOVES_COUNT + 7) / 8] = {0};
    const struct LevelUpMove *levelUp;
    const u16 *teach, *egg;
    u32 count = 0, i, move, stage;

    memset(seen, 0, sizeof(seen));
#define ADD_MOVE(m)                                                     \
    {                                                                   \
        move = (m);                                                     \
        if (move != MOVE_NONE && move < MOVES_COUNT && count < max     \
         && !(seen[move / 8] & (1 << (move % 8))))                      \
        {                                                               \
            seen[move / 8] |= 1 << (move % 8);                          \
            out[count++] = move;                                        \
        }                                                               \
    }
    for (stage = 0; stage < 3 && species != SPECIES_NONE; stage++, species = GetSpeciesPreEvolution(species))
    {
        levelUp = GetSpeciesLevelUpLearnset(species);
        teach = GetSpeciesTeachableLearnset(species);
        egg = GetSpeciesEggMoves(species);
        for (i = 0; levelUp != NULL && levelUp[i].move != LEVEL_UP_MOVE_END; i++)
            ADD_MOVE(levelUp[i].move);
        for (i = 0; teach != NULL && teach[i] != MOVE_UNAVAILABLE; i++)
            ADD_MOVE(teach[i]);
        for (i = 0; egg != NULL && egg[i] != MOVE_UNAVAILABLE; i++)
            ADD_MOVE(egg[i]);
    }
#undef ADD_MOVE
    return count;
}

// ---------------------------------------------------------------------------
// Sets <-> Pokémon
// ---------------------------------------------------------------------------

static u32 SimValidAbilityNum(u32 species, u32 abilityNum)
{
    if (abilityNum < NUM_ABILITY_SLOTS && GetSpeciesAbility(species, abilityNum) != ABILITY_NONE)
        return abilityNum;
    return 0;
}

static void SimSetToMon(const struct SimSet *set, struct Pokemon *mon, u32 levelOverride)
{
    u32 i, level = levelOverride ? levelOverride : set->level;
    u32 personality = GetMonPersonality(set->species, MON_GENDER_RANDOM, set->nature, RANDOM_UNOWN_LETTER);
    u32 value;

    CreateMon(mon, set->species, level, personality, OTID_STRUCT_PLAYER_ID);
    value = set->item;
    SetMonData(mon, MON_DATA_HELD_ITEM, &value);
    value = SimValidAbilityNum(set->species, set->abilityNum);
    SetMonData(mon, MON_DATA_ABILITY_NUM, &value);
    value = set->shiny;
    SetMonData(mon, MON_DATA_IS_SHINY, &value);
    for (i = 0; i < NUM_STATS; i++)
    {
        value = set->evs[i];
        SetMonData(mon, MON_DATA_HP_EV + i, &value);
        value = set->ivs[i];
        SetMonData(mon, MON_DATA_HP_IV + i, &value);
    }
    for (i = 0; i < MAX_MON_MOVES; i++)
        SetMonMoveSlot(mon, set->moves[i], i);
    CalculateMonStats(mon);
}

static void SimBoxToSet(struct BoxPokemon *box, struct SimSet *set)
{
    u32 i;

    set->species = GetBoxMonData(box, MON_DATA_SPECIES);
    set->item = GetBoxMonData(box, MON_DATA_HELD_ITEM);
    set->level = GetLevelFromBoxMonExp(box);
    set->nature = GetNatureFromPersonality(GetBoxMonData(box, MON_DATA_PERSONALITY));
    set->abilityNum = GetBoxMonData(box, MON_DATA_ABILITY_NUM);
    set->shiny = GetBoxMonData(box, MON_DATA_IS_SHINY);
    for (i = 0; i < NUM_STATS; i++)
    {
        set->evs[i] = GetBoxMonData(box, MON_DATA_HP_EV + i);
        set->ivs[i] = GetBoxMonData(box, MON_DATA_HP_IV + i);
    }
    for (i = 0; i < MAX_MON_MOVES; i++)
        set->moves[i] = GetBoxMonData(box, MON_DATA_MOVE1 + i);
}

static struct BoxPokemon *SimBoxMon(u32 team, u32 slot)
{
    return &gPokemonStoragePtr->boxes[team][slot];
}

static bool32 SimSlotFilled(u32 team, u32 slot)
{
    return GetBoxMonData(SimBoxMon(team, slot), MON_DATA_SPECIES) != SPECIES_NONE;
}

static u32 SimTeamCount(u32 team)
{
    u32 i, count = 0;
    for (i = 0; i < PARTY_SIZE; i++)
        if (SimSlotFilled(team, i))
            count++;
    return count;
}

static void SimStoreEdit(void)
{
    struct Pokemon *mon = AllocZeroed(sizeof(struct Pokemon));
    SimSetToMon(&sSim.edit, mon, 0);
    *SimBoxMon(sSim.team, sSim.slot) = mon->box;
    Free(mon);
}

static void SimDefaultSet(struct SimSet *set, u32 species)
{
    struct Pokemon *mon = AllocZeroed(sizeof(struct Pokemon));
    u32 i;

    CreateMon(mon, species, MAX_LEVEL, 0, OTID_STRUCT_PLAYER_ID);
    GiveMonInitialMoveset(mon); // standaardmoves = laatste level-up-moves
    set->species = species;
    set->level = MAX_LEVEL;
    set->abilityNum = SimValidAbilityNum(species, set->abilityNum);
    for (i = 0; i < MAX_MON_MOVES; i++)
        set->moves[i] = GetMonData(mon, MON_DATA_MOVE1 + i);
    Free(mon);
}

static void SimNewSet(struct SimSet *set, u32 species)
{
    u32 i;
    memset(set, 0, sizeof(*set));
    for (i = 0; i < NUM_STATS; i++)
        set->ivs[i] = MAX_PER_STAT_IVS;
    set->nature = NATURE_HARDY;
    SimDefaultSet(set, species);
}

// ---------------------------------------------------------------------------
// Random teams
// ---------------------------------------------------------------------------

// Moves die in een willekeurige set (bijna) nooit werken: voorwaarde of partner nodig.
static bool32 SimMoveUselessInRandomSet(u32 move)
{
    switch (GetMoveEffect(move))
    {
    case EFFECT_BELCH:
    case EFFECT_LAST_RESORT:
    case EFFECT_SNORE:
    case EFFECT_SLEEP_TALK:
    case EFFECT_DREAM_EATER:
    case EFFECT_NATURAL_GIFT:
    case EFFECT_SPIT_UP:
    case EFFECT_SWALLOW:
    case EFFECT_SYNCHRONOISE:
    case EFFECT_HELPING_HAND:
    case EFFECT_ALLY_SWITCH:
    case EFFECT_AFTER_YOU:
    case EFFECT_FLING:
    case EFFECT_STEEL_ROLLER:
    case EFFECT_AURORA_VEIL:
    case EFFECT_FAIL_IF_NOT_ARG_TYPE:
    case EFFECT_SHELL_TRAP:
    case EFFECT_RECYCLE:
    case EFFECT_STUFF_CHEEKS:
    case EFFECT_TEATIME:
        return TRUE;
    default:
        return FALSE;
    }
}

static bool32 SimItemBlocksStatusMoves(u32 item)
{
    return item == ITEM_ASSAULT_VEST || item == ITEM_CHOICE_BAND
        || item == ITEM_CHOICE_SPECS || item == ITEM_CHOICE_SCARF;
}

// Choice Band bij een special set (of andersom) en een nature die de gebruikte aanvalsstat verlaagt zijn zonde
static bool32 SimItemFitsAttacks(u32 item, u32 physical, u32 special)
{
    if (item == ITEM_CHOICE_BAND)
        return special == 0;
    if (item == ITEM_CHOICE_SPECS)
        return physical == 0;
    return TRUE;
}

static void SimRandomSet(struct SimSet *set, u32 species, u16 *moveBuf)
{
    u32 count, i, j, tries, move;
    u32 type1 = GetSpeciesType(species, 0), type2 = GetSpeciesType(species, 1);
    u32 picked = 0, physical = 0, special = 0;
    u32 mainCategory = gSpeciesInfo[species].baseAttack >= gSpeciesInfo[species].baseSpAttack ? DAMAGE_CATEGORY_PHYSICAL : DAMAGE_CATEGORY_SPECIAL;
    bool32 status = FALSE;

    memset(set, 0, sizeof(*set));
    set->species = species;
    set->level = MAX_LEVEL;
    set->nature = Random() % NUM_NATURES;
    do
    {
        set->abilityNum = Random() % NUM_ABILITY_SLOTS;
    } while (GetSpeciesAbility(species, set->abilityNum) == ABILITY_NONE);
    set->item = sRandomItems[Random() % ARRAY_COUNT(sRandomItems)];
    for (i = 0; i < NUM_STATS; i++)
    {
        set->evs[i] = 84; // 6 x 84 = 504, zoals Showdown Random Battles
        set->ivs[i] = MAX_PER_STAT_IVS;
    }

    count = SimGetLearnableMoves(species, moveBuf, SIM_MOVE_BUF);
    // eerst twee aanvallen van het eigen type, dan willekeurig (zonder dubbele)
    for (tries = 0; tries < 200 && picked < MAX_MON_MOVES && count != 0; tries++)
    {
        bool32 dup = FALSE;
        move = moveBuf[Random() % count];
        if (SimMoveUselessInRandomSet(move))
            continue;
        if (picked < 2 && (GetMovePower(move) < 60
                           || (GetMoveType(move) != type1 && GetMoveType(move) != type2)))
            continue;
        if (tries < 150 && GetMovePower(move) != 0 && GetMoveCategory(move) != mainCategory)
            continue; // aanvallen met de beste aanvalsstat (lukt dat niet, dan alles)
        if (picked >= 2 && tries < 150 && GetMovePower(move) == 0 && (Random() % 2))
            continue; // iets meer aanvallen dan statusmoves
        for (j = 0; j < picked; j++)
            if (set->moves[j] == move)
                dup = TRUE;
        if (!dup)
            set->moves[picked++] = move;
    }
    for (i = 0; i < count && picked < MAX_MON_MOVES; i++)
    {
        bool32 dup = SimMoveUselessInRandomSet(moveBuf[i]);
        for (j = 0; j < picked; j++)
            if (set->moves[j] == moveBuf[i])
                dup = TRUE;
        if (!dup)
            set->moves[picked++] = moveBuf[i];
    }
    for (i = 0; i < picked; i++)
    {
        if (GetMoveCategory(set->moves[i]) == DAMAGE_CATEGORY_STATUS)
            status = TRUE;
        else if (GetMoveCategory(set->moves[i]) == DAMAGE_CATEGORY_PHYSICAL)
            physical++;
        else
            special++;
    }
    // statusmoves + Assault Vest of Choice-item gaat niet samen: ander item kiezen
    while ((status && SimItemBlocksStatusMoves(set->item)) || !SimItemFitsAttacks(set->item, physical, special))
        set->item = sRandomItems[Random() % ARRAY_COUNT(sRandomItems)];
    while ((physical > special && gNaturesInfo[set->nature].statDown == STAT_ATK && gNaturesInfo[set->nature].statUp != STAT_ATK)
        || (special > physical && gNaturesInfo[set->nature].statDown == STAT_SPATK && gNaturesInfo[set->nature].statUp != STAT_SPATK))
        set->nature = Random() % NUM_NATURES;
}

static void SimRandomParty(struct Pokemon *party, u32 level)
{
    u16 *moveBuf = Alloc(SIM_MOVE_BUF * sizeof(u16));
    struct SimSet set;
    u16 chosen[PARTY_SIZE];
    u32 i, j, species;

    SimBuildPools();
    ZeroPartyMons(party);
    for (i = 0; i < PARTY_SIZE; i++)
    {
        bool32 dup;
        do // soortclausule: geen dubbele soorten (ook geen twee vormen van dezelfde)
        {
            species = sRandomPool[Random() % sRandomPoolCount];
            dup = FALSE;
            for (j = 0; j < i; j++)
                if (gSpeciesInfo[chosen[j]].natDexNum == gSpeciesInfo[species].natDexNum)
                    dup = TRUE;
        } while (dup);
        chosen[i] = species;
        SimRandomSet(&set, species, moveBuf);
        SimSetToMon(&set, &party[i], level);
    }
    Free(moveBuf);
}

static void SimTeamParty(struct Pokemon *party, u32 team, u32 level)
{
    struct SimSet set;
    u32 i, n = 0;

    ZeroPartyMons(party);
    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (!SimSlotFilled(team, i))
            continue;
        SimBoxToSet(SimBoxMon(team, i), &set);
        SimSetToMon(&set, &party[n++], level);
    }
}

// ---------------------------------------------------------------------------
// Ungrounded-teams (Battle Stadium-pool, Jordi 17 dec)
// ---------------------------------------------------------------------------

struct SimSpeciesHint
{
    u16 species;
    u8 type1;
    u8 type2;
    u16 bst;
};

#include "data/battle_sim/ungrounded_teams.h"
#include "data/battle_sim/showcase_teams.h"

#define SIM_NUM_UNGROUNDED ARRAY_COUNT(sSimUngroundedTrainers)

static EWRAM_DATA struct TrainerMon sSimOpponentMons[PARTY_SIZE] = {0};
static EWRAM_DATA u16 sSimReplaced[SIM_NUM_UNGROUNDED][PARTY_SIZE] = {0}; // vervangingen, één keer berekend
static EWRAM_DATA u8 sSimReplacedDone[(SIM_NUM_UNGROUNDED + 7) / 8] = {0};

static const struct SimSpeciesHint *SimFindHint(u32 species)
{
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sSimSpeciesHints); i++)
        if (sSimSpeciesHints[i].species == species)
            return &sSimSpeciesHints[i];
    return NULL;
}

// Soort die niet (meer) in de ROM zit -> een vergelijkbare: zelfde types, BST zo dicht mogelijk,
// liefst een eindvorm en geen soort die al in het team zit. Vast (geen toeval), zodat de lijst en het
// gevecht hetzelfde tonen.
static u32 SimReplaceSpecies(u32 species, const u16 *taken, u32 takenCount)
{
    const struct SimSpeciesHint *hint = SimFindHint(species);
    u32 i, j, best = SPECIES_NONE, bestScore = 0xFFFFFFFF;

    SimBuildPools();
    for (i = 0; i < sSpeciesPoolCount; i++)
    {
        u32 cand = sSpeciesPool[i], score, t1, t2;
        bool32 dup = FALSE;
        for (j = 0; j < takenCount; j++)
            if (taken[j] == cand)
                dup = TRUE;
        if (dup)
            continue;
        if (hint == NULL)
        {
            score = ((cand * 2654435761u) ^ species) & 0xFFFF; // vaste "willekeurige" keuze
        }
        else
        {
            t1 = sSpeciesPoolTypes[i][0] & 0x7F;
            t2 = sSpeciesPoolTypes[i][1];
            score = sSpeciesPoolBst[i] > hint->bst ? sSpeciesPoolBst[i] - hint->bst : hint->bst - sSpeciesPoolBst[i];
            if (!((t1 == hint->type1 && t2 == hint->type2) || (t1 == hint->type2 && t2 == hint->type1)))
            {
                if (t1 == hint->type1 || t2 == hint->type1)
                    score += 60;
                else if (t1 == hint->type2 || t2 == hint->type2)
                    score += 100;
                else
                    score += 400;
            }
        }
        if (sSpeciesPoolTypes[i][0] & 0x80) // geen eindvorm
            score += 80;
        if (score < bestScore)
        {
            bestScore = score;
            best = cand;
        }
    }
    return best;
}

// Zet het team van Ungrounded-trainer n klaar in sSimOpponentMons (met vervangingen). Geeft het aantal.
static u32 SimPrepareUngroundedMons(u32 n)
{
    const struct Trainer *trainer = &sSimUngroundedTrainers[n];
    u32 i, count = trainer->partySize > PARTY_SIZE ? PARTY_SIZE : trainer->partySize;
    u16 taken[PARTY_SIZE];

    if (!(sSimReplacedDone[n / 8] & (1 << (n % 8))))
    {
        for (i = 0; i < count; i++)
            taken[i] = trainer->party[i].species;
        for (i = 0; i < count; i++)
        {
            if (!IsSpeciesEnabled(trainer->party[i].species))
                taken[i] = SimReplaceSpecies(trainer->party[i].species, taken, count);
            sSimReplaced[n][i] = taken[i];
        }
        sSimReplacedDone[n / 8] |= 1 << (n % 8);
    }
    for (i = 0; i < count; i++)
    {
        u32 slot;
        sSimOpponentMons[i] = trainer->party[i];
        sSimOpponentMons[i].species = sSimReplaced[n][i];
        // ability die de (vervangen of herziene) soort niet heeft: standaard-ability (anders stopt de engine)
        for (slot = 0; slot < NUM_ABILITY_SLOTS; slot++)
            if (GetSpeciesAbility(sSimOpponentMons[i].species, slot) == sSimOpponentMons[i].ability)
                break;
        if (slot == NUM_ABILITY_SLOTS)
            sSimOpponentMons[i].ability = ABILITY_NONE;
    }
    return count;
}

static void SimUngroundedParty(u32 n, u32 level)
{
    const struct Trainer *trainer = &sSimUngroundedTrainers[n];
    u32 i, count, exp;

    count = SimPrepareUngroundedMons(n);
    sSimOpponent = *trainer;
    sSimOpponent.party = sSimOpponentMons;
    sSimOpponent.partySize = count;
    sSimOpponent.poolSize = 0;
    sSimOpponent.overrideTrainer = 0;
    // foto's van Ungrounded-personages die niet meer in de ROM zitten: Cooltrainer van het juiste geslacht
    if (sSimOpponent.trainerPic == TRAINER_PIC_COOLTRAINER_M && sSimOpponent.gender == TRAINER_GENDER_FEMALE)
        sSimOpponent.trainerPic = TRAINER_PIC_COOLTRAINER_F;
    CreateNPCTrainerPartyFromTrainer(gParties[B_TRAINER_OPPONENT_A], &sSimOpponent);
    if (level != 0)
    {
        for (i = 0; i < count; i++)
        {
            struct Pokemon *mon = &gParties[B_TRAINER_OPPONENT_A][i];
            exp = gExperienceTables[gSpeciesInfo[GetMonData(mon, MON_DATA_SPECIES)].growthRate][level];
            SetMonData(mon, MON_DATA_EXP, &exp);
            CalculateMonStats(mon);
        }
    }
}

// ---------------------------------------------------------------------------
// Showcase-teams (kant-en-klaar, voor jezelf en als tegenstander; src/data/battle_sim/showcase.party)
// ---------------------------------------------------------------------------

#define SIM_NUM_SHOWCASE ARRAY_COUNT(sSimShowcaseTrainers)

static void SimTrainerMonToSet(const struct TrainerMon *mon, struct SimSet *set)
{
    static const u8 sEvOrder[NUM_STATS] = {STAT_HP, STAT_ATK, STAT_DEF, STAT_SPATK, STAT_SPDEF, STAT_SPEED}; // Showdown-volgorde
    u32 i;

    memset(set, 0, sizeof(*set));
    set->species = mon->species;
    set->item = mon->heldItem;
    set->level = mon->lvl;
    set->nature = mon->nature;
    set->shiny = mon->isShiny;
    for (i = 0; i < NUM_ABILITY_SLOTS; i++)
        if (mon->ability != ABILITY_NONE && GetSpeciesAbility(mon->species, i) == mon->ability)
            set->abilityNum = i;
    for (i = 0; i < NUM_STATS; i++)
    {
        if (mon->ev != NULL)
            set->evs[sEvOrder[i]] = mon->ev[i];
        set->ivs[i] = (mon->iv >> (5 * i)) & MAX_PER_STAT_IVS;
    }
    for (i = 0; i < MAX_MON_MOVES; i++)
        set->moves[i] = mon->moves[i];
}

static bool32 SimShowcaseIsDoubles(u32 n)
{
    return sSimShowcaseTrainers[n].battleType == TRAINER_BATTLE_TYPE_DOUBLES;
}

static bool32 SimIsDoublesKind(void)
{
    return sSim.battleKind == MAIN_RANDOM_DOUBLES || sSim.battleKind == MAIN_TEAM_DOUBLES;
}

static void SimShowcaseParty(struct Pokemon *party, u32 n, u32 level)
{
    struct SimSet set;
    u32 i;

    ZeroPartyMons(party);
    for (i = 0; i < sSimShowcaseTrainers[n].partySize; i++)
    {
        SimTrainerMonToSet(&sSimShowcaseTrainers[n].party[i], &set);
        SimSetToMon(&set, &party[i], level);
    }
}

// Willekeurig showcase-team voor dit soort gevecht, niet hetzelfde als `not`
static u32 SimRandomShowcase(u32 not)
{
    u32 n;
    do
    {
        n = Random() % SIM_NUM_SHOWCASE;
    } while (n == not || SimShowcaseIsDoubles(n) != SimIsDoublesKind());
    return n;
}

static void SimLoadShowcase(u32 team, u32 n)
{
    struct Pokemon *mon = AllocZeroed(sizeof(struct Pokemon));
    struct SimSet set;
    u32 i;

    for (i = 0; i < PARTY_SIZE; i++)
    {
        ZeroBoxMonData(SimBoxMon(team, i));
        if (i >= sSimShowcaseTrainers[n].partySize)
            continue;
        SimTrainerMonToSet(&sSimShowcaseTrainers[n].party[i], &set);
        SimSetToMon(&set, mon, 0);
        *SimBoxMon(team, i) = mon->box;
    }
    Free(mon);
}

// ---------------------------------------------------------------------------
// Gevecht
// ---------------------------------------------------------------------------

const struct Trainer *BattleSim_GetOpponent(void)
{
    return &sSimOpponent;
}

static u32 SimLevel(bool32 randomTeam)
{
    switch (sSim.levelMode)
    {
    case SIM_LEVEL_50:
        return 50;
    case SIM_LEVEL_100:
        return MAX_LEVEL;
    default:
        return randomTeam ? MAX_LEVEL : 0;
    }
}

static void SimSetupOpponent(void)
{
    memset(&sSimOpponent, 0, sizeof(sSimOpponent));
    sSimOpponent.aiFlags = sAiModeFlags[sSim.aiMode];
    sSimOpponent.trainerClass = TRAINER_CLASS_COOLTRAINER;
    sSimOpponent.gender = Random() % 2;
    sSimOpponent.trainerPic = sSimOpponent.gender ? TRAINER_PIC_COOLTRAINER_F : TRAINER_PIC_COOLTRAINER_M;
    sSimOpponent.partySize = PARTY_SIZE;
    StringCopy(sSimOpponent.trainerName, sOpponentNames[Random() % ARRAY_COUNT(sOpponentNames)]);
}

static void Task_SimStartBattle(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        SimClosePage();
        SimHidePic();
        FreeAllWindowBuffers();
        // lijstgeheugen vrijgeven: het gevecht heeft de heap nodig
        TRY_FREE_AND_SET_NULL(sListItems);
        TRY_FREE_AND_SET_NULL(sPickIds);
        TRY_FREE_AND_SET_NULL(sRowText);
        SetMainCallback2(CB2_InitBattle);
        DestroyTask(taskId);
    }
}

static void SimStartBattle(void)
{
    bool32 doubles = SimIsDoublesKind();
    u32 showcase = SIM_NUM_SHOWCASE; // showcase-team van de speler (SIM_NUM_SHOWCASE = geen)
    bool32 randomPlayer = (sSim.battleKind == MAIN_RANDOM_SINGLES || sSim.battleKind == MAIN_RANDOM_DOUBLES);

    if (randomPlayer)
        SimRandomParty(gParties[B_TRAINER_PLAYER], SimLevel(TRUE));
    else if (sSim.playerTeam == OPPONENT_RANDOM_SHOWCASE || sSim.playerTeam >= OPPONENT_SHOWCASE)
    {
        if (sSim.playerTeam >= OPPONENT_SHOWCASE)
            showcase = sSim.playerTeam - OPPONENT_SHOWCASE;
        else // een vast gekozen tegenstander niet ook zelf krijgen
            showcase = SimRandomShowcase(sSim.opponentTeam >= OPPONENT_SHOWCASE ? sSim.opponentTeam - OPPONENT_SHOWCASE : SIM_NUM_SHOWCASE);
        SimShowcaseParty(gParties[B_TRAINER_PLAYER], showcase, SimLevel(FALSE));
    }
    else
        SimTeamParty(gParties[B_TRAINER_PLAYER], sSim.playerTeam, SimLevel(FALSE));

    SimSetupOpponent();
    if (randomPlayer || sSim.opponentTeam == OPPONENT_RANDOM)
        SimRandomParty(gParties[B_TRAINER_OPPONENT_A], SimLevel(TRUE));
    else if (sSim.opponentTeam == OPPONENT_RANDOM_UNGROUNDED)
        SimUngroundedParty(Random() % SIM_NUM_UNGROUNDED, SimLevel(FALSE));
    else if (sSim.opponentTeam == OPPONENT_RANDOM_SHOWCASE)
        SimShowcaseParty(gParties[B_TRAINER_OPPONENT_A], SimRandomShowcase(showcase), SimLevel(FALSE));
    else if (sSim.opponentTeam >= OPPONENT_SHOWCASE)
        SimShowcaseParty(gParties[B_TRAINER_OPPONENT_A], sSim.opponentTeam - OPPONENT_SHOWCASE, SimLevel(FALSE));
    else if (sSim.opponentTeam >= OPPONENT_UNGROUNDED)
        SimUngroundedParty(sSim.opponentTeam - OPPONENT_UNGROUNDED, SimLevel(FALSE));
    else
        SimTeamParty(gParties[B_TRAINER_OPPONENT_A], sSim.opponentTeam, SimLevel(FALSE));
    sSimOpponent.aiFlags = sAiModeFlags[sSim.aiMode];

    CalculatePlayerPartyCount();
    CalculateEnemyPartyCount();
    if (doubles && (gPartiesCount[B_TRAINER_PLAYER] < 2 || gPartiesCount[B_TRAINER_OPPONENT_A] < 2))
        doubles = FALSE; // dubbel kan pas vanaf twee Pokémon per kant

    gBattleTypeFlags = BATTLE_TYPE_TRAINER | (doubles ? BATTLE_TYPE_DOUBLE : 0);
    TRAINER_BATTLE_PARAM.opponentA = 1; // alleen niet-nul; de gegevens komen uit sSimOpponent
    TRAINER_BATTLE_PARAM.defeatTextA = (u8 *)sText_OpponentLost; // anders een leeg tekstvak na winst
    gIsDebugBattle = TRUE;              // laat GetTrainerStructFromId en de AI naar de sim kijken
    gDebugAIFlags = sSimOpponent.aiFlags;
    gBattleEnvironment = sEnvironments[Random() % ARRAY_COUNT(sEnvironments)];
    gMain.savedCallback = CB2_BattleSim_AfterBattle;
    sSim.hasLastBattle = TRUE;

    PlayMapChosenOrBattleBGM(0);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    CreateTask(Task_SimStartBattle, 0);
}

static void CB2_BattleSim_AfterBattle(void)
{
    gIsDebugBattle = FALSE;
    sSim.lastOutcome = gBattleOutcome;
    ZeroPartyMons(gParties[B_TRAINER_PLAYER]);
    ZeroPartyMons(gParties[B_TRAINER_OPPONENT_A]);
    gPartiesCount[B_TRAINER_PLAYER] = 0;
    sSim.page = PAGE_MAIN;
    gMain.state = 0;
    SetMainCallback2(CB2_BattleSim_Init);
}

// ---------------------------------------------------------------------------
// Lijsten opbouwen
// ---------------------------------------------------------------------------

static void SimFormatMainRow(u32 i)
{
    if (i == MAIN_LEVEL)
    {
        StringCopy(sRowText[i], COMPOUND_STRING("Level: "));
        StringAppend(sRowText[i], sLevelModeNames[sSim.levelMode]);
    }
    else if (i == MAIN_AI)
    {
        StringCopy(sRowText[i], COMPOUND_STRING("AI: "));
        StringAppend(sRowText[i], sAiModeNames[sSim.aiMode]);
    }
    else
    {
        StringCopy(sRowText[i], sMainNames[i]);
    }
}

static const u8 *SimMoveName(u32 move)
{
    return move == MOVE_NONE ? sText_None : GetMoveName(move);
}

static void SimFormatEditRow(u32 i)
{
    struct SimSet *set = &sSim.edit;
    u8 *dst = sRowText[i];
    u32 j;

    switch (i)
    {
    case EDIT_SPECIES:
        StringCopy(dst, GetSpeciesName(set->species));
        break;
    case EDIT_LEVEL:
        dst = StringCopy(dst, COMPOUND_STRING("Level "));
        ConvertIntToDecimalStringN(dst, set->level, STR_CONV_MODE_LEFT_ALIGN, 3);
        break;
    case EDIT_ITEM:
        dst = StringCopy(dst, COMPOUND_STRING("Item: "));
        StringCopy(dst, set->item == ITEM_NONE ? sText_None : GetItemName(set->item));
        break;
    case EDIT_ABILITY:
        StringCopy(dst, gAbilitiesInfo[GetSpeciesAbility(set->species, SimValidAbilityNum(set->species, set->abilityNum))].name);
        break;
    case EDIT_NATURE:
        dst = StringCopy(dst, gNaturesInfo[set->nature].name);
        if (gNaturesInfo[set->nature].statUp != gNaturesInfo[set->nature].statDown)
        {
            dst = StringCopy(dst, COMPOUND_STRING(" +"));
            dst = StringCopy(dst, sStatNames[gNaturesInfo[set->nature].statUp]);
            dst = StringCopy(dst, COMPOUND_STRING(" -"));
            StringCopy(dst, sStatNames[gNaturesInfo[set->nature].statDown]);
        }
        break;
    case EDIT_MOVE1:
    case EDIT_MOVE2:
    case EDIT_MOVE3:
    case EDIT_MOVE4:
        dst = StringCopy(dst, COMPOUND_STRING("- "));
        StringCopy(dst, SimMoveName(set->moves[i - EDIT_MOVE1]));
        break;
    case EDIT_EVS:
    case EDIT_IVS:
        dst = StringCopy(dst, i == EDIT_EVS ? COMPOUND_STRING("EVs ") : COMPOUND_STRING("IVs "));
        for (j = 0; j < NUM_STATS; j++)
        {
            ConvertIntToDecimalStringN(dst, i == EDIT_EVS ? set->evs[j] : set->ivs[j], STR_CONV_MODE_LEFT_ALIGN, 3);
            dst += StringLength(dst);
            if (j != NUM_STATS - 1)
                *dst++ = CHAR_SLASH;
        }
        *dst = EOS;
        break;
    case EDIT_SHINY:
        StringCopy(dst, set->shiny ? COMPOUND_STRING("Shiny: Yes") : COMPOUND_STRING("Shiny: No"));
        break;
    case EDIT_REMOVE:
        StringCopy(dst, COMPOUND_STRING("Remove Pokémon"));
        break;
    }
}

static void SimFormatStatRow(u32 i)
{
    u8 *dst = StringCopy(sRowText[i], sStatNames[i]);
    *dst++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(dst, sSim.statsIv ? sSim.edit.ivs[i] : sSim.edit.evs[i], STR_CONV_MODE_LEFT_ALIGN, 3);
}

static void SimFormatTeamsRow(u32 i)
{
    u8 *dst;
    ConvertIntToDecimalStringN(gStringVar1, i + 1, STR_CONV_MODE_LEFT_ALIGN, 1);
    StringExpandPlaceholders(sRowText[i], sText_Team);
    dst = sRowText[i] + StringLength(sRowText[i]);
    dst = StringCopy(dst, COMPOUND_STRING("  ("));
    ConvertIntToDecimalStringN(dst, SimTeamCount(i), STR_CONV_MODE_LEFT_ALIGN, 1);
    StringAppend(dst, COMPOUND_STRING(")"));
}

// Voor een gevecht: "Random showcase" + de teams voor singles of doubles. Anders (bouwer): allemaal.
static u32 SimAddShowcaseRows(u32 n, bool32 forBattle)
{
    u32 i;

    if (forBattle)
    {
        sListItems[n].name = sText_RandomShowcase;
        sListItems[n++].id = OPPONENT_RANDOM_SHOWCASE;
    }
    for (i = 0; i < SIM_NUM_SHOWCASE; i++)
    {
        if (forBattle && SimShowcaseIsDoubles(i) != SimIsDoublesKind())
            continue;
        sListItems[n].name = sSimShowcaseTitles[i];
        sListItems[n++].id = OPPONENT_SHOWCASE + i;
    }
    return n;
}

// Bouwt sListItems voor een pagina. Geeft het aantal regels.
static u32 SimBuildList(u8 page)
{
    u32 i, n = 0;

    switch (page)
    {
    case PAGE_MAIN:
        for (i = 0; i < MAIN_COUNT; i++)
        {
            if (i == MAIN_AGAIN && !sSim.hasLastBattle)
                continue;
            SimFormatMainRow(i);
            sListItems[n].name = sRowText[i];
            sListItems[n++].id = i;
        }
        break;
    case PAGE_TEAMS:
        for (i = 0; i < SIM_NUM_TEAMS; i++)
        {
            if (sSim.pickForBattle && SimTeamCount(i) == 0)
                continue;
            SimFormatTeamsRow(i);
            sListItems[n].name = sRowText[i];
            sListItems[n++].id = i;
        }
        if (sSim.pickForBattle)
            n = SimAddShowcaseRows(n, TRUE);
        break;
    case PAGE_SHOWCASE:
        n = SimAddShowcaseRows(n, FALSE);
        break;
    case PAGE_OPPONENT:
        sListItems[n].name = sText_RandomTeam;
        sListItems[n++].id = OPPONENT_RANDOM;
        for (i = 0; i < SIM_NUM_TEAMS; i++)
        {
            if (SimTeamCount(i) == 0)
                continue;
            SimFormatTeamsRow(i);
            sListItems[n].name = sRowText[i];
            sListItems[n++].id = i;
        }
        n = SimAddShowcaseRows(n, TRUE);
        sListItems[n].name = COMPOUND_STRING("Random Ungrounded");
        sListItems[n++].id = OPPONENT_RANDOM_UNGROUNDED;
        for (i = 0; i < SIM_NUM_UNGROUNDED; i++)
        {
            sListItems[n].name = sSimUngroundedTrainers[i].trainerName;
            sListItems[n++].id = OPPONENT_UNGROUNDED + i;
        }
        break;
    case PAGE_TEAM:
        for (i = 0; i < PARTY_SIZE; i++)
        {
            u32 species = GetBoxMonData(SimBoxMon(sSim.team, i), MON_DATA_SPECIES);
            sListItems[n].name = species ? GetSpeciesName(species) : sText_Empty;
            sListItems[n++].id = i;
        }
        sListItems[n].name = sText_LoadShowcase;
        sListItems[n++].id = TEAM_LOAD_SHOWCASE;
        break;
    case PAGE_EDIT:
        for (i = 0; i < EDIT_COUNT; i++)
        {
            SimFormatEditRow(i);
            sListItems[n].name = sRowText[i];
            sListItems[n++].id = i;
        }
        break;
    case PAGE_STATS:
        for (i = 0; i < NUM_STATS; i++)
        {
            SimFormatStatRow(i);
            sListItems[n].name = sRowText[i];
            sListItems[n++].id = i;
        }
        break;
    case PAGE_PICK_SPECIES:
        SimBuildPools();
        for (i = 0; i < sSpeciesPoolCount; i++)
        {
            sListItems[n].name = GetSpeciesName(sSpeciesPool[i]);
            sListItems[n++].id = sSpeciesPool[i];
        }
        break;
    case PAGE_PICK_MOVE:
    {
        u32 count = SimGetLearnableMoves(sSim.edit.species, sPickIds, SIM_MAX_LIST - 1);
        sListItems[n].name = sText_None;
        sListItems[n++].id = MOVE_NONE;
        for (i = 0; i < count; i++)
        {
            sListItems[n].name = GetMoveName(sPickIds[i]);
            sListItems[n++].id = sPickIds[i];
        }
        break;
    }
    case PAGE_PICK_ITEM:
        sListItems[n].name = sText_None;
        sListItems[n++].id = ITEM_NONE;
        for (i = ITEM_NONE + 1; i < ITEMS_COUNT && n < SIM_MAX_LIST; i++)
        {
            u32 pocket = GetItemPocket(i);
            if ((pocket != POCKET_ITEMS && pocket != POCKET_BERRIES)
             || GetItemImportance(i) || ItemIsMail(i) || GetItemHoldEffect(i) == HOLD_EFFECT_NONE)
                continue;
            sListItems[n].name = GetItemName(i);
            sListItems[n++].id = i;
        }
        break;
    }
    return n;
}

// ---------------------------------------------------------------------------
// Infovak rechts
// ---------------------------------------------------------------------------

static void SimHidePic(void)
{
    if (sSim.picSpriteId != PIC_NONE)
    {
        FreeAndDestroyMonPicSprite(sSim.picSpriteId);
        sSim.picSpriteId = PIC_NONE;
    }
    sSim.picSpecies = SPECIES_NONE;
}

static void SimShowPic(u32 species, bool32 shiny)
{
    if (species == sSim.picSpecies && shiny == sSim.picShiny && sSim.picSpriteId != PIC_NONE)
        return;
    SimHidePic();
    if (species == SPECIES_NONE)
        return;
    sSim.picSpriteId = CreateMonPicSprite(species, shiny, 0, TRUE, PIC_X, PIC_Y, 0, TAG_NONE);
    if (sSim.picSpriteId != 0xFFFF)
        gSprites[sSim.picSpriteId].oam.priority = 0;
    else
        sSim.picSpriteId = PIC_NONE;
    sSim.picSpecies = species;
    sSim.picShiny = shiny;
}

// Typeblokjes (32x16, zelfde sprites als het summary-scherm) op regel y van het infovak
#define INFO_X  (20 * 8)
#define INFO_Y  (5 * 8)

static void SimCreateTypeSprites(void)
{
    u32 i;
    LoadCompressedSpriteSheet(&gSpriteSheet_MoveTypes);
    LoadPalette(gMoveTypes_Pal, OBJ_PLTT_ID(12), 4 * PLTT_SIZE_4BPP); // 12 = Cosmic, 13-15 = de rest
    for (i = 0; i < ARRAY_COUNT(sSim.typeSpriteIds); i++)
    {
        sSim.typeSpriteIds[i] = CreateSprite(&gSpriteTemplate_MoveTypes, 0, 0, 0);
        if (sSim.typeSpriteIds[i] != MAX_SPRITES)
        {
            gSprites[sSim.typeSpriteIds[i]].oam.priority = 0;
            gSprites[sSim.typeSpriteIds[i]].invisible = TRUE;
        }
    }
}

static void SimHideTypes(void)
{
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sSim.typeSpriteIds); i++)
        if (sSim.typeSpriteIds[i] != MAX_SPRITES)
            gSprites[sSim.typeSpriteIds[i]].invisible = TRUE;
}

static void SimShowType(u32 index, u32 type, u32 x, u32 y)
{
    struct Sprite *sprite;
    if (sSim.typeSpriteIds[index] == MAX_SPRITES)
        return;
    sprite = &gSprites[sSim.typeSpriteIds[index]];
    StartSpriteAnim(sprite, type);
    sprite->oam.paletteNum = gTypesInfo[type].palette;
    sprite->x = INFO_X + x + 16;
    sprite->y = INFO_Y + y + 8;
    sprite->invisible = FALSE;
}

static void SimPrintTypes(u32 species, u8 y)
{
    u32 t1 = GetSpeciesType(species, 0), t2 = GetSpeciesType(species, 1);
    SimShowType(0, t1, 0, y);
    if (t2 != t1)
        SimShowType(1, t2, 34, y);
}

static void SimPrintSpeciesInfo(u32 species, bool32 shiny)
{
    SimShowPic(species, shiny);
    if (species == SPECIES_NONE)
        return;
    SimPrintTypes(species, 64);
    StringCopy(gStringVar4, COMPOUND_STRING("BST "));
    ConvertIntToDecimalStringN(gStringVar4 + 4, GetSpeciesBaseStatTotal(species), STR_CONV_MODE_LEFT_ALIGN, 3);
    SimPrint(WIN_INFO, gStringVar4, 0, 80);
}

static void SimPrintCalculatedStats(void)
{
    struct Pokemon *mon = AllocZeroed(sizeof(struct Pokemon));
    u32 i, total = 0;
    u8 *dst;

    SimSetToMon(&sSim.edit, mon, 0);
    for (i = 0; i < NUM_STATS; i++)
    {
        dst = StringCopy(gStringVar4, sStatNames[i]);
        *dst++ = CHAR_SPACE;
        ConvertIntToDecimalStringN(dst, GetMonData(mon, MON_DATA_MAX_HP + i), STR_CONV_MODE_LEFT_ALIGN, 3);
        SimPrint(WIN_INFO, gStringVar4, 0, i * 14);
        total += sSim.edit.evs[i];
    }
    if (!sSim.statsIv)
    {
        dst = StringCopy(gStringVar4, COMPOUND_STRING("EVs "));
        ConvertIntToDecimalStringN(dst, total, STR_CONV_MODE_LEFT_ALIGN, 3);
        StringAppend(gStringVar4, COMPOUND_STRING("/510"));
        SimPrint(WIN_INFO, gStringVar4, 0, 6 * 14 + 4);
    }
    Free(mon);
}

static void SimPrintMoveInfo(u32 move)
{
    u8 *dst;
    static const u8 *const sCategoryNames[] =
    {
        [DAMAGE_CATEGORY_PHYSICAL] = COMPOUND_STRING("Physical"),
        [DAMAGE_CATEGORY_SPECIAL]  = COMPOUND_STRING("Special"),
        [DAMAGE_CATEGORY_STATUS]   = COMPOUND_STRING("Status"),
    };

    if (move == MOVE_NONE)
        return;
    SimShowType(0, GetMoveType(move), 0, 64);
    SimPrint(WIN_INFO, sCategoryNames[GetMoveCategory(move)], 0, 80);
    // kracht en accuracy: "90 / 100%" ("-" als het niet van toepassing is)
    if (GetMovePower(move) == 0)
        dst = StringCopy(gStringVar4, COMPOUND_STRING("-"));
    else
        dst = ConvertIntToDecimalStringN(gStringVar4, GetMovePower(move), STR_CONV_MODE_LEFT_ALIGN, 3);
    dst = StringCopy(dst, COMPOUND_STRING(" / "));
    if (GetMoveAccuracy(move) == 0)
        StringCopy(dst, COMPOUND_STRING("-"));
    else
        StringAppend(ConvertIntToDecimalStringN(dst, GetMoveAccuracy(move), STR_CONV_MODE_LEFT_ALIGN, 3), COMPOUND_STRING("%"));
    SimPrint(WIN_INFO, gStringVar4, 0, 94);
}

static void SimDrawInfo(s32 id)
{
    u32 i;

    FillWindowPixelBuffer(WIN_INFO, PIXEL_FILL(1));
    SimHideTypes();
    switch (sSim.page)
    {
    case PAGE_MAIN:
        SimHidePic();
        if (id >= 0 && id < MAIN_COUNT)
            SimPrint(WIN_INFO, sMainInfo[id], 0, 0);
        if (sSim.lastOutcome == B_OUTCOME_WON)
            SimPrint(WIN_INFO, sText_Won, 0, 80);
        else if (sSim.lastOutcome == B_OUTCOME_LOST)
            SimPrint(WIN_INFO, sText_Lost, 0, 80);
        else if (sSim.lastOutcome == B_OUTCOME_DREW)
            SimPrint(WIN_INFO, sText_Draw, 0, 80);
        else if (sSim.lastOutcome == B_OUTCOME_FORFEITED)
            SimPrint(WIN_INFO, sText_Forfeited, 0, 80);
        break;
    case PAGE_TEAMS:
    case PAGE_OPPONENT:
    case PAGE_SHOWCASE:
        SimHidePic();
        if (id >= 0 && id < SIM_NUM_TEAMS)
        {
            for (i = 0; i < PARTY_SIZE; i++)
            {
                u32 species = GetBoxMonData(SimBoxMon(id, i), MON_DATA_SPECIES);
                if (species != SPECIES_NONE)
                    SimPrint(WIN_INFO, GetSpeciesName(species), 0, i * 14);
            }
        }
        else if (id == OPPONENT_RANDOM)
        {
            SimPrint(WIN_INFO, COMPOUND_STRING("Six random\nPokémon."), 0, 0);
        }
        else if (id == OPPONENT_RANDOM_UNGROUNDED)
        {
            SimPrint(WIN_INFO, COMPOUND_STRING("A random\nUngrounded\ntrainer."), 0, 0);
        }
        else if (id == OPPONENT_RANDOM_SHOWCASE)
        {
            SimPrint(WIN_INFO, COMPOUND_STRING("A random\nready-made\nteam."), 0, 0);
        }
        else if (id >= OPPONENT_SHOWCASE)
        {
            const struct Trainer *showcase = &sSimShowcaseTrainers[id - OPPONENT_SHOWCASE];
            for (i = 0; i < showcase->partySize; i++)
                SimPrint(WIN_INFO, GetSpeciesName(showcase->party[i].species), 0, i * 14);
            SimPrint(WIN_INFO, SimShowcaseIsDoubles(id - OPPONENT_SHOWCASE) ? COMPOUND_STRING("(Doubles)") : COMPOUND_STRING("(Singles)"), 0, 6 * 14);
        }
        else if (id >= OPPONENT_UNGROUNDED)
        {
            // team na vervanging; + = soort vervangen (zat niet meer in de ROM)
            u32 count = SimPrepareUngroundedMons(id - OPPONENT_UNGROUNDED);
            const struct TrainerMon *orig = sSimUngroundedTrainers[id - OPPONENT_UNGROUNDED].party;
            for (i = 0; i < count; i++)
            {
                u8 *dst = gStringVar4;
                if (sSimOpponentMons[i].species != orig[i].species)
                    *dst++ = CHAR_PLUS;
                StringCopy(dst, GetSpeciesName(sSimOpponentMons[i].species));
                SimPrint(WIN_INFO, gStringVar4, 0, i * 14);
            }
            StringCopy(gStringVar4, COMPOUND_STRING("Lv "));
            ConvertIntToDecimalStringN(gStringVar4 + 3, orig[count - 1].lvl, STR_CONV_MODE_LEFT_ALIGN, 3);
            if (sSim.levelMode == SIM_LEVEL_AS_BUILT)
                SimPrint(WIN_INFO, gStringVar4, 0, 6 * 14);
        }
        break;
    case PAGE_TEAM:
        if (id >= 0 && id < PARTY_SIZE && SimSlotFilled(sSim.team, id))
        {
            struct SimSet set;
            SimBoxToSet(SimBoxMon(sSim.team, id), &set);
            SimPrintSpeciesInfo(set.species, set.shiny);
            StringCopy(gStringVar4, COMPOUND_STRING("Lv "));
            ConvertIntToDecimalStringN(gStringVar4 + 3, set.level, STR_CONV_MODE_LEFT_ALIGN, 3);
            SimPrint(WIN_INFO, gStringVar4, 0, 94);
        }
        else
        {
            SimHidePic();
            if (id == TEAM_LOAD_SHOWCASE)
                SimPrint(WIN_INFO, COMPOUND_STRING("Fill this team\nwith a ready-\nmade one."), 0, 0);
            else
                SimPrint(WIN_INFO, COMPOUND_STRING("A: add a\nPokémon."), 0, 0);
        }
        break;
    case PAGE_EDIT:
        SimPrintSpeciesInfo(sSim.edit.species, sSim.edit.shiny);
        if (id >= EDIT_MOVE1 && id <= EDIT_MOVE4)
        {
            FillWindowPixelBuffer(WIN_INFO, PIXEL_FILL(1));
            SimHideTypes();
            SimPrintMoveInfo(sSim.edit.moves[id - EDIT_MOVE1]);
        }
        else if (id == EDIT_LEVEL || id == EDIT_ABILITY || id == EDIT_NATURE || id == EDIT_SHINY)
        {
            SimPrint(WIN_INFO, COMPOUND_STRING("{LEFT_ARROW}{RIGHT_ARROW} change"), 0, 94);
        }
        break;
    case PAGE_STATS:
        SimHidePic();
        SimPrintCalculatedStats();
        break;
    case PAGE_PICK_SPECIES:
        if (id > 0)
            SimPrintSpeciesInfo(id, FALSE);
        break;
    case PAGE_PICK_MOVE:
        SimShowPic(sSim.edit.species, sSim.edit.shiny);
        SimPrintMoveInfo(id);
        break;
    case PAGE_PICK_ITEM:
        SimShowPic(sSim.edit.species, sSim.edit.shiny);
        break;
    }
    CopyWindowToVram(WIN_INFO, COPYWIN_FULL);
}

static void SimMoveCursor(s32 id, bool8 onInit, struct ListMenu *list)
{
    if (!onInit)
        PlaySE(SE_SELECT);
    SimDrawInfo(id);
}

// ---------------------------------------------------------------------------
// Pagina's
// ---------------------------------------------------------------------------

static void SimSetPageTitle(void)
{
    switch (sSim.page)
    {
    case PAGE_MAIN:
        SimSetTitle(sText_Title);
        break;
    case PAGE_TEAMS:
        SimSetTitle(sSim.pickForBattle ? sText_ChooseTeam : sText_Teams);
        break;
    case PAGE_OPPONENT:
        SimSetTitle(sText_Opponent);
        break;
    case PAGE_TEAM:
        ConvertIntToDecimalStringN(gStringVar1, sSim.team + 1, STR_CONV_MODE_LEFT_ALIGN, 1);
        SimSetTitle(sText_Team);
        break;
    case PAGE_SHOWCASE:
        ConvertIntToDecimalStringN(gStringVar1, sSim.team + 1, STR_CONV_MODE_LEFT_ALIGN, 1);
        SimSetTitle(sText_ReplaceTeam);
        break;
    case PAGE_EDIT:
        SimSetTitle(sText_Edit);
        break;
    case PAGE_STATS:
        SimSetTitle(sSim.statsIv ? sText_Ivs : sText_Evs);
        break;
    case PAGE_PICK_SPECIES:
        SimSetTitle(sText_PickSpecies);
        break;
    case PAGE_PICK_MOVE:
        SimSetTitle(sText_PickMove);
        break;
    case PAGE_PICK_ITEM:
        SimSetTitle(sText_PickItem);
        break;
    }
}

static void SimClosePage(void)
{
    if (sSim.listTaskId != TASK_NONE)
    {
        DestroyListMenuTask(sSim.listTaskId, &sSim.scroll[sSim.page], &sSim.row[sSim.page]);
        sSim.listTaskId = TASK_NONE;
    }
}

static void SimOpenPage(u8 page)
{
    struct ListMenuTemplate template = {0};
    u32 count;

    SimClosePage();
    if (page >= PAGE_COUNT)
        page = PAGE_MAIN;
    sSim.page = page;
    count = SimBuildList(page);
    if (sSim.scroll[page] + sSim.row[page] >= count)
    {
        sSim.scroll[page] = 0;
        sSim.row[page] = 0;
    }

    FillWindowPixelBuffer(WIN_LIST, PIXEL_FILL(1));
    template.items = sListItems;
    template.moveCursorFunc = SimMoveCursor;
    template.totalItems = count;
    template.maxShowed = count < SIM_LIST_ROWS ? count : SIM_LIST_ROWS;
    template.windowId = WIN_LIST;
    template.header_X = 0;
    template.item_X = 8;
    template.cursor_X = 0;
    template.upText_Y = 1;
    template.cursorPal = 2;
    template.fillValue = 1;
    template.cursorShadowPal = 3;
    template.lettersSpacing = 0;
    template.itemVerticalPadding = 0;
    template.scrollMultiple = (page >= PAGE_PICK_SPECIES || page == PAGE_TEAMS || page == PAGE_OPPONENT || page == PAGE_SHOWCASE) ? LIST_MULTIPLE_SCROLL_L_R : LIST_NO_MULTIPLE_SCROLL;
    template.fontId = FONT_NORMAL;
    template.cursorKind = CURSOR_BLACK_ARROW;
    SimSetPageTitle();
    sSim.listTaskId = ListMenuInit(&template, sSim.scroll[page], sSim.row[page]);
    CopyWindowToVram(WIN_LIST, COPYWIN_FULL);
}

static void SimRefreshPage(void)
{
    SimOpenPage(sSim.page);
}

// Sim-gegevens bij de eerste start van een nieuwe (lege) save
static void SimInitSaveData(void)
{
    u32 i;

    if (gSaveFileStatus != SAVE_STATUS_OK)
    {
        NewGameInitData();
        StringCopy(gSaveBlock2Ptr->playerName, COMPOUND_STRING("PLAYER"));
        gSaveBlock2Ptr->playerGender = MALE;
        gSaveFileStatus = SAVE_STATUS_OK;
    }
    gSaveBlock2Ptr->optionsBattleStyle = OPTIONS_BATTLE_STYLE_SET; // geen "wil je wisselen?" na een KO
    if (gSaveBlock2Ptr->optionsTextSpeed < OPTIONS_TEXT_SPEED_FAST)
        gSaveBlock2Ptr->optionsTextSpeed = OPTIONS_TEXT_SPEED_FAST;
    for (i = FLAG_BADGE01_GET; i <= FLAG_BADGE08_GET; i++)
        FlagSet(i); // alle badges: geen gehoorzaamheidsproblemen
}

void CB2_BattleSim_Init(void)
{
    switch (gMain.state)
    {
    case 0:
        SetVBlankCallback(NULL);
        SetHBlankCallback(NULL);
        DmaClearLarge16(3, (void *)(VRAM), VRAM_SIZE, 0x1000);
        DmaClear32(3, OAM, OAM_SIZE);
        DmaClear16(3, PLTT, PLTT_SIZE);
        SetGpuReg(REG_OFFSET_DISPCNT, 0);
        ScanlineEffect_Stop();
        ResetTasks();
        ResetSpriteData();
        ResetPaletteFade();
        FreeAllSpritePalettes();
        gMain.state++;
        break;
    case 1:
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sSimBgTemplates, ARRAY_COUNT(sSimBgTemplates));
        memset(sTilemap, 0, sizeof(sTilemap));
        SetBgTilemapBuffer(0, sTilemap);
        ChangeBgX(0, 0, BG_COORD_SET);
        ChangeBgY(0, 0, BG_COORD_SET);
        InitWindows(sSimWindowTemplates);
        DeactivateAllTextPrinters();
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        gMain.state++;
        break;
    case 2:
        LoadPalette(sSimBgColor, BG_PLTT_ID(0), sizeof(sSimBgColor));
        LoadUserWindowBorderGfx(WIN_TITLE, FRAME_TILE, BG_PLTT_ID(FRAME_PAL));
        LoadPalette(GetOverworldTextboxPalettePtr(), BG_PLTT_ID(TEXT_PAL), PLTT_SIZE_4BPP);
        gMain.state++;
        break;
    case 3:
        if (!sSim.initDone)
        {
            SimInitSaveData();
            sSim.levelMode = SIM_LEVEL_AS_BUILT;
            sSim.aiMode = SIM_AI_SMART;
            sSim.page = PAGE_MAIN;
            sSim.initDone = TRUE;
        }
        sSim.listTaskId = TASK_NONE;
        sSim.picSpriteId = PIC_NONE;
        sSim.picSpecies = SPECIES_NONE;
        if (sListItems == NULL)
            sListItems = AllocZeroed(sizeof(struct ListMenuItem) * SIM_MAX_LIST);
        if (sPickIds == NULL)
            sPickIds = AllocZeroed(sizeof(u16) * SIM_MAX_LIST);
        if (sRowText == NULL)
            sRowText = AllocZeroed(40 * 16);
        gMain.state++;
        break;
    case 4:
        PutWindowTilemap(WIN_TITLE);
        PutWindowTilemap(WIN_LIST);
        PutWindowTilemap(WIN_INFO);
        DrawStdFrameWithCustomTileAndPalette(WIN_TITLE, FALSE, FRAME_TILE, FRAME_PAL);
        DrawStdFrameWithCustomTileAndPalette(WIN_LIST, FALSE, FRAME_TILE, FRAME_PAL);
        DrawStdFrameWithCustomTileAndPalette(WIN_INFO, FALSE, FRAME_TILE, FRAME_PAL);
        SimCreateTypeSprites();
        sSim.page = PAGE_MAIN;
        SimOpenPage(PAGE_MAIN);
        CopyBgTilemapBufferToVram(0);
        gMain.state++;
        break;
    case 5:
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
        ShowBg(0);
        SetVBlankCallback(VBlankCB_Sim);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        PlayBGM(MUS_B_FRONTIER);
        CreateTask(Task_SimMenu, 0);
        SetMainCallback2(MainCB2_Sim);
        gMain.state = 0;
        break;
    }
}

// ---------------------------------------------------------------------------
// Invoer
// ---------------------------------------------------------------------------

static s32 SimCurrentId(void)
{
    u16 index;
    ListMenuGetCurrentItemArrayId(sSim.listTaskId, &index);
    return sListItems[index].id;
}

static void SimChangeLevel(s32 delta)
{
    s32 level = sSim.edit.level + delta;
    if (level < MIN_LEVEL)
        level = MAX_LEVEL;
    else if (level > MAX_LEVEL)
        level = MIN_LEVEL;
    sSim.edit.level = level;
}

static void SimCycleAbility(s32 dir)
{
    u32 i, num = sSim.edit.abilityNum;
    for (i = 0; i < NUM_ABILITY_SLOTS; i++)
    {
        num = (num + NUM_ABILITY_SLOTS + dir) % NUM_ABILITY_SLOTS;
        if (GetSpeciesAbility(sSim.edit.species, num) != ABILITY_NONE)
            break;
    }
    sSim.edit.abilityNum = num;
}

static void SimChangeStat(u32 stat, s32 delta, bool32 toEdge)
{
    u32 i, others = 0;
    s32 value;

    if (sSim.statsIv)
    {
        value = toEdge ? (delta > 0 ? MAX_PER_STAT_IVS : 0) : sSim.edit.ivs[stat] + delta;
        sSim.edit.ivs[stat] = (value < 0) ? 0 : (value > MAX_PER_STAT_IVS ? MAX_PER_STAT_IVS : value);
        return;
    }
    for (i = 0; i < NUM_STATS; i++)
        if (i != stat)
            others += sSim.edit.evs[i];
    value = toEdge ? (delta > 0 ? MAX_PER_STAT_EVS : 0) : sSim.edit.evs[stat] + delta * 4;
    if (value < 0)
        value = 0;
    if (value > MAX_PER_STAT_EVS)
        value = MAX_PER_STAT_EVS;
    if (others + value > MAX_TOTAL_EVS)
        value = MAX_TOTAL_EVS - others;
    sSim.edit.evs[stat] = value;
}

// Links/rechts (en L/R) op regels met een waarde. Geeft TRUE als er iets veranderde.
static bool32 SimHandleLeftRight(void)
{
    s32 dir = 0, id;
    bool32 big = FALSE;

    if (JOY_REPEAT(DPAD_LEFT))
        dir = -1;
    else if (JOY_REPEAT(DPAD_RIGHT))
        dir = 1;
    else if (sSim.page == PAGE_EDIT || sSim.page == PAGE_STATS)
    {
        if (JOY_NEW(L_BUTTON))
            dir = -1, big = TRUE;
        else if (JOY_NEW(R_BUTTON))
            dir = 1, big = TRUE;
    }
    if (dir == 0)
        return FALSE;

    id = SimCurrentId();
    switch (sSim.page)
    {
    case PAGE_MAIN:
        if (id == MAIN_LEVEL)
            sSim.levelMode = (sSim.levelMode + SIM_LEVEL_MODES + dir) % SIM_LEVEL_MODES;
        else if (id == MAIN_AI)
            sSim.aiMode = (sSim.aiMode + SIM_AI_MODES + dir) % SIM_AI_MODES;
        else
            return FALSE;
        break;
    case PAGE_EDIT:
        switch (id)
        {
        case EDIT_LEVEL:
            SimChangeLevel(big ? dir * 10 : dir);
            break;
        case EDIT_ABILITY:
            SimCycleAbility(dir);
            break;
        case EDIT_NATURE:
            sSim.edit.nature = (sSim.edit.nature + NUM_NATURES + dir) % NUM_NATURES;
            break;
        case EDIT_SHINY:
            sSim.edit.shiny ^= 1;
            break;
        default:
            return FALSE;
        }
        SimStoreEdit();
        break;
    case PAGE_STATS:
        SimChangeStat(id, dir, big);
        SimStoreEdit();
        break;
    default:
        return FALSE;
    }
    PlaySE(SE_SELECT);
    SimRefreshPage();
    return TRUE;
}

static void SimOpenEditor(u32 team, u32 slot)
{
    sSim.team = team;
    sSim.slot = slot;
    if (SimSlotFilled(team, slot))
    {
        SimBoxToSet(SimBoxMon(team, slot), &sSim.edit);
        sSim.newSlot = FALSE;
        sSim.scroll[PAGE_EDIT] = sSim.row[PAGE_EDIT] = 0;
        SimOpenPage(PAGE_EDIT);
    }
    else
    {
        SimNewSet(&sSim.edit, sSpeciesPool[0]);
        sSim.newSlot = TRUE;
        SimOpenPage(PAGE_PICK_SPECIES);
    }
}

static void SimHandleA(s32 id)
{
    u32 i;

    switch (sSim.page)
    {
    case PAGE_MAIN:
        switch (id)
        {
        case MAIN_RANDOM_SINGLES:
        case MAIN_RANDOM_DOUBLES:
            PlaySE(SE_SELECT);
            sSim.battleKind = id;
            SimStartBattle();
            return;
        case MAIN_TEAM_SINGLES:
        case MAIN_TEAM_DOUBLES:
            PlaySE(SE_SELECT);
            sSim.battleKind = id;
            sSim.pickForBattle = TRUE;
            SimOpenPage(PAGE_TEAMS);
            return;
        case MAIN_AGAIN:
            PlaySE(SE_SELECT);
            SimStartBattle();
            return;
        case MAIN_BUILDER:
            PlaySE(SE_SELECT);
            sSim.pickForBattle = FALSE;
            SimOpenPage(PAGE_TEAMS);
            return;
        case MAIN_LEVEL:
            sSim.levelMode = (sSim.levelMode + 1) % SIM_LEVEL_MODES;
            break;
        case MAIN_AI:
            sSim.aiMode = (sSim.aiMode + 1) % SIM_AI_MODES;
            break;
        case MAIN_SAVE:
            i = TrySavingData(SAVE_NORMAL);
            PlaySE(i == SAVE_STATUS_OK ? SE_SAVE : SE_FAILURE);
            FillWindowPixelBuffer(WIN_INFO, PIXEL_FILL(1));
            SimPrint(WIN_INFO, i == SAVE_STATUS_OK ? sText_Saved : sText_SaveFailed, 0, 0);
            CopyWindowToVram(WIN_INFO, COPYWIN_FULL);
            return;
        }
        PlaySE(SE_SELECT);
        SimRefreshPage();
        break;
    case PAGE_TEAMS:
        PlaySE(SE_SELECT);
        if (sSim.pickForBattle)
        {
            sSim.playerTeam = id;
            SimOpenPage(PAGE_OPPONENT);
        }
        else
        {
            sSim.team = id;
            SimOpenPage(PAGE_TEAM);
        }
        break;
    case PAGE_OPPONENT:
        PlaySE(SE_SELECT);
        sSim.opponentTeam = id;
        SimStartBattle();
        break;
    case PAGE_TEAM:
        PlaySE(SE_SELECT);
        SimBuildPools();
        if (id == TEAM_LOAD_SHOWCASE)
            SimOpenPage(PAGE_SHOWCASE);
        else
            SimOpenEditor(sSim.team, id);
        break;
    case PAGE_SHOWCASE:
        PlaySE(SE_SELECT);
        SimLoadShowcase(sSim.team, id - OPPONENT_SHOWCASE);
        SimOpenPage(PAGE_TEAM);
        break;
    case PAGE_EDIT:
        PlaySE(SE_SELECT);
        switch (id)
        {
        case EDIT_SPECIES:
            SimOpenPage(PAGE_PICK_SPECIES);
            break;
        case EDIT_ITEM:
            SimOpenPage(PAGE_PICK_ITEM);
            break;
        case EDIT_MOVE1:
        case EDIT_MOVE2:
        case EDIT_MOVE3:
        case EDIT_MOVE4:
            sSim.moveSlot = id - EDIT_MOVE1;
            SimOpenPage(PAGE_PICK_MOVE);
            break;
        case EDIT_EVS:
        case EDIT_IVS:
            sSim.statsIv = (id == EDIT_IVS);
            sSim.scroll[PAGE_STATS] = sSim.row[PAGE_STATS] = 0;
            SimOpenPage(PAGE_STATS);
            break;
        case EDIT_ABILITY:
            SimCycleAbility(1);
            SimStoreEdit();
            SimRefreshPage();
            break;
        case EDIT_NATURE:
            sSim.edit.nature = (sSim.edit.nature + 1) % NUM_NATURES;
            SimStoreEdit();
            SimRefreshPage();
            break;
        case EDIT_SHINY:
            sSim.edit.shiny ^= 1;
            SimStoreEdit();
            SimRefreshPage();
            break;
        case EDIT_REMOVE:
            ZeroBoxMonData(SimBoxMon(sSim.team, sSim.slot));
            SimOpenPage(PAGE_TEAM);
            break;
        }
        break;
    case PAGE_PICK_SPECIES:
        PlaySE(SE_SELECT);
        if (sSim.edit.species != (u32)id || sSim.newSlot)
            SimDefaultSet(&sSim.edit, id);
        sSim.newSlot = FALSE;
        SimStoreEdit();
        sSim.scroll[PAGE_EDIT] = sSim.row[PAGE_EDIT] = 0;
        SimOpenPage(PAGE_EDIT);
        break;
    case PAGE_PICK_MOVE:
        PlaySE(SE_SELECT);
        for (i = 0; i < MAX_MON_MOVES; i++)
            if (i != sSim.moveSlot && id != MOVE_NONE && sSim.edit.moves[i] == (u32)id)
                sSim.edit.moves[i] = sSim.edit.moves[sSim.moveSlot]; // dubbele move: plekken ruilen
        sSim.edit.moves[sSim.moveSlot] = id;
        SimStoreEdit();
        SimOpenPage(PAGE_EDIT);
        break;
    case PAGE_PICK_ITEM:
        PlaySE(SE_SELECT);
        sSim.edit.item = id;
        SimStoreEdit();
        SimOpenPage(PAGE_EDIT);
        break;
    }
}

static void SimHandleB(void)
{
    PlaySE(SE_SELECT);
    switch (sSim.page)
    {
    case PAGE_MAIN:
        break;
    case PAGE_TEAMS:
        SimOpenPage(PAGE_MAIN);
        break;
    case PAGE_OPPONENT:
        SimOpenPage(PAGE_TEAMS);
        break;
    case PAGE_TEAM:
        SimOpenPage(PAGE_TEAMS);
        break;
    case PAGE_EDIT:
    case PAGE_SHOWCASE:
        SimOpenPage(PAGE_TEAM);
        break;
    case PAGE_STATS:
    case PAGE_PICK_MOVE:
    case PAGE_PICK_ITEM:
        SimOpenPage(PAGE_EDIT);
        break;
    case PAGE_PICK_SPECIES:
        SimOpenPage(sSim.newSlot ? PAGE_TEAM : PAGE_EDIT);
        sSim.newSlot = FALSE;
        break;
    }
}

static void Task_SimMenu(u8 taskId)
{
    s32 input;

    if (gPaletteFade.active || sSim.listTaskId == TASK_NONE)
        return;
    if (SimHandleLeftRight())
        return;

    input = ListMenu_ProcessInput(sSim.listTaskId);
    switch (input)
    {
    case LIST_NOTHING_CHOSEN:
        break;
    case LIST_CANCEL:
        SimHandleB();
        break;
    default:
        SimHandleA(input);
        if (gMain.callback2 != MainCB2_Sim || sSim.listTaskId == TASK_NONE)
            DestroyTask(taskId);
        break;
    }
}

#else // !BATTLE_SIM

// In de hoofdgame bestaat de sim niet; deze stubs houden de linker tevreden.
void CB2_BattleSim_Init(void)
{
}

const struct Trainer *BattleSim_GetOpponent(void)
{
    return NULL;
}

#endif // BATTLE_SIM
