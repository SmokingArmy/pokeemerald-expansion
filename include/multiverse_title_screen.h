#ifndef GUARD_MULTIVERSE_TITLE_SCREEN_H
#define GUARD_MULTIVERSE_TITLE_SCREEN_H

#include "global.h"

#define MULTIVERSE_TITLE_WIDTH  240
#define MULTIVERSE_TITLE_HEIGHT 160

void MultiverseTitleScreen_Init(void);
void MultiverseTitleScreen_Update(void);
void MultiverseTitleScreen_VBlank(void);
void MultiverseTitleScreen_BeginFadeOut(u16 color);
bool8 MultiverseTitleScreen_IsFadeComplete(void);
void MultiverseTitleScreen_Shutdown(void);

#endif // GUARD_MULTIVERSE_TITLE_SCREEN_H
