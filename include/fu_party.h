#ifndef GUARD_FU_PARTY_H
#define GUARD_FU_PARTY_H

// Eén regel in het teamscherm. party_menu.c vult dit, fu_party.c tekent het.
struct FuPartySlot
{
    enum Species species; // SPECIES_NONE = leeg
    enum Item item;
    u32 personality;
    u16 hp;
    u16 maxHp;
    u8 level;
    u8 gender;
    bool8 isEgg;
    bool8 isShiny;
    bool8 isPartner;
    bool8 isSelected;
    bool8 isOrigin;     // opgepakt bij wisselen of een item verplaatsen
    const u8 *desc;     // tekst in plaats van de HP-balk ("Able!")
    u8 name[POKEMON_NAME_LENGTH + 1];
};

#define FU_PARTY_ICON_X 18
#define FU_PARTY_ICON_Y(i) (31 + (i) * 23)

extern struct FuPartySlot gFuParty[PARTY_SIZE];

void FuParty_LoadGraphics(void);
void FuParty_CreateSprites(void);
void FuParty_Free(void);
void FuParty_DrawFrame(void);
void FuParty_SetMessage(const u8 *str);
void FuParty_DrawConfirm(bool32 selected);
void FuParty_DrawSlot(u32 slot);
void FuParty_DrawHp(u32 slot);
void FuParty_ShowDetail(u32 slot);
void FuParty_Frame(void);
void FuParty_LoadPics(void);

#endif // GUARD_FU_PARTY_H
