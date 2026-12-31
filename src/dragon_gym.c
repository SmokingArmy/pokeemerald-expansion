// The Dragon Gym of Crownreach: red decks in a dark tower, and an old dragon that lies between them.
// People walk over its back. Every drum calls it to another bed. VAR_TEMP_9 holds the bed, counted from the first one.
#include "global.h"
#include "event_data.h"
#include "event_scripts.h"
#include "field_camera.h"
#include "fieldmap.h"
#include "random.h"
#include "script.h"
#include "sound.h"
#include "task.h"
#include "constants/songs.h"
#include "constants/vars.h"

#include "data/dragon_gym.h"

enum { NORTH_, EAST_, SOUTH_, WEST_ };
enum { PIECE_STRAIGHT = 0, PIECE_CORNER = 2, PIECE_HEAD = 6, PIECE_TAIL = 10 };

static u32 GetBed(void)
{
    return (VarGet(VAR_TEMP_9) + DRAGON_FIRST_BED) % ARRAY_COUNT(sBeds);
}

static u32 GetDirection(const u8 *from, const u8 *to)
{
    if (to[1] < from[1])
        return NORTH_;
    if (to[0] > from[0])
        return EAST_;
    if (to[1] > from[1])
        return SOUTH_;
    return WEST_;
}

// Which piece lies on square i when the dragon reaches from square 'tail' to square 'head' of its bed?
static u32 GetPiece(u32 bed, u32 i, u32 tail, u32 head)
{
    u32 back, front;

    if (i == head)
        return PIECE_HEAD + (i == 0 ? GetDirection(sBeds[bed][0], sBeds[bed][1]) : GetDirection(sBeds[bed][i - 1], sBeds[bed][i]));
    front = GetDirection(sBeds[bed][i], sBeds[bed][i + 1]);
    if (i == tail)
        return PIECE_TAIL + front;
    back = GetDirection(sBeds[bed][i], sBeds[bed][i - 1]);
    if ((back + 2) % 4 == front)
        return PIECE_STRAIGHT + front % 2;
    if (back > front)
    {
        u32 swap = back;

        back = front;
        front = swap;
    }
    return PIECE_CORNER + (back == NORTH_ && front == WEST_ ? 3 : back);
}

static const u8 sOutside[] = {2, 0, 1, 3}; // where it bends, one quarter of the square is empty

static void SetSquare(u32 bed, u32 i, s32 piece, bool32 draw)
{
    for (u32 k = 0; k < 4; k++)
    {
        s32 x = sBeds[bed][i][0] * 2 + k % 2, y = sBeds[bed][i][1] * 2 + k / 2;
        u32 block;
        bool32 beside = piece >= PIECE_CORNER && piece < PIECE_HEAD && k == sOutside[piece - PIECE_CORNER];

        if (piece < 0) // nothing but the dark again
            block = gMapHeader.mapLayout->map[x + y * gMapHeader.mapLayout->width] | MAPGRID_IMPASSABLE;
        else
            block = sDragonPieces[piece][k] | (3 << MAPGRID_ELEVATION_SHIFT) | (piece >= PIECE_HEAD || beside ? MAPGRID_IMPASSABLE : 0);
        MapGridSetMetatileEntryAt(x + MAP_OFFSET, y + MAP_OFFSET, block);
        if (draw)
            CurrentMapDrawMetatileAt(x + MAP_OFFSET, y + MAP_OFFSET);
    }
}

// callnative
void DragonGym_Draw(void)
{
    u32 bed = GetBed();

    for (u32 i = 0; i < sBedLength[bed]; i++)
        SetSquare(bed, i, GetPiece(bed, i, 0, sBedLength[bed] - 1), FALSE);
}

#define tBed   data[0]
#define tNext  data[1]
#define tStep  data[2]
#define tTimer data[3]

// First it slips off its old bed, tail last; then it comes up out of the dark, head first
static void Task_DragonMoves(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    u32 bed = tBed, length;

    SetCameraPanning(0, tTimer % 4 < 2);
    if (++tTimer % (tNext >= 0 ? 2 : 4) != 0)
        return;
    length = sBedLength[bed];
    if (tNext >= 0) // away
    {
        if (tStep < length)
        {
            SetSquare(bed, tStep, -1, TRUE);
            tStep++;
            if (tStep < length - 1)
                SetSquare(bed, tStep, PIECE_TAIL + GetDirection(sBeds[bed][tStep], sBeds[bed][tStep + 1]), TRUE);
        }
        else if (++tStep > length + 6)
        {
            tBed = tNext;
            tNext = -1;
            tStep = 0;
            PlaySE(SE_M_DRAGON_RAGE);
        }
        return;
    }
    if (tStep < length)
    {
        SetSquare(bed, tStep, GetPiece(bed, tStep, 0, tStep), TRUE);
        if (tStep > 0)
            SetSquare(bed, tStep - 1, GetPiece(bed, tStep - 1, 0, tStep), TRUE);
        tStep++;
        return;
    }
    SetCameraPanning(0, 0);
    InstallCameraPanAheadCallback();
    DestroyTask(taskId);
    ScriptContext_Enable();
}

// special, then waitstate: VAR_0x8004 = the bed the drum calls it to. VAR_RESULT: FALSE if it lies there already
void DragonGym_Call(void)
{
    u32 bed = GetBed(), next = gSpecialVar_0x8004;
    u8 taskId;

    gSpecialVar_Result = bed != next;
    taskId = CreateTask(Task_DragonMoves, 80);
    gTasks[taskId].tBed = bed;
    gTasks[taskId].tNext = next;
    if (bed == next) // it only lifts its head and sighs
    {
        gTasks[taskId].tNext = -1;
        gTasks[taskId].tStep = sBedLength[bed];
    }
    SetCameraPanningCallback(NULL);
    VarSet(VAR_TEMP_9, (next + ARRAY_COUNT(sBeds) - DRAGON_FIRST_BED) % ARRAY_COUNT(sBeds));
}
