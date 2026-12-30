#include "global.h"
#include "constants/trainers.h"
#include "fu_protagonist.h"

static enum TrainerPicID GetEmeraldTrainerPic(enum Gender gender)
{
    return GetProtagonistTrainerPic(); // Fully Ungrounded
}
static enum TrainerPicID GetRSTrainerPic(enum Gender gender)
{
    return GetProtagonistTrainerPic(); // Fully Ungrounded
}

static enum TrainerPicID GetKantoTrainerPic(enum Gender gender)
{
    return gender == MALE ? TRAINER_PIC_RED : TRAINER_PIC_LEAF;
}

enum TrainerPicID GetPlayerTrainerPic(enum Gender gender, enum GameVersion version)
{
    switch (version)
    {
        case VERSION_SAPPHIRE:
        case VERSION_RUBY:
            return GetRSTrainerPic(gender);
        case VERSION_LEAF_GREEN:
        case VERSION_FIRE_RED:
            return GetKantoTrainerPic(gender);
        case VERSION_EMERALD:
        default:
            return GetEmeraldTrainerPic(gender);
    }
}
