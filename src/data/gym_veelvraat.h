// Gemaakt door tools/grounded/maptools/gymzaal_veelvraat.py; niet met de hand wijzigen.
static const struct VeelWissel sWissels0[] =
{
    {6, 40, {0x27, 0x133}},
    {6, 41, {0x49F, 0x135}},
};
static const struct VeelWissel sWissels1[] =
{
    {13, 40, {0x85, 0x27}},
    {13, 41, {0x48F, 0x12E}},
    {13, 42, {0x92, 0xCE}},
};
static const struct VeelWissel sWissels2[] =
{
    {4, 46, {0x10F, 0x138}},
};
static const struct VeelWissel sWissels3[] =
{
    {13, 27, {0x27, 0x133}},
    {13, 28, {0x49F, 0x135}},
};
static const struct VeelWissel sWissels4[] =
{
    {12, 30, {0xD6, 0x136}},
};
static const struct VeelWissel sWissels5[] =
{
    {7, 30, {0xD5, 0xFD}},
    {7, 31, {0x49E, 0x137}},
    {7, 32, {0x92, 0xCE}},
    {8, 32, {0x92, 0x104}},
};
static const struct VeelWissel sWissels6[] =
{
    {5, 15, {0x85, 0x27}},
    {5, 16, {0x48F, 0x12E}},
    {5, 17, {0x94, 0x12F}},
    {6, 17, {0x95, 0x130}},
};
static const struct VeelWissel sWissels7[] =
{
    {11, 17, {0x98, 0x131}},
};
static const struct VeelWissel sWissels8[] =
{
    {12, 17, {0x99, 0x132}},
};
static const struct VeelWissel sWissels9[] =
{
    {8, 18, {0x9B, 0x27}},
    {8, 19, {0x49E, 0x134}},
    {8, 20, {0x92, 0xCE}},
    {9, 20, {0x92, 0x104}},
};
static const struct VeelWissel sWissels10[] =
{
    {12, 18, {0x27, 0x133}},
    {12, 19, {0x49F, 0x135}},
};

static const struct VeelZaal sZalen[ZALEN] =
{
    {
        .kaart = ".###.....#....###.....#......#.....#...#####G######A..................................................##...a.......##",
        .tegels =
        {
            {'G', 44, ARRAY_COUNT(sWissels0), sWissels0},
            {'A', 51, ARRAY_COUNT(sWissels1), sWissels1},
            {'a', 107, ARRAY_COUNT(sWissels2), sWissels2},
        },
        .aantal = 3, .dingen = 2, .y0 = 38, .gulpinId = 1, .dingId = {2, 3}, .dingCel = {24, 87},
        .gulpin = 109, .vlag = FLAG_VEELVRAAT_ZAAL1,
    },
    {
        .kaart = "##...........##...........############G######.......######.....a.######A######.............##...........##...........",
        .tegels =
        {
            {'G', 38, ARRAY_COUNT(sWissels3), sWissels3},
            {'a', 63, ARRAY_COUNT(sWissels4), sWissels4},
            {'A', 71, ARRAY_COUNT(sWissels5), sWissels5},
        },
        .aantal = 3, .dingen = 2, .y0 = 26, .gulpinId = 4, .dingId = {5, 6}, .dingCel = {50, 89},
        .gulpin = 109, .vlag = FLAG_VEELVRAAT_ZAAL2,
    },
    {
        .kaart = "##.....########.....##########A########........#.ab.........#....#######B###G#........................##...........##",
        .tegels =
        {
            {'A', 30, ARRAY_COUNT(sWissels6), sWissels6},
            {'a', 49, ARRAY_COUNT(sWissels7), sWissels7},
            {'b', 50, ARRAY_COUNT(sWissels8), sWissels8},
            {'B', 72, ARRAY_COUNT(sWissels9), sWissels9},
            {'G', 76, ARRAY_COUNT(sWissels10), sWissels10},
        },
        .aantal = 5, .dingen = 3, .y0 = 14, .gulpinId = 7, .dingId = {8, 9, 10}, .dingCel = {48, 96, 105},
        .gulpin = 109, .vlag = FLAG_VEELVRAAT_ZAAL3,
    },
};
