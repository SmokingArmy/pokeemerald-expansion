#include "global.h"
#include "blue_world.h"
#include "event_data.h"
#include "fieldmap.h"
#include "overworld.h"
#include "palette.h"
#include "script.h"
#include "silver_world.h"
#include "task.h"
#include "constants/flags.h"
#include "constants/layouts.h"
#include "constants/map_groups.h"
#include "constants/rgb.h"
#include "constants/vars.h"

// The lake village: a world drawn in the colours of the second handheld, four to a tile.
// It rains there until the red GYARADOS is calm. Then the light comes back.

#define SILVER_CALM 6 // VAR_SILVER_STATE
#define FULL_LIGHT  32

extern const u8 SLake_Mast1[];
extern const u8 SLake_Mast2[];
extern const u8 SLake_Mast3[];

static const struct {u16 flag; u8 x, y; const u8 *script;} sMasts[] =
{
    {FLAG_SILVER_MAST_1, 4, 12, SLake_Mast1},
    {FLAG_SILVER_MAST_2, 22, 1, SLake_Mast2},
    {FLAG_SILVER_MAST_3, 36, 14, SLake_Mast3},
};

static EWRAM_DATA u8 sLight = 0; // while the clouds open: 1 to FULL_LIGHT

bool32 InSilverWorld(void)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_SILVER_LAKE);
}

// Worlds that are older than the player's own: no phone, no way to fly home, plain text boxes
bool32 InOldWorld(void)
{
    return InBlueWorld() || InSilverWorld();
}

bool32 IsSilverRain(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_SILVER_LAKE && VarGet(VAR_SILVER_STATE) < SILVER_CALM && sLight == 0;
}

// Rain takes away red first and blue last
void SilverWorld_SetLight(void)
{
    static const u8 sRainLight[] = {180, 195, 235}; // of 256
    const struct MapLayout *layout = gMapHeader.mapLayout;
    u32 light;

    if (gMapHeader.mapLayoutId != LAYOUT_SILVER_LAKE)
        return;
    light = sLight != 0 ? sLight : VarGet(VAR_SILVER_STATE) < SILVER_CALM ? 0 : FULL_LIGHT;
    if (light == FULL_LIGHT && sLight == 0)
        return;
    for (u32 pal = 0; pal < 13; pal++)
    {
        const u16 *src = pal < NUM_PALS_IN_PRIMARY ? layout->primaryTileset->palettes[pal] : layout->secondaryTileset->palettes[pal];

        for (u32 i = 1; i < 16; i++)
        {
            u32 r = GET_R(src[i]) * (sRainLight[0] + (256 - sRainLight[0]) * light / FULL_LIGHT) / 256;
            u32 g = GET_G(src[i]) * (sRainLight[1] + (256 - sRainLight[1]) * light / FULL_LIGHT) / 256;
            u32 b = GET_B(src[i]) * (sRainLight[2] + (256 - sRainLight[2]) * light / FULL_LIGHT) / 256;

            gPlttBufferUnfaded[BG_PLTT_ID(pal) + i] = RGB(r, g, b);
            if (sLight != 0)
                gPlttBufferFaded[BG_PLTT_ID(pal) + i] = RGB(r, g, b);
        }
    }
}

static void Task_CloudsOpen(u8 taskId)
{
    if (++gTasks[taskId].data[0] % 4 != 0)
        return;
    sLight++;
    SilverWorld_SetLight();
    if (sLight >= FULL_LIGHT)
    {
        sLight = 0;
        DestroyTask(taskId);
        ScriptContext_Enable();
    }
}

// Special with waitstate. The script sets VAR_SILVER_STATE first.
void SilverCloudsOpen(void)
{
    sLight = 1;
    CreateTask(Task_CloudsOpen, 10);
}

// How loud the radio hums: 0 far away, 4 on top of the nearest mast that is still sending
u32 GetSilverSignal(void)
{
    u32 best = 0xFF;

    if (gMapHeader.mapLayoutId != LAYOUT_SILVER_LAKE || VarGet(VAR_SILVER_STATE) != 4)
        return 0xFF;
    for (u32 i = 0; i < ARRAY_COUNT(sMasts); i++)
    {
        s32 dx = abs(sMasts[i].x - gSaveBlock1Ptr->pos.x), dy = abs(sMasts[i].y - gSaveBlock1Ptr->pos.y);
        u32 distance = max(dx, dy) + min(dx, dy) / 2;

        if (!FlagGet(sMasts[i].flag) && distance < best)
            best = distance;
    }
    return best <= 3 ? 4 : best <= 7 ? 3 : best <= 12 ? 2 : best <= 18 ? 1 : 0;
}

bool32 TryFindSilverMast(void)
{
    if (gMapHeader.mapLayoutId != LAYOUT_SILVER_LAKE || VarGet(VAR_SILVER_STATE) != 4)
        return FALSE;
    for (u32 i = 0; i < ARRAY_COUNT(sMasts); i++)
    {
        s32 dx = abs(sMasts[i].x - gSaveBlock1Ptr->pos.x), dy = abs(sMasts[i].y - gSaveBlock1Ptr->pos.y);

        if (!FlagGet(sMasts[i].flag) && dx + dy == 1)
        {
            ScriptContext_SetupScript(sMasts[i].script);
            return TRUE;
        }
    }
    return FALSE;
}

// Pokemon of that world: white, black and two colours between them
const u16 *SilverWorld_FourColors(const u16 *palette, u16 *buffer)
{
    u32 sum[2][4] = {0}, light[16];
    u16 middle[2];

    for (u32 i = 0; i < 16; i++)
    {
        light[i] = (GET_R(palette[i]) * 77 + GET_G(palette[i]) * 151 + GET_B(palette[i]) * 28) / 256;
        if (i != 0 && light[i] >= 5 && light[i] < 26)
        {
            u32 k = light[i] >= 14 ? 0 : 1;

            sum[k][0] += GET_R(palette[i]);
            sum[k][1] += GET_G(palette[i]);
            sum[k][2] += GET_B(palette[i]);
            sum[k][3]++;
        }
    }
    for (u32 k = 0; k < 2; k++)
        middle[k] = sum[k][3] == 0 ? (k == 0 ? RGB(22, 22, 22) : RGB(10, 10, 11)) : RGB(sum[k][0] / sum[k][3], sum[k][1] / sum[k][3], sum[k][2] / sum[k][3]);
    for (u32 i = 0; i < 16; i++)
        buffer[i] = light[i] >= 26 ? RGB(31, 31, 31) : light[i] >= 14 ? middle[0] : light[i] >= 5 ? middle[1] : RGB(3, 2, 3);
    return buffer;
}
