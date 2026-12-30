// Gemaakt door tools/grounded/maptools/sielo_wereld.py uit tools/concept/kaarten/dungeons.py; niet met de hand wijzigen.

// ---- Spoortunnel
static const u8 sSpoorPad0[] = {4, 9, 2, 24, 3, 11, 0};
static const u8 sSpoorPad1[] = {4, 18, 2, 15, 4, 12, 0};
static const u8 sSpoorPad2[] = {4, 31, 0};
static const u8 sSpoorPad3[] = {4, 9, 2, 12, 3, 12, 0};
static const u8 sSpoorPad4[] = {4, 18, 2, 28, 4, 12, 0};
static const u8 sSpoorPad5[] = {3, 31, 0};
static const u8 sSpoorPad6[] = {4, 10, 1, 24, 3, 10, 0};
static const u8 sSpoorPad7[] = {3, 11, 1, 28, 3, 19, 0};
static const u8 sSpoorPad8[] = {4, 11, 1, 12, 3, 10, 0};
static const u8 sSpoorPad9[] = {4, 7, 1, 14, 0};
static const u8 sSpoorPad10[] = {4, 14, 0};
static const u8 sSpoorPad11[] = {3, 14, 0};
static const u8 sSpoorPad12[] = {2, 13, 3, 8, 0};
static const u8 sSpoorPad13[] = {3, 11, 1, 15, 3, 19, 0};
static const u8 sHaltes[][2] =
{
    {18, 38},
    {48, 38},
    {17, 14},
    {47, 10},
    {16, 26},
    {75, 12},
    {88, 12},
    {82, 25},
    {47, 23},
};
static const struct FuSpoorRit sSpoorRitten[][8] =
{
    {{2, sSpoorPad0}, {8, sSpoorPad1}, {2, sSpoorPad0}, {1, sSpoorPad2}, {4, sSpoorPad3}, {3, sSpoorPad4}, {4, sSpoorPad3}, {1, sSpoorPad2}},
    {{0, sSpoorPad5}, {0, sSpoorPad5}, {0, sSpoorPad5}, {0, sSpoorPad5}, {0, sSpoorPad5}, {0, sSpoorPad5}, {0, sSpoorPad5}, {0, sSpoorPad5}},
    {{0, sSpoorPad6}, {0, sSpoorPad6}, {0, sSpoorPad6}, {0, sSpoorPad6}, {0, sSpoorPad6}, {0, sSpoorPad6}, {0, sSpoorPad6}, {0, sSpoorPad6}},
    {{0, sSpoorPad7}, {0, sSpoorPad7}, {0, sSpoorPad7}, {0, sSpoorPad7}, {0, sSpoorPad7}, {0, sSpoorPad7}, {0, sSpoorPad7}, {0, sSpoorPad7}},
    {{0, sSpoorPad8}, {0, sSpoorPad8}, {0, sSpoorPad8}, {0, sSpoorPad8}, {0, sSpoorPad8}, {0, sSpoorPad8}, {0, sSpoorPad8}, {0, sSpoorPad8}},
    {{7, sSpoorPad9}, {7, sSpoorPad9}, {7, sSpoorPad9}, {7, sSpoorPad9}, {6, sSpoorPad10}, {6, sSpoorPad10}, {6, sSpoorPad10}, {6, sSpoorPad10}},
    {{5, sSpoorPad11}, {5, sSpoorPad11}, {5, sSpoorPad11}, {5, sSpoorPad11}, {5, sSpoorPad11}, {5, sSpoorPad11}, {5, sSpoorPad11}, {5, sSpoorPad11}},
    {{5, sSpoorPad12}, {5, sSpoorPad12}, {5, sSpoorPad12}, {5, sSpoorPad12}, {5, sSpoorPad12}, {5, sSpoorPad12}, {5, sSpoorPad12}, {5, sSpoorPad12}},
    {{0, sSpoorPad13}, {0, sSpoorPad13}, {0, sSpoorPad13}, {0, sSpoorPad13}, {0, sSpoorPad13}, {0, sSpoorPad13}, {0, sSpoorPad13}, {0, sSpoorPad13}},
};
static const struct FuPatch sPatches_Spoortunnel[] =
{
    {0, 0, 27, 38, 1, 1},
    {1, 0, 36, 38, 1, 1},
    {2, 0, 27, 26, 1, 1},
    {2, 0, 82, 12, 1, 1},
    {2, 0, 36, 23, 1, 1},
    {0, 0, 12, 36, 1, 1},
    {1, 0, 52, 35, 1, 1},
    {1, 0, 52, 8, 1, 1},
    {2, 0, 9, 24, 1, 1},
    {2, 0, 85, 28, 1, 1},
    {5, 0, 39, 45, 2, 6},
    {8, 0, 18, 38, 1, 1},
    {9, 0, 48, 38, 1, 1},
    {10, 0, 17, 14, 1, 1},
    {11, 0, 47, 10, 1, 1},
    {12, 0, 16, 26, 1, 1},
    {13, 0, 75, 12, 1, 1},
    {14, 0, 88, 12, 1, 1},
    {15, 0, 82, 25, 1, 1},
    {16, 0, 47, 23, 1, 1},
};
static const struct FuPunt sPunten_Spoortunnel[] =
{
    {12, 36, 0},
    {52, 35, 1},
    {52, 8, 1},
    {9, 24, 2},
    {85, 28, 2},
};
static const u16 sAlt_Spoortunnel0[] = INCBIN_U16("data/layouts/Spoortunnel/alt0.bin");

