#ifndef GUARD_FU_OPENING_SHOTS_H
#define GUARD_FU_OPENING_SHOTS_H

struct FuShot
{
    enum Species user;
    enum Species target;
    enum Move move;
    u8 environment;
    bool8 fromFoe;      // de gebruiker staat aan de overkant
    u16 skip;           // zoveel beelden van de animatie overslaan (onder de flits)
};

void FuShots_Start(void);
void FuShots_Load(const struct FuShot *shot);
void FuShots_Show(void);
void FuShots_Frame(void);
void FuShots_End(void);
void VBlankCB_OpeningKeys(void);   // src/data/fu_opening.h

#endif // GUARD_FU_OPENING_SHOTS_H
