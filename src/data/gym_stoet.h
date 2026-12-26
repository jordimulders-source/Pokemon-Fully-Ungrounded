// Gemaakt door tools/grounded/maptools/gymzaal_stoet.py
#define STOET_DANSERS 12

extern const u8 Strandstad_Gym_EventScript_Poort0[];
extern const u8 Strandstad_Gym_EventScript_Poort1[];
extern const u8 Strandstad_Gym_EventScript_Poort2[];
extern const u8 Strandstad_Gym_EventScript_Poort3[];

static const struct StoetTrom sStoetTrommels[] =
{
    {7, 24, 0, 297, 427},
    {7, 25, 0, 317, 428},
    {7, 26, 0, 335, 429},
    {12, 6, 1, 133, 416},
    {11, 7, 1, 151, 419},
    {10, 8, 1, 173, 421},
    {35, 5, 3, 122, 415},
    {34, 6, 3, 142, 417},
    {36, 6, 3, 143, 418},
    {35, 7, 3, 163, 420},
    {24, 9, 2, 195, 423},
    {26, 9, 2, 195, 423},
    {25, 10, 2, 211, 424},
};

static const struct StoetGroep sStoetGroepen[] =
{
    {FLAG_STOET_ZAAL1, Strandstad_Gym_EventScript_Poort0},
    {FLAG_STOET_ZAAL2, Strandstad_Gym_EventScript_Poort1},
    {FLAG_STOET_HEK, Strandstad_Gym_EventScript_Poort2},
    {FLAG_STOET_ZAAL3, Strandstad_Gym_EventScript_Poort3},
};