// ---- Ijsgrot
static const struct FuKamer sKamers[] =
{
    {6, 86, 6, 8, 255, 0, 14, 87},
    {25, 12, 6, 8, 28, 18, 38, 15},
    {22, 43, 6, 8, 26, 49, 30, 46},
};
static const struct FuPatch sPatches_Ijsgrot[] =
{
    {0, 0, 8, 84, 2, 2},
    {0, 0, 14, 87, 1, 1},
    {1, 0, 27, 10, 2, 2},
    {1, 0, 38, 15, 1, 1},
    {1, 0, 28, 18, 1, 1},
    {2, 0, 24, 41, 2, 2},
    {2, 0, 30, 46, 1, 1},
    {2, 0, 26, 49, 1, 1},
};
static const struct FuPunt sPunten_Ijsgrot[] =
{
    {255, 255, 0},
};
static const u16 sAlt_Ijsgrot0[] = INCBIN_U16("data/layouts/Ijsgrot/alt0.bin");

// ---- Lagunegrot
static const struct FuVent sVents[] =
{
    {2, 12, 27},
    {4, 10, 23},
    {4, 13, 13},
    {2, 12, 12},
};
static const struct FuTocht sTochtgaten[] =
{
    {24, 62, 1, 28},
    {30, 76, 1, 15},
    {47, 74, 1, 15},
    {9, 81, 1, 13},
    {45, 94, 3, 15},
    {57, 93, 3, 26},
    {43, 34, 3, 15},
    {45, 17, 1, 14},
    {21, 33, 3, 12},
    {9, 34, 4, 14},
};
static const struct FuPatch sPatches_Lagunegrot[] =
{
    {0, 0, 27, 86, 1, 3},
    {4, 1, 27, 86, 1, 3},
    {8, 2, 27, 86, 1, 3},
    {1, 0, 33, 90, 1, 3},
    {5, 1, 33, 90, 1, 3},
    {9, 2, 33, 90, 1, 3},
    {2, 0, 31, 30, 1, 3},
    {6, 1, 31, 30, 1, 3},
    {10, 2, 31, 30, 1, 3},
    {3, 0, 49, 27, 1, 3},
    {7, 1, 49, 27, 1, 3},
    {11, 2, 49, 27, 1, 3},
};
static const struct FuPunt sPunten_Lagunegrot[] =
{
    {27, 88, 0},
    {33, 92, 1},
    {31, 32, 2},
    {49, 29, 3},
};
static const u16 sAlt_Lagunegrot0[] = INCBIN_U16("data/layouts/Lagunegrot/alt0.bin");
static const u16 sAlt_Lagunegrot1[] = INCBIN_U16("data/layouts/Lagunegrot/alt1.bin");
static const u16 sAlt_Lagunegrot2[] = INCBIN_U16("data/layouts/Lagunegrot/alt2.bin");

