// Gemaakt door tools/grounded/maptools/gymzaal_stoet.py
#define STOET_DANSERS 12

extern const u8 Strandstad_Gym_EventScript_Poort0[];
extern const u8 Strandstad_Gym_EventScript_Poort1[];
extern const u8 Strandstad_Gym_EventScript_Poort2[];
extern const u8 Strandstad_Gym_EventScript_Poort3[];

static const struct StoetTrom sStoetTrommels[] =
{
    {7, 24, 0, 266, 412},
    {7, 25, 0, 287, 413},
    {7, 26, 0, 309, 414},
    {12, 6, 1, 109, 402},
    {11, 7, 1, 125, 404},
    {10, 8, 1, 142, 406},
    {35, 5, 3, 101, 401},
    {34, 6, 3, 116, 403},
    {36, 6, 3, 116, 403},
    {35, 7, 3, 132, 405},
    {24, 9, 2, 162, 407},
    {26, 9, 2, 164, 408},
    {25, 10, 2, 182, 409},
};

static const struct StoetGroep sStoetGroepen[] =
{
    {FLAG_STOET_ZAAL1, Strandstad_Gym_EventScript_Poort0},
    {FLAG_STOET_ZAAL2, Strandstad_Gym_EventScript_Poort1},
    {FLAG_STOET_HEK, Strandstad_Gym_EventScript_Poort2},
    {FLAG_STOET_ZAAL3, Strandstad_Gym_EventScript_Poort3},
};
