// Gemaakt door tools/grounded/maptools/gymzaal_stoet.py
#define STOET_DANSERS 12

extern const u8 Strandstad_Gym_EventScript_Poort0[];
extern const u8 Strandstad_Gym_EventScript_Poort1[];
extern const u8 Strandstad_Gym_EventScript_Poort2[];
extern const u8 Strandstad_Gym_EventScript_Poort3[];

static const struct StoetTrom sStoetTrommels[] =
{
    {7, 24, 0, 326, 462},
    {7, 25, 0, 346, 463},
    {7, 26, 0, 365, 463},
    {12, 6, 1, 144, 455},
    {11, 7, 1, 144, 455},
    {10, 8, 1, 144, 455},
    {35, 5, 3, 132, 454},
    {34, 6, 3, 155, 456},
    {36, 6, 3, 155, 456},
    {35, 7, 3, 175, 457},
    {24, 9, 2, 205, 458},
    {26, 9, 2, 205, 458},
    {25, 10, 2, 225, 459},
};

static const struct StoetGroep sStoetGroepen[] =
{
    {FLAG_STOET_ZAAL1, Strandstad_Gym_EventScript_Poort0},
    {FLAG_STOET_ZAAL2, Strandstad_Gym_EventScript_Poort1},
    {FLAG_STOET_HEK, Strandstad_Gym_EventScript_Poort2},
    {FLAG_STOET_ZAAL3, Strandstad_Gym_EventScript_Poort3},
};
