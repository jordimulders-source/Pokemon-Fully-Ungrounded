// Gemaakt door tools/grounded/maptools/sielo_wereld.py uit tools/concept/kaarten/dungeons.py; niet met de hand wijzigen.

// ---- Spoortunnel
static const u8 sSpoorPad0[] = {4, 10, 2, 24, 3, 10, 0};
static const u8 sSpoorPad1[] = {4, 18, 2, 25, 4, 7, 0};
static const u8 sSpoorPad2[] = {4, 26, 0};
static const u8 sSpoorPad3[] = {4, 10, 2, 13, 3, 11, 0};
static const u8 sSpoorPad4[] = {3, 26, 0};
static const u8 sSpoorPad5[] = {4, 9, 1, 24, 3, 11, 0};
static const u8 sSpoorPad6[] = {3, 6, 1, 25, 3, 19, 0};
static const u8 sSpoorPad7[] = {4, 10, 1, 13, 3, 11, 0};
static const u8 sHaltes[][2] =
{
    {18, 38},
    {43, 38},
    {19, 14},
    {42, 13},
    {18, 25},
};
static const struct FuSpoorRit sSpoorRitten[][8] =
{
    {{2, sSpoorPad0}, {3, sSpoorPad1}, {2, sSpoorPad0}, {1, sSpoorPad2}, {4, sSpoorPad3}, {3, sSpoorPad1}, {4, sSpoorPad3}, {1, sSpoorPad2}},
    {{0, sSpoorPad4}, {0, sSpoorPad4}, {0, sSpoorPad4}, {0, sSpoorPad4}, {0, sSpoorPad4}, {0, sSpoorPad4}, {0, sSpoorPad4}, {0, sSpoorPad4}},
    {{0, sSpoorPad5}, {0, sSpoorPad5}, {0, sSpoorPad5}, {0, sSpoorPad5}, {0, sSpoorPad5}, {0, sSpoorPad5}, {0, sSpoorPad5}, {0, sSpoorPad5}},
    {{0, sSpoorPad6}, {0, sSpoorPad6}, {0, sSpoorPad6}, {0, sSpoorPad6}, {0, sSpoorPad6}, {0, sSpoorPad6}, {0, sSpoorPad6}, {0, sSpoorPad6}},
    {{0, sSpoorPad7}, {0, sSpoorPad7}, {0, sSpoorPad7}, {0, sSpoorPad7}, {0, sSpoorPad7}, {0, sSpoorPad7}, {0, sSpoorPad7}, {0, sSpoorPad7}},
};
static const struct FuPatch sPatches_Spoortunnel[] =
{
    {0, 0, 28, 38, 1, 1},
    {1, 0, 36, 38, 1, 1},
    {2, 0, 28, 25, 1, 1},
    {0, 0, 14, 33, 1, 1},
    {1, 0, 47, 33, 1, 1},
    {1, 0, 9, 8, 1, 1},
    {2, 0, 51, 8, 1, 1},
    {2, 0, 10, 24, 1, 1},
    {8, 0, 18, 38, 1, 1},
    {9, 0, 43, 38, 1, 1},
    {10, 0, 19, 14, 1, 1},
    {11, 0, 42, 13, 1, 1},
    {12, 0, 18, 25, 1, 1},
};
static const struct FuPunt sPunten_Spoortunnel[] =
{
    {14, 33, 0},
    {47, 33, 1},
    {9, 8, 1},
    {51, 8, 2},
    {10, 24, 2},
};
static const u16 sAlt_Spoortunnel0[] = INCBIN_U16("data/layouts/Spoortunnel/alt0.bin");

// ---- Ijsgrot
static const struct FuKamer sKamers[] =
{
    {6, 43, 6, 8, 255, 0, 14, 44},
    {34, 29, 6, 8, 37, 35, 47, 32},
    {9, 15, 6, 8, 13, 21, 17, 18},
};
static const struct FuPatch sPatches_Ijsgrot[] =
{
    {0, 0, 8, 41, 2, 2},
    {0, 0, 14, 44, 1, 1},
    {1, 0, 36, 27, 2, 2},
    {1, 0, 47, 32, 1, 1},
    {1, 0, 37, 35, 1, 1},
    {2, 0, 11, 13, 2, 2},
    {2, 0, 17, 18, 1, 1},
    {2, 0, 13, 21, 1, 1},
};
static const struct FuPunt sPunten_Ijsgrot[] =
{
    {255, 255, 0},
};
static const u16 sAlt_Ijsgrot0[] = INCBIN_U16("data/layouts/Ijsgrot/alt0.bin");

