#ifndef GUARD_MAP_NAME_POPUP_H
#define GUARD_MAP_NAME_POPUP_H

// Exported type declarations

// Exported RAM declarations

// Exported ROM declarations
void HideMapNamePopUpWindow(void);
bool32 IsPlaceSeen(u32 mapSec);
void SetPlaceSeen(u32 mapSec);
void ShowMapNamePopup(void);
void ShowItemPickupPopup(void);
bool8 IsItemObtainedBefore(void);
u8 *GetPopUpMapName(u8 *dest, const struct MapHeader *mapHeader);

#define MAP_POPUP_STRING_BUFFER_LENGTH 27
#define MAP_POPUP_PREFIX_BUFFER_LENGTH 6

#define MAP_NAME_BAND_WIDTH 28 // breedte in tegels van de grote plaatsnaam (letters op dubbele grootte)

#endif //GUARD_MAP_NAME_POPUP_H
