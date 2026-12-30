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

// 0 to 191 around the colour wheel
static s32 GetHue(u16 color)
{
    s32 r = GET_R(color), g = GET_G(color), b = GET_B(color);
    s32 most = max(r, max(g, b)), spread = most - min(r, min(g, b));

    if (spread == 0)
        return 0;
    if (most == r)
        return (192 + 32 * (g - b) / spread) % 192;
    if (most == g)
        return 64 + 32 * (b - r) / spread;
    return 128 + 32 * (r - g) / spread;
}

static bool32 IsHueClose(s32 a, s32 b)
{
    s32 distance = abs(a - b);

    return min(distance, 192 - distance) <= 20;
}

// Pokemon of that world: white, black and two colours between them.
// Each of the two is the one that covers most of the picture, never a mix of different colours.
const u16 *SilverWorld_FourColors(const u16 *palette, u16 *buffer, const u8 *pic)
{
    u32 count[16] = {0}, weight[16], light[16];
    s32 hue[16];
    u16 middle[2] = {RGB(20, 20, 20), RGB(9, 9, 9)};

    for (u32 i = 0; i < MON_PIC_SIZE; i++)
    {
        count[pic[i] & 0xF]++;
        count[pic[i] >> 4]++;
    }
    for (u32 i = 0; i < 16; i++)
    {
        u32 r = GET_R(palette[i]), g = GET_G(palette[i]), b = GET_B(palette[i]);

        light[i] = (r * 77 + g * 151 + b * 28) / 256;
        weight[i] = count[i] * (4 + max(r, max(g, b)) - min(r, min(g, b)));
        hue[i] = GetHue(palette[i]);
    }
    for (u32 k = 0; k < 2; k++)
    {
        u32 lowest = k == 0 ? 14 : 5, highest = k == 0 ? 25 : 13;
        u32 best = 0, bestSum = 0, sum[3] = {0};

        for (u32 i = 1; i < 16; i++)
        {
            u32 total = 0;

            if (light[i] < lowest || light[i] > highest)
                continue;
            for (u32 j = 1; j < 16; j++)
            {
                if (light[j] >= lowest && light[j] <= highest && IsHueClose(hue[i], hue[j]))
                    total += weight[j];
            }
            if (total > bestSum)
                best = i, bestSum = total;
        }
        if (bestSum == 0)
            continue;
        for (u32 j = 1; j < 16; j++)
        {
            if (light[j] >= lowest && light[j] <= highest && IsHueClose(hue[best], hue[j]))
            {
                sum[0] += GET_R(palette[j]) * weight[j];
                sum[1] += GET_G(palette[j]) * weight[j];
                sum[2] += GET_B(palette[j]) * weight[j];
            }
        }
        // A little stronger than the average
        s32 r = sum[0] / bestSum, g = sum[1] / bestSum, b = sum[2] / bestSum;
        s32 grey = (r * 77 + g * 151 + b * 28) / 256;

        r = grey + (r - grey) * 5 / 4;
        g = grey + (g - grey) * 5 / 4;
        b = grey + (b - grey) * 5 / 4;
        middle[k] = RGB(min(31, max(0, r)), min(31, max(0, g)), min(31, max(0, b)));
    }
    for (u32 i = 0; i < 16; i++)
        buffer[i] = light[i] >= 26 ? RGB(31, 31, 31) : light[i] >= 14 ? middle[0] : light[i] >= 5 ? middle[1] : RGB(3, 2, 3);
    return buffer;
}