// ---- Kratergrot
#define STERREN_KLAAR 0xC9047
static const struct FuLijn sLijnen[] =
{
    {0, 1},
    {1, 2},
    {2, 3},
    {1, 4},
    {5, 0},
    {6, 5},
    {8, 7},
    {9, 8},
    {11, 9},
    {11, 12},
    {13, 7},
    {12, 13},
    {12, 8},
    {10, 9},
    {14, 15},
    {19, 14},
    {16, 15},
    {17, 16},
    {18, 17},
    {18, 19},
    {20, 19},
};
static const u32 sSterrenbeelden[] =
{
    983040,
    4992,
};
static const struct FuPatch sPatches_Kratergrot[] =
{
    {0, 0, 24, 104, 14, 1},
    {1, 0, 39, 104, 14, 1},
    {2, 0, 53, 90, 1, 14},
    {3, 0, 38, 90, 1, 14},
    {4, 0, 10, 104, 13, 1},
    {5, 0, 9, 90, 1, 14},
    {6, 0, 39, 66, 14, 1},
    {7, 0, 23, 66, 15, 1},
    {8, 0, 22, 54, 1, 12},
    {9, 0, 23, 53, 15, 1},
    {10, 0, 53, 54, 1, 12},
    {11, 0, 39, 53, 14, 1},
    {12, 0, 38, 54, 1, 12},
    {13, 0, 10, 66, 12, 1},
    {14, 0, 39, 28, 14, 1},
    {15, 0, 23, 28, 15, 1},
    {16, 0, 53, 15, 1, 13},
    {17, 0, 39, 14, 14, 1},
    {18, 0, 23, 14, 15, 1},
    {19, 0, 22, 15, 1, 13},
    {20, 0, 10, 28, 12, 1},
    {28, 0, 36, 8, 4, 3},
    {29, 0, 21, 47, 4, 3},
};
static const struct FuPunt sPunten_Kratergrot[] =
{
    {23, 104, 0},
    {38, 104, 1},
    {53, 104, 2},
    {53, 89, 3},
    {38, 89, 4},
    {9, 104, 5},
    {9, 89, 6},
    {53, 66, 7},
    {38, 66, 8},
    {22, 66, 9},
    {9, 66, 10},
    {22, 53, 11},
    {38, 53, 12},
    {53, 53, 13},
    {38, 28, 14},
    {53, 28, 15},
    {53, 14, 16},
    {38, 14, 17},
    {22, 14, 18},
    {22, 28, 19},
    {9, 28, 20},
};
static const u16 sAlt_Kratergrot0[] = INCBIN_U16("data/layouts/Kratergrot/alt0.bin");

// ---- Spooktunnel
static const struct FuPatch sPatches_Spooktunnel[] =
{
    {0, 0, 26, 103, 9, 2},
    {0, 0, 8, 90, 2, 10},
    {0, 0, 24, 89, 2, 15},
    {0, 0, 13, 86, 10, 2},
    {0, 0, 42, 86, 2, 14},
    {0, 0, 13, 59, 10, 2},
    {0, 0, 30, 59, 9, 2},
    {0, 0, 48, 59, 7, 2},
    {0, 0, 9, 48, 2, 11},
    {0, 0, 27, 47, 2, 9},
    {0, 0, 14, 44, 13, 2},
    {0, 0, 28, 21, 9, 2},
    {0, 0, 45, 22, 8, 2},
    {0, 0, 9, 11, 2, 11},
    {0, 0, 16, 8, 12, 2},
    {0, 0, 37, 10, 2, 11},
    {0, 0, 6, 100, 1, 2},
    {0, 0, 5, 84, 1, 2},
    {0, 0, 29, 85, 1, 2},
    {0, 0, 47, 83, 1, 2},
    {0, 0, 8, 43, 1, 2},
    {0, 0, 27, 18, 1, 2},
    {0, 0, 44, 22, 1, 2},
    {0, 0, 7, 6, 1, 2},
};
static const struct FuPunt sPunten_Spooktunnel[] =
{
    {6, 101, 0},
    {5, 85, 0},
    {29, 86, 0},
    {47, 84, 0},
    {8, 44, 0},
    {27, 19, 0},
    {44, 23, 0},
    {7, 7, 0},
};
static const u16 sAlt_Spooktunnel0[] = INCBIN_U16("data/layouts/Spooktunnel/alt0.bin");

