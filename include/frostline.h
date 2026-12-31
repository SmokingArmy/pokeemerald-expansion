#ifndef GUARD_FROSTLINE_H
#define GUARD_FROSTLINE_H

extern u8 gSnowballPath[];

bool32 InFrostland(void);
void Frostline_DrawCracks(void);
void Frostline_PushSnowball(void);
void Frostline_FillCrack(void);
u32 GetLightSpot(s32 *x, s32 *y);

#endif // GUARD_FROSTLINE_H
