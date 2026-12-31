// The snow country: Frostline Pass and Northveil.
// A snowball rolls until something stops it. If it rolls into a crack, it fills one cell of it, and there you can cross.
#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "frostline.h"
#include "constants/event_object_movement.h"
#include "constants/flags.h"
#include "constants/layouts.h"
#include "constants/vars.h"

#define FILLED_CRACK 0x3BD
#define MAX_ROLL 24

static const struct {u8 y; u16 flag, var;} sCracks[] =
{
    {57, FLAG_FROST_CRACK_1, 0},
    {43, FLAG_FROST_CRACK_2, 0},
    {25, FLAG_FROST_CRACK_3, 0},
};

EWRAM_DATA u8 gSnowballPath[MAX_ROLL + 6] = {0};
static EWRAM_DATA s16 sFallX = 0;
static EWRAM_DATA s16 sFallY = 0;

bool32 InFrostland(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_FROSTLINE_PASS || gMapHeader.mapLayoutId == LAYOUT_NORTHVEIL;
}

static s32 FindCrack(s32 y)
{
    for (u32 i = 0; i < ARRAY_COUNT(sCracks); i++)
        if (y == sCracks[i].y + MAP_OFFSET)
            return i;
    return -1;
}

// Where each crack was filled: VAR_FROST_CRACKS holds the three columns, five bits each, counted from cell 10
static u32 GetFilledColumn(u32 crack)
{
    return 10 + ((VarGet(VAR_FROST_CRACKS) >> (crack * 5)) & 31);
}

// callnative
void Frostline_DrawCracks(void)
{
    for (u32 i = 0; i < ARRAY_COUNT(sCracks); i++)
        if (FlagGet(sCracks[i].flag))
            MapGridSetMetatileIdAt(GetFilledColumn(i) + MAP_OFFSET, sCracks[i].y + MAP_OFFSET, FILLED_CRACK);
}

// callnative. VAR_RESULT: 0 it does not move, 1 it rolls, 2 it rolls into a crack
void Frostline_PushSnowball(void)
{
    static const u8 sRoll[] = {[DIR_SOUTH] = MOVEMENT_ACTION_WALK_FAST_DOWN, [DIR_NORTH] = MOVEMENT_ACTION_WALK_FAST_UP, [DIR_WEST] = MOVEMENT_ACTION_WALK_FAST_LEFT, [DIR_EAST] = MOVEMENT_ACTION_WALK_FAST_RIGHT};
    struct ObjectEvent *ball = &gObjectEvents[gSelectedObjectEvent];
    u32 direction = GetPlayerFacingDirection(), n = 0;
    s16 x = ball->currentCoords.x, y = ball->currentCoords.y;

    gSpecialVar_Result = 0;
    while (n < MAX_ROLL)
    {
        s32 crack;

        MoveCoords(direction, &x, &y);
        crack = FindCrack(y);
        if (crack >= 0 && !FlagGet(sCracks[crack].flag) && (direction == DIR_NORTH || direction == DIR_SOUTH))
        {
            gSnowballPath[n++] = sRoll[direction];
            sFallX = x;
            sFallY = y;
            gSpecialVar_Result = 2;
            break;
        }
        if (MapGridGetCollisionAt(x, y) != 0 || MapGridGetElevationAt(x, y) != 3 || GetObjectEventIdByXY(x, y) != OBJECT_EVENTS_COUNT)
            break;
        gSnowballPath[n++] = sRoll[direction];
        gSpecialVar_Result = 1;
    }
    gSnowballPath[n] = MOVEMENT_ACTION_STEP_END;
}

// callnative
void Frostline_FillCrack(void)
{
    s32 crack = FindCrack(sFallY);
    u32 value = VarGet(VAR_FROST_CRACKS);

    if (crack < 0)
        return;
    value &= ~(31 << (crack * 5));
    value |= ((sFallX - MAP_OFFSET - 10) & 31) << (crack * 5);
    VarSet(VAR_FROST_CRACKS, value);
    FlagSet(sCracks[crack].flag);
    Frostline_DrawCracks();
}

// The light under the ice of Northveil, in pixels of the map. Returns 0 when there is nothing to see
u32 GetLightSpot(s32 *x, s32 *y)
{
    static const u8 sSpots[][2] = {{25, 36}, {30, 44}, {34, 37}};
    u32 state = VarGet(VAR_FROST_STATE);

    if (gMapHeader.mapLayoutId != LAYOUT_NORTHVEIL || state < 2)
        return 0;
    state = min(state - 2, ARRAY_COUNT(sSpots) - 1);
    *x = sSpots[state][0] * 16 + 8;
    *y = sSpots[state][1] * 16 + 8;
    return 1 + state;
}
