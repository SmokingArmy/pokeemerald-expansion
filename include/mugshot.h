#ifndef GUARD_MUGSHOT_H
#define GUARD_MUGSHOT_H

#include "constants/mugshots.h"

// A framed 64x64 portrait. x and y are its centre.
u8 CreateMugshot(u32 who, u32 expression, s16 x, s16 y);
void SetMugshotExpression(u8 spriteId, u32 expression);
void SetMugshotDimmed(u8 spriteId, bool32 dimmed);
void DestroyMugshot(u8 spriteId);

// The portrait that stands on the overworld text box.
void ShowFieldMugshot(u32 who, u32 expression);
void HideFieldMugshot(void);

#endif // GUARD_MUGSHOT_H
