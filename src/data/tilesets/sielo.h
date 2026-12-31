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

static const u32 sTiles_Sielo_spoortunnel0[] = INCGFX_U32("data/tilesets/sielo/spoortunnel/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_spoortunnel0[] = INCBIN_U16("data/tilesets/sielo/spoortunnel/metatiles0.bin");
static const u16 sAttributes_Sielo_spoortunnel0[] = INCBIN_U16("data/tilesets/sielo/spoortunnel/metatile_attributes0.bin");

static const u32 sTiles_Sielo_spoortunnel1[] = INCGFX_U32("data/tilesets/sielo/spoortunnel/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_spoortunnel1[] = INCBIN_U16("data/tilesets/sielo/spoortunnel/metatiles1.bin");
static const u16 sAttributes_Sielo_spoortunnel1[] = INCBIN_U16("data/tilesets/sielo/spoortunnel/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_spoortunnel[] = INCBIN_U16("data/tilesets/sielo/spoortunnel/palettes.bin");
const struct Tileset gTileset_Sielo_spoortunnel0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_spoortunnel0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_spoortunnel,
    .metatiles = sMetatiles_Sielo_spoortunnel0,
    .metatileAttributes = sAttributes_Sielo_spoortunnel0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_spoortunnel1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_spoortunnel1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_spoortunnel,
    .metatiles = sMetatiles_Sielo_spoortunnel1,
    .metatileAttributes = sAttributes_Sielo_spoortunnel1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_ijsgrot0[] = INCGFX_U32("data/tilesets/sielo/ijsgrot/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_ijsgrot0[] = INCBIN_U16("data/tilesets/sielo/ijsgrot/metatiles0.bin");
static const u16 sAttributes_Sielo_ijsgrot0[] = INCBIN_U16("data/tilesets/sielo/ijsgrot/metatile_attributes0.bin");

static const u32 sTiles_Sielo_ijsgrot1[] = INCGFX_U32("data/tilesets/sielo/ijsgrot/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_ijsgrot1[] = INCBIN_U16("data/tilesets/sielo/ijsgrot/metatiles1.bin");
static const u16 sAttributes_Sielo_ijsgrot1[] = INCBIN_U16("data/tilesets/sielo/ijsgrot/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_ijsgrot[] = INCBIN_U16("data/tilesets/sielo/ijsgrot/palettes.bin");
const struct Tileset gTileset_Sielo_ijsgrot0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_ijsgrot0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_ijsgrot,
    .metatiles = sMetatiles_Sielo_ijsgrot0,
    .metatileAttributes = sAttributes_Sielo_ijsgrot0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_ijsgrot1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_ijsgrot1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_ijsgrot,
    .metatiles = sMetatiles_Sielo_ijsgrot1,
    .metatileAttributes = sAttributes_Sielo_ijsgrot1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_lagunegrot0[] = INCGFX_U32("data/tilesets/sielo/lagunegrot/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_lagunegrot0[] = INCBIN_U16("data/tilesets/sielo/lagunegrot/metatiles0.bin");
static const u16 sAttributes_Sielo_lagunegrot0[] = INCBIN_U16("data/tilesets/sielo/lagunegrot/metatile_attributes0.bin");

static const u32 sTiles_Sielo_lagunegrot1[] = INCGFX_U32("data/tilesets/sielo/lagunegrot/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_lagunegrot1[] = INCBIN_U16("data/tilesets/sielo/lagunegrot/metatiles1.bin");
static const u16 sAttributes_Sielo_lagunegrot1[] = INCBIN_U16("data/tilesets/sielo/lagunegrot/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_lagunegrot[] = INCBIN_U16("data/tilesets/sielo/lagunegrot/palettes.bin");
const struct Tileset gTileset_Sielo_lagunegrot0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_lagunegrot0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_lagunegrot,
    .metatiles = sMetatiles_Sielo_lagunegrot0,
    .metatileAttributes = sAttributes_Sielo_lagunegrot0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_lagunegrot1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_lagunegrot1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_lagunegrot,
    .metatiles = sMetatiles_Sielo_lagunegrot1,
    .metatileAttributes = sAttributes_Sielo_lagunegrot1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_ruinestad0[] = INCGFX_U32("data/tilesets/sielo/ruinestad/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_ruinestad0[] = INCBIN_U16("data/tilesets/sielo/ruinestad/metatiles0.bin");
static const u16 sAttributes_Sielo_ruinestad0[] = INCBIN_U16("data/tilesets/sielo/ruinestad/metatile_attributes0.bin");

static const u32 sTiles_Sielo_ruinestad1[] = INCGFX_U32("data/tilesets/sielo/ruinestad/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_ruinestad1[] = INCBIN_U16("data/tilesets/sielo/ruinestad/metatiles1.bin");
static const u16 sAttributes_Sielo_ruinestad1[] = INCBIN_U16("data/tilesets/sielo/ruinestad/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_ruinestad[] = INCBIN_U16("data/tilesets/sielo/ruinestad/palettes.bin");
const struct Tileset gTileset_Sielo_ruinestad0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_ruinestad0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_ruinestad,
    .metatiles = sMetatiles_Sielo_ruinestad0,
    .metatileAttributes = sAttributes_Sielo_ruinestad0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_ruinestad1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_ruinestad1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_ruinestad,
    .metatiles = sMetatiles_Sielo_ruinestad1,
    .metatileAttributes = sAttributes_Sielo_ruinestad1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_verlaten_ruines0[] = INCGFX_U32("data/tilesets/sielo/verlaten_ruines/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_verlaten_ruines0[] = INCBIN_U16("data/tilesets/sielo/verlaten_ruines/metatiles0.bin");
static const u16 sAttributes_Sielo_verlaten_ruines0[] = INCBIN_U16("data/tilesets/sielo/verlaten_ruines/metatile_attributes0.bin");

static const u32 sTiles_Sielo_verlaten_ruines1[] = INCGFX_U32("data/tilesets/sielo/verlaten_ruines/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_verlaten_ruines1[] = INCBIN_U16("data/tilesets/sielo/verlaten_ruines/metatiles1.bin");
static const u16 sAttributes_Sielo_verlaten_ruines1[] = INCBIN_U16("data/tilesets/sielo/verlaten_ruines/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_verlaten_ruines[] = INCBIN_U16("data/tilesets/sielo/verlaten_ruines/palettes.bin");
const struct Tileset gTileset_Sielo_verlaten_ruines0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_verlaten_ruines0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_verlaten_ruines,
    .metatiles = sMetatiles_Sielo_verlaten_ruines0,
    .metatileAttributes = sAttributes_Sielo_verlaten_ruines0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_verlaten_ruines1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_verlaten_ruines1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_verlaten_ruines,
    .metatiles = sMetatiles_Sielo_verlaten_ruines1,
    .metatileAttributes = sAttributes_Sielo_verlaten_ruines1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_discogrot0[] = INCGFX_U32("data/tilesets/sielo/discogrot/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_discogrot0[] = INCBIN_U16("data/tilesets/sielo/discogrot/metatiles0.bin");
static const u16 sAttributes_Sielo_discogrot0[] = INCBIN_U16("data/tilesets/sielo/discogrot/metatile_attributes0.bin");

static const u32 sTiles_Sielo_discogrot1[] = INCGFX_U32("data/tilesets/sielo/discogrot/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_discogrot1[] = INCBIN_U16("data/tilesets/sielo/discogrot/metatiles1.bin");
static const u16 sAttributes_Sielo_discogrot1[] = INCBIN_U16("data/tilesets/sielo/discogrot/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_discogrot[] = INCBIN_U16("data/tilesets/sielo/discogrot/palettes.bin");
const struct Tileset gTileset_Sielo_discogrot0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_discogrot0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_discogrot,
    .metatiles = sMetatiles_Sielo_discogrot0,
    .metatileAttributes = sAttributes_Sielo_discogrot0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_discogrot1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_discogrot1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_discogrot,
    .metatiles = sMetatiles_Sielo_discogrot1,
    .metatileAttributes = sAttributes_Sielo_discogrot1,
    .callback = InitTilesetAnim_Disco,
};

static const u32 sTiles_Sielo_woestijnroute0[] = INCGFX_U32("data/tilesets/sielo/woestijnroute/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_woestijnroute0[] = INCBIN_U16("data/tilesets/sielo/woestijnroute/metatiles0.bin");
static const u16 sAttributes_Sielo_woestijnroute0[] = INCBIN_U16("data/tilesets/sielo/woestijnroute/metatile_attributes0.bin");

static const u32 sTiles_Sielo_woestijnroute1[] = INCGFX_U32("data/tilesets/sielo/woestijnroute/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_woestijnroute1[] = INCBIN_U16("data/tilesets/sielo/woestijnroute/metatiles1.bin");
static const u16 sAttributes_Sielo_woestijnroute1[] = INCBIN_U16("data/tilesets/sielo/woestijnroute/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_woestijnroute[] = INCBIN_U16("data/tilesets/sielo/woestijnroute/palettes.bin");
const struct Tileset gTileset_Sielo_woestijnroute0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_woestijnroute0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_woestijnroute,
    .metatiles = sMetatiles_Sielo_woestijnroute0,
    .metatileAttributes = sAttributes_Sielo_woestijnroute0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_woestijnroute1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_woestijnroute1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_woestijnroute,
    .metatiles = sMetatiles_Sielo_woestijnroute1,
    .metatileAttributes = sAttributes_Sielo_woestijnroute1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_woestijndorp0[] = INCGFX_U32("data/tilesets/sielo/woestijndorp/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_woestijndorp0[] = INCBIN_U16("data/tilesets/sielo/woestijndorp/metatiles0.bin");
static const u16 sAttributes_Sielo_woestijndorp0[] = INCBIN_U16("data/tilesets/sielo/woestijndorp/metatile_attributes0.bin");

static const u32 sTiles_Sielo_woestijndorp1[] = INCGFX_U32("data/tilesets/sielo/woestijndorp/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_woestijndorp1[] = INCBIN_U16("data/tilesets/sielo/woestijndorp/metatiles1.bin");
static const u16 sAttributes_Sielo_woestijndorp1[] = INCBIN_U16("data/tilesets/sielo/woestijndorp/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_woestijndorp[] = INCBIN_U16("data/tilesets/sielo/woestijndorp/palettes.bin");
const struct Tileset gTileset_Sielo_woestijndorp0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_woestijndorp0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_woestijndorp,
    .metatiles = sMetatiles_Sielo_woestijndorp0,
    .metatileAttributes = sAttributes_Sielo_woestijndorp0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_woestijndorp1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_woestijndorp1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_woestijndorp,
    .metatiles = sMetatiles_Sielo_woestijndorp1,
    .metatileAttributes = sAttributes_Sielo_woestijndorp1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_kratervallei0[] = INCGFX_U32("data/tilesets/sielo/kratervallei/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kratervallei0[] = INCBIN_U16("data/tilesets/sielo/kratervallei/metatiles0.bin");
static const u16 sAttributes_Sielo_kratervallei0[] = INCBIN_U16("data/tilesets/sielo/kratervallei/metatile_attributes0.bin");

static const u32 sTiles_Sielo_kratervallei1[] = INCGFX_U32("data/tilesets/sielo/kratervallei/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kratervallei1[] = INCBIN_U16("data/tilesets/sielo/kratervallei/metatiles1.bin");
static const u16 sAttributes_Sielo_kratervallei1[] = INCBIN_U16("data/tilesets/sielo/kratervallei/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_kratervallei[] = INCBIN_U16("data/tilesets/sielo/kratervallei/palettes.bin");
const struct Tileset gTileset_Sielo_kratervallei0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_kratervallei0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kratervallei,
    .metatiles = sMetatiles_Sielo_kratervallei0,
    .metatileAttributes = sAttributes_Sielo_kratervallei0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_kratervallei1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_kratervallei1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kratervallei,
    .metatiles = sMetatiles_Sielo_kratervallei1,
    .metatileAttributes = sAttributes_Sielo_kratervallei1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_kratergrot0[] = INCGFX_U32("data/tilesets/sielo/kratergrot/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kratergrot0[] = INCBIN_U16("data/tilesets/sielo/kratergrot/metatiles0.bin");
static const u16 sAttributes_Sielo_kratergrot0[] = INCBIN_U16("data/tilesets/sielo/kratergrot/metatile_attributes0.bin");

static const u32 sTiles_Sielo_kratergrot1[] = INCGFX_U32("data/tilesets/sielo/kratergrot/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kratergrot1[] = INCBIN_U16("data/tilesets/sielo/kratergrot/metatiles1.bin");
static const u16 sAttributes_Sielo_kratergrot1[] = INCBIN_U16("data/tilesets/sielo/kratergrot/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_kratergrot[] = INCBIN_U16("data/tilesets/sielo/kratergrot/palettes.bin");
const struct Tileset gTileset_Sielo_kratergrot0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_kratergrot0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kratergrot,
    .metatiles = sMetatiles_Sielo_kratergrot0,
    .metatileAttributes = sAttributes_Sielo_kratergrot0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_kratergrot1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_kratergrot1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kratergrot,
    .metatiles = sMetatiles_Sielo_kratergrot1,
    .metatileAttributes = sAttributes_Sielo_kratergrot1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_hogepas0[] = INCGFX_U32("data/tilesets/sielo/hogepas/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_hogepas0[] = INCBIN_U16("data/tilesets/sielo/hogepas/metatiles0.bin");
static const u16 sAttributes_Sielo_hogepas0[] = INCBIN_U16("data/tilesets/sielo/hogepas/metatile_attributes0.bin");

static const u32 sTiles_Sielo_hogepas1[] = INCGFX_U32("data/tilesets/sielo/hogepas/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_hogepas1[] = INCBIN_U16("data/tilesets/sielo/hogepas/metatiles1.bin");
static const u16 sAttributes_Sielo_hogepas1[] = INCBIN_U16("data/tilesets/sielo/hogepas/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_hogepas[] = INCBIN_U16("data/tilesets/sielo/hogepas/palettes.bin");
const struct Tileset gTileset_Sielo_hogepas0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_hogepas0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_hogepas,
    .metatiles = sMetatiles_Sielo_hogepas0,
    .metatileAttributes = sAttributes_Sielo_hogepas0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_hogepas1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_hogepas1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_hogepas,
    .metatiles = sMetatiles_Sielo_hogepas1,
    .metatileAttributes = sAttributes_Sielo_hogepas1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_cactuswoestijn0[] = INCGFX_U32("data/tilesets/sielo/cactuswoestijn/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_cactuswoestijn0[] = INCBIN_U16("data/tilesets/sielo/cactuswoestijn/metatiles0.bin");
static const u16 sAttributes_Sielo_cactuswoestijn0[] = INCBIN_U16("data/tilesets/sielo/cactuswoestijn/metatile_attributes0.bin");

static const u32 sTiles_Sielo_cactuswoestijn1[] = INCGFX_U32("data/tilesets/sielo/cactuswoestijn/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_cactuswoestijn1[] = INCBIN_U16("data/tilesets/sielo/cactuswoestijn/metatiles1.bin");
static const u16 sAttributes_Sielo_cactuswoestijn1[] = INCBIN_U16("data/tilesets/sielo/cactuswoestijn/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_cactuswoestijn[] = INCBIN_U16("data/tilesets/sielo/cactuswoestijn/palettes.bin");
const struct Tileset gTileset_Sielo_cactuswoestijn0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_cactuswoestijn0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_cactuswoestijn,
    .metatiles = sMetatiles_Sielo_cactuswoestijn0,
    .metatileAttributes = sAttributes_Sielo_cactuswoestijn0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_cactuswoestijn1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_cactuswoestijn1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_cactuswoestijn,
    .metatiles = sMetatiles_Sielo_cactuswoestijn1,
    .metatileAttributes = sAttributes_Sielo_cactuswoestijn1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_sneeuwtoppen0[] = INCGFX_U32("data/tilesets/sielo/sneeuwtoppen/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_sneeuwtoppen0[] = INCBIN_U16("data/tilesets/sielo/sneeuwtoppen/metatiles0.bin");
static const u16 sAttributes_Sielo_sneeuwtoppen0[] = INCBIN_U16("data/tilesets/sielo/sneeuwtoppen/metatile_attributes0.bin");

static const u32 sTiles_Sielo_sneeuwtoppen1[] = INCGFX_U32("data/tilesets/sielo/sneeuwtoppen/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_sneeuwtoppen1[] = INCBIN_U16("data/tilesets/sielo/sneeuwtoppen/metatiles1.bin");
static const u16 sAttributes_Sielo_sneeuwtoppen1[] = INCBIN_U16("data/tilesets/sielo/sneeuwtoppen/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_sneeuwtoppen[] = INCBIN_U16("data/tilesets/sielo/sneeuwtoppen/palettes.bin");
const struct Tileset gTileset_Sielo_sneeuwtoppen0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_sneeuwtoppen0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_sneeuwtoppen,
    .metatiles = sMetatiles_Sielo_sneeuwtoppen0,
    .metatileAttributes = sAttributes_Sielo_sneeuwtoppen0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_sneeuwtoppen1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_sneeuwtoppen1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_sneeuwtoppen,
    .metatiles = sMetatiles_Sielo_sneeuwtoppen1,
    .metatileAttributes = sAttributes_Sielo_sneeuwtoppen1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_kloven0[] = INCGFX_U32("data/tilesets/sielo/kloven/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kloven0[] = INCBIN_U16("data/tilesets/sielo/kloven/metatiles0.bin");
static const u16 sAttributes_Sielo_kloven0[] = INCBIN_U16("data/tilesets/sielo/kloven/metatile_attributes0.bin");

static const u32 sTiles_Sielo_kloven1[] = INCGFX_U32("data/tilesets/sielo/kloven/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kloven1[] = INCBIN_U16("data/tilesets/sielo/kloven/metatiles1.bin");
static const u16 sAttributes_Sielo_kloven1[] = INCBIN_U16("data/tilesets/sielo/kloven/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_kloven[] = INCBIN_U16("data/tilesets/sielo/kloven/palettes.bin");
const struct Tileset gTileset_Sielo_kloven0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_kloven0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kloven,
    .metatiles = sMetatiles_Sielo_kloven0,
    .metatileAttributes = sAttributes_Sielo_kloven0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_kloven1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_kloven1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kloven,
    .metatiles = sMetatiles_Sielo_kloven1,
    .metatileAttributes = sAttributes_Sielo_kloven1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_wijnvallei0[] = INCGFX_U32("data/tilesets/sielo/wijnvallei/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_wijnvallei0[] = INCBIN_U16("data/tilesets/sielo/wijnvallei/metatiles0.bin");
static const u16 sAttributes_Sielo_wijnvallei0[] = INCBIN_U16("data/tilesets/sielo/wijnvallei/metatile_attributes0.bin");

static const u32 sTiles_Sielo_wijnvallei1[] = INCGFX_U32("data/tilesets/sielo/wijnvallei/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_wijnvallei1[] = INCBIN_U16("data/tilesets/sielo/wijnvallei/metatiles1.bin");
static const u16 sAttributes_Sielo_wijnvallei1[] = INCBIN_U16("data/tilesets/sielo/wijnvallei/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_wijnvallei[] = INCBIN_U16("data/tilesets/sielo/wijnvallei/palettes.bin");
const struct Tileset gTileset_Sielo_wijnvallei0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_wijnvallei0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_wijnvallei,
    .metatiles = sMetatiles_Sielo_wijnvallei0,
    .metatileAttributes = sAttributes_Sielo_wijnvallei0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_wijnvallei1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_wijnvallei1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_wijnvallei,
    .metatiles = sMetatiles_Sielo_wijnvallei1,
    .metatileAttributes = sAttributes_Sielo_wijnvallei1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_meren0[] = INCGFX_U32("data/tilesets/sielo/meren/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_meren0[] = INCBIN_U16("data/tilesets/sielo/meren/metatiles0.bin");
static const u16 sAttributes_Sielo_meren0[] = INCBIN_U16("data/tilesets/sielo/meren/metatile_attributes0.bin");

static const u32 sTiles_Sielo_meren1[] = INCGFX_U32("data/tilesets/sielo/meren/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_meren1[] = INCBIN_U16("data/tilesets/sielo/meren/metatiles1.bin");
static const u16 sAttributes_Sielo_meren1[] = INCBIN_U16("data/tilesets/sielo/meren/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_meren[] = INCBIN_U16("data/tilesets/sielo/meren/palettes.bin");
const struct Tileset gTileset_Sielo_meren0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_meren0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_meren,
    .metatiles = sMetatiles_Sielo_meren0,
    .metatileAttributes = sAttributes_Sielo_meren0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_meren1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_meren1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_meren,
    .metatiles = sMetatiles_Sielo_meren1,
    .metatileAttributes = sAttributes_Sielo_meren1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_gletsjer0[] = INCGFX_U32("data/tilesets/sielo/gletsjer/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gletsjer0[] = INCBIN_U16("data/tilesets/sielo/gletsjer/metatiles0.bin");
static const u16 sAttributes_Sielo_gletsjer0[] = INCBIN_U16("data/tilesets/sielo/gletsjer/metatile_attributes0.bin");

static const u32 sTiles_Sielo_gletsjer1[] = INCGFX_U32("data/tilesets/sielo/gletsjer/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gletsjer1[] = INCBIN_U16("data/tilesets/sielo/gletsjer/metatiles1.bin");
static const u16 sAttributes_Sielo_gletsjer1[] = INCBIN_U16("data/tilesets/sielo/gletsjer/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_gletsjer[] = INCBIN_U16("data/tilesets/sielo/gletsjer/palettes.bin");
const struct Tileset gTileset_Sielo_gletsjer0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_gletsjer0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gletsjer,
    .metatiles = sMetatiles_Sielo_gletsjer0,
    .metatileAttributes = sAttributes_Sielo_gletsjer0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_gletsjer1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_gletsjer1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gletsjer,
    .metatiles = sMetatiles_Sielo_gletsjer1,
    .metatileAttributes = sAttributes_Sielo_gletsjer1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_gletsjergrot0[] = INCGFX_U32("data/tilesets/sielo/gletsjergrot/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gletsjergrot0[] = INCBIN_U16("data/tilesets/sielo/gletsjergrot/metatiles0.bin");
static const u16 sAttributes_Sielo_gletsjergrot0[] = INCBIN_U16("data/tilesets/sielo/gletsjergrot/metatile_attributes0.bin");

static const u32 sTiles_Sielo_gletsjergrot1[] = INCGFX_U32("data/tilesets/sielo/gletsjergrot/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gletsjergrot1[] = INCBIN_U16("data/tilesets/sielo/gletsjergrot/metatiles1.bin");
static const u16 sAttributes_Sielo_gletsjergrot1[] = INCBIN_U16("data/tilesets/sielo/gletsjergrot/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_gletsjergrot[] = INCBIN_U16("data/tilesets/sielo/gletsjergrot/palettes.bin");
const struct Tileset gTileset_Sielo_gletsjergrot0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_gletsjergrot0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gletsjergrot,
    .metatiles = sMetatiles_Sielo_gletsjergrot0,
    .metatileAttributes = sAttributes_Sielo_gletsjergrot0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_gletsjergrot1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_gletsjergrot1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gletsjergrot,
    .metatiles = sMetatiles_Sielo_gletsjergrot1,
    .metatileAttributes = sAttributes_Sielo_gletsjergrot1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_kustpad0[] = INCGFX_U32("data/tilesets/sielo/kustpad/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kustpad0[] = INCBIN_U16("data/tilesets/sielo/kustpad/metatiles0.bin");
static const u16 sAttributes_Sielo_kustpad0[] = INCBIN_U16("data/tilesets/sielo/kustpad/metatile_attributes0.bin");

static const u32 sTiles_Sielo_kustpad1[] = INCGFX_U32("data/tilesets/sielo/kustpad/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kustpad1[] = INCBIN_U16("data/tilesets/sielo/kustpad/metatiles1.bin");
static const u16 sAttributes_Sielo_kustpad1[] = INCBIN_U16("data/tilesets/sielo/kustpad/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_kustpad[] = INCBIN_U16("data/tilesets/sielo/kustpad/palettes.bin");
const struct Tileset gTileset_Sielo_kustpad0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_kustpad0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kustpad,
    .metatiles = sMetatiles_Sielo_kustpad0,
    .metatileAttributes = sAttributes_Sielo_kustpad0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_kustpad1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_kustpad1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kustpad,
    .metatiles = sMetatiles_Sielo_kustpad1,
    .metatileAttributes = sAttributes_Sielo_kustpad1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_havenstad0[] = INCGFX_U32("data/tilesets/sielo/havenstad/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_havenstad0[] = INCBIN_U16("data/tilesets/sielo/havenstad/metatiles0.bin");
static const u16 sAttributes_Sielo_havenstad0[] = INCBIN_U16("data/tilesets/sielo/havenstad/metatile_attributes0.bin");

static const u32 sTiles_Sielo_havenstad1[] = INCGFX_U32("data/tilesets/sielo/havenstad/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_havenstad1[] = INCBIN_U16("data/tilesets/sielo/havenstad/metatiles1.bin");
static const u16 sAttributes_Sielo_havenstad1[] = INCBIN_U16("data/tilesets/sielo/havenstad/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_havenstad[] = INCBIN_U16("data/tilesets/sielo/havenstad/palettes.bin");
const struct Tileset gTileset_Sielo_havenstad0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_havenstad0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_havenstad,
    .metatiles = sMetatiles_Sielo_havenstad0,
    .metatileAttributes = sAttributes_Sielo_havenstad0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_havenstad1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_havenstad1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_havenstad,
    .metatiles = sMetatiles_Sielo_havenstad1,
    .metatileAttributes = sAttributes_Sielo_havenstad1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_havenstad20[] = INCGFX_U32("data/tilesets/sielo/havenstad2/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_havenstad20[] = INCBIN_U16("data/tilesets/sielo/havenstad2/metatiles0.bin");
static const u16 sAttributes_Sielo_havenstad20[] = INCBIN_U16("data/tilesets/sielo/havenstad2/metatile_attributes0.bin");

static const u32 sTiles_Sielo_havenstad21[] = INCGFX_U32("data/tilesets/sielo/havenstad2/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_havenstad21[] = INCBIN_U16("data/tilesets/sielo/havenstad2/metatiles1.bin");
static const u16 sAttributes_Sielo_havenstad21[] = INCBIN_U16("data/tilesets/sielo/havenstad2/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_havenstad2[] = INCBIN_U16("data/tilesets/sielo/havenstad2/palettes.bin");
const struct Tileset gTileset_Sielo_havenstad20 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_havenstad20,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_havenstad2,
    .metatiles = sMetatiles_Sielo_havenstad20,
    .metatileAttributes = sAttributes_Sielo_havenstad20,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_havenstad21 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_havenstad21,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_havenstad2,
    .metatiles = sMetatiles_Sielo_havenstad21,
    .metatileAttributes = sAttributes_Sielo_havenstad21,
    .callback = NULL,
};

static const u32 sTiles_Sielo_watervalroute0[] = INCGFX_U32("data/tilesets/sielo/watervalroute/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_watervalroute0[] = INCBIN_U16("data/tilesets/sielo/watervalroute/metatiles0.bin");
static const u16 sAttributes_Sielo_watervalroute0[] = INCBIN_U16("data/tilesets/sielo/watervalroute/metatile_attributes0.bin");

static const u32 sTiles_Sielo_watervalroute1[] = INCGFX_U32("data/tilesets/sielo/watervalroute/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_watervalroute1[] = INCBIN_U16("data/tilesets/sielo/watervalroute/metatiles1.bin");
static const u16 sAttributes_Sielo_watervalroute1[] = INCBIN_U16("data/tilesets/sielo/watervalroute/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_watervalroute[] = INCBIN_U16("data/tilesets/sielo/watervalroute/palettes.bin");
const struct Tileset gTileset_Sielo_watervalroute0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_watervalroute0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_watervalroute,
    .metatiles = sMetatiles_Sielo_watervalroute0,
    .metatileAttributes = sAttributes_Sielo_watervalroute0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_watervalroute1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_watervalroute1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_watervalroute,
    .metatiles = sMetatiles_Sielo_watervalroute1,
    .metatileAttributes = sAttributes_Sielo_watervalroute1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_waterval0[] = INCGFX_U32("data/tilesets/sielo/waterval/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_waterval0[] = INCBIN_U16("data/tilesets/sielo/waterval/metatiles0.bin");
static const u16 sAttributes_Sielo_waterval0[] = INCBIN_U16("data/tilesets/sielo/waterval/metatile_attributes0.bin");

static const u32 sTiles_Sielo_waterval1[] = INCGFX_U32("data/tilesets/sielo/waterval/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_waterval1[] = INCBIN_U16("data/tilesets/sielo/waterval/metatiles1.bin");
static const u16 sAttributes_Sielo_waterval1[] = INCBIN_U16("data/tilesets/sielo/waterval/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_waterval[] = INCBIN_U16("data/tilesets/sielo/waterval/palettes.bin");
const struct Tileset gTileset_Sielo_waterval0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_waterval0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_waterval,
    .metatiles = sMetatiles_Sielo_waterval0,
    .metatileAttributes = sAttributes_Sielo_waterval0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_waterval1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_waterval1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_waterval,
    .metatiles = sMetatiles_Sielo_waterval1,
    .metatileAttributes = sAttributes_Sielo_waterval1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_krimpwereld0[] = INCGFX_U32("data/tilesets/sielo/krimpwereld/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_krimpwereld0[] = INCBIN_U16("data/tilesets/sielo/krimpwereld/metatiles0.bin");
static const u16 sAttributes_Sielo_krimpwereld0[] = INCBIN_U16("data/tilesets/sielo/krimpwereld/metatile_attributes0.bin");

static const u32 sTiles_Sielo_krimpwereld1[] = INCGFX_U32("data/tilesets/sielo/krimpwereld/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_krimpwereld1[] = INCBIN_U16("data/tilesets/sielo/krimpwereld/metatiles1.bin");
static const u16 sAttributes_Sielo_krimpwereld1[] = INCBIN_U16("data/tilesets/sielo/krimpwereld/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_krimpwereld[] = INCBIN_U16("data/tilesets/sielo/krimpwereld/palettes.bin");
const struct Tileset gTileset_Sielo_krimpwereld0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_krimpwereld0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_krimpwereld,
    .metatiles = sMetatiles_Sielo_krimpwereld0,
    .metatileAttributes = sAttributes_Sielo_krimpwereld0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_krimpwereld1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_krimpwereld1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_krimpwereld,
    .metatiles = sMetatiles_Sielo_krimpwereld1,
    .metatileAttributes = sAttributes_Sielo_krimpwereld1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_strandroute0[] = INCGFX_U32("data/tilesets/sielo/strandroute/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_strandroute0[] = INCBIN_U16("data/tilesets/sielo/strandroute/metatiles0.bin");
static const u16 sAttributes_Sielo_strandroute0[] = INCBIN_U16("data/tilesets/sielo/strandroute/metatile_attributes0.bin");

static const u32 sTiles_Sielo_strandroute1[] = INCGFX_U32("data/tilesets/sielo/strandroute/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_strandroute1[] = INCBIN_U16("data/tilesets/sielo/strandroute/metatiles1.bin");
static const u16 sAttributes_Sielo_strandroute1[] = INCBIN_U16("data/tilesets/sielo/strandroute/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_strandroute[] = INCBIN_U16("data/tilesets/sielo/strandroute/palettes.bin");
const struct Tileset gTileset_Sielo_strandroute0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_strandroute0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_strandroute,
    .metatiles = sMetatiles_Sielo_strandroute0,
    .metatileAttributes = sAttributes_Sielo_strandroute0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_strandroute1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_strandroute1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_strandroute,
    .metatiles = sMetatiles_Sielo_strandroute1,
    .metatileAttributes = sAttributes_Sielo_strandroute1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_strandstad0[] = INCGFX_U32("data/tilesets/sielo/strandstad/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_strandstad0[] = INCBIN_U16("data/tilesets/sielo/strandstad/metatiles0.bin");
static const u16 sAttributes_Sielo_strandstad0[] = INCBIN_U16("data/tilesets/sielo/strandstad/metatile_attributes0.bin");

static const u32 sTiles_Sielo_strandstad1[] = INCGFX_U32("data/tilesets/sielo/strandstad/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_strandstad1[] = INCBIN_U16("data/tilesets/sielo/strandstad/metatiles1.bin");
static const u16 sAttributes_Sielo_strandstad1[] = INCBIN_U16("data/tilesets/sielo/strandstad/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_strandstad[] = INCBIN_U16("data/tilesets/sielo/strandstad/palettes.bin");
const struct Tileset gTileset_Sielo_strandstad0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_strandstad0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_strandstad,
    .metatiles = sMetatiles_Sielo_strandstad0,
    .metatileAttributes = sAttributes_Sielo_strandstad0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_strandstad1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_strandstad1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_strandstad,
    .metatiles = sMetatiles_Sielo_strandstad1,
    .metatileAttributes = sAttributes_Sielo_strandstad1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_glitchcity0[] = INCGFX_U32("data/tilesets/sielo/glitchcity/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_glitchcity0[] = INCBIN_U16("data/tilesets/sielo/glitchcity/metatiles0.bin");
static const u16 sAttributes_Sielo_glitchcity0[] = INCBIN_U16("data/tilesets/sielo/glitchcity/metatile_attributes0.bin");

static const u32 sTiles_Sielo_glitchcity1[] = INCGFX_U32("data/tilesets/sielo/glitchcity/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_glitchcity1[] = INCBIN_U16("data/tilesets/sielo/glitchcity/metatiles1.bin");
static const u16 sAttributes_Sielo_glitchcity1[] = INCBIN_U16("data/tilesets/sielo/glitchcity/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_glitchcity[] = INCBIN_U16("data/tilesets/sielo/glitchcity/palettes.bin");
const struct Tileset gTileset_Sielo_glitchcity0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_glitchcity0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_glitchcity,
    .metatiles = sMetatiles_Sielo_glitchcity0,
    .metatileAttributes = sAttributes_Sielo_glitchcity0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_glitchcity1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_glitchcity1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_glitchcity,
    .metatiles = sMetatiles_Sielo_glitchcity1,
    .metatileAttributes = sAttributes_Sielo_glitchcity1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_spoorroute0[] = INCGFX_U32("data/tilesets/sielo/spoorroute/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_spoorroute0[] = INCBIN_U16("data/tilesets/sielo/spoorroute/metatiles0.bin");
static const u16 sAttributes_Sielo_spoorroute0[] = INCBIN_U16("data/tilesets/sielo/spoorroute/metatile_attributes0.bin");

static const u32 sTiles_Sielo_spoorroute1[] = INCGFX_U32("data/tilesets/sielo/spoorroute/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_spoorroute1[] = INCBIN_U16("data/tilesets/sielo/spoorroute/metatiles1.bin");
static const u16 sAttributes_Sielo_spoorroute1[] = INCBIN_U16("data/tilesets/sielo/spoorroute/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_spoorroute[] = INCBIN_U16("data/tilesets/sielo/spoorroute/palettes.bin");
const struct Tileset gTileset_Sielo_spoorroute0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_spoorroute0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_spoorroute,
    .metatiles = sMetatiles_Sielo_spoorroute0,
    .metatileAttributes = sAttributes_Sielo_spoorroute0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_spoorroute1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_spoorroute1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_spoorroute,
    .metatiles = sMetatiles_Sielo_spoorroute1,
    .metatileAttributes = sAttributes_Sielo_spoorroute1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_schroothoop0[] = INCGFX_U32("data/tilesets/sielo/schroothoop/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_schroothoop0[] = INCBIN_U16("data/tilesets/sielo/schroothoop/metatiles0.bin");
static const u16 sAttributes_Sielo_schroothoop0[] = INCBIN_U16("data/tilesets/sielo/schroothoop/metatile_attributes0.bin");

static const u32 sTiles_Sielo_schroothoop1[] = INCGFX_U32("data/tilesets/sielo/schroothoop/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_schroothoop1[] = INCBIN_U16("data/tilesets/sielo/schroothoop/metatiles1.bin");
static const u16 sAttributes_Sielo_schroothoop1[] = INCBIN_U16("data/tilesets/sielo/schroothoop/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_schroothoop[] = INCBIN_U16("data/tilesets/sielo/schroothoop/palettes.bin");
const struct Tileset gTileset_Sielo_schroothoop0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_schroothoop0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_schroothoop,
    .metatiles = sMetatiles_Sielo_schroothoop0,
    .metatileAttributes = sAttributes_Sielo_schroothoop0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_schroothoop1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_schroothoop1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_schroothoop,
    .metatiles = sMetatiles_Sielo_schroothoop1,
    .metatileAttributes = sAttributes_Sielo_schroothoop1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_spooktunnel0[] = INCGFX_U32("data/tilesets/sielo/spooktunnel/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_spooktunnel0[] = INCBIN_U16("data/tilesets/sielo/spooktunnel/metatiles0.bin");
static const u16 sAttributes_Sielo_spooktunnel0[] = INCBIN_U16("data/tilesets/sielo/spooktunnel/metatile_attributes0.bin");

static const u32 sTiles_Sielo_spooktunnel1[] = INCGFX_U32("data/tilesets/sielo/spooktunnel/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_spooktunnel1[] = INCBIN_U16("data/tilesets/sielo/spooktunnel/metatiles1.bin");
static const u16 sAttributes_Sielo_spooktunnel1[] = INCBIN_U16("data/tilesets/sielo/spooktunnel/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_spooktunnel[] = INCBIN_U16("data/tilesets/sielo/spooktunnel/palettes.bin");
const struct Tileset gTileset_Sielo_spooktunnel0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_spooktunnel0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_spooktunnel,
    .metatiles = sMetatiles_Sielo_spooktunnel0,
    .metatileAttributes = sAttributes_Sielo_spooktunnel0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_spooktunnel1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_spooktunnel1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_spooktunnel,
    .metatiles = sMetatiles_Sielo_spooktunnel1,
    .metatileAttributes = sAttributes_Sielo_spooktunnel1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_meerroute0[] = INCGFX_U32("data/tilesets/sielo/meerroute/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_meerroute0[] = INCBIN_U16("data/tilesets/sielo/meerroute/metatiles0.bin");
static const u16 sAttributes_Sielo_meerroute0[] = INCBIN_U16("data/tilesets/sielo/meerroute/metatile_attributes0.bin");

static const u32 sTiles_Sielo_meerroute1[] = INCGFX_U32("data/tilesets/sielo/meerroute/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_meerroute1[] = INCBIN_U16("data/tilesets/sielo/meerroute/metatiles1.bin");
static const u16 sAttributes_Sielo_meerroute1[] = INCBIN_U16("data/tilesets/sielo/meerroute/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_meerroute[] = INCBIN_U16("data/tilesets/sielo/meerroute/palettes.bin");
const struct Tileset gTileset_Sielo_meerroute0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_meerroute0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_meerroute,
    .metatiles = sMetatiles_Sielo_meerroute0,
    .metatileAttributes = sAttributes_Sielo_meerroute0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_meerroute1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_meerroute1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_meerroute,
    .metatiles = sMetatiles_Sielo_meerroute1,
    .metatileAttributes = sAttributes_Sielo_meerroute1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_hoogmeer0[] = INCGFX_U32("data/tilesets/sielo/hoogmeer/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_hoogmeer0[] = INCBIN_U16("data/tilesets/sielo/hoogmeer/metatiles0.bin");
static const u16 sAttributes_Sielo_hoogmeer0[] = INCBIN_U16("data/tilesets/sielo/hoogmeer/metatile_attributes0.bin");

static const u32 sTiles_Sielo_hoogmeer1[] = INCGFX_U32("data/tilesets/sielo/hoogmeer/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_hoogmeer1[] = INCBIN_U16("data/tilesets/sielo/hoogmeer/metatiles1.bin");
static const u16 sAttributes_Sielo_hoogmeer1[] = INCBIN_U16("data/tilesets/sielo/hoogmeer/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_hoogmeer[] = INCBIN_U16("data/tilesets/sielo/hoogmeer/palettes.bin");
const struct Tileset gTileset_Sielo_hoogmeer0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_hoogmeer0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_hoogmeer,
    .metatiles = sMetatiles_Sielo_hoogmeer0,
    .metatileAttributes = sAttributes_Sielo_hoogmeer0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_hoogmeer1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_hoogmeer1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_hoogmeer,
    .metatiles = sMetatiles_Sielo_hoogmeer1,
    .metatileAttributes = sAttributes_Sielo_hoogmeer1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_kleurenberg0[] = INCGFX_U32("data/tilesets/sielo/kleurenberg/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kleurenberg0[] = INCBIN_U16("data/tilesets/sielo/kleurenberg/metatiles0.bin");
static const u16 sAttributes_Sielo_kleurenberg0[] = INCBIN_U16("data/tilesets/sielo/kleurenberg/metatile_attributes0.bin");

static const u32 sTiles_Sielo_kleurenberg1[] = INCGFX_U32("data/tilesets/sielo/kleurenberg/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kleurenberg1[] = INCBIN_U16("data/tilesets/sielo/kleurenberg/metatiles1.bin");
static const u16 sAttributes_Sielo_kleurenberg1[] = INCBIN_U16("data/tilesets/sielo/kleurenberg/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_kleurenberg[] = INCBIN_U16("data/tilesets/sielo/kleurenberg/palettes.bin");
const struct Tileset gTileset_Sielo_kleurenberg0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_kleurenberg0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kleurenberg,
    .metatiles = sMetatiles_Sielo_kleurenberg0,
    .metatileAttributes = sAttributes_Sielo_kleurenberg0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_kleurenberg1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_kleurenberg1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kleurenberg,
    .metatiles = sMetatiles_Sielo_kleurenberg1,
    .metatileAttributes = sAttributes_Sielo_kleurenberg1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_wolken0[] = INCGFX_U32("data/tilesets/sielo/wolken/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_wolken0[] = INCBIN_U16("data/tilesets/sielo/wolken/metatiles0.bin");
static const u16 sAttributes_Sielo_wolken0[] = INCBIN_U16("data/tilesets/sielo/wolken/metatile_attributes0.bin");

static const u32 sTiles_Sielo_wolken1[] = INCGFX_U32("data/tilesets/sielo/wolken/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_wolken1[] = INCBIN_U16("data/tilesets/sielo/wolken/metatiles1.bin");
static const u16 sAttributes_Sielo_wolken1[] = INCBIN_U16("data/tilesets/sielo/wolken/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_wolken[] = INCBIN_U16("data/tilesets/sielo/wolken/palettes.bin");
const struct Tileset gTileset_Sielo_wolken0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_wolken0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_wolken,
    .metatiles = sMetatiles_Sielo_wolken0,
    .metatileAttributes = sAttributes_Sielo_wolken0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_wolken1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_wolken1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_wolken,
    .metatiles = sMetatiles_Sielo_wolken1,
    .metatileAttributes = sAttributes_Sielo_wolken1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_inkapad0[] = INCGFX_U32("data/tilesets/sielo/inkapad/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_inkapad0[] = INCBIN_U16("data/tilesets/sielo/inkapad/metatiles0.bin");
static const u16 sAttributes_Sielo_inkapad0[] = INCBIN_U16("data/tilesets/sielo/inkapad/metatile_attributes0.bin");

static const u32 sTiles_Sielo_inkapad1[] = INCGFX_U32("data/tilesets/sielo/inkapad/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_inkapad1[] = INCBIN_U16("data/tilesets/sielo/inkapad/metatiles1.bin");
static const u16 sAttributes_Sielo_inkapad1[] = INCBIN_U16("data/tilesets/sielo/inkapad/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_inkapad[] = INCBIN_U16("data/tilesets/sielo/inkapad/palettes.bin");
const struct Tileset gTileset_Sielo_inkapad0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_inkapad0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_inkapad,
    .metatiles = sMetatiles_Sielo_inkapad0,
    .metatileAttributes = sAttributes_Sielo_inkapad0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_inkapad1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_inkapad1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_inkapad,
    .metatiles = sMetatiles_Sielo_inkapad1,
    .metatileAttributes = sAttributes_Sielo_inkapad1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_inkapad20[] = INCGFX_U32("data/tilesets/sielo/inkapad2/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_inkapad20[] = INCBIN_U16("data/tilesets/sielo/inkapad2/metatiles0.bin");
static const u16 sAttributes_Sielo_inkapad20[] = INCBIN_U16("data/tilesets/sielo/inkapad2/metatile_attributes0.bin");

static const u32 sTiles_Sielo_inkapad21[] = INCGFX_U32("data/tilesets/sielo/inkapad2/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_inkapad21[] = INCBIN_U16("data/tilesets/sielo/inkapad2/metatiles1.bin");
static const u16 sAttributes_Sielo_inkapad21[] = INCBIN_U16("data/tilesets/sielo/inkapad2/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_inkapad2[] = INCBIN_U16("data/tilesets/sielo/inkapad2/palettes.bin");
const struct Tileset gTileset_Sielo_inkapad20 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_inkapad20,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_inkapad2,
    .metatiles = sMetatiles_Sielo_inkapad20,
    .metatileAttributes = sAttributes_Sielo_inkapad20,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_inkapad21 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_inkapad21,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_inkapad2,
    .metatiles = sMetatiles_Sielo_inkapad21,
    .metatileAttributes = sAttributes_Sielo_inkapad21,
    .callback = NULL,
};

static const u32 sTiles_Sielo_inkapad30[] = INCGFX_U32("data/tilesets/sielo/inkapad3/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_inkapad30[] = INCBIN_U16("data/tilesets/sielo/inkapad3/metatiles0.bin");
static const u16 sAttributes_Sielo_inkapad30[] = INCBIN_U16("data/tilesets/sielo/inkapad3/metatile_attributes0.bin");

static const u32 sTiles_Sielo_inkapad31[] = INCGFX_U32("data/tilesets/sielo/inkapad3/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_inkapad31[] = INCBIN_U16("data/tilesets/sielo/inkapad3/metatiles1.bin");
static const u16 sAttributes_Sielo_inkapad31[] = INCBIN_U16("data/tilesets/sielo/inkapad3/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_inkapad3[] = INCBIN_U16("data/tilesets/sielo/inkapad3/palettes.bin");
const struct Tileset gTileset_Sielo_inkapad30 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_inkapad30,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_inkapad3,
    .metatiles = sMetatiles_Sielo_inkapad30,
    .metatileAttributes = sAttributes_Sielo_inkapad30,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_inkapad31 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_inkapad31,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_inkapad3,
    .metatiles = sMetatiles_Sielo_inkapad31,
    .metatileAttributes = sAttributes_Sielo_inkapad31,
    .callback = NULL,
};

static const u32 sTiles_Sielo_league0[] = INCGFX_U32("data/tilesets/sielo/league/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_league0[] = INCBIN_U16("data/tilesets/sielo/league/metatiles0.bin");
static const u16 sAttributes_Sielo_league0[] = INCBIN_U16("data/tilesets/sielo/league/metatile_attributes0.bin");

static const u32 sTiles_Sielo_league1[] = INCGFX_U32("data/tilesets/sielo/league/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_league1[] = INCBIN_U16("data/tilesets/sielo/league/metatiles1.bin");
static const u16 sAttributes_Sielo_league1[] = INCBIN_U16("data/tilesets/sielo/league/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_league[] = INCBIN_U16("data/tilesets/sielo/league/palettes.bin");
const struct Tileset gTileset_Sielo_league0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_league0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_league,
    .metatiles = sMetatiles_Sielo_league0,
    .metatileAttributes = sAttributes_Sielo_league0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_league1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_league1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_league,
    .metatiles = sMetatiles_Sielo_league1,
    .metatileAttributes = sAttributes_Sielo_league1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_psychictempel0[] = INCGFX_U32("data/tilesets/sielo/psychictempel/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_psychictempel0[] = INCBIN_U16("data/tilesets/sielo/psychictempel/metatiles0.bin");
static const u16 sAttributes_Sielo_psychictempel0[] = INCBIN_U16("data/tilesets/sielo/psychictempel/metatile_attributes0.bin");

static const u32 sTiles_Sielo_psychictempel1[] = INCGFX_U32("data/tilesets/sielo/psychictempel/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_psychictempel1[] = INCBIN_U16("data/tilesets/sielo/psychictempel/metatiles1.bin");
static const u16 sAttributes_Sielo_psychictempel1[] = INCBIN_U16("data/tilesets/sielo/psychictempel/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_psychictempel[] = INCBIN_U16("data/tilesets/sielo/psychictempel/palettes.bin");
const struct Tileset gTileset_Sielo_psychictempel0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_psychictempel0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_psychictempel,
    .metatiles = sMetatiles_Sielo_psychictempel0,
    .metatileAttributes = sAttributes_Sielo_psychictempel0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_psychictempel1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_psychictempel1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_psychictempel,
    .metatiles = sMetatiles_Sielo_psychictempel1,
    .metatileAttributes = sAttributes_Sielo_psychictempel1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_haven0[] = INCGFX_U32("data/tilesets/sielo/haven/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_haven0[] = INCBIN_U16("data/tilesets/sielo/haven/metatiles0.bin");
static const u16 sAttributes_Sielo_haven0[] = INCBIN_U16("data/tilesets/sielo/haven/metatile_attributes0.bin");

static const u32 sTiles_Sielo_haven1[] = INCGFX_U32("data/tilesets/sielo/haven/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_haven1[] = INCBIN_U16("data/tilesets/sielo/haven/metatiles1.bin");
static const u16 sAttributes_Sielo_haven1[] = INCBIN_U16("data/tilesets/sielo/haven/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_haven[] = INCBIN_U16("data/tilesets/sielo/haven/palettes.bin");
const struct Tileset gTileset_Sielo_haven0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_haven0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_haven,
    .metatiles = sMetatiles_Sielo_haven0,
    .metatileAttributes = sAttributes_Sielo_haven0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_haven1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_haven1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_haven,
    .metatiles = sMetatiles_Sielo_haven1,
    .metatileAttributes = sAttributes_Sielo_haven1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_galapagos0[] = INCGFX_U32("data/tilesets/sielo/galapagos/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_galapagos0[] = INCBIN_U16("data/tilesets/sielo/galapagos/metatiles0.bin");
static const u16 sAttributes_Sielo_galapagos0[] = INCBIN_U16("data/tilesets/sielo/galapagos/metatile_attributes0.bin");

static const u32 sTiles_Sielo_galapagos1[] = INCGFX_U32("data/tilesets/sielo/galapagos/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_galapagos1[] = INCBIN_U16("data/tilesets/sielo/galapagos/metatiles1.bin");
static const u16 sAttributes_Sielo_galapagos1[] = INCBIN_U16("data/tilesets/sielo/galapagos/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_galapagos[] = INCBIN_U16("data/tilesets/sielo/galapagos/palettes.bin");
const struct Tileset gTileset_Sielo_galapagos0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_galapagos0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_galapagos,
    .metatiles = sMetatiles_Sielo_galapagos0,
    .metatileAttributes = sAttributes_Sielo_galapagos0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_galapagos1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_galapagos1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_galapagos,
    .metatiles = sMetatiles_Sielo_galapagos1,
    .metatileAttributes = sAttributes_Sielo_galapagos1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_nevelwoud0[] = INCGFX_U32("data/tilesets/sielo/nevelwoud/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_nevelwoud0[] = INCBIN_U16("data/tilesets/sielo/nevelwoud/metatiles0.bin");
static const u16 sAttributes_Sielo_nevelwoud0[] = INCBIN_U16("data/tilesets/sielo/nevelwoud/metatile_attributes0.bin");

static const u32 sTiles_Sielo_nevelwoud1[] = INCGFX_U32("data/tilesets/sielo/nevelwoud/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_nevelwoud1[] = INCBIN_U16("data/tilesets/sielo/nevelwoud/metatiles1.bin");
static const u16 sAttributes_Sielo_nevelwoud1[] = INCBIN_U16("data/tilesets/sielo/nevelwoud/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_nevelwoud[] = INCBIN_U16("data/tilesets/sielo/nevelwoud/palettes.bin");
const struct Tileset gTileset_Sielo_nevelwoud0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_nevelwoud0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_nevelwoud,
    .metatiles = sMetatiles_Sielo_nevelwoud0,
    .metatileAttributes = sAttributes_Sielo_nevelwoud0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_nevelwoud1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_nevelwoud1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_nevelwoud,
    .metatiles = sMetatiles_Sielo_nevelwoud1,
    .metatileAttributes = sAttributes_Sielo_nevelwoud1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_feewereld0[] = INCGFX_U32("data/tilesets/sielo/feewereld/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_feewereld0[] = INCBIN_U16("data/tilesets/sielo/feewereld/metatiles0.bin");
static const u16 sAttributes_Sielo_feewereld0[] = INCBIN_U16("data/tilesets/sielo/feewereld/metatile_attributes0.bin");

static const u32 sTiles_Sielo_feewereld1[] = INCGFX_U32("data/tilesets/sielo/feewereld/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_feewereld1[] = INCBIN_U16("data/tilesets/sielo/feewereld/metatiles1.bin");
static const u16 sAttributes_Sielo_feewereld1[] = INCBIN_U16("data/tilesets/sielo/feewereld/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_feewereld[] = INCBIN_U16("data/tilesets/sielo/feewereld/palettes.bin");
const struct Tileset gTileset_Sielo_feewereld0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_feewereld0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_feewereld,
    .metatiles = sMetatiles_Sielo_feewereld0,
    .metatileAttributes = sAttributes_Sielo_feewereld0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_feewereld1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_feewereld1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_feewereld,
    .metatiles = sMetatiles_Sielo_feewereld1,
    .metatileAttributes = sAttributes_Sielo_feewereld1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_onweersmoeras0[] = INCGFX_U32("data/tilesets/sielo/onweersmoeras/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_onweersmoeras0[] = INCBIN_U16("data/tilesets/sielo/onweersmoeras/metatiles0.bin");
static const u16 sAttributes_Sielo_onweersmoeras0[] = INCBIN_U16("data/tilesets/sielo/onweersmoeras/metatile_attributes0.bin");

static const u32 sTiles_Sielo_onweersmoeras1[] = INCGFX_U32("data/tilesets/sielo/onweersmoeras/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_onweersmoeras1[] = INCBIN_U16("data/tilesets/sielo/onweersmoeras/metatiles1.bin");
static const u16 sAttributes_Sielo_onweersmoeras1[] = INCBIN_U16("data/tilesets/sielo/onweersmoeras/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_onweersmoeras[] = INCBIN_U16("data/tilesets/sielo/onweersmoeras/palettes.bin");
const struct Tileset gTileset_Sielo_onweersmoeras0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_onweersmoeras0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_onweersmoeras,
    .metatiles = sMetatiles_Sielo_onweersmoeras0,
    .metatileAttributes = sAttributes_Sielo_onweersmoeras0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_onweersmoeras1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_onweersmoeras1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_onweersmoeras,
    .metatiles = sMetatiles_Sielo_onweersmoeras1,
    .metatileAttributes = sAttributes_Sielo_onweersmoeras1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_smeltkroes0[] = INCGFX_U32("data/tilesets/sielo/smeltkroes/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_smeltkroes0[] = INCBIN_U16("data/tilesets/sielo/smeltkroes/metatiles0.bin");
static const u16 sAttributes_Sielo_smeltkroes0[] = INCBIN_U16("data/tilesets/sielo/smeltkroes/metatile_attributes0.bin");

static const u32 sTiles_Sielo_smeltkroes1[] = INCGFX_U32("data/tilesets/sielo/smeltkroes/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_smeltkroes1[] = INCBIN_U16("data/tilesets/sielo/smeltkroes/metatiles1.bin");
static const u16 sAttributes_Sielo_smeltkroes1[] = INCBIN_U16("data/tilesets/sielo/smeltkroes/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_smeltkroes[] = INCBIN_U16("data/tilesets/sielo/smeltkroes/palettes.bin");
const struct Tileset gTileset_Sielo_smeltkroes0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_smeltkroes0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_smeltkroes,
    .metatiles = sMetatiles_Sielo_smeltkroes0,
    .metatileAttributes = sAttributes_Sielo_smeltkroes0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_smeltkroes1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_smeltkroes1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_smeltkroes,
    .metatiles = sMetatiles_Sielo_smeltkroes1,
    .metatileAttributes = sAttributes_Sielo_smeltkroes1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_smeltkroes_zuid0[] = INCGFX_U32("data/tilesets/sielo/smeltkroes_zuid/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_smeltkroes_zuid0[] = INCBIN_U16("data/tilesets/sielo/smeltkroes_zuid/metatiles0.bin");
static const u16 sAttributes_Sielo_smeltkroes_zuid0[] = INCBIN_U16("data/tilesets/sielo/smeltkroes_zuid/metatile_attributes0.bin");

static const u32 sTiles_Sielo_smeltkroes_zuid1[] = INCGFX_U32("data/tilesets/sielo/smeltkroes_zuid/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_smeltkroes_zuid1[] = INCBIN_U16("data/tilesets/sielo/smeltkroes_zuid/metatiles1.bin");
static const u16 sAttributes_Sielo_smeltkroes_zuid1[] = INCBIN_U16("data/tilesets/sielo/smeltkroes_zuid/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_smeltkroes_zuid[] = INCBIN_U16("data/tilesets/sielo/smeltkroes_zuid/palettes.bin");
const struct Tileset gTileset_Sielo_smeltkroes_zuid0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_smeltkroes_zuid0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_smeltkroes_zuid,
    .metatiles = sMetatiles_Sielo_smeltkroes_zuid0,
    .metatileAttributes = sAttributes_Sielo_smeltkroes_zuid0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_smeltkroes_zuid1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_smeltkroes_zuid1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_smeltkroes_zuid,
    .metatiles = sMetatiles_Sielo_smeltkroes_zuid1,
    .metatileAttributes = sAttributes_Sielo_smeltkroes_zuid1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_tafelberg0[] = INCGFX_U32("data/tilesets/sielo/tafelberg/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_tafelberg0[] = INCBIN_U16("data/tilesets/sielo/tafelberg/metatiles0.bin");
static const u16 sAttributes_Sielo_tafelberg0[] = INCBIN_U16("data/tilesets/sielo/tafelberg/metatile_attributes0.bin");

static const u32 sTiles_Sielo_tafelberg1[] = INCGFX_U32("data/tilesets/sielo/tafelberg/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_tafelberg1[] = INCBIN_U16("data/tilesets/sielo/tafelberg/metatiles1.bin");
static const u16 sAttributes_Sielo_tafelberg1[] = INCBIN_U16("data/tilesets/sielo/tafelberg/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_tafelberg[] = INCBIN_U16("data/tilesets/sielo/tafelberg/palettes.bin");
const struct Tileset gTileset_Sielo_tafelberg0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_tafelberg0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_tafelberg,
    .metatiles = sMetatiles_Sielo_tafelberg0,
    .metatileAttributes = sAttributes_Sielo_tafelberg0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_tafelberg1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_tafelberg1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_tafelberg,
    .metatiles = sMetatiles_Sielo_tafelberg1,
    .metatileAttributes = sAttributes_Sielo_tafelberg1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_rivierroute0[] = INCGFX_U32("data/tilesets/sielo/rivierroute/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_rivierroute0[] = INCBIN_U16("data/tilesets/sielo/rivierroute/metatiles0.bin");
static const u16 sAttributes_Sielo_rivierroute0[] = INCBIN_U16("data/tilesets/sielo/rivierroute/metatile_attributes0.bin");

static const u32 sTiles_Sielo_rivierroute1[] = INCGFX_U32("data/tilesets/sielo/rivierroute/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_rivierroute1[] = INCBIN_U16("data/tilesets/sielo/rivierroute/metatiles1.bin");
static const u16 sAttributes_Sielo_rivierroute1[] = INCBIN_U16("data/tilesets/sielo/rivierroute/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_rivierroute[] = INCBIN_U16("data/tilesets/sielo/rivierroute/palettes.bin");
const struct Tileset gTileset_Sielo_rivierroute0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_rivierroute0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_rivierroute,
    .metatiles = sMetatiles_Sielo_rivierroute0,
    .metatileAttributes = sAttributes_Sielo_rivierroute0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_rivierroute1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_rivierroute1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_rivierroute,
    .metatiles = sMetatiles_Sielo_rivierroute1,
    .metatileAttributes = sAttributes_Sielo_rivierroute1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_verdronkenwoud0[] = INCGFX_U32("data/tilesets/sielo/verdronkenwoud/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_verdronkenwoud0[] = INCBIN_U16("data/tilesets/sielo/verdronkenwoud/metatiles0.bin");
static const u16 sAttributes_Sielo_verdronkenwoud0[] = INCBIN_U16("data/tilesets/sielo/verdronkenwoud/metatile_attributes0.bin");

static const u32 sTiles_Sielo_verdronkenwoud1[] = INCGFX_U32("data/tilesets/sielo/verdronkenwoud/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_verdronkenwoud1[] = INCBIN_U16("data/tilesets/sielo/verdronkenwoud/metatiles1.bin");
static const u16 sAttributes_Sielo_verdronkenwoud1[] = INCBIN_U16("data/tilesets/sielo/verdronkenwoud/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_verdronkenwoud[] = INCBIN_U16("data/tilesets/sielo/verdronkenwoud/palettes.bin");
const struct Tileset gTileset_Sielo_verdronkenwoud0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_verdronkenwoud0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_verdronkenwoud,
    .metatiles = sMetatiles_Sielo_verdronkenwoud0,
    .metatileAttributes = sAttributes_Sielo_verdronkenwoud0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_verdronkenwoud1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_verdronkenwoud1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_verdronkenwoud,
    .metatiles = sMetatiles_Sielo_verdronkenwoud1,
    .metatileAttributes = sAttributes_Sielo_verdronkenwoud1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_kloofdorp0[] = INCGFX_U32("data/tilesets/sielo/kloofdorp/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kloofdorp0[] = INCBIN_U16("data/tilesets/sielo/kloofdorp/metatiles0.bin");
static const u16 sAttributes_Sielo_kloofdorp0[] = INCBIN_U16("data/tilesets/sielo/kloofdorp/metatile_attributes0.bin");

static const u32 sTiles_Sielo_kloofdorp1[] = INCGFX_U32("data/tilesets/sielo/kloofdorp/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kloofdorp1[] = INCBIN_U16("data/tilesets/sielo/kloofdorp/metatiles1.bin");
static const u16 sAttributes_Sielo_kloofdorp1[] = INCBIN_U16("data/tilesets/sielo/kloofdorp/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_kloofdorp[] = INCBIN_U16("data/tilesets/sielo/kloofdorp/palettes.bin");
const struct Tileset gTileset_Sielo_kloofdorp0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_kloofdorp0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kloofdorp,
    .metatiles = sMetatiles_Sielo_kloofdorp0,
    .metatileAttributes = sAttributes_Sielo_kloofdorp0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_kloofdorp1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_kloofdorp1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kloofdorp,
    .metatiles = sMetatiles_Sielo_kloofdorp1,
    .metatileAttributes = sAttributes_Sielo_kloofdorp1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_watervalstad0[] = INCGFX_U32("data/tilesets/sielo/watervalstad/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_watervalstad0[] = INCBIN_U16("data/tilesets/sielo/watervalstad/metatiles0.bin");
static const u16 sAttributes_Sielo_watervalstad0[] = INCBIN_U16("data/tilesets/sielo/watervalstad/metatile_attributes0.bin");

static const u32 sTiles_Sielo_watervalstad1[] = INCGFX_U32("data/tilesets/sielo/watervalstad/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_watervalstad1[] = INCBIN_U16("data/tilesets/sielo/watervalstad/metatiles1.bin");
static const u16 sAttributes_Sielo_watervalstad1[] = INCBIN_U16("data/tilesets/sielo/watervalstad/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_watervalstad[] = INCBIN_U16("data/tilesets/sielo/watervalstad/palettes.bin");
const struct Tileset gTileset_Sielo_watervalstad0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_watervalstad0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_watervalstad,
    .metatiles = sMetatiles_Sielo_watervalstad0,
    .metatileAttributes = sAttributes_Sielo_watervalstad0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_watervalstad1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_watervalstad1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_watervalstad,
    .metatiles = sMetatiles_Sielo_watervalstad1,
    .metatileAttributes = sAttributes_Sielo_watervalstad1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_oerwouddorp0[] = INCGFX_U32("data/tilesets/sielo/oerwouddorp/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_oerwouddorp0[] = INCBIN_U16("data/tilesets/sielo/oerwouddorp/metatiles0.bin");
static const u16 sAttributes_Sielo_oerwouddorp0[] = INCBIN_U16("data/tilesets/sielo/oerwouddorp/metatile_attributes0.bin");

static const u32 sTiles_Sielo_oerwouddorp1[] = INCGFX_U32("data/tilesets/sielo/oerwouddorp/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_oerwouddorp1[] = INCBIN_U16("data/tilesets/sielo/oerwouddorp/metatiles1.bin");
static const u16 sAttributes_Sielo_oerwouddorp1[] = INCBIN_U16("data/tilesets/sielo/oerwouddorp/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_oerwouddorp[] = INCBIN_U16("data/tilesets/sielo/oerwouddorp/palettes.bin");
const struct Tileset gTileset_Sielo_oerwouddorp0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_oerwouddorp0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_oerwouddorp,
    .metatiles = sMetatiles_Sielo_oerwouddorp0,
    .metatileAttributes = sAttributes_Sielo_oerwouddorp0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_oerwouddorp1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_oerwouddorp1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_oerwouddorp,
    .metatiles = sMetatiles_Sielo_oerwouddorp1,
    .metatileAttributes = sAttributes_Sielo_oerwouddorp1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_koffiedorp0[] = INCGFX_U32("data/tilesets/sielo/koffiedorp/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_koffiedorp0[] = INCBIN_U16("data/tilesets/sielo/koffiedorp/metatiles0.bin");
static const u16 sAttributes_Sielo_koffiedorp0[] = INCBIN_U16("data/tilesets/sielo/koffiedorp/metatile_attributes0.bin");

static const u32 sTiles_Sielo_koffiedorp1[] = INCGFX_U32("data/tilesets/sielo/koffiedorp/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_koffiedorp1[] = INCBIN_U16("data/tilesets/sielo/koffiedorp/metatiles1.bin");
static const u16 sAttributes_Sielo_koffiedorp1[] = INCBIN_U16("data/tilesets/sielo/koffiedorp/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_koffiedorp[] = INCBIN_U16("data/tilesets/sielo/koffiedorp/palettes.bin");
const struct Tileset gTileset_Sielo_koffiedorp0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_koffiedorp0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_koffiedorp,
    .metatiles = sMetatiles_Sielo_koffiedorp0,
    .metatileAttributes = sAttributes_Sielo_koffiedorp0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_koffiedorp1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_koffiedorp1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_koffiedorp,
    .metatiles = sMetatiles_Sielo_koffiedorp1,
    .metatileAttributes = sAttributes_Sielo_koffiedorp1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_rivierdorp0[] = INCGFX_U32("data/tilesets/sielo/rivierdorp/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_rivierdorp0[] = INCBIN_U16("data/tilesets/sielo/rivierdorp/metatiles0.bin");
static const u16 sAttributes_Sielo_rivierdorp0[] = INCBIN_U16("data/tilesets/sielo/rivierdorp/metatile_attributes0.bin");

static const u32 sTiles_Sielo_rivierdorp1[] = INCGFX_U32("data/tilesets/sielo/rivierdorp/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_rivierdorp1[] = INCBIN_U16("data/tilesets/sielo/rivierdorp/metatiles1.bin");
static const u16 sAttributes_Sielo_rivierdorp1[] = INCBIN_U16("data/tilesets/sielo/rivierdorp/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_rivierdorp[] = INCBIN_U16("data/tilesets/sielo/rivierdorp/palettes.bin");
const struct Tileset gTileset_Sielo_rivierdorp0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_rivierdorp0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_rivierdorp,
    .metatiles = sMetatiles_Sielo_rivierdorp0,
    .metatileAttributes = sAttributes_Sielo_rivierdorp0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_rivierdorp1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_rivierdorp1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_rivierdorp,
    .metatiles = sMetatiles_Sielo_rivierdorp1,
    .metatileAttributes = sAttributes_Sielo_rivierdorp1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_vissersdorp0[] = INCGFX_U32("data/tilesets/sielo/vissersdorp/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_vissersdorp0[] = INCBIN_U16("data/tilesets/sielo/vissersdorp/metatiles0.bin");
static const u16 sAttributes_Sielo_vissersdorp0[] = INCBIN_U16("data/tilesets/sielo/vissersdorp/metatile_attributes0.bin");

static const u32 sTiles_Sielo_vissersdorp1[] = INCGFX_U32("data/tilesets/sielo/vissersdorp/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_vissersdorp1[] = INCBIN_U16("data/tilesets/sielo/vissersdorp/metatiles1.bin");
static const u16 sAttributes_Sielo_vissersdorp1[] = INCBIN_U16("data/tilesets/sielo/vissersdorp/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_vissersdorp[] = INCBIN_U16("data/tilesets/sielo/vissersdorp/palettes.bin");
const struct Tileset gTileset_Sielo_vissersdorp0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_vissersdorp0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_vissersdorp,
    .metatiles = sMetatiles_Sielo_vissersdorp0,
    .metatileAttributes = sAttributes_Sielo_vissersdorp0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_vissersdorp1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_vissersdorp1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_vissersdorp,
    .metatiles = sMetatiles_Sielo_vissersdorp1,
    .metatileAttributes = sAttributes_Sielo_vissersdorp1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_kruinwoud0[] = INCGFX_U32("data/tilesets/sielo/kruinwoud/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kruinwoud0[] = INCBIN_U16("data/tilesets/sielo/kruinwoud/metatiles0.bin");
static const u16 sAttributes_Sielo_kruinwoud0[] = INCBIN_U16("data/tilesets/sielo/kruinwoud/metatile_attributes0.bin");

static const u32 sTiles_Sielo_kruinwoud1[] = INCGFX_U32("data/tilesets/sielo/kruinwoud/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kruinwoud1[] = INCBIN_U16("data/tilesets/sielo/kruinwoud/metatiles1.bin");
static const u16 sAttributes_Sielo_kruinwoud1[] = INCBIN_U16("data/tilesets/sielo/kruinwoud/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_kruinwoud[] = INCBIN_U16("data/tilesets/sielo/kruinwoud/palettes.bin");
const struct Tileset gTileset_Sielo_kruinwoud0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_kruinwoud0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kruinwoud,
    .metatiles = sMetatiles_Sielo_kruinwoud0,
    .metatileAttributes = sAttributes_Sielo_kruinwoud0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_kruinwoud1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_kruinwoud1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kruinwoud,
    .metatiles = sMetatiles_Sielo_kruinwoud1,
    .metatileAttributes = sAttributes_Sielo_kruinwoud1,
    .callback = InitTilesetAnim_Levend_kruinwoud,
};

static const u32 sTiles_Sielo_kruinen0[] = INCGFX_U32("data/tilesets/sielo/kruinen/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kruinen0[] = INCBIN_U16("data/tilesets/sielo/kruinen/metatiles0.bin");
static const u16 sAttributes_Sielo_kruinen0[] = INCBIN_U16("data/tilesets/sielo/kruinen/metatile_attributes0.bin");

static const u32 sTiles_Sielo_kruinen1[] = INCGFX_U32("data/tilesets/sielo/kruinen/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_kruinen1[] = INCBIN_U16("data/tilesets/sielo/kruinen/metatiles1.bin");
static const u16 sAttributes_Sielo_kruinen1[] = INCBIN_U16("data/tilesets/sielo/kruinen/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_kruinen[] = INCBIN_U16("data/tilesets/sielo/kruinen/palettes.bin");
const struct Tileset gTileset_Sielo_kruinen0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_kruinen0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kruinen,
    .metatiles = sMetatiles_Sielo_kruinen0,
    .metatileAttributes = sAttributes_Sielo_kruinen0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_kruinen1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_kruinen1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_kruinen,
    .metatiles = sMetatiles_Sielo_kruinen1,
    .metatileAttributes = sAttributes_Sielo_kruinen1,
    .callback = InitTilesetAnim_Levend_kruinen,
};

static const u32 sTiles_Sielo_diepejungle0[] = INCGFX_U32("data/tilesets/sielo/diepejungle/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_diepejungle0[] = INCBIN_U16("data/tilesets/sielo/diepejungle/metatiles0.bin");
static const u16 sAttributes_Sielo_diepejungle0[] = INCBIN_U16("data/tilesets/sielo/diepejungle/metatile_attributes0.bin");

static const u32 sTiles_Sielo_diepejungle1[] = INCGFX_U32("data/tilesets/sielo/diepejungle/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_diepejungle1[] = INCBIN_U16("data/tilesets/sielo/diepejungle/metatiles1.bin");
static const u16 sAttributes_Sielo_diepejungle1[] = INCBIN_U16("data/tilesets/sielo/diepejungle/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_diepejungle[] = INCBIN_U16("data/tilesets/sielo/diepejungle/palettes.bin");
const struct Tileset gTileset_Sielo_diepejungle0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_diepejungle0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_diepejungle,
    .metatiles = sMetatiles_Sielo_diepejungle0,
    .metatileAttributes = sAttributes_Sielo_diepejungle0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_diepejungle1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_diepejungle1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_diepejungle,
    .metatiles = sMetatiles_Sielo_diepejungle1,
    .metatileAttributes = sAttributes_Sielo_diepejungle1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_jungleafdaling0[] = INCGFX_U32("data/tilesets/sielo/jungleafdaling/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_jungleafdaling0[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling/metatiles0.bin");
static const u16 sAttributes_Sielo_jungleafdaling0[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling/metatile_attributes0.bin");

static const u32 sTiles_Sielo_jungleafdaling1[] = INCGFX_U32("data/tilesets/sielo/jungleafdaling/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_jungleafdaling1[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling/metatiles1.bin");
static const u16 sAttributes_Sielo_jungleafdaling1[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_jungleafdaling[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling/palettes.bin");
const struct Tileset gTileset_Sielo_jungleafdaling0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_jungleafdaling0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_jungleafdaling,
    .metatiles = sMetatiles_Sielo_jungleafdaling0,
    .metatileAttributes = sAttributes_Sielo_jungleafdaling0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_jungleafdaling1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_jungleafdaling1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_jungleafdaling,
    .metatiles = sMetatiles_Sielo_jungleafdaling1,
    .metatileAttributes = sAttributes_Sielo_jungleafdaling1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_jungleafdaling20[] = INCGFX_U32("data/tilesets/sielo/jungleafdaling2/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_jungleafdaling20[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling2/metatiles0.bin");
static const u16 sAttributes_Sielo_jungleafdaling20[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling2/metatile_attributes0.bin");

static const u32 sTiles_Sielo_jungleafdaling21[] = INCGFX_U32("data/tilesets/sielo/jungleafdaling2/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_jungleafdaling21[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling2/metatiles1.bin");
static const u16 sAttributes_Sielo_jungleafdaling21[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling2/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_jungleafdaling2[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling2/palettes.bin");
const struct Tileset gTileset_Sielo_jungleafdaling20 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_jungleafdaling20,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_jungleafdaling2,
    .metatiles = sMetatiles_Sielo_jungleafdaling20,
    .metatileAttributes = sAttributes_Sielo_jungleafdaling20,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_jungleafdaling21 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_jungleafdaling21,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_jungleafdaling2,
    .metatiles = sMetatiles_Sielo_jungleafdaling21,
    .metatileAttributes = sAttributes_Sielo_jungleafdaling21,
    .callback = NULL,
};

static const u32 sTiles_Sielo_jungleafdaling30[] = INCGFX_U32("data/tilesets/sielo/jungleafdaling3/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_jungleafdaling30[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling3/metatiles0.bin");
static const u16 sAttributes_Sielo_jungleafdaling30[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling3/metatile_attributes0.bin");

static const u32 sTiles_Sielo_jungleafdaling31[] = INCGFX_U32("data/tilesets/sielo/jungleafdaling3/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_jungleafdaling31[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling3/metatiles1.bin");
static const u16 sAttributes_Sielo_jungleafdaling31[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling3/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_jungleafdaling3[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling3/palettes.bin");
const struct Tileset gTileset_Sielo_jungleafdaling30 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_jungleafdaling30,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_jungleafdaling3,
    .metatiles = sMetatiles_Sielo_jungleafdaling30,
    .metatileAttributes = sAttributes_Sielo_jungleafdaling30,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_jungleafdaling31 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_jungleafdaling31,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_jungleafdaling3,
    .metatiles = sMetatiles_Sielo_jungleafdaling31,
    .metatileAttributes = sAttributes_Sielo_jungleafdaling31,
    .callback = NULL,
};

static const u32 sTiles_Sielo_jungleafdaling40[] = INCGFX_U32("data/tilesets/sielo/jungleafdaling4/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_jungleafdaling40[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling4/metatiles0.bin");
static const u16 sAttributes_Sielo_jungleafdaling40[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling4/metatile_attributes0.bin");

static const u32 sTiles_Sielo_jungleafdaling41[] = INCGFX_U32("data/tilesets/sielo/jungleafdaling4/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_jungleafdaling41[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling4/metatiles1.bin");
static const u16 sAttributes_Sielo_jungleafdaling41[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling4/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_jungleafdaling4[] = INCBIN_U16("data/tilesets/sielo/jungleafdaling4/palettes.bin");
const struct Tileset gTileset_Sielo_jungleafdaling40 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_jungleafdaling40,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_jungleafdaling4,
    .metatiles = sMetatiles_Sielo_jungleafdaling40,
    .metatileAttributes = sAttributes_Sielo_jungleafdaling40,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_jungleafdaling41 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_jungleafdaling41,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_jungleafdaling4,
    .metatiles = sMetatiles_Sielo_jungleafdaling41,
    .metatileAttributes = sAttributes_Sielo_jungleafdaling41,
    .callback = NULL,
};

static const u32 sTiles_Sielo_zwammenrijk0[] = INCGFX_U32("data/tilesets/sielo/zwammenrijk/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_zwammenrijk0[] = INCBIN_U16("data/tilesets/sielo/zwammenrijk/metatiles0.bin");
static const u16 sAttributes_Sielo_zwammenrijk0[] = INCBIN_U16("data/tilesets/sielo/zwammenrijk/metatile_attributes0.bin");

static const u32 sTiles_Sielo_zwammenrijk1[] = INCGFX_U32("data/tilesets/sielo/zwammenrijk/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_zwammenrijk1[] = INCBIN_U16("data/tilesets/sielo/zwammenrijk/metatiles1.bin");
static const u16 sAttributes_Sielo_zwammenrijk1[] = INCBIN_U16("data/tilesets/sielo/zwammenrijk/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_zwammenrijk[] = INCBIN_U16("data/tilesets/sielo/zwammenrijk/palettes.bin");
const struct Tileset gTileset_Sielo_zwammenrijk0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_zwammenrijk0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_zwammenrijk,
    .metatiles = sMetatiles_Sielo_zwammenrijk0,
    .metatileAttributes = sAttributes_Sielo_zwammenrijk0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_zwammenrijk1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_zwammenrijk1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_zwammenrijk,
    .metatiles = sMetatiles_Sielo_zwammenrijk1,
    .metatileAttributes = sAttributes_Sielo_zwammenrijk1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_zeeroute0[] = INCGFX_U32("data/tilesets/sielo/zeeroute/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_zeeroute0[] = INCBIN_U16("data/tilesets/sielo/zeeroute/metatiles0.bin");
static const u16 sAttributes_Sielo_zeeroute0[] = INCBIN_U16("data/tilesets/sielo/zeeroute/metatile_attributes0.bin");

static const u32 sTiles_Sielo_zeeroute1[] = INCGFX_U32("data/tilesets/sielo/zeeroute/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_zeeroute1[] = INCBIN_U16("data/tilesets/sielo/zeeroute/metatiles1.bin");
static const u16 sAttributes_Sielo_zeeroute1[] = INCBIN_U16("data/tilesets/sielo/zeeroute/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_zeeroute[] = INCBIN_U16("data/tilesets/sielo/zeeroute/palettes.bin");
const struct Tileset gTileset_Sielo_zeeroute0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_zeeroute0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_zeeroute,
    .metatiles = sMetatiles_Sielo_zeeroute0,
    .metatileAttributes = sAttributes_Sielo_zeeroute0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_zeeroute1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_zeeroute1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_zeeroute,
    .metatiles = sMetatiles_Sielo_zeeroute1,
    .metatileAttributes = sAttributes_Sielo_zeeroute1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_onderwater0[] = INCGFX_U32("data/tilesets/sielo/onderwater/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_onderwater0[] = INCBIN_U16("data/tilesets/sielo/onderwater/metatiles0.bin");
static const u16 sAttributes_Sielo_onderwater0[] = INCBIN_U16("data/tilesets/sielo/onderwater/metatile_attributes0.bin");

static const u32 sTiles_Sielo_onderwater1[] = INCGFX_U32("data/tilesets/sielo/onderwater/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_onderwater1[] = INCBIN_U16("data/tilesets/sielo/onderwater/metatiles1.bin");
static const u16 sAttributes_Sielo_onderwater1[] = INCBIN_U16("data/tilesets/sielo/onderwater/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_onderwater[] = INCBIN_U16("data/tilesets/sielo/onderwater/palettes.bin");
const struct Tileset gTileset_Sielo_onderwater0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_onderwater0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_onderwater,
    .metatiles = sMetatiles_Sielo_onderwater0,
    .metatileAttributes = sAttributes_Sielo_onderwater0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_onderwater1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_onderwater1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_onderwater,
    .metatiles = sMetatiles_Sielo_onderwater1,
    .metatileAttributes = sAttributes_Sielo_onderwater1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_ruimte0[] = INCGFX_U32("data/tilesets/sielo/ruimte/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_ruimte0[] = INCBIN_U16("data/tilesets/sielo/ruimte/metatiles0.bin");
static const u16 sAttributes_Sielo_ruimte0[] = INCBIN_U16("data/tilesets/sielo/ruimte/metatile_attributes0.bin");

static const u32 sTiles_Sielo_ruimte1[] = INCGFX_U32("data/tilesets/sielo/ruimte/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_ruimte1[] = INCBIN_U16("data/tilesets/sielo/ruimte/metatiles1.bin");
static const u16 sAttributes_Sielo_ruimte1[] = INCBIN_U16("data/tilesets/sielo/ruimte/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_ruimte[] = INCBIN_U16("data/tilesets/sielo/ruimte/palettes.bin");
const struct Tileset gTileset_Sielo_ruimte0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_ruimte0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_ruimte,
    .metatiles = sMetatiles_Sielo_ruimte0,
    .metatileAttributes = sAttributes_Sielo_ruimte0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_ruimte1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_ruimte1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_ruimte,
    .metatiles = sMetatiles_Sielo_ruimte1,
    .metatileAttributes = sAttributes_Sielo_ruimte1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_donderwolken0[] = INCGFX_U32("data/tilesets/sielo/donderwolken/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_donderwolken0[] = INCBIN_U16("data/tilesets/sielo/donderwolken/metatiles0.bin");
static const u16 sAttributes_Sielo_donderwolken0[] = INCBIN_U16("data/tilesets/sielo/donderwolken/metatile_attributes0.bin");

static const u32 sTiles_Sielo_donderwolken1[] = INCGFX_U32("data/tilesets/sielo/donderwolken/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_donderwolken1[] = INCBIN_U16("data/tilesets/sielo/donderwolken/metatiles1.bin");
static const u16 sAttributes_Sielo_donderwolken1[] = INCBIN_U16("data/tilesets/sielo/donderwolken/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_donderwolken[] = INCBIN_U16("data/tilesets/sielo/donderwolken/palettes.bin");
const struct Tileset gTileset_Sielo_donderwolken0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_donderwolken0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_donderwolken,
    .metatiles = sMetatiles_Sielo_donderwolken0,
    .metatileAttributes = sAttributes_Sielo_donderwolken0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_donderwolken1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_donderwolken1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_donderwolken,
    .metatiles = sMetatiles_Sielo_donderwolken1,
    .metatileAttributes = sAttributes_Sielo_donderwolken1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_wolkholte0[] = INCGFX_U32("data/tilesets/sielo/wolkholte/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_wolkholte0[] = INCBIN_U16("data/tilesets/sielo/wolkholte/metatiles0.bin");
static const u16 sAttributes_Sielo_wolkholte0[] = INCBIN_U16("data/tilesets/sielo/wolkholte/metatile_attributes0.bin");

static const u32 sTiles_Sielo_wolkholte1[] = INCGFX_U32("data/tilesets/sielo/wolkholte/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_wolkholte1[] = INCBIN_U16("data/tilesets/sielo/wolkholte/metatiles1.bin");
static const u16 sAttributes_Sielo_wolkholte1[] = INCBIN_U16("data/tilesets/sielo/wolkholte/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_wolkholte[] = INCBIN_U16("data/tilesets/sielo/wolkholte/palettes.bin");
const struct Tileset gTileset_Sielo_wolkholte0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_wolkholte0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_wolkholte,
    .metatiles = sMetatiles_Sielo_wolkholte0,
    .metatileAttributes = sAttributes_Sielo_wolkholte0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_wolkholte1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_wolkholte1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_wolkholte,
    .metatiles = sMetatiles_Sielo_wolkholte1,
    .metatileAttributes = sAttributes_Sielo_wolkholte1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_gym_zandloper0[] = INCGFX_U32("data/tilesets/sielo/gym_zandloper/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_zandloper0[] = INCBIN_U16("data/tilesets/sielo/gym_zandloper/metatiles0.bin");
static const u16 sAttributes_Sielo_gym_zandloper0[] = INCBIN_U16("data/tilesets/sielo/gym_zandloper/metatile_attributes0.bin");

static const u32 sTiles_Sielo_gym_zandloper1[] = INCGFX_U32("data/tilesets/sielo/gym_zandloper/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_zandloper1[] = INCBIN_U16("data/tilesets/sielo/gym_zandloper/metatiles1.bin");
static const u16 sAttributes_Sielo_gym_zandloper1[] = INCBIN_U16("data/tilesets/sielo/gym_zandloper/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_gym_zandloper[] = INCBIN_U16("data/tilesets/sielo/gym_zandloper/palettes.bin");
const struct Tileset gTileset_Sielo_gym_zandloper0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_gym_zandloper0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_zandloper,
    .metatiles = sMetatiles_Sielo_gym_zandloper0,
    .metatileAttributes = sAttributes_Sielo_gym_zandloper0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_gym_zandloper1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_gym_zandloper1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_zandloper,
    .metatiles = sMetatiles_Sielo_gym_zandloper1,
    .metatileAttributes = sAttributes_Sielo_gym_zandloper1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_gym_stoet0[] = INCGFX_U32("data/tilesets/sielo/gym_stoet/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_stoet0[] = INCBIN_U16("data/tilesets/sielo/gym_stoet/metatiles0.bin");
static const u16 sAttributes_Sielo_gym_stoet0[] = INCBIN_U16("data/tilesets/sielo/gym_stoet/metatile_attributes0.bin");

static const u32 sTiles_Sielo_gym_stoet1[] = INCGFX_U32("data/tilesets/sielo/gym_stoet/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_stoet1[] = INCBIN_U16("data/tilesets/sielo/gym_stoet/metatiles1.bin");
static const u16 sAttributes_Sielo_gym_stoet1[] = INCBIN_U16("data/tilesets/sielo/gym_stoet/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_gym_stoet[] = INCBIN_U16("data/tilesets/sielo/gym_stoet/palettes.bin");
const struct Tileset gTileset_Sielo_gym_stoet0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_gym_stoet0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_stoet,
    .metatiles = sMetatiles_Sielo_gym_stoet0,
    .metatileAttributes = sAttributes_Sielo_gym_stoet0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_gym_stoet1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_gym_stoet1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_stoet,
    .metatiles = sMetatiles_Sielo_gym_stoet1,
    .metatileAttributes = sAttributes_Sielo_gym_stoet1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_gym_lont0[] = INCGFX_U32("data/tilesets/sielo/gym_lont/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_lont0[] = INCBIN_U16("data/tilesets/sielo/gym_lont/metatiles0.bin");
static const u16 sAttributes_Sielo_gym_lont0[] = INCBIN_U16("data/tilesets/sielo/gym_lont/metatile_attributes0.bin");

static const u32 sTiles_Sielo_gym_lont1[] = INCGFX_U32("data/tilesets/sielo/gym_lont/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_lont1[] = INCBIN_U16("data/tilesets/sielo/gym_lont/metatiles1.bin");
static const u16 sAttributes_Sielo_gym_lont1[] = INCBIN_U16("data/tilesets/sielo/gym_lont/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_gym_lont[] = INCBIN_U16("data/tilesets/sielo/gym_lont/palettes.bin");
const struct Tileset gTileset_Sielo_gym_lont0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_gym_lont0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_lont,
    .metatiles = sMetatiles_Sielo_gym_lont0,
    .metatileAttributes = sAttributes_Sielo_gym_lont0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_gym_lont1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_gym_lont1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_lont,
    .metatiles = sMetatiles_Sielo_gym_lont1,
    .metatileAttributes = sAttributes_Sielo_gym_lont1,
    .callback = InitTilesetAnim_Levend_gym_lont,
};

static const u32 sTiles_Sielo_gym_ontdooiers0[] = INCGFX_U32("data/tilesets/sielo/gym_ontdooiers/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_ontdooiers0[] = INCBIN_U16("data/tilesets/sielo/gym_ontdooiers/metatiles0.bin");
static const u16 sAttributes_Sielo_gym_ontdooiers0[] = INCBIN_U16("data/tilesets/sielo/gym_ontdooiers/metatile_attributes0.bin");

static const u32 sTiles_Sielo_gym_ontdooiers1[] = INCGFX_U32("data/tilesets/sielo/gym_ontdooiers/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_ontdooiers1[] = INCBIN_U16("data/tilesets/sielo/gym_ontdooiers/metatiles1.bin");
static const u16 sAttributes_Sielo_gym_ontdooiers1[] = INCBIN_U16("data/tilesets/sielo/gym_ontdooiers/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_gym_ontdooiers[] = INCBIN_U16("data/tilesets/sielo/gym_ontdooiers/palettes.bin");
const struct Tileset gTileset_Sielo_gym_ontdooiers0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_gym_ontdooiers0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_ontdooiers,
    .metatiles = sMetatiles_Sielo_gym_ontdooiers0,
    .metatileAttributes = sAttributes_Sielo_gym_ontdooiers0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_gym_ontdooiers1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_gym_ontdooiers1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_ontdooiers,
    .metatiles = sMetatiles_Sielo_gym_ontdooiers1,
    .metatileAttributes = sAttributes_Sielo_gym_ontdooiers1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_gym_dakraam0[] = INCGFX_U32("data/tilesets/sielo/gym_dakraam/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_dakraam0[] = INCBIN_U16("data/tilesets/sielo/gym_dakraam/metatiles0.bin");
static const u16 sAttributes_Sielo_gym_dakraam0[] = INCBIN_U16("data/tilesets/sielo/gym_dakraam/metatile_attributes0.bin");

static const u32 sTiles_Sielo_gym_dakraam1[] = INCGFX_U32("data/tilesets/sielo/gym_dakraam/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_dakraam1[] = INCBIN_U16("data/tilesets/sielo/gym_dakraam/metatiles1.bin");
static const u16 sAttributes_Sielo_gym_dakraam1[] = INCBIN_U16("data/tilesets/sielo/gym_dakraam/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_gym_dakraam[] = INCBIN_U16("data/tilesets/sielo/gym_dakraam/palettes.bin");
const struct Tileset gTileset_Sielo_gym_dakraam0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_gym_dakraam0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_dakraam,
    .metatiles = sMetatiles_Sielo_gym_dakraam0,
    .metatileAttributes = sAttributes_Sielo_gym_dakraam0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_gym_dakraam1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_gym_dakraam1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_dakraam,
    .metatiles = sMetatiles_Sielo_gym_dakraam1,
    .metatileAttributes = sAttributes_Sielo_gym_dakraam1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_gym_planeten0[] = INCGFX_U32("data/tilesets/sielo/gym_planeten/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_planeten0[] = INCBIN_U16("data/tilesets/sielo/gym_planeten/metatiles0.bin");
static const u16 sAttributes_Sielo_gym_planeten0[] = INCBIN_U16("data/tilesets/sielo/gym_planeten/metatile_attributes0.bin");

static const u32 sTiles_Sielo_gym_planeten1[] = INCGFX_U32("data/tilesets/sielo/gym_planeten/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_planeten1[] = INCBIN_U16("data/tilesets/sielo/gym_planeten/metatiles1.bin");
static const u16 sAttributes_Sielo_gym_planeten1[] = INCBIN_U16("data/tilesets/sielo/gym_planeten/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_gym_planeten[] = INCBIN_U16("data/tilesets/sielo/gym_planeten/palettes.bin");
const struct Tileset gTileset_Sielo_gym_planeten0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_gym_planeten0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_planeten,
    .metatiles = sMetatiles_Sielo_gym_planeten0,
    .metatileAttributes = sAttributes_Sielo_gym_planeten0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_gym_planeten1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_gym_planeten1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_planeten,
    .metatiles = sMetatiles_Sielo_gym_planeten1,
    .metatileAttributes = sAttributes_Sielo_gym_planeten1,
    .callback = NULL,
};

static const u32 sTiles_Sielo_gym_veelvraat0[] = INCGFX_U32("data/tilesets/sielo/gym_veelvraat/tiles0.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_veelvraat0[] = INCBIN_U16("data/tilesets/sielo/gym_veelvraat/metatiles0.bin");
static const u16 sAttributes_Sielo_gym_veelvraat0[] = INCBIN_U16("data/tilesets/sielo/gym_veelvraat/metatile_attributes0.bin");

static const u32 sTiles_Sielo_gym_veelvraat1[] = INCGFX_U32("data/tilesets/sielo/gym_veelvraat/tiles1.png", ".4bpp.fastSmol");
static const u16 sMetatiles_Sielo_gym_veelvraat1[] = INCBIN_U16("data/tilesets/sielo/gym_veelvraat/metatiles1.bin");
static const u16 sAttributes_Sielo_gym_veelvraat1[] = INCBIN_U16("data/tilesets/sielo/gym_veelvraat/metatile_attributes1.bin");
static const u16 ALIGNED(4) sPalettes_Sielo_gym_veelvraat[] = INCBIN_U16("data/tilesets/sielo/gym_veelvraat/palettes.bin");
const struct Tileset gTileset_Sielo_gym_veelvraat0 = {
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = sTiles_Sielo_gym_veelvraat0,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_veelvraat,
    .metatiles = sMetatiles_Sielo_gym_veelvraat0,
    .metatileAttributes = sAttributes_Sielo_gym_veelvraat0,
    .callback = NULL,
};
const struct Tileset gTileset_Sielo_gym_veelvraat1 = {
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = sTiles_Sielo_gym_veelvraat1,
    .palettes = (const u16 (*)[16])sPalettes_Sielo_gym_veelvraat,
    .metatiles = sMetatiles_Sielo_gym_veelvraat1,
    .metatileAttributes = sAttributes_Sielo_gym_veelvraat1,
    .callback = NULL,
};
