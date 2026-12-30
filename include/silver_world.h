#ifndef GUARD_SILVER_WORLD_H
#define GUARD_SILVER_WORLD_H

bool32 InSilverWorld(void);
bool32 InOldWorld(void);
bool32 IsSilverRain(void);
void SilverWorld_SetLight(void);
u32 GetSilverSignal(void);
bool32 TryFindSilverMast(void);
const u16 *SilverWorld_FourColors(const u16 *palette, u16 *buffer, const u8 *pic);

#endif // GUARD_SILVER_WORLD_H
