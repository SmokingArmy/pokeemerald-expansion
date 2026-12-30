// The Observatory Gym in Meridian City: starlight, mirrors and three crystals.
// Every mirror has one bit in VAR_TEMP_9, set when it was turned. VAR_TEMP_A counts the crystals that shine.
#include "global.h"
#include "event_data.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "constants/flags.h"
#include "constants/vars.h"

#define ROOM_W 17
#define ROOM_H 5

struct StarRoom
{
    u8 top, x, y;
    s8 dx, dy;
    u8 goalX, goalY, gateX, firstBit, count;
    u8 start, solved; // one bit per mirror: 0 is /, 1 is the other way
    u8 mirrors[6][2];
    u16 gate[2][2];
    u16 goal[2];
};

#include "data/star_gym.h"

static void SetCell(u32 x, u32 y, u32 metatile)
{
    MapGridSetMetatileIdAt(x + MAP_OFFSET, y + MAP_OFFSET, metatile);
}

static s32 FindMirror(const struct StarRoom *room, s32 x, s32 y)
{
    for (u32 i = 0; i < room->count; i++)
        if (room->mirrors[i][0] == x && room->mirrors[i][1] == y)
            return i;
    return -1;
}

static u32 GetMirrors(const struct StarRoom *room)
{
    if (FlagGet(FLAG_BADGE06_GET))
        return room->solved;
    return room->start ^ ((VarGet(VAR_TEMP_9) >> room->firstBit) & ((1 << room->count) - 1));
}

// Draws one room and tells if the light reaches the crystal
static bool32 DrawRoom(u32 id, bool32 lit)
{
    const struct StarRoom *room = &sStarRooms[id];
    u8 beam[ROOM_H][ROOM_W] = {};
    u32 mirrors = GetMirrors(room);
    s32 x = room->x, y = room->y, dx = room->dx, dy = room->dy, turn;
    bool32 reached = FALSE;

    for (u32 steps = 0; lit && steps < 200; steps++)
    {
        s32 mirror;

        if (x == room->goalX && y == room->goalY)
        {
            reached = TRUE;
            break;
        }
        if (x < 1 || x > ROOM_W || y < room->top || y >= room->top + ROOM_H)
            break;
        beam[y - room->top][x - 1] |= dx != 0 ? 1 : 2;
        mirror = FindMirror(room, x, y);
        if (mirror >= 0)
        {
            turn = dx;
            if (mirrors & (1 << mirror))
                dx = dy, dy = turn;
            else
                dx = -dy, dy = -turn;
        }
        x += dx;
        y += dy;
    }
    for (y = 0; y < ROOM_H; y++)
    {
        for (x = 0; x < ROOM_W; x++)
        {
            s32 mirror = FindMirror(room, x + 1, y + room->top);
            u32 look = beam[y][x];

            if (mirror >= 0)
                look = (mirrors & (1 << mirror)) ? (look ? 2 : 3) : (look ? 1 : 0);
            SetCell(x + 1, y + room->top, sStarCells[id][y][x][look]);
        }
    }
    return reached;
}

static void DrawCrystal(u32 id, bool32 lit)
{
    const struct StarRoom *room = &sStarRooms[id];

    SetCell(room->goalX, room->goalY, room->goal[lit]);
    SetCell(room->gateX, room->top - 2, room->gate[lit][0]);
    SetCell(room->gateX, room->top - 1, room->gate[lit][1]);
}

// A crystal that shines keeps shining, so nobody can lock themselves in or out.
void StarGym_Draw(void)
{
    u32 done = FlagGet(FLAG_BADGE06_GET) ? ARRAY_COUNT(sStarRooms) : VarGet(VAR_TEMP_A);

    gSpecialVar_Result = 0;
    for (u32 i = 0; i < ARRAY_COUNT(sStarRooms); i++)
    {
        if (DrawRoom(i, i <= done) && i == done)
        {
            done++;
            VarSet(VAR_TEMP_A, done);
            gSpecialVar_Result = done; // this one is new
        }
        DrawCrystal(i, i < done);
    }
}

// The mirror in front of the player goes round by a quarter
void StarGym_Turn(void)
{
    s16 x, y;

    GetXYCoordsOneStepInFrontOfPlayer(&x, &y);
    for (u32 i = 0; i < ARRAY_COUNT(sStarRooms); i++)
    {
        s32 mirror = FindMirror(&sStarRooms[i], x - MAP_OFFSET, y - MAP_OFFSET);

        if (mirror >= 0)
            VarSet(VAR_TEMP_9, VarGet(VAR_TEMP_9) ^ (1 << (sStarRooms[i].firstBit + mirror)));
    }
    StarGym_Draw();
}
