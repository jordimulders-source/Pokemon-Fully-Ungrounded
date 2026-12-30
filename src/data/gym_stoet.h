// Gemaakt door tools/grounded/maptools/gymzaal_stoet.py
#define STOET_DANSERS 12

extern const u8 Strandstad_Gym_EventScript_Poort0[];
extern const u8 Strandstad_Gym_EventScript_Poort1[];
extern const u8 Strandstad_Gym_EventScript_Poort2[];
extern const u8 Strandstad_Gym_EventScript_Poort3[];

static const struct StoetTrom sStoetTrommels[] =
{
    {7, 24, 0, 226, 348},
    {7, 25, 0, 240, 349},
    {7, 26, 0, 257, 350},
    {12, 6, 1, 96, 338},
    {11, 7, 1, 110, 340},
    {10, 8, 1, 126, 342},
    {35, 5, 3, 88, 337},
    {34, 6, 3, 103, 339},
    {36, 6, 3, 103, 339},
    {35, 7, 3, 117, 341},
    {24, 9, 2, 141, 343},
    {26, 9, 2, 143, 344},
    {25, 10, 2, 161, 345},
};

static const struct StoetGroep sStoetGroepen[] =
{
    {FLAG_STOET_ZAAL1, Strandstad_Gym_EventScript_Poort0},
    {FLAG_STOET_ZAAL2, Strandstad_Gym_EventScript_Poort1},
    {FLAG_STOET_HEK, Strandstad_Gym_EventScript_Poort2},
    {FLAG_STOET_ZAAL3, Strandstad_Gym_EventScript_Poort3},
};
