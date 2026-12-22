#ifndef GUARD_TITLE_SCREEN_H
#define GUARD_TITLE_SCREEN_H

extern const u16 gTitleScreenAlphaBlend[64];

void CB2_InitTitleScreen(void);
void CB2_InitTitleScreenFrlg(void);

// de berg als achtergrond van het hoofdmenu
void TitleBackdrop_Init(bool32 showLogo);
void TitleBackdrop_Update(void);
void TitleBackdrop_VBlank(void);
void TitleBackdrop_Stop(void);

#endif // GUARD_TITLE_SCREEN_H