// ---- Gletsjergrot
static const struct FuKalf sKalven[] =
{
    {4, 1, 133},
    {4, 0, 134},
    {3, 0, 82},
    {2, 1, 68},
    {0, 1, 6},
};
static const u16 sLigplaatsen[] =
{
    12,
    45,
    74,
    108,
    139,
    177,
};
#define NAUWTES 20
static const u8 sRivier[][2] =
{
    {4, 13}, {5, 13}, {6, 13}, {7, 13}, {8, 13}, {9, 13}, {10, 13}, {11, 13}, {12, 13}, {13, 13}, {14, 13}, {15, 13}, {16, 13}, {17, 13}, {18, 13}, {19, 13}, {20, 13}, {21, 13}, {22, 13}, {23, 13}, {24, 13}, {25, 13}, {26, 13}, {27, 13}, {27, 14}, {27, 15}, {27, 16}, {28, 16}, {29, 16}, {30, 16}, {31, 16}, {32, 16}, {33, 16}, {34, 16}, {35, 16}, {36, 16}, {37, 16}, {38, 16}, {39, 16}, {40, 16}, {41, 16}, {42, 16}, {43, 16}, {44, 16}, {45, 16}, {46, 16}, {47, 16}, {48, 16}, {49, 16}, {50, 16}, {51, 16}, {52, 16}, {53, 16}, {54, 16}, {55, 16}, {56, 16}, {57, 16}, {57, 17}, {57, 18}, {57, 19}, {57, 20}, {57, 45}, {57, 46}, {57, 47}, {57, 48}, {57, 49}, {56, 49}, {55, 49}, {54, 49}, {53, 49}, {52, 49}, {51, 49}, {50, 49}, {49, 49}, {48, 49}, {47, 49}, {46, 49}, {45, 49}, {44, 49}, {43, 49}, {42, 49}, {41, 49}, {40, 49}, {39, 49}, {38, 49}, {37, 49}, {36, 49}, {35, 49}, {35, 50}, {35, 51}, {35, 52}, {35, 53}, {34, 53}, {33, 53}, {32, 53}, {31, 53}, {30, 53}, {29, 53}, {28, 53}, {27, 53}, {26, 53}, {25, 53}, {24, 53}, {23, 53}, {22, 53}, {21, 53}, {20, 53}, {19, 53}, {18, 53}, {17, 53}, {16, 53}, {15, 53}, {14, 53}, {13, 53}, {12, 53}, {11, 53}, {10, 53}, {9, 53}, {8, 53}, {7, 53}, {6, 53}, {5, 53}, {5, 54}, {5, 55}, {5, 56}, {5, 57}, {5, 81}, {5, 82}, {5, 83}, {5, 84}, {5, 85}, {6, 85}, {7, 85}, {8, 85}, {9, 85}, {10, 85}, {11, 85}, {12, 85}, {13, 85}, {14, 85}, {15, 85}, {16, 85}, {17, 85}, {18, 85}, {19, 85}, {20, 85}, {21, 85}, {22, 85}, {23, 85}, {24, 85}, {25, 85}, {25, 86}, {25, 87}, {25, 88}, {26, 88}, {27, 88}, {28, 88}, {29, 88}, {30, 88}, {31, 88}, {32, 88}, {33, 88}, {34, 88}, {35, 88}, {36, 88}, {37, 88}, {38, 88}, {39, 88}, {39, 87}, {39, 86}, {39, 85}, {40, 85}, {41, 85}, {42, 85}, {43, 85}, {44, 85}, {45, 85}, {46, 85}, {47, 85}, {48, 85}, {49, 85}, {50, 85}, {51, 85}, {52, 85}, {53, 85}, {54, 85}, {55, 85}, {56, 85}, {57, 85}, {58, 85}, {59, 85}
};
static const struct FuPatch sPatches_Gletsjergrot[] =
{
    {0, 0, 16, 13, 2, 2},
    {1, 0, 46, 16, 2, 2},
    {2, 0, 48, 49, 2, 2},
    {3, 0, 18, 53, 2, 2},
    {4, 0, 14, 85, 2, 2},
    {5, 0, 46, 85, 2, 2},
};
static const struct FuPunt sPunten_Gletsjergrot[] =
{
    {8, 88, 0},
    {8, 87, 0},
    {9, 88, 0},
    {9, 87, 0},
    {9, 84, 1},
    {9, 83, 1},
    {10, 84, 1},
    {10, 83, 1},
    {40, 48, 2},
    {40, 47, 2},
    {41, 48, 2},
    {41, 47, 2},
    {54, 52, 3},
    {54, 51, 3},
    {55, 52, 3},
    {55, 51, 3},
    {10, 16, 4},
    {10, 15, 4},
    {11, 16, 4},
    {11, 15, 4},
    {23, 92, 128},
    {52, 93, 128},
    {39, 57, 128},
};
static const u16 sAlt_Gletsjergrot0[] = INCBIN_U16("data/layouts/Gletsjergrot/alt0.bin");

