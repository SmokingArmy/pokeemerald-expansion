#include "global.h"
#include "fieldmap.h"
#include "frostline.h"
#include "summit.h"
#include "windward.h"
#include "constants/layouts.h"
#include "data/valley_border.h"

// The highlands east of Meridian: Windward Highlands and Aerie Town. Wind, rotors and kites are in multiverse_ambient.c

bool32 InHighlands(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_WINDWARD || gMapHeader.mapLayoutId == LAYOUT_AERIE
        || gMapHeader.mapLayoutId == LAYOUT_AERIE_PEAK || gMapHeader.mapLayoutId == LAYOUT_AERIE_GYM || InFrostland() || InSummitland() || gMapHeader.mapLayoutId == LAYOUT_STILLWORLD || gMapHeader.mapLayoutId == LAYOUT_LEAGUE_SQUARE;
}

// The valley goes on past the end of the map, and it has to fit
u16 GetValleyBorderBlock(s32 x, s32 y)
{
    const u16 *border = sValleyBorder_Aerie;

    if (gMapHeader.mapLayoutId == LAYOUT_WINDWARD)
        border = sValleyBorder_Windward;
    else if (gMapHeader.mapLayoutId == LAYOUT_FROSTLINE_PASS)
        border = sValleyBorder_FrostlinePass;
    else if (gMapHeader.mapLayoutId == LAYOUT_NORTHVEIL)
        border = sValleyBorder_Northveil;
    else if (gMapHeader.mapLayoutId == LAYOUT_SUMMIT_ROAD)
        border = sValleyBorder_SummitRoad;
    else if (gMapHeader.mapLayoutId == LAYOUT_CROWN_GYM)
        border = sValleyBorder_CrownGym;
    else if (gMapHeader.mapLayoutId == LAYOUT_LEAGUE_SQUARE)
        border = sValleyBorder_League;
    else if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)
        border = sValleyBorder_Stillworld;
    else if (gMapHeader.mapLayoutId == LAYOUT_CROWNREACH)
        border = sValleyBorder_Crownreach;
    else if (gMapHeader.mapLayoutId == LAYOUT_AERIE_PEAK)
        border = sValleyBorder_AeriePeak;
    else if (gMapHeader.mapLayoutId == LAYOUT_AERIE_GYM)
        border = sValleyBorder_AerieGym;

    return border[((x - MAP_OFFSET) & 7) + ((y - MAP_OFFSET) & 3) * 8] | MAPGRID_IMPASSABLE | (1 << MAPGRID_ELEVATION_SHIFT);
}
