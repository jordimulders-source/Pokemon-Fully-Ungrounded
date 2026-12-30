// Gemaakt door tools/grounded/maptools/gymzaal_planeten.py; niet met de hand wijzigen.
#define PLANETEN_KLOK 48
#define PLATEAU_BREED 5
#define GAT_X 15

extern const u8 Diepejungle_Gym_EventScript_Gat0[];
extern const u8 Diepejungle_Gym_EventScript_Gat1[];
extern const u8 Diepejungle_Gym_EventScript_Gat2[];
extern const u8 Diepejungle_Gym_EventScript_Cosimo[];
extern const u8 Diepejungle_Gym_EventScript_Estrella[];

static const s8 sBaan0[][2] =
{
    {3, -1}, {3, 0}, {3, 1}, {2, 2}, {1, 3}, {0, 3}, {-1, 3}, {-2, 2}, {-3, 1}, {-3, 0},
    {-3, -1}, {-2, -2}, {-1, -3}, {0, -3}, {1, -3}, {2, -2},
};
static const s8 sBaan1[][2] =
{
    {5, -1}, {5, 0}, {5, 1}, {4, 2}, {3, 3}, {2, 4}, {1, 5}, {0, 5}, {-1, 5}, {-2, 4},
    {-3, 3}, {-4, 2}, {-5, 1}, {-5, 0}, {-5, -1}, {-4, -2}, {-3, -3}, {-2, -4}, {-1, -5}, {0, -5},
    {1, -5}, {2, -4}, {3, -3}, {4, -2},
};
static const s8 sBaan2[][2] =
{
    {7, -5}, {7, -4}, {7, -3}, {7, -2}, {7, -1}, {7, 0}, {7, 1}, {7, 2}, {7, 3}, {7, 4},
    {7, 5}, {6, 6}, {5, 7}, {4, 7}, {3, 7}, {2, 7}, {1, 7}, {0, 7}, {-1, 7}, {-2, 7},
    {-3, 7}, {-4, 7}, {-5, 7}, {-6, 6}, {-7, 5}, {-7, 4}, {-7, 3}, {-7, 2}, {-7, 1}, {-7, 0},
    {-7, -1}, {-7, -2}, {-7, -3}, {-7, -4}, {-7, -5}, {-6, -6}, {-5, -7}, {-4, -7}, {-3, -7}, {-2, -7},
    {-1, -7}, {0, -7}, {1, -7}, {2, -7}, {3, -7}, {4, -7}, {5, -7}, {6, -6},
};

static const struct PlBaan sBanen[] =
{
    {sBaan0, ARRAY_COUNT(sBaan0)},
    {sBaan1, ARRAY_COUNT(sBaan1)},
    {sBaan2, ARRAY_COUNT(sBaan2)},
};

enum
{
    GEZICHT_AARDE,
    GEZICHT_ZAND,
    GEZICHT_IJS,
    GEZICHT_GAS,
    GEZICHT_LAVA,
    GEZICHT_GOUD,
    GEZICHT_SNOEP,
    GEZICHT_JUNGLE,
    GEZICHT_STAD,
};

static const u8 sTextuur_aarde[] = INCBIN_U8("graphics/gym_planeten/aarde.bin");
static const u16 ALIGNED(4) sPalet_aarde[] = INCBIN_U16("graphics/gym_planeten/aarde.gbapal.bin");
static const u8 sTextuur_zand[] = INCBIN_U8("graphics/gym_planeten/zand.bin");
static const u16 ALIGNED(4) sPalet_zand[] = INCBIN_U16("graphics/gym_planeten/zand.gbapal.bin");
static const u8 sTextuur_ijs[] = INCBIN_U8("graphics/gym_planeten/ijs.bin");
static const u16 ALIGNED(4) sPalet_ijs[] = INCBIN_U16("graphics/gym_planeten/ijs.gbapal.bin");
static const u8 sTextuur_gas[] = INCBIN_U8("graphics/gym_planeten/gas.bin");
static const u16 ALIGNED(4) sPalet_gas[] = INCBIN_U16("graphics/gym_planeten/gas.gbapal.bin");
static const u8 sTextuur_lava[] = INCBIN_U8("graphics/gym_planeten/lava.bin");
static const u16 ALIGNED(4) sPalet_lava[] = INCBIN_U16("graphics/gym_planeten/lava.gbapal.bin");
static const u8 sTextuur_goud[] = INCBIN_U8("graphics/gym_planeten/goud.bin");
static const u16 ALIGNED(4) sPalet_goud[] = INCBIN_U16("graphics/gym_planeten/goud.gbapal.bin");
static const u8 sTextuur_snoep[] = INCBIN_U8("graphics/gym_planeten/snoep.bin");
static const u16 ALIGNED(4) sPalet_snoep[] = INCBIN_U16("graphics/gym_planeten/snoep.gbapal.bin");
static const u8 sTextuur_jungle[] = INCBIN_U8("graphics/gym_planeten/jungle.bin");
static const u16 ALIGNED(4) sPalet_jungle[] = INCBIN_U16("graphics/gym_planeten/jungle.gbapal.bin");
static const u8 sTextuur_stad[] = INCBIN_U8("graphics/gym_planeten/stad.bin");
static const u16 ALIGNED(4) sPalet_stad[] = INCBIN_U16("graphics/gym_planeten/stad.gbapal.bin");

