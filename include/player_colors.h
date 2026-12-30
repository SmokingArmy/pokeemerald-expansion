#ifndef GUARD_PLAYER_COLORS_H
#define GUARD_PLAYER_COLORS_H

#include "constants/vars.h"

// Four choices of four bits each, in a var nothing else uses. 0 = the original look, which is what old saves hold.
#define VAR_PLAYER_COLORS VAR_FORTREE_CITY_STATE

enum
{
    PLAYER_COLOR_TRIM,
    PLAYER_COLOR_JACKET,
    PLAYER_COLOR_HAIR,
    PLAYER_COLOR_SKIN,
    PLAYER_COLOR_COUNT,
};

u32 GetPlayerColor(u32 part);
void ChangePlayerColor(u32 part, s32 delta);
const u8 *GetPlayerColorPartName(u32 part);
const u8 *GetPlayerColorName(u32 part);
const u16 *RecolorPlayerPalette(const u16 *palette, u32 gender);
const u16 *RecolorTrainerPicPalette(const u16 *palette);
void RefreshPlayerObjectPalettes(void); // in event_object_movement.c, next to the palette table

#endif // GUARD_PLAYER_COLORS_H
