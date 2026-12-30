#ifndef GUARD_FU_PROTAGONIST_H
#define GUARD_FU_PROTAGONIST_H

// De negen protagonisten van Sielo (docs/concept/sprites/protagonist/SPEC.md); zelfde volgorde als TRAINER_PIC_MADS e.v.
enum Protagonist
{
    PROTAGONIST_MADS,
    PROTAGONIST_EDUARDO,
    PROTAGONIST_JUNINHO,
    PROTAGONIST_CARLOS,
    PROTAGONIST_KYLIE,
    PROTAGONIST_DONNA,
    PROTAGONIST_SELENA,
    PROTAGONIST_OPHELIE,
    PROTAGONIST_XZOYC,
    PROTAGONIST_COUNT,
    PROTAGONIST_CHOICES = PROTAGONIST_XZOYC, // Xzoyc is geheim en staat niet in het keuzescherm
};

#define PROTAGONIST_NAME_COUNT 4 // de eigen naam en drie suggesties

enum Protagonist GetProtagonist(void);
void SetProtagonist(enum Protagonist protagonist); // zet ook playerGender
enum TrainerPicID GetProtagonistTrainerPic(void);
const u8 *GetProtagonistName(enum Protagonist protagonist, u32 nameId);
const u8 *GetProtagonistMapIcon(void);
const u16 *GetProtagonistPalette(void);

#endif // GUARD_FU_PROTAGONIST_H