// ---- Lagunegrot
static const struct FuVent sVents[] =
{
    {2, 12, 32},
    {4, 10, 23},
    {2, 13, 13},
    {3, 13, 13},
};
static const struct FuTocht sTochtgaten[] =
{
    {24, 13, 1, 34},
    {30, 32, 1, 15},
    {50, 31, 1, 15},
    {9, 34, 1, 14},
    {45, 50, 3, 15},
    {57, 49, 3, 26},
};
static const struct FuPatch sPatches_Lagunegrot[] =
{
    {0, 0, 27, 42, 1, 3},
    {4, 1, 27, 42, 1, 3},
    {8, 2, 27, 42, 1, 3},
    {1, 0, 33, 46, 1, 3},
    {5, 1, 33, 46, 1, 3},
    {9, 2, 33, 46, 1, 3},
    {2, 0, 47, 42, 1, 3},
    {6, 1, 47, 42, 1, 3},
    {10, 2, 47, 42, 1, 3},
    {3, 0, 23, 30, 1, 3},
    {7, 1, 23, 30, 1, 3},
    {11, 2, 23, 30, 1, 3},
};
static const struct FuPunt sPunten_Lagunegrot[] =
{
    {27, 44, 0},
    {33, 48, 1},
    {47, 44, 2},
    {23, 32, 3},
};
static const u16 sAlt_Lagunegrot0[] = INCBIN_U16("data/layouts/Lagunegrot/alt0.bin");
static const u16 sAlt_Lagunegrot1[] = INCBIN_U16("data/layouts/Lagunegrot/alt1.bin");
static const u16 sAlt_Lagunegrot2[] = INCBIN_U16("data/layouts/Lagunegrot/alt2.bin");
static const u16 sAlt_Lagunegrot3[] = INCBIN_U16("data/layouts/Lagunegrot/alt3.bin");

// ---- Kratergrot
static const struct FuLijn sLijnen[] =
{
    {0, 1},
    {0, 4},
    {1, 2},
    {1, 5},
    {2, 6},
    {3, 7},
    {4, 5},
    {4, 8},
    {5, 6},
    {5, 9},
    {6, 10},
    {7, 8},
    {7, 11},
    {8, 9},
    {9, 10},
    {9, 12},
    {10, 13},
    {11, 12},
    {12, 13},
};
static const u32 sSterrenbeelden[] =
{
    49672,
    22530,
};
static const struct FuPatch sPatches_Kratergrot[] =
{
    {0, 0, 22, 51, 15, 1},
    {1, 0, 21, 40, 1, 11},
    {2, 0, 38, 51, 15, 1},
    {3, 0, 37, 40, 1, 11},
    {4, 0, 53, 40, 1, 11},
    {5, 0, 9, 25, 1, 14},
    {6, 0, 22, 39, 15, 1},
    {7, 0, 21, 25, 1, 14},
    {8, 0, 38, 39, 15, 1},
    {9, 0, 37, 25, 1, 14},
    {10, 0, 53, 25, 1, 14},
    {11, 0, 10, 24, 11, 1},
    {12, 0, 9, 13, 1, 11},
    {13, 0, 22, 24, 15, 1},
    {14, 0, 38, 24, 15, 1},
    {15, 0, 37, 13, 1, 11},
    {16, 0, 53, 13, 1, 11},
    {17, 0, 10, 12, 27, 1},
    {18, 0, 38, 12, 15, 1},
    {28, 0, 36, 6, 4, 3},
    {29, 0, 8, 6, 4, 3},
};
static const struct FuPunt sPunten_Kratergrot[] =
{
    {21, 51, 0},
    {37, 51, 1},
    {53, 51, 2},
    {9, 39, 3},
    {21, 39, 4},
    {37, 39, 5},
    {53, 39, 6},
    {9, 24, 7},
    {21, 24, 8},
    {37, 24, 9},
    {53, 24, 10},
    {9, 12, 11},
    {37, 12, 12},
    {53, 12, 13},
};
static const u16 sAlt_Kratergrot0[] = INCBIN_U16("data/layouts/Kratergrot/alt0.bin");