// ---- Zwammenrijk
static const struct FuPatch sPatches_Zwammenrijk[] =
{
    {0, 0, 16, 103, 10, 2},
    {0, 0, 15, 103, 1, 1},
    {1, 0, 32, 102, 10, 2},
    {1, 0, 31, 102, 1, 1},
    {2, 0, 13, 86, 12, 2},
    {2, 0, 25, 86, 1, 1},
    {3, 0, 28, 91, 2, 12},
    {3, 0, 28, 103, 1, 1},
    {4, 0, 35, 85, 16, 2},
    {4, 0, 34, 85, 1, 1},
    {5, 0, 14, 59, 10, 2},
    {5, 0, 24, 59, 1, 1},
    {6, 0, 10, 46, 2, 12},
    {6, 0, 10, 58, 1, 1},
    {7, 0, 29, 48, 2, 8},
    {7, 0, 29, 47, 1, 1},
    {8, 0, 32, 22, 10, 2},
    {8, 0, 31, 22, 1, 1},
    {9, 0, 47, 22, 10, 2},
    {9, 0, 46, 22, 1, 1},
    {10, 0, 18, 8, 12, 2},
    {10, 0, 30, 8, 1, 1},
    {11, 0, 37, 8, 8, 2},
    {11, 0, 36, 8, 1, 1},
    {12, 0, 55, 7, 2, 8},
    {12, 0, 55, 6, 1, 1},
    {13, 0, 30, 9, 2, 10},
    {13, 0, 30, 19, 1, 1},
    {16, 0, 53, 98, 1, 1},
    {17, 0, 55, 83, 1, 1},
};
static const struct FuPunt sPunten_Zwammenrijk[] =
{
    {15, 103, 0},
    {31, 102, 1},
    {25, 86, 2},
    {28, 103, 3},
    {34, 85, 4},
    {24, 59, 5},
    {10, 58, 6},
    {29, 47, 7},
    {31, 22, 8},
    {46, 22, 9},
    {30, 8, 10},
    {36, 8, 11},
    {55, 6, 12},
    {30, 19, 13},
    {53, 98, 128},
    {55, 83, 129},
};
static const u16 sAlt_Zwammenrijk0[] = INCBIN_U16("data/layouts/Zwammenrijk/alt0.bin");

