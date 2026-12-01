#ifndef GUARD_CONTEST_H
#define GUARD_CONTEST_H

// Fully Ungrounded: contests zijn uit de game gehaald. Wat hier over is, hebben alleen de
// gevechtsanimaties nog nodig: hun contest-takken staan achter IsContest(), dat nu altijd FALSE
// is (battle_anim.h), zodat de compiler ze weglaat. gContestResources bestaat dus niet meer.

struct ContestMoveAnimData
{
    enum Species species;
    enum Species targetSpecies;
    bool8 hasTargetAnim:1;
    u8 isShiny:1;
    u8 targetIsShiny:1;
    u8 contestant;
    u32 personality;
    u32 otId;
    u32 targetPersonality;
};

struct ContestResources
{
    struct ContestMoveAnimData *moveAnim;
};

extern struct ContestResources *gContestResources;

void LoadContestBgAfterMoveAnim(void);
bool8 IsSpeciesNotUnown(enum Species species);

#endif //GUARD_CONTEST_H