// ---- Spooktunnel
static const struct FuPatch sPatches_Spooktunnel[] =
{
    {0, 0, 13, 32, 10, 2},
    {0, 0, 12, 50, 10, 2},
    {0, 0, 11, 12, 7, 2},
    {0, 0, 24, 36, 2, 14},
    {0, 0, 44, 13, 9, 2},
    {0, 0, 25, 17, 2, 14},
    {0, 0, 7, 15, 2, 11},
    {0, 0, 46, 29, 5, 2},
    {0, 0, 27, 31, 11, 2},
    {0, 0, 44, 48, 8, 2},
    {0, 0, 41, 16, 2, 12},
    {0, 0, 27, 50, 8, 2},
    {0, 0, 38, 32, 2, 11},
    {0, 0, 58, 35, 2, 10},
    {0, 0, 53, 14, 2, 14},
    {0, 0, 6, 46, 1, 2},
    {0, 0, 41, 43, 1, 2},
    {0, 0, 59, 45, 1, 2},
    {0, 0, 5, 10, 1, 2},
    {0, 0, 20, 10, 1, 2},
    {0, 0, 42, 11, 1, 2},
};
static const struct FuPunt sPunten_Spooktunnel[] =
{
    {6, 47, 0},
    {41, 44, 0},
    {59, 46, 0},
    {5, 11, 0},
    {20, 11, 0},
    {42, 12, 0},
};
static const u16 sAlt_Spooktunnel0[] = INCBIN_U16("data/layouts/Spooktunnel/alt0.bin");

// ---- Gletsjergrot
static const struct FuKalf sKalven[] =
{
    {4, 1, 140},
    {4, 0, 141},
    {3, 0, 85},
    {2, 1, 71},
    {0, 1, 6},
};
static const u16 sLigplaatsen[] =
{
    12,
    45,
    77,
    111,
    146,
    184,
};
#define NAUWTES 20
static const u8 sRivier[][2] =
{
    {4, 13}, {5, 13}, {6, 13}, {7, 13}, {8, 13}, {9, 13}, {10, 13}, {11, 13}, {12, 13}, {13, 13}, {14, 13}, {15, 13}, {16, 13}, {17, 13}, {18, 13}, {19, 13}, {20, 13}, {21, 13}, {22, 13}, {23, 13}, {24, 13}, {25, 13}, {26, 13}, {27, 13}, {27, 14}, {27, 15}, {27, 16}, {28, 16}, {29, 16}, {30, 16}, {31, 16}, {32, 16}, {33, 16}, {34, 16}, {35, 16}, {36, 16}, {37, 16}, {38, 16}, {39, 16}, {40, 16}, {41, 16}, {42, 16}, {43, 16}, {44, 16}, {45, 16}, {46, 16}, {47, 16}, {48, 16}, {49, 16}, {50, 16}, {51, 16}, {52, 16}, {53, 16}, {54, 16}, {55, 16}, {56, 16}, {57, 16}, {57, 17}, {57, 18}, {57, 19}, {57, 20}, {57, 21}, {57, 22}, {57, 23}, {57, 24}, {57, 25}, {57, 26}, {57, 27}, {57, 28}, {56, 28}, {55, 28}, {54, 28}, {53, 28}, {52, 28}, {51, 28}, {50, 28}, {49, 28}, {48, 28}, {47, 28}, {46, 28}, {45, 28}, {44, 28}, {43, 28}, {42, 28}, {41, 28}, {40, 28}, {39, 28}, {38, 28}, {37, 28}, {36, 28}, {35, 28}, {35, 29}, {35, 30}, {35, 31}, {35, 32}, {34, 32}, {33, 32}, {32, 32}, {31, 32}, {30, 32}, {29, 32}, {28, 32}, {27, 32}, {26, 32}, {25, 32}, {24, 32}, {23, 32}, {22, 32}, {21, 32}, {20, 32}, {19, 32}, {18, 32}, {17, 32}, {16, 32}, {15, 32}, {14, 32}, {13, 32}, {12, 32}, {11, 32}, {10, 32}, {9, 32}, {8, 32}, {7, 32}, {6, 32}, {5, 32}, {5, 33}, {5, 34}, {5, 35}, {5, 36}, {5, 37}, {5, 38}, {5, 39}, {5, 40}, {5, 41}, {5, 42}, {5, 43}, {5, 44}, {5, 45}, {6, 45}, {7, 45}, {8, 45}, {9, 45}, {10, 45}, {11, 45}, {12, 45}, {13, 45}, {14, 45}, {15, 45}, {16, 45}, {17, 45}, {18, 45}, {19, 45}, {20, 45}, {21, 45}, {22, 45}, {23, 45}, {24, 45}, {25, 45}, {25, 46}, {25, 47}, {25, 48}, {26, 48}, {27, 48}, {28, 48}, {29, 48}, {30, 48}, {31, 48}, {32, 48}, {33, 48}, {34, 48}, {35, 48}, {36, 48}, {37, 48}, {38, 48}, {39, 48}, {39, 47}, {39, 46}, {39, 45}, {40, 45}, {41, 45}, {42, 45}, {43, 45}, {44, 45}, {45, 45}, {46, 45}, {47, 45}, {48, 45}, {49, 45}, {50, 45}, {51, 45}, {52, 45}, {53, 45}, {54, 45}, {55, 45}, {56, 45}, {57, 45}, {58, 45}, {59, 45}
};
static const struct FuPatch sPatches_Gletsjergrot[] =
{
    {0, 0, 16, 13, 2, 2},
    {1, 0, 46, 16, 2, 2},
    {2, 0, 48, 28, 2, 2},
    {3, 0, 18, 32, 2, 2},
    {4, 0, 14, 45, 2, 2},
    {5, 0, 46, 45, 2, 2},
};
static const struct FuPunt sPunten_Gletsjergrot[] =
{
    {8, 48, 0},
    {8, 47, 0},
    {9, 48, 0},
    {9, 47, 0},
    {9, 44, 1},
    {9, 43, 1},
    {10, 44, 1},
    {10, 43, 1},
    {40, 27, 2},
    {40, 26, 2},
    {41, 27, 2},
    {41, 26, 2},
    {54, 31, 3},
    {54, 30, 3},
    {55, 31, 3},
    {55, 30, 3},
    {10, 16, 4},
    {10, 15, 4},
    {11, 16, 4},
    {11, 15, 4},
    {23, 52, 128},
    {52, 53, 128},
    {39, 36, 128},
};
static const u16 sAlt_Gletsjergrot0[] = INCBIN_U16("data/layouts/Gletsjergrot/alt0.bin");

