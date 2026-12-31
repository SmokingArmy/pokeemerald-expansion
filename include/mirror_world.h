#ifndef GUARD_MIRROR_WORLD_H
#define GUARD_MIRROR_WORLD_H

bool32 InMirrorWorld(void);
u16 GetMirrorBorderBlock(s32 x, s32 y);
void UpdateMirrorLight(void);
void StopMirrorLight(void);
bool32 TryCrossMirrorEdge(void);

#endif // GUARD_MIRROR_WORLD_H
