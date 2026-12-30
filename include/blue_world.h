#ifndef GUARD_BLUE_WORLD_H
#define GUARD_BLUE_WORLD_H

extern const u16 gBlueBloomPalette[];

bool32 InBlueWorld(void);
const u16 *BlueWorld_GetColorPalette(u16 tag);
const u16 *BlueWorld_Shades(const u16 *palette, u16 *buffer, u32 count);
const u16 *BlueWorld_BattlePalette(const u16 *palette, u16 *buffer, const void *enemyPic);
void BlueWorld_BlankBattleBg(void);
bool32 BlueWorld_LoadMessageBox(u32 bg, u16 tile, u8 paletteOffset);
bool32 BlueWorld_LoadWindow(u32 bg, u16 tile, u8 paletteOffset);

#endif // GUARD_BLUE_WORLD_H