// ---- Zwammenrijk
static const struct FuPatch sPatches_Zwammenrijk[] =
{
    {0, 0, 17, 50, 8, 2},
    {0, 0, 16, 50, 1, 1},
    {1, 0, 53, 35, 2, 10},
    {1, 0, 53, 34, 1, 1},
    {2, 0, 9, 17, 2, 10},
    {2, 0, 9, 27, 1, 1},
    {3, 0, 29, 16, 2, 16},
    {3, 0, 29, 15, 1, 1},
    {4, 0, 44, 29, 8, 2},
    {4, 0, 43, 29, 1, 1},
    {5, 0, 33, 13, 14, 2},
    {5, 0, 32, 13, 1, 1},
    {6, 0, 42, 31, 2, 14},
    {6, 0, 42, 45, 1, 1},
    {7, 0, 18, 13, 10, 2},
    {7, 0, 17, 13, 1, 1},
    {8, 0, 9, 36, 2, 8},
    {8, 0, 9, 44, 1, 1},
    {9, 0, 12, 31, 8, 2},
    {9, 0, 11, 31, 1, 1},
    {10, 0, 54, 18, 2, 8},
    {10, 0, 54, 26, 1, 1},
    {11, 0, 27, 35, 2, 14},
    {11, 0, 27, 49, 1, 1},
    {12, 0, 32, 49, 12, 2},
    {12, 0, 31, 49, 1, 1},
    {16, 0, 22, 31, 1, 1},
    {17, 0, 55, 49, 1, 1},
};
static const struct FuPunt sPunten_Zwammenrijk[] =
{
    {16, 50, 0},
    {53, 34, 1},
    {9, 27, 2},
    {29, 15, 3},
    {43, 29, 4},
    {32, 13, 5},
    {42, 45, 6},
    {17, 13, 7},
    {9, 44, 8},
    {11, 31, 9},
    {54, 26, 10},
    {27, 49, 11},
    {31, 49, 12},
    {22, 31, 128},
    {55, 49, 129},
};
static const u16 sAlt_Zwammenrijk0[] = INCBIN_U16("data/layouts/Zwammenrijk/alt0.bin");

