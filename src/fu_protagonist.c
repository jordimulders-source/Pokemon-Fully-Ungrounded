#include "global.h"
#include "fu_protagonist.h"
#include "constants/trainers.h"

// Fully Ungrounded: wie de speler is. Vervangt Brendan en May overal.
// Overworld: src/data/object_events/fu_protagonist.h. Sprites: tools/grounded/protagonist/maak.py.

static const u8 sIcon_Mads[] = INCGFX_U8("graphics/protagonist/mads/icon.png", ".4bpp");
static const u16 sPal_Mads[] = INCGFX_U16("graphics/protagonist/mads/walk.png", ".gbapal");
static const u8 sIcon_Eduardo[] = INCGFX_U8("graphics/protagonist/eduardo/icon.png", ".4bpp");
static const u16 sPal_Eduardo[] = INCGFX_U16("graphics/protagonist/eduardo/walk.png", ".gbapal");
static const u8 sIcon_Juninho[] = INCGFX_U8("graphics/protagonist/juninho/icon.png", ".4bpp");
static const u16 sPal_Juninho[] = INCGFX_U16("graphics/protagonist/juninho/walk.png", ".gbapal");
static const u8 sIcon_Carlos[] = INCGFX_U8("graphics/protagonist/carlos/icon.png", ".4bpp");
static const u16 sPal_Carlos[] = INCGFX_U16("graphics/protagonist/carlos/walk.png", ".gbapal");
static const u8 sIcon_Kylie[] = INCGFX_U8("graphics/protagonist/kylie/icon.png", ".4bpp");
static const u16 sPal_Kylie[] = INCGFX_U16("graphics/protagonist/kylie/walk.png", ".gbapal");
static const u8 sIcon_Donna[] = INCGFX_U8("graphics/protagonist/donna/icon.png", ".4bpp");
static const u16 sPal_Donna[] = INCGFX_U16("graphics/protagonist/donna/walk.png", ".gbapal");
static const u8 sIcon_Selena[] = INCGFX_U8("graphics/protagonist/selena/icon.png", ".4bpp");
static const u16 sPal_Selena[] = INCGFX_U16("graphics/protagonist/selena/walk.png", ".gbapal");
static const u8 sIcon_Ophelie[] = INCGFX_U8("graphics/protagonist/ophelie/icon.png", ".4bpp");
static const u16 sPal_Ophelie[] = INCGFX_U16("graphics/protagonist/ophelie/walk.png", ".gbapal");
static const u8 sIcon_Xzoyc[] = INCGFX_U8("graphics/protagonist/xzoyc/icon.png", ".4bpp");
static const u16 sPal_Xzoyc[] = INCGFX_U16("graphics/protagonist/xzoyc/walk.png", ".gbapal");

static const struct
{
    const u8 *names[PROTAGONIST_NAME_COUNT];
    const u8 *icon;
    const u16 *palette;
    enum Gender gender;
} sProtagonists[PROTAGONIST_COUNT] =
{
    [PROTAGONIST_MADS] = {{COMPOUND_STRING("Mads"), COMPOUND_STRING("Mikkel"), COMPOUND_STRING("Björn"), COMPOUND_STRING("Anders")}, sIcon_Mads, sPal_Mads, MALE},
    [PROTAGONIST_EDUARDO] = {{COMPOUND_STRING("Eduardo"), COMPOUND_STRING("Esteban"), COMPOUND_STRING("Javier"), COMPOUND_STRING("Paco")}, sIcon_Eduardo, sPal_Eduardo, MALE},
    [PROTAGONIST_JUNINHO] = {{COMPOUND_STRING("Juninho"), COMPOUND_STRING("Thiago"), COMPOUND_STRING("Caio"), COMPOUND_STRING("Romário")}, sIcon_Juninho, sPal_Juninho, MALE},
    [PROTAGONIST_CARLOS] = {{COMPOUND_STRING("Carlos"), COMPOUND_STRING("Diego"), COMPOUND_STRING("Rafa"), COMPOUND_STRING("Hugo")}, sIcon_Carlos, sPal_Carlos, MALE},
    [PROTAGONIST_KYLIE] = {{COMPOUND_STRING("Kylie"), COMPOUND_STRING("Britt"), COMPOUND_STRING("Daisy"), COMPOUND_STRING("Tess")}, sIcon_Kylie, sPal_Kylie, FEMALE},
    [PROTAGONIST_DONNA] = {{COMPOUND_STRING("Donna"), COMPOUND_STRING("Imani"), COMPOUND_STRING("Naomi"), COMPOUND_STRING("Cleo")}, sIcon_Donna, sPal_Donna, FEMALE},
    [PROTAGONIST_SELENA] = {{COMPOUND_STRING("Selena"), COMPOUND_STRING("Nayra"), COMPOUND_STRING("Camila"), COMPOUND_STRING("Ximena")}, sIcon_Selena, sPal_Selena, FEMALE},
    [PROTAGONIST_OPHELIE] = {{COMPOUND_STRING("Ophélie"), COMPOUND_STRING("Colette"), COMPOUND_STRING("Margot"), COMPOUND_STRING("Amélie")}, sIcon_Ophelie, sPal_Ophelie, FEMALE},
    [PROTAGONIST_XZOYC] = {{COMPOUND_STRING("Xzoyc"), COMPOUND_STRING("Zuvo"), COMPOUND_STRING("Oolu"), COMPOUND_STRING("Human")}, sIcon_Xzoyc, sPal_Xzoyc, MALE},
};

// In de save staat protagonist + 1; 0 = oude save, dan de standaard van dat geslacht.
enum Protagonist GetProtagonist(void)
{
    u32 value = gSaveBlock1Ptr->fuProtagonist;

    if (value == 0 || value > PROTAGONIST_COUNT)
        return gSaveBlock2Ptr->playerGender == FEMALE ? PROTAGONIST_DEFAULT_FEMALE : PROTAGONIST_DEFAULT_MALE;
    return value - 1;
}

void SetProtagonist(enum Protagonist protagonist)
{
    gSaveBlock1Ptr->fuProtagonist = protagonist + 1;
    gSaveBlock2Ptr->playerGender = sProtagonists[protagonist].gender;
}

enum Protagonist GetNextProtagonistChoice(s32 step, bool32 withXzoyc)
{
    static const u8 sChoices[PROTAGONIST_COUNT] =
    {
        PROTAGONIST_DEFAULT_MALE, PROTAGONIST_DEFAULT_FEMALE, PROTAGONIST_MADS, PROTAGONIST_JUNINHO,
        PROTAGONIST_CARLOS, PROTAGONIST_KYLIE, PROTAGONIST_DONNA, PROTAGONIST_OPHELIE, PROTAGONIST_XZOYC,
    };
    u32 i, count = withXzoyc ? PROTAGONIST_COUNT : PROTAGONIST_CHOICES;

    for (i = 0; i < count - 1; i++)
    {
        if (sChoices[i] == GetProtagonist())
            break;
    }
    return sChoices[(i + count + step) % count];
}

enum TrainerPicID GetProtagonistTrainerPic(void)
{
    return TRAINER_PIC_MADS + GetProtagonist();
}

const u8 *GetProtagonistName(enum Protagonist protagonist, u32 nameId)
{
    return sProtagonists[protagonist].names[nameId];
}

const u8 *GetProtagonistMapIcon(void)
{
    return sProtagonists[GetProtagonist()].icon;
}

const u16 *GetProtagonistPalette(void)
{
    return sProtagonists[GetProtagonist()].palette;
}
