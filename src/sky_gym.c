// The Flying Gym of Aerie Town: marble decks in the sky. The wind carries whoever steps on a pad to the next deck,
// and every dial turns the wind by a quarter. VAR_TEMP_9 counts the turns; the wind starts from the south and blows north.
#include "global.h"
#include "event_data.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "sky_gym.h"
#include "sprite.h"
#include "constants/event_object_movement.h"
#include "constants/vars.h"

struct SkyPad
{
    u8 x, y;
    u8 steps[4]; // 0: nothing to land on that way
    u16 still, awake;
};

#include "data/sky_gym.h"

EWRAM_DATA bool8 gSkyGymFlying = FALSE;
EWRAM_DATA u8 gSkyGymPath[20] = {0};

// 0 to the north, 1 to the east, 2 to the south, 3 to the west
u32 GetSkyGymWind(void)
{
    return VarGet(VAR_TEMP_9) % 4;
}

// callnative
void SkyGym_Draw(void)
{
    u32 wind = GetSkyGymWind();

    for (u32 i = 0; i < ARRAY_COUNT(sSkyPads); i++)
        MapGridSetMetatileIdAt(sSkyPads[i].x + MAP_OFFSET, sSkyPads[i].y + MAP_OFFSET, sSkyPads[i].steps[wind] ? sSkyPads[i].awake : sSkyPads[i].still);
    for (u32 i = 0; i < ARRAY_COUNT(sWindDials); i++)
        MapGridSetMetatileIdAt(sWindDials[i][0] + MAP_OFFSET, sWindDials[i][1] - 1 + MAP_OFFSET, sDialLooks[wind]);
}

// callnative
void SkyGym_Turn(void)
{
    VarSet(VAR_TEMP_9, (VarGet(VAR_TEMP_9) + 1) % 4);
    SkyGym_Draw();
}

// callnative: writes the way through the air into gSkyGymPath. VAR_RESULT: FALSE if the wind goes nowhere from here
void SkyGym_Fly(void)
{
    static const u8 sWalk[] = {MOVEMENT_ACTION_WALK_FAST_UP, MOVEMENT_ACTION_WALK_FAST_RIGHT, MOVEMENT_ACTION_WALK_FAST_DOWN, MOVEMENT_ACTION_WALK_FAST_LEFT};
    static const u8 sFace[] = {MOVEMENT_ACTION_FACE_UP, MOVEMENT_ACTION_FACE_RIGHT, MOVEMENT_ACTION_FACE_DOWN, MOVEMENT_ACTION_FACE_LEFT};
    u32 wind = GetSkyGymWind(), n = 0;
    s32 x = gSaveBlock1Ptr->pos.x, y = gSaveBlock1Ptr->pos.y;

    gSpecialVar_Result = FALSE;
    for (u32 i = 0; i < ARRAY_COUNT(sSkyPads); i++)
    {
        if (sSkyPads[i].x != x || sSkyPads[i].y != y || sSkyPads[i].steps[wind] == 0)
            continue;
        gSkyGymPath[n++] = sFace[wind];
        gSkyGymPath[n++] = MOVEMENT_ACTION_DELAY_16;
        gSkyGymPath[n++] = MOVEMENT_ACTION_DISABLE_ANIMATION;
        for (u32 k = 0; k < sSkyPads[i].steps[wind]; k++)
            gSkyGymPath[n++] = sWalk[wind];
        gSkyGymPath[n++] = MOVEMENT_ACTION_RESTORE_ANIMATION;
        gSkyGymPath[n] = MOVEMENT_ACTION_STEP_END;
        gSkyGymFlying = TRUE;
        gSpecialVar_Result = TRUE;
        return;
    }
}

// callnative
void SkyGym_Land(void)
{
    gSkyGymFlying = FALSE;
    gSprites[gPlayerAvatar.spriteId].y2 = 0;
}
