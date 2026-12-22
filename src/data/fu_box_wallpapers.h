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
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(9, 21, 12), RGB(7, 17, 10), RGB(18, 25, 19)}, {RGB(0, 0, 0), RGB(19, 27, 30), RGB(25, 30, 29), RGB(14, 24, 14), RGB(20, 28, 15), RGB(9, 19, 12), RGB(20, 15, 10), RGB(31, 31, 30), RGB(22, 28, 30), RGB(27, 30, 29), RGB(19, 26, 19), RGB(23, 29, 20), RGB(15, 22, 17), RGB(23, 20, 16), RGB(31, 31, 30)}},
        .tiles = sFuBoxTiles_Forest,
        .tilemap = sFuBoxTilemap_Forest,
    },
    [WALLPAPER_CITY] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(12, 19, 26), RGB(10, 16, 22), RGB(19, 24, 28)}, {RGB(0, 0, 0), RGB(17, 25, 30), RGB(22, 28, 31), RGB(28, 30, 30), RGB(21, 25, 27), RGB(30, 22, 19), RGB(15, 21, 26), RGB(31, 31, 29), RGB(21, 27, 30), RGB(24, 29, 31), RGB(29, 30, 30), RGB(24, 27, 28), RGB(30, 24, 22), RGB(20, 24, 27), RGB(31, 31, 29)}},
        .tiles = sFuBoxTiles_City,
        .tilemap = sFuBoxTilemap_City,
    },
    [WALLPAPER_DESERT] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(28, 19, 10), RGB(23, 16, 8), RGB(29, 24, 18)}, {RGB(0, 0, 0), RGB(18, 27, 29), RGB(25, 29, 28), RGB(31, 29, 22), RGB(31, 26, 17), RGB(29, 22, 14), RGB(11, 21, 15), RGB(31, 31, 28), RGB(22, 28, 29), RGB(27, 29, 29), RGB(31, 29, 24), RGB(31, 27, 21), RGB(29, 24, 19), RGB(17, 24, 20), RGB(31, 31, 29)}},
        .tiles = sFuBoxTiles_Desert,
        .tilemap = sFuBoxTilemap_Desert,
    },
    [WALLPAPER_SAVANNA] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(23, 21, 8), RGB(19, 17, 6), RGB(26, 25, 17)}, {RGB(0, 0, 0), RGB(21, 27, 29), RGB(30, 29, 24), RGB(31, 27, 15), RGB(25, 26, 13), RGB(17, 22, 11), RGB(19, 14, 10), RGB(31, 31, 27), RGB(24, 28, 29), RGB(30, 29, 26), RGB(31, 28, 20), RGB(27, 27, 18), RGB(21, 24, 17), RGB(22, 19, 16), RGB(31, 31, 28)}},
        .tiles = sFuBoxTiles_Savanna,
        .tilemap = sFuBoxTilemap_Savanna,
    },
    [WALLPAPER_CRAG] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(21, 16, 14), RGB(17, 13, 11), RGB(25, 22, 21)}, {RGB(0, 0, 0), RGB(19, 26, 30), RGB(25, 28, 30), RGB(28, 26, 24), RGB(25, 21, 18), RGB(20, 16, 15), RGB(21, 26, 16), RGB(31, 31, 30), RGB(22, 27, 30), RGB(27, 29, 30), RGB(29, 27, 26), RGB(27, 24, 22), RGB(23, 20, 20), RGB(24, 27, 20), RGB(31, 31, 30)}},
        .tiles = sFuBoxTiles_Crag,
        .tilemap = sFuBoxTilemap_Crag,
    },
    [WALLPAPER_VOLCANO] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(29, 14, 10), RGB(24, 11, 8), RGB(30, 21, 18)}, {RGB(0, 0, 0), RGB(31, 27, 23), RGB(31, 29, 26), RGB(25, 18, 17), RGB(21, 14, 15), RGB(31, 26, 12), RGB(31, 17, 11), RGB(31, 31, 29), RGB(31, 28, 25), RGB(31, 30, 27), RGB(27, 22, 21), RGB(24, 19, 20), RGB(31, 27, 17), RGB(31, 21, 17), RGB(31, 31, 29)}},
        .tiles = sFuBoxTiles_Volcano,
        .tilemap = sFuBoxTilemap_Volcano,
    },
    [WALLPAPER_SNOW] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(12, 21, 27), RGB(10, 17, 22), RGB(19, 25, 28)}, {RGB(0, 0, 0), RGB(18, 25, 30), RGB(22, 27, 31), RGB(26, 29, 31), RGB(23, 27, 30), RGB(14, 23, 24), RGB(10, 17, 21), RGB(31, 31, 31), RGB(22, 27, 30), RGB(24, 28, 31), RGB(27, 29, 31), RGB(25, 28, 30), RGB(19, 25, 26), RGB(16, 21, 24), RGB(31, 31, 31)}},
        .tiles = sFuBoxTiles_Snow,
        .tilemap = sFuBoxTilemap_Snow,
    },
    [WALLPAPER_CAVE] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(18, 15, 25), RGB(15, 12, 21), RGB(23, 21, 27)}, {RGB(0, 0, 0), RGB(18, 16, 23), RGB(22, 20, 27), RGB(26, 24, 30), RGB(29, 27, 31), RGB(15, 26, 27), RGB(23, 30, 30), RGB(31, 31, 31), RGB(22, 20, 25), RGB(24, 23, 28), RGB(27, 26, 30), RGB(29, 28, 31), RGB(20, 27, 28), RGB(25, 30, 30), RGB(31, 31, 31)}},
        .tiles = sFuBoxTiles_Cave,
        .tilemap = sFuBoxTilemap_Cave,
    },
    [WALLPAPER_BEACH] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(6, 22, 25), RGB(5, 18, 21), RGB(16, 25, 27)}, {RGB(0, 0, 0), RGB(18, 27, 31), RGB(24, 30, 31), RGB(13, 26, 28), RGB(29, 19, 14), RGB(10, 21, 16), RGB(31, 29, 22), RGB(31, 31, 31), RGB(22, 28, 31), RGB(26, 30, 31), RGB(18, 27, 29), RGB(29, 22, 19), RGB(16, 24, 20), RGB(31, 29, 24), RGB(31, 31, 31)}},
        .tiles = sFuBoxTiles_Beach,
        .tilemap = sFuBoxTilemap_Beach,
    },
    [WALLPAPER_SEAFLOOR] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(7, 17, 25), RGB(5, 14, 21), RGB(16, 22, 27)}, {RGB(0, 0, 0), RGB(10, 20, 26), RGB(14, 24, 28), RGB(19, 27, 29), RGB(25, 30, 30), RGB(9, 21, 19), RGB(31, 30, 25), RGB(31, 19, 17), RGB(16, 23, 27), RGB(19, 26, 29), RGB(22, 28, 29), RGB(27, 30, 30), RGB(15, 24, 22), RGB(31, 30, 27), RGB(31, 22, 21)}},
        .tiles = sFuBoxTiles_Seafloor,
        .tilemap = sFuBoxTilemap_Seafloor,
    },
    [WALLPAPER_RIVER] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(7, 21, 19), RGB(5, 17, 16), RGB(16, 25, 24)}, {RGB(0, 0, 0), RGB(19, 27, 31), RGB(25, 30, 31), RGB(17, 26, 15), RGB(23, 29, 17), RGB(10, 20, 13), RGB(13, 24, 29), RGB(31, 31, 31), RGB(22, 28, 31), RGB(27, 30, 31), RGB(21, 27, 20), RGB(25, 29, 21), RGB(16, 23, 18), RGB(18, 26, 29), RGB(31, 31, 31)}},
        .tiles = sFuBoxTiles_River,
        .tilemap = sFuBoxTilemap_River,
    },
    [WALLPAPER_SKY] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(11, 20, 29), RGB(9, 17, 24), RGB(19, 24, 30)}, {RGB(0, 0, 0), RGB(16, 24, 31), RGB(31, 29, 19), RGB(22, 28, 31), RGB(27, 30, 31), RGB(21, 28, 23), RGB(31, 23, 24), RGB(31, 31, 31), RGB(20, 26, 31), RGB(31, 29, 22), RGB(24, 29, 31), RGB(28, 30, 31), RGB(24, 29, 25), RGB(31, 25, 26), RGB(31, 31, 31)}},
        .tiles = sFuBoxTiles_Sky,
        .tilemap = sFuBoxTilemap_Sky,
    },
    [WALLPAPER_POLKADOT] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(29, 15, 21), RGB(24, 12, 17), RGB(30, 21, 25)}, {RGB(0, 0, 0), RGB(31, 29, 30), RGB(31, 23, 26), RGB(23, 27, 31), RGB(31, 28, 20), RGB(31, 29, 30), RGB(31, 29, 30), RGB(31, 31, 31), RGB(31, 29, 30), RGB(31, 25, 27), RGB(25, 28, 31), RGB(31, 29, 23), RGB(31, 29, 30), RGB(31, 29, 30), RGB(31, 31, 31)}},
        .tiles = sFuBoxTiles_PolkaDot,
        .tilemap = sFuBoxTilemap_PolkaDot,
    },
    [WALLPAPER_POKECENTER] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(28, 11, 11), RGB(23, 9, 9), RGB(29, 19, 19)}, {RGB(0, 0, 0), RGB(31, 27, 26), RGB(31, 28, 27), RGB(30, 16, 15), RGB(31, 30, 30), RGB(31, 22, 20), RGB(26, 25, 26), RGB(31, 31, 31), RGB(31, 28, 27), RGB(31, 29, 28), RGB(30, 20, 20), RGB(31, 30, 30), RGB(31, 24, 23), RGB(27, 27, 27), RGB(31, 31, 31)}},
        .tiles = sFuBoxTiles_Pokecenter,
        .tilemap = sFuBoxTilemap_Pokecenter,
    },
    [WALLPAPER_MACHINE] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(14, 17, 21), RGB(11, 14, 17), RGB(21, 22, 25)}, {RGB(0, 0, 0), RGB(26, 27, 29), RGB(21, 23, 26), RGB(28, 29, 30), RGB(13, 25, 23), RGB(31, 19, 16), RGB(31, 26, 14), RGB(31, 31, 31), RGB(27, 28, 29), RGB(24, 26, 27), RGB(29, 30, 30), RGB(18, 27, 25), RGB(31, 22, 20), RGB(31, 27, 19), RGB(31, 31, 31)}},
        .tiles = sFuBoxTiles_Machine,
        .tilemap = sFuBoxTilemap_Machine,
    },
    [WALLPAPER_PLAIN] =
    {
        .palettes = {{RGB(0, 0, 0), RGB(1, 1, 3), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(0, 0, 0), RGB(14, 16, 22), RGB(11, 13, 18), RGB(21, 22, 25)}, {RGB(0, 0, 0), RGB(22, 24, 28), RGB(24, 26, 29), RGB(31, 31, 31), RGB(31, 31, 31), RGB(31, 31, 31), RGB(31, 31, 31), RGB(31, 31, 31), RGB(24, 26, 29), RGB(26, 27, 30), RGB(31, 31, 31), RGB(31, 31, 31), RGB(31, 31, 31), RGB(31, 31, 31), RGB(31, 31, 31)}},
        .tiles = sFuBoxTiles_Plain,
        .tilemap = sFuBoxTilemap_Plain,
    },
};
