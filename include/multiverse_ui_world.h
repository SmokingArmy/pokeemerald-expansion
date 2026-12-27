#ifndef GUARD_MULTIVERSE_UI_WORLD_H
#define GUARD_MULTIVERSE_UI_WORLD_H
void MultiverseUI_LoadWorld(u8 charBase);
void MultiverseUI_LoadFrame(u8 bg, u16 tile, u8 pal);
void MultiverseUI_DrawFrame(u8 bg, u16 tile, u8 pal, u8 x, u8 y, u8 w, u8 h);
void MultiverseUI_PulseFrame(u8 pal, u8 phase);
void MultiverseUI_DrawBadge(u8 bg, u16 tile, u8 pal, u8 x, u8 y);
void MultiverseUI_InitGlass(void);
void MultiverseUI_CommitGlass(void);
void MultiverseUI_ApplyHud(u8 windowId, u8 bgIndex, u8 detailBase);
#endif
