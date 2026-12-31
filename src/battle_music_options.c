#include "global.h"
#include "battle_music_options.h"
#include "event_data.h"
#include "constants/flags.h"
#include "overworld.h"
#include "constants/game_stat.h"
#include "constants/songs.h"
#include "constants/vars.h"

// Project Grounded: keuzes voor gevechtsmuziek in het optiemenu. Fully Ungrounded: alleen eigen
// nummers; de muziek van Emerald, FRLG en Crystal is uit de ROM.
const struct BattleMusicOption gWildBattleMusicOptions[] =
{
    { COMPOUND_STRING("Standard"),     MUS_NONE }, // MUS_VS_WILD: zolang er geen eigen wild thema is, wijst die naar Battle! Trainer
    { COMPOUND_STRING("Keccles"),      MUS_GROUNDED_VS_KECCLES },
};

const struct BattleMusicOption gTrainerBattleMusicOptions[] =
{
    { COMPOUND_STRING("Standard"),     MUS_NONE }, // Battle! Trainer
    { COMPOUND_STRING("Keccles"),      MUS_GROUNDED_VS_KECCLES },
};

// Fully Ungrounded: het rouleren (Jordi, Project Grounded: "3/4 wild pokemon/trainer battle themes rouleren") komt terug zodra
// er meer eigen thema's zijn: zet ze dan in deze lijsten.
static const u16 sWildRotation[] = { MUS_VS_WILD };
static const u16 sTrainerRotation[] = { MUS_VS_TRAINER };

const u8 gWildBattleMusicOptionsCount = ARRAY_COUNT(gWildBattleMusicOptions);
const u8 gTrainerBattleMusicOptionsCount = ARRAY_COUNT(gTrainerBattleMusicOptions);

u16 GetChosenWildBattleMusic(void)
{
    u16 choice = VarGet(VAR_BATTLE_MUSIC_WILD);

    if (choice >= ARRAY_COUNT(gWildBattleMusicOptions))
        choice = 0;
    if (gWildBattleMusicOptions[choice].song == MUS_NONE)
        return sWildRotation[GetGameStat(GAME_STAT_WILD_BATTLES) % ARRAY_COUNT(sWildRotation)];
    return gWildBattleMusicOptions[choice].song;
}

u16 GetChosenTrainerBattleMusic(void)
{
    u16 choice = VarGet(VAR_BATTLE_MUSIC_TRAINER);

    if (choice >= ARRAY_COUNT(gTrainerBattleMusicOptions))
        choice = 0;
    if (gTrainerBattleMusicOptions[choice].song == MUS_NONE)
        return sTrainerRotation[GetGameStat(GAME_STAT_TRAINER_BATTLES) % ARRAY_COUNT(sTrainerRotation)];
    return gTrainerBattleMusicOptions[choice].song;
}

// Alle keuzes zijn vrij (het slot op de Mario-wereldmuziek is met die muziek verdwenen).
bool8 IsBattleMusicOptionUnlocked(const struct BattleMusicOption *option)
{
    return TRUE;
}
