#ifndef GUARD_OPTION_MENU_H
#define GUARD_OPTION_MENU_H

void CB2_InitOptionMenu(void);

enum { GAME_OPT_TEXT, GAME_OPT_SCENE, GAME_OPT_STYLE, GAME_OPT_SOUND,
       GAME_OPT_BUTTON, GAME_OPT_FRAME, GAME_OPT_COUNT };
extern const u8 gGameOptionCounts[GAME_OPT_COUNT];
void GameOptions_Read(u8 values[GAME_OPT_COUNT]);
bool8 GameOptions_Apply(const u8 values[GAME_OPT_COUNT]);
u8 GameOptions_Cycle(u8 value, u8 count, bool8 left);

#endif // GUARD_OPTION_MENU_H
