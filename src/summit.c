// Summit Road: three long flights of stairs. The GOLEMS up there roll down for fun, and whoever gets in the way goes down too.
// The rolling itself and the bell of Crownreach are in multiverse_ambient.c
#include "global.h"
#include "event_data.h"
#include "fieldmap.h"
#include "summit.h"
#include "constants/event_object_movement.h"
#include "constants/layouts.h"

static const u8 sStairs[][2] = {{62, 76}, {36, 52}, {12, 28}}; // first row, row after the last

EWRAM_DATA u8 gTumblePath[24] = {0};

bool32 InSummitland(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_SUMMIT_ROAD || gMapHeader.mapLayoutId == LAYOUT_CROWNREACH
        || gMapHeader.mapLayoutId == LAYOUT_CROWN_GYM;
}

// Which flight is this row of the map part of? -1: none
s32 GetStairs(s32 y)
{
    for (u32 i = 0; i < ARRAY_COUNT(sStairs); i++)
        if (y >= sStairs[i][0] && y < sStairs[i][1])
            return i;
    return -1;
}

u32 GetStairsStart(u32 stairs) { return sStairs[stairs][0]; }
u32 GetStairsEnd(u32 stairs) { return sStairs[stairs][1]; }

// callnative: all the way down to the foot of the stairs, head over heels
void Summit_Tumble(void)
{
    static const u8 sSpin[] = {MOVEMENT_ACTION_FACE_LEFT, MOVEMENT_ACTION_FACE_UP, MOVEMENT_ACTION_FACE_RIGHT, MOVEMENT_ACTION_FACE_DOWN};
    s32 y = gSaveBlock1Ptr->pos.y, stairs = GetStairs(y);
    u32 n = 0, k = 0;

    gTumblePath[n++] = sSpin[1];
    if (stairs >= 0)
    {
        s32 rows = sStairs[stairs][1] - y;

        while (rows >= 2 && n < ARRAY_COUNT(gTumblePath) - 4)
        {
            gTumblePath[n++] = MOVEMENT_ACTION_JUMP_2_DOWN;
            rows -= 2;
            k++;
        }
        if (rows > 0)
            gTumblePath[n++] = MOVEMENT_ACTION_WALK_FASTER_DOWN;
    }
    gTumblePath[n++] = MOVEMENT_ACTION_FACE_DOWN;
    gTumblePath[n] = MOVEMENT_ACTION_STEP_END;
}
