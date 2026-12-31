#ifndef GUARD_SKY_GYM_H
#define GUARD_SKY_GYM_H

extern bool8 gSkyGymFlying;
extern u8 gSkyGymPath[];

u32 GetSkyGymWind(void);
void SkyGym_Draw(void);
void SkyGym_Turn(void);
void SkyGym_Fly(void);
void SkyGym_Land(void);

#endif // GUARD_SKY_GYM_H