static const struct FuDungeon sDungeons[] =
{
    {
        .map = MAP_SPOORTUNNEL, .soort = FU_SPOOR,
        .aantalPatches = ARRAY_COUNT(sPatches_Spoortunnel), .aantalPunten = ARRAY_COUNT(sPunten_Spoortunnel),
        .beginX = 8, .beginY = 54, .verX = 54, .verY = 57,
        .start = 0x0, .opgelost = 0x27, .blijft = 0x0,
        .patches = sPatches_Spoortunnel, .punten = sPunten_Spoortunnel,
        .alt = {sAlt_Spoortunnel0},
    },
    {
        .map = MAP_IJSGROT, .soort = FU_IJS,
        .aantalPatches = ARRAY_COUNT(sPatches_Ijsgrot), .aantalPunten = ARRAY_COUNT(sPunten_Ijsgrot),
        .beginX = 8, .beginY = 107, .verX = 54, .verY = 109,
        .start = 0x0, .opgelost = 0x0, .blijft = 0x7,
        .patches = sPatches_Ijsgrot, .punten = sPunten_Ijsgrot,
        .alt = {sAlt_Ijsgrot0},
    },
    {
        .map = MAP_LAGUNEGROT, .soort = FU_LAGUNE,
        .aantalPatches = ARRAY_COUNT(sPatches_Lagunegrot), .aantalPunten = ARRAY_COUNT(sPunten_Lagunegrot),
        .beginX = 26, .beginY = 101, .verX = 27, .verY = 0,
        .start = 0x0, .opgelost = 0xE, .blijft = 0x0,
        .patches = sPatches_Lagunegrot, .punten = sPunten_Lagunegrot,
        .alt = {sAlt_Lagunegrot0, sAlt_Lagunegrot1, sAlt_Lagunegrot2},
    },
    {
        .map = MAP_KRATERGROT, .soort = FU_KRATER,
        .aantalPatches = ARRAY_COUNT(sPatches_Kratergrot), .aantalPunten = ARRAY_COUNT(sPunten_Kratergrot),
        .beginX = 23, .beginY = 109, .verX = 36, .verY = 0,
        .start = 0xFFFFF, .opgelost = 0xFFFFF, .blijft = 0x18000000,
        .patches = sPatches_Kratergrot, .punten = sPunten_Kratergrot,
        .alt = {sAlt_Kratergrot0},
    },
    {
        .map = MAP_SPOOKTUNNEL, .soort = FU_SPOOK,
        .aantalPatches = ARRAY_COUNT(sPatches_Spooktunnel), .aantalPunten = ARRAY_COUNT(sPunten_Spooktunnel),
        .beginX = 8, .beginY = 109, .verX = 55, .verY = 111,
        .start = 0x0, .opgelost = 0x0, .blijft = 0x0,
        .patches = sPatches_Spooktunnel, .punten = sPunten_Spooktunnel,
        .alt = {sAlt_Spooktunnel0},
    },
    {
        .map = MAP_GLETSJERGROT, .soort = FU_GLETSJER,
        .aantalPatches = ARRAY_COUNT(sPatches_Gletsjergrot), .aantalPunten = ARRAY_COUNT(sPunten_Gletsjergrot),
        .beginX = 17, .beginY = 97, .verX = 63, .verY = 8,
        .start = 0x0, .opgelost = 0x1E, .blijft = 0x0,
        .patches = sPatches_Gletsjergrot, .punten = sPunten_Gletsjergrot,
        .alt = {sAlt_Gletsjergrot0},
    },
    {
        .map = MAP_ZWAMMENRIJK, .soort = FU_ZWAM,
        .aantalPatches = ARRAY_COUNT(sPatches_Zwammenrijk), .aantalPunten = ARRAY_COUNT(sPunten_Zwammenrijk),
        .beginX = 9, .beginY = 109, .verX = 51, .verY = 0,
        .start = 0x0, .opgelost = 0x32881, .blijft = 0x30000,
        .patches = sPatches_Zwammenrijk, .punten = sPunten_Zwammenrijk,
        .alt = {sAlt_Zwammenrijk0},
    },
};