static const struct FuDungeon sDungeons[] =
{
    {
        .map = MAP_SPOORTUNNEL, .soort = FU_SPOOR,
        .aantalPatches = ARRAY_COUNT(sPatches_Spoortunnel), .aantalPunten = ARRAY_COUNT(sPunten_Spoortunnel),
        .beginX = 7, .beginY = 49, .verX = 54, .verY = 51,
        .start = 0x0, .opgelost = 0x3, .blijft = 0x0,
        .patches = sPatches_Spoortunnel, .punten = sPunten_Spoortunnel,
        .alt = {sAlt_Spoortunnel0},
    },
    {
        .map = MAP_IJSGROT, .soort = FU_IJS,
        .aantalPatches = ARRAY_COUNT(sPatches_Ijsgrot), .aantalPunten = ARRAY_COUNT(sPunten_Ijsgrot),
        .beginX = 8, .beginY = 63, .verX = 53, .verY = 65,
        .start = 0x0, .opgelost = 0x0, .blijft = 0x7,
        .patches = sPatches_Ijsgrot, .punten = sPunten_Ijsgrot,
        .alt = {sAlt_Ijsgrot0},
    },
    {
        .map = MAP_LAGUNEGROT, .soort = FU_LAGUNE,
        .aantalPatches = ARRAY_COUNT(sPatches_Lagunegrot), .aantalPunten = ARRAY_COUNT(sPunten_Lagunegrot),
        .beginX = 26, .beginY = 57, .verX = 27, .verY = 0,
        .start = 0x0, .opgelost = 0xE, .blijft = 0x0,
        .patches = sPatches_Lagunegrot, .punten = sPunten_Lagunegrot,
        .alt = {sAlt_Lagunegrot0, sAlt_Lagunegrot1, sAlt_Lagunegrot2, sAlt_Lagunegrot3},
    },
    {
        .map = MAP_KRATERGROT, .soort = FU_KRATER,
        .aantalPatches = ARRAY_COUNT(sPatches_Kratergrot), .aantalPunten = ARRAY_COUNT(sPunten_Kratergrot),
        .beginX = 23, .beginY = 58, .verX = 37, .verY = 0,
        .start = 0xFFFFF, .opgelost = 0x7A460, .blijft = 0x18000000,
        .patches = sPatches_Kratergrot, .punten = sPunten_Kratergrot,
        .alt = {sAlt_Kratergrot0},
    },
    {
        .map = MAP_SPOOKTUNNEL, .soort = FU_SPOOK,
        .aantalPatches = ARRAY_COUNT(sPatches_Spooktunnel), .aantalPunten = ARRAY_COUNT(sPunten_Spooktunnel),
        .beginX = 8, .beginY = 57, .verX = 56, .verY = 59,
        .start = 0x0, .opgelost = 0x0, .blijft = 0x0,
        .patches = sPatches_Spooktunnel, .punten = sPunten_Spooktunnel,
        .alt = {sAlt_Spooktunnel0},
    },
    {
        .map = MAP_GLETSJERGROT, .soort = FU_GLETSJER,
        .aantalPatches = ARRAY_COUNT(sPatches_Gletsjergrot), .aantalPunten = ARRAY_COUNT(sPunten_Gletsjergrot),
        .beginX = 17, .beginY = 57, .verX = 63, .verY = 8,
        .start = 0x0, .opgelost = 0x1E, .blijft = 0x0,
        .patches = sPatches_Gletsjergrot, .punten = sPunten_Gletsjergrot,
        .alt = {sAlt_Gletsjergrot0},
    },
    {
        .map = MAP_ZWAMMENRIJK, .soort = FU_ZWAM,
        .aantalPatches = ARRAY_COUNT(sPatches_Zwammenrijk), .aantalPunten = ARRAY_COUNT(sPunten_Zwammenrijk),
        .beginX = 9, .beginY = 57, .verX = 51, .verY = 0,
        .start = 0x0, .opgelost = 0x301A4, .blijft = 0x30000,
        .patches = sPatches_Zwammenrijk, .punten = sPunten_Zwammenrijk,
        .alt = {sAlt_Zwammenrijk0},
    },
};
