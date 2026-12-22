// Gemaakt door tools/grounded/maptools/sielo_wereld.py; niet met de hand wijzigen.

static const u32 sTiles_Sielo_startstad0[] = INCGFX_U32("data/tilesets/sielo/startstad/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_startstad0[] = INCBIN_U16("data/tilesets/sielo/startstad/metatiles0.bin");
static const u16 sAttributes_Sielo_startstad0[] = INCBIN_U16("data/tilesets/sielo/startstad/metatile_attributes0.bin");

static const u32 sTiles_Sielo_startstad1[] = INCGFX_U32("data/tilesets/sielo/startstad/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_startstad1[] = INCBIN_U16("data/tilesets/sielo/startstad/metatiles1.bin");
static const u16 sAttributes_Sielo_startstad1[] = INCBIN_U16("data/tilesets/sielo/startstad/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_startstad[] = INCBIN_U16("data/tilesets/sielo/startstad/palettes.bin");
const struct Tileset gTileset_Sielo_startstad0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_startstad0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_startstad,
    .metatiles = sMetatiles_Sielo_startstad0,
    .metatileAttributes = sAttributes_Sielo_startstad0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_startstad1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_startstad1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_startstad,
    .metatiles = sMetatiles_Sielo_startstad1,
    .metatileAttributes = sAttributes_Sielo_startstad1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_hoogvlakte0[] = INCGFX_U32("data/tilesets/sielo/hoogvlakte/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_hoogvlakte0[] = INCBIN_U16("data/tilesets/sielo/hoogvlakte/metatiles0.bin");
static const u16 sAttributes_Sielo_hoogvlakte0[] = INCBIN_U16("data/tilesets/sielo/hoogvlakte/metatile_attributes0.bin");

static const u32 sTiles_Sielo_hoogvlakte1[] = INCGFX_U32("data/tilesets/sielo/hoogvlakte/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_hoogvlakte1[] = INCBIN_U16("data/tilesets/sielo/hoogvlakte/metatiles1.bin");
static const u16 sAttributes_Sielo_hoogvlakte1[] = INCBIN_U16("data/tilesets/sielo/hoogvlakte/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_hoogvlakte[] = INCBIN_U16("data/tilesets/sielo/hoogvlakte/palettes.bin");
const struct Tileset gTileset_Sielo_hoogvlakte0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_hoogvlakte0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_hoogvlakte,
    .metatiles = sMetatiles_Sielo_hoogvlakte0,
    .metatileAttributes = sAttributes_Sielo_hoogvlakte0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_hoogvlakte1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_hoogvlakte1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_hoogvlakte,
    .metatiles = sMetatiles_Sielo_hoogvlakte1,
    .metatileAttributes = sAttributes_Sielo_hoogvlakte1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_zoutvlakte0[] = INCGFX_U32("data/tilesets/sielo/zoutvlakte/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_zoutvlakte0[] = INCBIN_U16("data/tilesets/sielo/zoutvlakte/metatiles0.bin");
static const u16 sAttributes_Sielo_zoutvlakte0[] = INCBIN_U16("data/tilesets/sielo/zoutvlakte/metatile_attributes0.bin");

static const u32 sTiles_Sielo_zoutvlakte1[] = INCGFX_U32("data/tilesets/sielo/zoutvlakte/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_zoutvlakte1[] = INCBIN_U16("data/tilesets/sielo/zoutvlakte/metatiles1.bin");
static const u16 sAttributes_Sielo_zoutvlakte1[] = INCBIN_U16("data/tilesets/sielo/zoutvlakte/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_zoutvlakte[] = INCBIN_U16("data/tilesets/sielo/zoutvlakte/palettes.bin");
const struct Tileset gTileset_Sielo_zoutvlakte0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_zoutvlakte0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_zoutvlakte,
    .metatiles = sMetatiles_Sielo_zoutvlakte0,
    .metatileAttributes = sAttributes_Sielo_zoutvlakte0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_zoutvlakte1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_zoutvlakte1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_zoutvlakte,
    .metatiles = sMetatiles_Sielo_zoutvlakte1,
    .metatileAttributes = sAttributes_Sielo_zoutvlakte1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_bergroute0[] = INCGFX_U32("data/tilesets/sielo/bergroute/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_bergroute0[] = INCBIN_U16("data/tilesets/sielo/bergroute/metatiles0.bin");
static const u16 sAttributes_Sielo_bergroute0[] = INCBIN_U16("data/tilesets/sielo/bergroute/metatile_attributes0.bin");

static const u32 sTiles_Sielo_bergroute1[] = INCGFX_U32("data/tilesets/sielo/bergroute/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_bergroute1[] = INCBIN_U16("data/tilesets/sielo/bergroute/metatiles1.bin");
static const u16 sAttributes_Sielo_bergroute1[] = INCBIN_U16("data/tilesets/sielo/bergroute/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_bergroute[] = INCBIN_U16("data/tilesets/sielo/bergroute/palettes.bin");
const struct Tileset gTileset_Sielo_bergroute0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_bergroute0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_bergroute,
    .metatiles = sMetatiles_Sielo_bergroute0,
    .metatileAttributes = sAttributes_Sielo_bergroute0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_bergroute1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_bergroute1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_bergroute,
    .metatiles = sMetatiles_Sielo_bergroute1,
    .metatileAttributes = sAttributes_Sielo_bergroute1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_sneeuwbergen0[] = INCGFX_U32("data/tilesets/sielo/sneeuwbergen/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_sneeuwbergen0[] = INCBIN_U16("data/tilesets/sielo/sneeuwbergen/metatiles0.bin");
static const u16 sAttributes_Sielo_sneeuwbergen0[] = INCBIN_U16("data/tilesets/sielo/sneeuwbergen/metatile_attributes0.bin");

static const u32 sTiles_Sielo_sneeuwbergen1[] = INCGFX_U32("data/tilesets/sielo/sneeuwbergen/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_sneeuwbergen1[] = INCBIN_U16("data/tilesets/sielo/sneeuwbergen/metatiles1.bin");
static const u16 sAttributes_Sielo_sneeuwbergen1[] = INCBIN_U16("data/tilesets/sielo/sneeuwbergen/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_sneeuwbergen[] = INCBIN_U16("data/tilesets/sielo/sneeuwbergen/palettes.bin");
const struct Tileset gTileset_Sielo_sneeuwbergen0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_sneeuwbergen0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_sneeuwbergen,
    .metatiles = sMetatiles_Sielo_sneeuwbergen0,
    .metatileAttributes = sAttributes_Sielo_sneeuwbergen0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_sneeuwbergen1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_sneeuwbergen1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_sneeuwbergen,
    .metatiles = sMetatiles_Sielo_sneeuwbergen1,
    .metatileAttributes = sAttributes_Sielo_sneeuwbergen1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_lagune0[] = INCGFX_U32("data/tilesets/sielo/lagune/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_lagune0[] = INCBIN_U16("data/tilesets/sielo/lagune/metatiles0.bin");
static const u16 sAttributes_Sielo_lagune0[] = INCBIN_U16("data/tilesets/sielo/lagune/metatile_attributes0.bin");

static const u32 sTiles_Sielo_lagune1[] = INCGFX_U32("data/tilesets/sielo/lagune/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_lagune1[] = INCBIN_U16("data/tilesets/sielo/lagune/metatiles1.bin");
static const u16 sAttributes_Sielo_lagune1[] = INCBIN_U16("data/tilesets/sielo/lagune/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_lagune[] = INCBIN_U16("data/tilesets/sielo/lagune/palettes.bin");
const struct Tileset gTileset_Sielo_lagune0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_lagune0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_lagune,
    .metatiles = sMetatiles_Sielo_lagune0,
    .metatileAttributes = sAttributes_Sielo_lagune0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_lagune1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_lagune1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_lagune,
    .metatiles = sMetatiles_Sielo_lagune1,
    .metatileAttributes = sAttributes_Sielo_lagune1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_grotten0[] = INCGFX_U32("data/tilesets/sielo/grotten/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_grotten0[] = INCBIN_U16("data/tilesets/sielo/grotten/metatiles0.bin");
static const u16 sAttributes_Sielo_grotten0[] = INCBIN_U16("data/tilesets/sielo/grotten/metatile_attributes0.bin");

static const u32 sTiles_Sielo_grotten1[] = INCGFX_U32("data/tilesets/sielo/grotten/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_grotten1[] = INCBIN_U16("data/tilesets/sielo/grotten/metatiles1.bin");
static const u16 sAttributes_Sielo_grotten1[] = INCBIN_U16("data/tilesets/sielo/grotten/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_grotten[] = INCBIN_U16("data/tilesets/sielo/grotten/palettes.bin");
const struct Tileset gTileset_Sielo_grotten0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_grotten0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_grotten,
    .metatiles = sMetatiles_Sielo_grotten0,
    .metatileAttributes = sAttributes_Sielo_grotten0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_grotten1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_grotten1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_grotten,
    .metatiles = sMetatiles_Sielo_grotten1,
    .metatileAttributes = sAttributes_Sielo_grotten1,
    .callback = NULL,
};
