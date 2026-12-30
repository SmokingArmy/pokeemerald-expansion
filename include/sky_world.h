#ifndef GUARD_SKY_WORLD_H
#define GUARD_SKY_WORLD_H

bool32 InSkyMap(void);
bool32 IsSkyStormUp(void);
bool32 IsSkyBlockedAt(s32 x, s32 y);
bool32 IsPlayerFacingOpenSky(void);
u16 GetSkyBorderBlock(s32 x, s32 y);
u16 GetJetPackGraphicsId(void);
const u8 *GetSkyInteractionScript(void);
bool32 TryCrossSkyEdge(void);

#endif // GUARD_SKY_WORLD_H
