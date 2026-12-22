// Gemaakt door tools/grounded/pc_scherm.py; de scenes staan in tools/grounded/pc_wallpapers.py
struct FuBoxWallpaper
{
    u16 palettes[2][16];
    const u32 *tiles;
    const u32 *tilemap;
};

static const u32 sFuBoxTiles_Forest[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/forest.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Forest[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/forest.bin", ".smolTM");
static const u32 sFuBoxTiles_City[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/city.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_City[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/city.bin", ".smolTM");
static const u32 sFuBoxTiles_Desert[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/desert.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Desert[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/desert.bin", ".smolTM");
static const u32 sFuBoxTiles_Savanna[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/savanna.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Savanna[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/savanna.bin", ".smolTM");
static const u32 sFuBoxTiles_Crag[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/crag.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Crag[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/crag.bin", ".smolTM");
static const u32 sFuBoxTiles_Volcano[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/volcano.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Volcano[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/volcano.bin", ".smolTM");
static const u32 sFuBoxTiles_Snow[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/snow.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Snow[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/snow.bin", ".smolTM");
static const u32 sFuBoxTiles_Cave[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/cave.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Cave[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/cave.bin", ".smolTM");
static const u32 sFuBoxTiles_Beach[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/beach.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Beach[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/beach.bin", ".smolTM");
static const u32 sFuBoxTiles_Seafloor[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/seafloor.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Seafloor[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/seafloor.bin", ".smolTM");
static const u32 sFuBoxTiles_River[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/river.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_River[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/river.bin", ".smolTM");
static const u32 sFuBoxTiles_Sky[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/sky.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Sky[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/sky.bin", ".smolTM");
static const u32 sFuBoxTiles_PolkaDot[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/polkadot.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_PolkaDot[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/polkadot.bin", ".smolTM");
static const u32 sFuBoxTiles_Pokecenter[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/pokecenter.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Pokecenter[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/pokecenter.bin", ".smolTM");
static const u32 sFuBoxTiles_Machine[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/machine.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Machine[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/machine.bin", ".smolTM");
static const u32 sFuBoxTiles_Plain[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/plain.png", ".4bpp.smol");
static const u32 sFuBoxTilemap_Plain[] = INCGFX_U32("graphics/pokemon_storage/fu/wallpapers/plain.bin", ".smolTM");

static const struct FuBoxWallpaper sFuBoxWallpapers[] =
{
    [WALLPAPER_FOREST] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(7, 18, 11), RGB(5, 15, 9), RGB(16, 23, 19)}, {RGB(0, 0, 0), RGB(3, 5, 9), RGB(4, 9, 11), RGB(6, 14, 13), RGB(9, 19, 14), RGB(5, 13, 10), RGB(2, 7, 7), RGB(30, 30, 21), RGB(2, 3, 6), RGB(2, 6, 7), RGB(4, 9, 9), RGB(6, 12, 9), RGB(3, 8, 7), RGB(1, 4, 5), RGB(20, 20, 14)}},
        .tiles = sFuBoxTiles_Forest,
        .tilemap = sFuBoxTilemap_Forest,
    },
    [WALLPAPER_CITY] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(12, 11, 20), RGB(10, 9, 17), RGB(19, 19, 24)}, {RGB(0, 0, 0), RGB(3, 3, 9), RGB(8, 6, 14), RGB(17, 10, 17), RGB(7, 7, 14), RGB(3, 4, 8), RGB(31, 23, 11), RGB(31, 30, 23), RGB(2, 2, 6), RGB(5, 4, 9), RGB(11, 6, 11), RGB(4, 4, 9), RGB(2, 2, 5), RGB(20, 15, 7), RGB(21, 20, 15)}},
        .tiles = sFuBoxTiles_City,
        .tilemap = sFuBoxTilemap_City,
    },
    [WALLPAPER_DESERT] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(26, 17, 9), RGB(22, 14, 7), RGB(28, 22, 18)}, {RGB(0, 0, 0), RGB(11, 5, 11), RGB(21, 9, 11), RGB(28, 15, 10), RGB(30, 22, 12), RGB(25, 15, 9), RGB(18, 10, 9), RGB(31, 30, 22), RGB(7, 3, 7), RGB(14, 6, 7), RGB(18, 10, 7), RGB(20, 14, 8), RGB(16, 10, 6), RGB(12, 6, 6), RGB(21, 20, 15)}},
        .tiles = sFuBoxTiles_Desert,
        .tilemap = sFuBoxTilemap_Desert,
    },
    [WALLPAPER_SAVANNA] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(27, 15, 7), RGB(22, 12, 5), RGB(28, 21, 16)}, {RGB(0, 0, 0), RGB(9, 6, 12), RGB(21, 9, 10), RGB(29, 16, 8), RGB(31, 23, 10), RGB(17, 12, 5), RGB(7, 5, 6), RGB(31, 29, 18), RGB(6, 4, 8), RGB(14, 6, 7), RGB(19, 10, 5), RGB(20, 15, 7), RGB(11, 8, 3), RGB(4, 3, 4), RGB(21, 19, 12)}},
        .tiles = sFuBoxTiles_Savanna,
        .tilemap = sFuBoxTilemap_Savanna,
    },
    [WALLPAPER_CRAG] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(18, 14, 13), RGB(15, 11, 11), RGB(23, 21, 20)}, {RGB(0, 0, 0), RGB(9, 11, 16), RGB(14, 16, 19), RGB(21, 21, 21), RGB(15, 14, 16), RGB(19, 15, 13), RGB(10, 8, 10), RGB(29, 27, 24), RGB(6, 7, 11), RGB(9, 10, 13), RGB(14, 14, 14), RGB(10, 9, 11), RGB(12, 10, 9), RGB(6, 5, 7), RGB(19, 18, 16)}},
        .tiles = sFuBoxTiles_Crag,
        .tilemap = sFuBoxTilemap_Crag,
    },
    [WALLPAPER_VOLCANO] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(26, 9, 6), RGB(22, 7, 5), RGB(28, 18, 16)}, {RGB(0, 0, 0), RGB(6, 3, 6), RGB(13, 4, 7), RGB(22, 7, 6), RGB(10, 6, 8), RGB(5, 3, 5), RGB(30, 12, 5), RGB(31, 26, 11), RGB(4, 2, 4), RGB(8, 2, 5), RGB(14, 4, 4), RGB(6, 4, 5), RGB(3, 2, 3), RGB(20, 8, 3), RGB(21, 17, 7)}},
        .tiles = sFuBoxTiles_Volcano,
        .tilemap = sFuBoxTilemap_Volcano,
    },
    [WALLPAPER_SNOW] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(11, 18, 25), RGB(9, 15, 21), RGB(19, 23, 27)}, {RGB(0, 0, 0), RGB(4, 7, 14), RGB(8, 13, 20), RGB(16, 21, 26), RGB(11, 15, 22), RGB(5, 8, 13), RGB(23, 26, 29), RGB(30, 31, 31), RGB(2, 4, 9), RGB(5, 8, 13), RGB(10, 14, 17), RGB(7, 10, 15), RGB(3, 5, 9), RGB(15, 17, 19), RGB(20, 20, 21)}},
        .tiles = sFuBoxTiles_Snow,
        .tilemap = sFuBoxTilemap_Snow,
    },
    [WALLPAPER_CAVE] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(15, 11, 21), RGB(12, 9, 17), RGB(21, 19, 25)}, {RGB(0, 0, 0), RGB(4, 3, 7), RGB(7, 5, 11), RGB(11, 8, 17), RGB(17, 12, 23), RGB(5, 4, 9), RGB(13, 26, 27), RGB(28, 26, 31), RGB(2, 2, 5), RGB(4, 3, 7), RGB(7, 5, 11), RGB(11, 8, 15), RGB(3, 2, 6), RGB(8, 17, 18), RGB(18, 17, 20)}},
        .tiles = sFuBoxTiles_Cave,
        .tilemap = sFuBoxTilemap_Cave,
    },
    [WALLPAPER_BEACH] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(5, 19, 21), RGB(4, 16, 17), RGB(15, 24, 25)}, {RGB(0, 0, 0), RGB(5, 9, 17), RGB(9, 18, 24), RGB(15, 26, 26), RGB(5, 19, 21), RGB(23, 16, 11), RGB(29, 24, 16), RGB(31, 31, 27), RGB(3, 6, 11), RGB(6, 12, 16), RGB(10, 17, 17), RGB(3, 12, 14), RGB(15, 10, 7), RGB(19, 16, 11), RGB(21, 20, 18)}},
        .tiles = sFuBoxTiles_Beach,
        .tilemap = sFuBoxTilemap_Beach,
    },
    [WALLPAPER_SEAFLOOR] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(5, 12, 22), RGB(4, 10, 18), RGB(15, 19, 25)}, {RGB(0, 0, 0), RGB(2, 5, 12), RGB(4, 10, 19), RGB(8, 17, 25), RGB(3, 8, 13), RGB(5, 6, 10), RGB(29, 14, 15), RGB(23, 29, 31), RGB(1, 3, 8), RGB(2, 6, 13), RGB(5, 11, 17), RGB(2, 5, 9), RGB(3, 4, 7), RGB(19, 9, 10), RGB(15, 19, 20)}},
        .tiles = sFuBoxTiles_Seafloor,
        .tilemap = sFuBoxTilemap_Seafloor,
    },
    [WALLPAPER_RIVER] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(5, 17, 15), RGB(4, 14, 12), RGB(15, 22, 21)}, {RGB(0, 0, 0), RGB(3, 10, 11), RGB(15, 25, 22), RGB(4, 14, 10), RGB(9, 20, 11), RGB(5, 16, 21), RGB(11, 23, 26), RGB(28, 31, 30), RGB(2, 6, 7), RGB(10, 16, 15), RGB(2, 9, 7), RGB(6, 13, 7), RGB(3, 10, 14), RGB(7, 15, 17), RGB(18, 20, 20)}},
        .tiles = sFuBoxTiles_River,
        .tilemap = sFuBoxTilemap_River,
    },
    [WALLPAPER_SKY] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(10, 17, 27), RGB(8, 14, 22), RGB(18, 22, 28)}, {RGB(0, 0, 0), RGB(5, 9, 21), RGB(8, 14, 26), RGB(13, 20, 29), RGB(19, 25, 30), RGB(21, 24, 29), RGB(27, 29, 31), RGB(31, 31, 31), RGB(3, 6, 14), RGB(5, 9, 17), RGB(8, 13, 19), RGB(12, 16, 20), RGB(14, 16, 19), RGB(18, 19, 20), RGB(21, 21, 21)}},
        .tiles = sFuBoxTiles_Sky,
        .tilemap = sFuBoxTilemap_Sky,
    },
    [WALLPAPER_POLKADOT] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(27, 12, 19), RGB(22, 10, 16), RGB(28, 19, 24)}, {RGB(0, 0, 0), RGB(14, 5, 11), RGB(19, 8, 15), RGB(25, 11, 18), RGB(30, 16, 21), RGB(22, 9, 16), RGB(31, 23, 26), RGB(31, 29, 30), RGB(9, 3, 7), RGB(12, 5, 10), RGB(16, 7, 12), RGB(20, 10, 14), RGB(14, 6, 11), RGB(20, 15, 17), RGB(21, 19, 20)}},
        .tiles = sFuBoxTiles_PolkaDot,
        .tilemap = sFuBoxTilemap_PolkaDot,
    },
    [WALLPAPER_POKECENTER] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(25, 7, 9), RGB(21, 5, 7), RGB(27, 16, 18)}, {RGB(0, 0, 0), RGB(15, 5, 7), RGB(19, 6, 8), RGB(7, 3, 6), RGB(28, 9, 9), RGB(23, 7, 8), RGB(26, 25, 27), RGB(31, 31, 31), RGB(10, 3, 5), RGB(12, 4, 5), RGB(4, 2, 4), RGB(18, 6, 6), RGB(15, 4, 5), RGB(17, 16, 18), RGB(21, 20, 20)}},
        .tiles = sFuBoxTiles_Pokecenter,
        .tilemap = sFuBoxTilemap_Pokecenter,
    },
    [WALLPAPER_MACHINE] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(12, 14, 17), RGB(10, 11, 14), RGB(19, 21, 22)}, {RGB(0, 0, 0), RGB(3, 4, 6), RGB(5, 6, 9), RGB(9, 10, 13), RGB(15, 17, 20), RGB(25, 11, 9), RGB(11, 27, 23), RGB(31, 26, 13), RGB(2, 2, 4), RGB(3, 4, 6), RGB(6, 7, 9), RGB(10, 11, 13), RGB(16, 7, 6), RGB(7, 18, 15), RGB(20, 17, 9)}},
        .tiles = sFuBoxTiles_Machine,
        .tilemap = sFuBoxTilemap_Machine,
    },
    [WALLPAPER_PLAIN] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(8, 9, 13), RGB(6, 7, 11), RGB(17, 18, 20)}, {RGB(0, 0, 0), RGB(4, 5, 8), RGB(5, 6, 10), RGB(9, 10, 14), RGB(9, 10, 14), RGB(9, 10, 14), RGB(9, 10, 14), RGB(9, 10, 14), RGB(3, 4, 6), RGB(4, 4, 7), RGB(6, 6, 9), RGB(6, 6, 9), RGB(6, 6, 9), RGB(6, 6, 9), RGB(6, 6, 9)}},
        .tiles = sFuBoxTiles_Plain,
        .tilemap = sFuBoxTilemap_Plain,
    },
};