static const struct PlGezicht sGezichten[] =
{
    [GEZICHT_AARDE] = {sTextuur_aarde, sPalet_aarde},
    [GEZICHT_ZAND] = {sTextuur_zand, sPalet_zand},
    [GEZICHT_IJS] = {sTextuur_ijs, sPalet_ijs},
    [GEZICHT_GAS] = {sTextuur_gas, sPalet_gas},
    [GEZICHT_LAVA] = {sTextuur_lava, sPalet_lava},
    [GEZICHT_GOUD] = {sTextuur_goud, sPalet_goud},
    [GEZICHT_SNOEP] = {sTextuur_snoep, sPalet_snoep},
    [GEZICHT_JUNGLE] = {sTextuur_jungle, sPalet_jungle},
    [GEZICHT_STAD] = {sTextuur_stad, sPalet_stad},
};

static const struct PlZaal sZalen[] =
{
    {
        .gatY = 77, .plateauY = 84, .buiten = 1, .aantal = 3, .aantalPuin = 1,
        .richting = {1, 1, 1},
        .planeten =
        {
            {.baan = 0, .begin = 0, .gezicht = GEZICHT_ZAND},
            {.baan = 1, .begin = 8, .gezicht = GEZICHT_AARDE},
            {.baan = 1, .begin = 4, .gezicht = GEZICHT_SNOEP},
        },
        .puin = {{1, 11}},
        .script = Diepejungle_Gym_EventScript_Gat0,
    },
    {
        .gatY = 53, .plateauY = 62, .buiten = 2, .aantal = 5, .aantalPuin = 3,
        .richting = {1, 1, -1},
        .planeten =
        {
            {.baan = 0, .begin = 6, .gezicht = GEZICHT_LAVA, .bewoner = OBJ_EVENT_GFX_EXPERT_M, .vlag = FLAG_PLANETEN_COSIMO_WEG, .script = Diepejungle_Gym_EventScript_Cosimo},
            {.baan = 1, .begin = 12, .gezicht = GEZICHT_JUNGLE},
            {.baan = 1, .begin = 0, .gezicht = GEZICHT_SNOEP},
            {.baan = 2, .begin = 21, .gezicht = GEZICHT_AARDE},
            {.baan = 2, .begin = 26, .gezicht = GEZICHT_IJS},
        },
        .puin = {{2, 3}, {0, 5}, {1, 5}},
        .script = Diepejungle_Gym_EventScript_Gat1,
    },
    {
        .gatY = 27, .plateauY = 36, .buiten = 2, .aantal = 6, .aantalPuin = 3,
        .richting = {-1, 1, 1},
        .planeten =
        {
            {.baan = 0, .begin = 15, .gezicht = GEZICHT_LAVA},
            {.baan = 0, .begin = 3, .gezicht = GEZICHT_GOUD, .bewoner = OBJ_EVENT_GFX_WOMAN_5, .vlag = FLAG_PLANETEN_ESTRELLA_WEG, .script = Diepejungle_Gym_EventScript_Estrella},
            {.baan = 1, .begin = 19, .gezicht = GEZICHT_GAS},
            {.baan = 1, .begin = 1, .gezicht = GEZICHT_SNOEP},
            {.baan = 2, .begin = 11, .gezicht = GEZICHT_STAD},
            {.baan = 2, .begin = 16, .gezicht = GEZICHT_IJS},
        },
        .puin = {{2, 24}, {1, 13}, {0, 5}},
        .script = Diepejungle_Gym_EventScript_Gat2,
    },
};

// de schijf van het zwarte gat: zes stappen in twee tinten, als plek in de achtergrondpaletten
static const u8 sSchijf[12] = {193, 194, 196, 197, 198, 199, 201, 206, 202, 195, 203, 204};
