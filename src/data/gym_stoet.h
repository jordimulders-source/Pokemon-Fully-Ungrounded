// Gemaakt door tools/grounded/maptools/gymzaal_stoet.py
#define STOET_DANSERS 12

extern const u8 Strandstad_Gym_EventScript_Poort0[];
extern const u8 Strandstad_Gym_EventScript_Poort1[];
extern const u8 Strandstad_Gym_EventScript_Poort2[];
extern const u8 Strandstad_Gym_EventScript_Poort3[];

static const struct StoetTrom sStoetTrommels[] =
{
    {7, 24, 0, 257, 393},
    {7, 25, 0, 277, 394},
    {7, 26, 0, 297, 395},
    {12, 6, 1, 101, 383},
    {11, 7, 1, 118, 385},
    {10, 8, 1, 135, 387},
    {35, 5, 3, 93, 382},
    {34, 6, 3, 108, 384},
    {36, 6, 3, 108, 384},
    {35, 7, 3, 125, 386},
    {24, 9, 2, 154, 388},
    {26, 9, 2, 156, 389},
    {25, 10, 2, 174, 390},
};

static const struct StoetGroep sStoetGroepen[] =
{
    {FLAG_STOET_ZAAL1, Strandstad_Gym_EventScript_Poort0},
    {FLAG_STOET_ZAAL2, Strandstad_Gym_EventScript_Poort1},
    {FLAG_STOET_HEK, Strandstad_Gym_EventScript_Poort2},
    {FLAG_STOET_ZAAL3, Strandstad_Gym_EventScript_Poort3},
};
