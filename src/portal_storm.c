#include "global.h"
#include "portal_storm.h"
#include "event_data.h"
#include "field_weather.h"
#include "overworld.h"
#include "palette.h"
#include "task.h"
#include "constants/maps.h"
#include "constants/map_groups.h"
#include "constants/rgb.h"
#include "constants/vars.h"

// The sky over the first portal: a violet dusk that fades in and out, plus a white flash.
// The darkness rides on the day/night tint, so screen fades, menus and warps all keep it.

static const struct BlendSettings sStormBlend = {.blendColor = 0xC88C80, .coeff = 12, .isTint = TRUE};

static const u16 sStormFogPalette[16] =
{
    RGB(0, 0, 0), RGB(6, 4, 15), RGB(6, 4, 15), RGB(6, 4, 15),
    RGB(6, 4, 15), RGB(8, 6, 16), RGB(10, 8, 18), RGB(12, 9, 19),
    RGB(14, 11, 21), RGB(16, 13, 22), RGB(18, 15, 24), RGB(20, 17, 25),
    RGB(22, 19, 27), RGB(24, 20, 28), RGB(26, 22, 30), RGB(28, 24, 31),
};

static bool32 OnPortalMap(void)
{
    if (gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_LITTLEROOT_TOWN)
     && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_LITTLEROOT_TOWN))
        return TRUE;
    if (gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_EVERMERE_LAKESIDE)
     && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_EVERMERE_LAKESIDE))
        return TRUE;
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_EVERMERE_STARTER_GROVE)
        && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_EVERMERE_STARTER_GROVE);
}

u32 PortalStorm_Level(void)
{
    return OnPortalMap() ? min(VarGet(VAR_PORTAL_STORM), PORTAL_STORM_MAX) : 0;
}

void PortalStorm_ApplyToTimeBlend(void)
{
    u32 level = PortalStorm_Level();

    if (level == 0)
        return;
    if (gTimeBlend.weight < 128)
        gTimeBlend.startBlend = gTimeBlend.endBlend;
    gTimeBlend.endBlend = sStormBlend;
    gTimeBlend.weight = 256 - level * 16;
}

const u16 *PortalStorm_FogPalette(void)
{
    return PortalStorm_Level() ? sStormFogPalette : gFogPalette;
}

static void Refresh(void)
{
    UpdateTimeOfDay(TRUE);
    ApplyWeatherColorMapIfIdle(gWeather.colorMapIndex);
}

#define tTimer data[0]
#define tStep  data[1]

static void Task_PortalStorm(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    s32 level;

    if (gPaletteFade.active || ++tTimer < 4)
        return;
    tTimer = 0;
    level = VarGet(VAR_PORTAL_STORM) + tStep;
    if (level < 0)
        level = 0;
    if (level > PORTAL_STORM_MAX)
        level = PORTAL_STORM_MAX;
    VarSet(VAR_PORTAL_STORM, level);
    Refresh();
    if (level == 0 || level == PORTAL_STORM_MAX)
        DestroyTask(taskId);
}

static void StartStormTask(s32 step)
{
    u8 taskId = FindTaskIdByFunc(Task_PortalStorm);

    if (taskId == TASK_NONE)
        taskId = CreateTask(Task_PortalStorm, 80);
    gTasks[taskId].tTimer = 0;
    gTasks[taskId].tStep = step;
}

void StartPortalStorm(void)
{
    StartStormTask(1);
}

void EndPortalStorm(void)
{
    StartStormTask(-1);
}

static void Task_RefreshWhenIdle(u8 taskId)
{
    if (gPaletteFade.active || gWeather.palProcessingState != WEATHER_PAL_STATE_IDLE)
        return;
    Refresh();
    DestroyTask(taskId);
}

// Walking across a map edge has no screen fade, so the sky has to be brought up to date by hand.
void PortalStorm_OnMapConnection(void)
{
    if (PortalStorm_Level() || gTimeBlend.endBlend.blendColor == sStormBlend.blendColor)
        CreateTask(Task_RefreshWhenIdle, 81);
}

static void Task_PortalFlash(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    Refresh();
    DestroyTask(taskId);
}

void PortalFlash(void)
{
    BeginTimeOfDayPaletteFade(PALETTES_ALL, 1, 16, 0, &gTimeBlend.startBlend, &gTimeBlend.endBlend, gTimeBlend.weight, RGB_WHITEALPHA);
    CreateTask(Task_PortalFlash, 81);
}

// The portal glows and pulses while the storm is up. Called every frame from the tileset animation.
void PortalStorm_PulseGlow(u32 timer)
{
    static const u8 sPulse[16] = {1, 1, 2, 3, 4, 5, 6, 6, 7, 6, 6, 5, 4, 3, 2, 1};
    u32 level = PortalStorm_Level();

    if (level < PORTAL_STORM_MAX || gPaletteFade.active || timer % 4 != 0)
        return;
    BlendPalettes(1 << PORTAL_BG_PALETTE, sPulse[(timer / 4) % 16], RGB(24, 28, 31));
}
