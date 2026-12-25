// Gemaakt door tools/grounded/bleb_intro.py, niet met de hand wijzigen. Tijden in beelden na het begin van de muziek.
#define BF_VOL1   174   // vanaf hier vullen de ringen het hele beeld
#define BF_VOL2   154
#define BF_LEEG   401   // de ringen zijn weg (niet bij Klunp)
#define BF_BLEH   423
#define BF_EIND   459
static const u16 sBleb_Snares[] = {443, 448, 454};
static const struct BlebFlorp sBleb_Florps[] =
{
    {sBleb_Hoofd_Slunk, 0x5A7F, 0x5DC8, {64, 64}},
    {sBleb_Hoofd_Floyl, 0x14A5, 0x7BDE, {64, 65}},
    {sBleb_Hoofd_Ooump, 0x2B7F, 0x18BA, {64, 64}},
    {sBleb_Hoofd_Klunp, 0x7FFF, 0x0C63, {64, 59}},
};
