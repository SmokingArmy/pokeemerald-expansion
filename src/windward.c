#include "global.h"
#include "fieldmap.h"
#include "windward.h"
#include "constants/layouts.h"
#include "data/valley_border.h"

// The highlands east of Meridian: Windward Highlands and Aerie Town. Wind, rotors and kites are in multiverse_ambient.c

bool32 InHighlands(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_WINDWARD || gMapHeader.mapLayoutId == LAYOUT_AERIE;
}

// The valley goes on past the end of the map, and it has to fit
u16 GetValleyBorderBlock(s32 x, s32 y)
{
    const u16 *border = gMapHeader.mapLayoutId == LAYOUT_WINDWARD ? sValleyBorder_Windward : sValleyBorder_Aerie;

    return border[((x - MAP_OFFSET) & 7) + ((y - MAP_OFFSET) & 3) * 8] | MAPGRID_IMPASSABLE | (1 << MAPGRID_ELEVATION_SHIFT);
}
