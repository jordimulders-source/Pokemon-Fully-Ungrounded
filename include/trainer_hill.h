#ifndef GUARD_TRAINER_HILL_H
#define GUARD_TRAINER_HILL_H

// Fully Ungrounded: de Trainer Hill is weg; alleen de structs blijven, voor de e-Reader-gegevens (ereader_helpers.c).

#define DUMMY_HILL_MON { .nickname = __("$$$$$$$$$$$") }

struct TrainerHillTrainer
{
    u8 name[TRAINER_NAME_LENGTH + 1];
    u8 facilityClass;
    bool32 unused; // Set to TRUE on JP trainers
    u16 speechBefore[EASY_CHAT_BATTLE_WORDS_COUNT];
    u16 speechWin[EASY_CHAT_BATTLE_WORDS_COUNT];
    u16 speechLose[EASY_CHAT_BATTLE_WORDS_COUNT];
    u16 speechAfter[EASY_CHAT_BATTLE_WORDS_COUNT];
    struct BattleTowerPokemon mons[PARTY_SIZE];
};

struct TrainerHillFloorMap
{
    u8 metatileData[HILL_FLOOR_WIDTH * HILL_FLOOR_HEIGHT_MAIN]; // Add NUM_METATILES_IN_PRIMARY to the values in this array to get metatile ids.
    u16 collisionData[HILL_FLOOR_WIDTH]; // One bit for each tile in column-major order, so every array entry is one row. 1 = impassable, 0 = passable
    u8 trainerCoords[HILL_TRAINERS_PER_FLOOR]; // Starting at (0,6). Format is 0bYYYYXXXX.
    u8 trainerDirections; // DIR_* - 1, 4 bits per trainer
    u8 trainerRanges; // 4 bits per trainer
};

struct TrainerHillFloor
{
    u8 trainerNum1;
    u8 trainerNum2;
    struct TrainerHillTrainer trainers[HILL_TRAINERS_PER_FLOOR];
    struct TrainerHillFloorMap map;
};

struct TrainerHillChallenge
{
    u8 numTrainers;
    u8 unused1;
    u8 numFloors;
    u32 checksum; // A byte array sum of the floor data
    struct TrainerHillFloor floors[0]; // Floor data is assumed to follow, so this will be intentionally read out of bounds
};

#endif // GUARD_TRAINER_HILL_H
