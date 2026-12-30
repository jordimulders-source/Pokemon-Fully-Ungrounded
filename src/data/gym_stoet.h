// Gemaakt door tools/grounded/maptools/gymzaal_stoet.py
#define STOET_DANSERS 12

extern const u8 Strandstad_Gym_EventScript_Poort0[];
extern const u8 Strandstad_Gym_EventScript_Poort1[];
extern const u8 Strandstad_Gym_EventScript_Poort2[];
extern const u8 Strandstad_Gym_EventScript_Poort3[];

static const struct StoetTrom sStoetTrommels[] =
{
    {7, 24, 0, 226, 349},
    {7, 25, 0, 240, 350},
    {7, 26, 0, 257, 351},
    {12, 6, 1, 96, 339},
    {11, 7, 1, 110, 341},
    {10, 8, 1, 126, 343},
    {35, 5, 3, 88, 338},
    {34, 6, 3, 103, 340},
    {36, 6, 3, 103, 340},
    {35, 7, 3, 117, 342},
    {24, 9, 2, 141, 344},
    {26, 9, 2, 143, 345},
    {25, 10, 2, 161, 346},
};

static const struct StoetGroep sStoetGroepen[] =
{
    {FLAG_STOET_ZAAL1, Strandstad_Gym_EventScript_Poort0},
    {FLAG_STOET_ZAAL2, Strandstad_Gym_EventScript_Poort1},
    {FLAG_STOET_HEK, Strandstad_Gym_EventScript_Poort2},
    {FLAG_STOET_ZAAL3, Strandstad_Gym_EventScript_Poort3},
};
