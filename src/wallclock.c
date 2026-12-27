#include "global.h"
#include "bg.h"
#include "clock.h"
#include "gpu_regs.h"
#include "main.h"
#include "menu.h"
#include "palette.h"
#include "rtc.h"
#include "scanline_effect.h"
#include "sound.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "wallclock.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "nexus_clock_assets.h"

// Isolated full-screen clock: BG3 artwork, BG0 opaque text and live digits.
// No global window palettes or field dialogue hooks are changed.
enum { WIN_TIME, WIN_PROMPT };
enum { MODE_SET, MODE_CONFIRM, MODE_VIEW };
#define tHours data[0]
#define tMinutes data[1]
#define tHeldFrames data[2]
#define tDirection data[3]
#define tChoice data[4]
#define tMode data[5]

static const struct BgTemplate sBgs[] = {
    { .bg = 0, .charBaseIndex = 2, .mapBaseIndex = 31, .priority = 0 },
    { .bg = 3, .charBaseIndex = 0, .mapBaseIndex = 15, .priority = 2 },
};
static const struct WindowTemplate sWindows[] = {
    { .bg = 0, .tilemapLeft = 5, .tilemapTop = 6, .width = 20, .height = 5, .paletteNum = 14, .baseBlock = 1 },
    { .bg = 0, .tilemapLeft = 2, .tilemapTop = 15, .width = 26, .height = 4, .paletteNum = 14, .baseBlock = 101 },
    DUMMY_WIN_TEMPLATE,
};
static const u8 sWhite[] = {0, 9, 11};
static const u8 sGold[] = {0, 10, 11};
static const u8 sAdjust[] = _("LEFT / RIGHT");
static const u8 sConfirm[] = _("A: CONFIRM");
static const u8 sLocalTime[] = _("LOCAL TIME");
static const u8 sExit[] = _("A / B: CANCEL");
static const u8 sDigitMasks[] = {0x3F, 6, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 7, 0x7F, 0x6F};
static const u8 sSegments[][4] = {
    {4,0,14,3}, {18,3,3,12}, {18,18,3,12}, {4,30,14,3},
    {1,18,3,12}, {1,3,3,12}, {4,15,14,3},
};

static void Task_Clock(u8 taskId);
static void Task_ExitClock(u8 taskId);

static void VBlankCB_Clock(void)
{
    TransferPlttBuffer();
}

static void CB2_Clock(void)
{
    RunTasks();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void DrawDigit(u8 digit, u8 x)
{
    u8 i;
    for (i = 0; i < ARRAY_COUNT(sSegments); i++)
    {
        const u8 *r = sSegments[i];
        bool32 active = sDigitMasks[digit] & (1 << i);
        FillWindowPixelRect(WIN_TIME, active ? 7 : 3, x + r[0], 7 + r[1], r[2], r[3]);
        if (active)
            FillWindowPixelRect(WIN_TIME, 9, x + r[0], 7 + r[1], r[2], 1);
    }
}

static void DrawTime(u8 taskId)
{
    u16 hours = gTasks[taskId].tHours;
    u16 minutes = gTasks[taskId].tMinutes;
    FillWindowPixelBuffer(WIN_TIME, PIXEL_FILL(0));
    DrawDigit(hours / 10, 25);
    DrawDigit(hours % 10, 50);
    DrawDigit(minutes / 10, 86);
    DrawDigit(minutes % 10, 111);
    FillWindowPixelRect(WIN_TIME, 8, 77, 17, 4, 4);
    FillWindowPixelRect(WIN_TIME, 8, 77, 29, 4, 4);
    CopyWindowToVram(WIN_TIME, COPYWIN_GFX);
}

static void PrintPrompt(const u8 *str, u8 x, u8 y, const u8 *colors)
{
    AddTextPrinterParameterized3(WIN_PROMPT, FONT_NORMAL, x, y, colors, TEXT_SKIP_DRAW, str);
}

static void PrintCentered(const u8 *str, u8 y, const u8 *colors)
{
    s32 width = GetStringWidth(FONT_NORMAL, str, 0);
    PrintPrompt(str, width < 208 ? (208 - width) / 2 : 0, y, colors);
}

static void DrawPrompt(u8 taskId)
{
    u8 i, x;
    FillWindowPixelBuffer(WIN_PROMPT, PIXEL_FILL(0));
    switch (gTasks[taskId].tMode)
    {
    case MODE_SET:
        PrintCentered(sAdjust, 0, sWhite);
        PrintCentered(sConfirm, 14, sGold);
        break;
    case MODE_VIEW:
        PrintCentered(sLocalTime, 0, sWhite);
        PrintCentered(sExit, 14, sGold);
        break;
    case MODE_CONFIRM:
        PrintPrompt(gText_IsThisTheCorrectTime, 6, 0, sWhite);
        PrintPrompt(gText_Yes, 46, 14, gTasks[taskId].tChoice == 0 ? sGold : sWhite);
        PrintPrompt(gText_No, 129, 14, gTasks[taskId].tChoice == 1 ? sGold : sWhite);
        x = gTasks[taskId].tChoice == 0 ? 37 : 120;
        for (i = 0; i < 4; i++)
            FillWindowPixelRect(WIN_PROMPT, 8, x + i, 19 + i, 1, 7 - i * 2 > 0 ? 7 - i * 2 : 1);
        break;
    }
    CopyWindowToVram(WIN_PROMPT, COPYWIN_GFX);
}

static void StartClock(bool32 view)
{
    u8 i, taskId;
    SetVBlankCallback(NULL);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_FORCED_BLANK);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDALPHA, 0);
    SetGpuReg(REG_OFFSET_BLDY, 0);
    SetGpuReg(REG_OFFSET_WININ, 0);
    SetGpuReg(REG_OFFSET_WINOUT, 0);
    ScanlineEffect_Stop();
    ResetTasks();
    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetPaletteFade();
    ClearScheduledBgCopiesToVram();
    DmaClearLarge16(3, (void *)VRAM, VRAM_SIZE, 0x1000);
    DmaClear32(3, (void *)OAM, OAM_SIZE);
    DmaClear16(3, (void *)PLTT, PLTT_SIZE);
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgs, ARRAY_COUNT(sBgs));
    for (i = 0; i < 4; i++)
    {
        ChangeBgX(i, 0, BG_COORD_SET);
        ChangeBgY(i, 0, BG_COORD_SET);
    }
    InitWindows(sWindows);
    DeactivateAllTextPrinters();
    DmaCopy16(3, sClockTiles, (void *)BG_CHAR_ADDR(0), sizeof(sClockTiles));
    DmaCopy16(3, sClockMap, (void *)BG_SCREEN_ADDR(15), sizeof(sClockMap));
    LoadPalette(sClockPalette, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
    LoadPalette(sClockPalette, BG_PLTT_ID(14), PLTT_SIZE_4BPP);
    if (view)
        RtcCalcLocalTime();
    taskId = CreateTask(Task_Clock, 0);
    gTasks[taskId].tHours = gLocalTime.hours % 24;
    gTasks[taskId].tMinutes = gLocalTime.minutes % 60;
    gTasks[taskId].tMode = view ? MODE_VIEW : MODE_SET;
    PutWindowTilemap(WIN_TIME);
    PutWindowTilemap(WIN_PROMPT);
    DrawTime(taskId);
    DrawPrompt(taskId);
    ScheduleBgCopyTilemapToVram(0);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
    TransferPlttBuffer();
    EnableInterrupts(INTR_FLAG_VBLANK);
    SetVBlankCallback(VBlankCB_Clock);
    SetMainCallback2(CB2_Clock);
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    ShowBg(0);
    ShowBg(3);
}

void CB2_StartWallClock(void)
{
    StartClock(FALSE);
}

void CB2_ViewWallClock(void)
{
    StartClock(TRUE);
}

static void BeginExit(u8 taskId)
{
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    gTasks[taskId].func = Task_ExitClock;
}

static void AdvanceTime(u8 taskId, s8 direction)
{
    s32 time = gTasks[taskId].tHours * 60 + gTasks[taskId].tMinutes + direction;
    if (time < 0)
        time += 1440;
    else if (time >= 1440)
        time -= 1440;
    gTasks[taskId].tHours = time / 60;
    gTasks[taskId].tMinutes = time % 60;
    DrawTime(taskId);
}

static void Task_Clock(u8 taskId)
{
    s8 direction = 0;
    u16 held;
    if (gPaletteFade.active)
        return;
    switch (gTasks[taskId].tMode)
    {
    case MODE_VIEW:
        RtcCalcLocalTime();
        if (gTasks[taskId].tHours != gLocalTime.hours || gTasks[taskId].tMinutes != gLocalTime.minutes)
        {
            gTasks[taskId].tHours = gLocalTime.hours % 24;
            gTasks[taskId].tMinutes = gLocalTime.minutes % 60;
            DrawTime(taskId);
        }
        if (JOY_NEW(A_BUTTON | B_BUTTON))
            BeginExit(taskId);
        break;
    case MODE_CONFIRM:
        if (JOY_NEW(B_BUTTON))
        {
            PlaySE(SE_SELECT);
            gTasks[taskId].tMode = MODE_SET;
            DrawPrompt(taskId);
        }
        else if (JOY_NEW(A_BUTTON))
        {
            PlaySE(SE_SELECT);
            if (gTasks[taskId].tChoice == 0)
            {
                RtcInitLocalTimeOffset(gTasks[taskId].tHours, gTasks[taskId].tMinutes);
                BeginExit(taskId);
            }
            else
            {
                gTasks[taskId].tMode = MODE_SET;
                DrawPrompt(taskId);
            }
        }
        else if (JOY_NEW(DPAD_LEFT | DPAD_UP) && gTasks[taskId].tChoice != 0)
        {
            gTasks[taskId].tChoice = 0;
            PlaySE(SE_SELECT);
            DrawPrompt(taskId);
        }
        else if (JOY_NEW(DPAD_RIGHT | DPAD_DOWN) && gTasks[taskId].tChoice != 1)
        {
            gTasks[taskId].tChoice = 1;
            PlaySE(SE_SELECT);
            DrawPrompt(taskId);
        }
        break;
    case MODE_SET:
        if (JOY_NEW(A_BUTTON))
        {
            gTasks[taskId].tMode = MODE_CONFIRM;
            gTasks[taskId].tChoice = 1; // Original default is NO.
            gTasks[taskId].tHeldFrames = 0;
            gTasks[taskId].tDirection = 0;
            DrawPrompt(taskId);
            break;
        }
        if (JOY_HELD(DPAD_LEFT)) direction = -1;
        if (JOY_HELD(DPAD_RIGHT)) direction = 1;
        if (direction == 0 || direction != gTasks[taskId].tDirection)
            gTasks[taskId].tHeldFrames = 0;
        gTasks[taskId].tDirection = direction;
        if (direction != 0)
        {
            held = gTasks[taskId].tHeldFrames;
            // Immediate single minute, then accelerate to one minute/frame.
            if (held == 0 || (held >= 60) || (held >= 30 && held % 3 == 0) || (held >= 12 && held % 6 == 0))
                AdvanceTime(taskId, direction);
            if (held < 120)
                gTasks[taskId].tHeldFrames++;
        }
        break;
    }
}

static void Task_ExitClock(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        FreeAllWindowBuffers();
        DestroyTask(taskId);
        SetMainCallback2(gMain.savedCallback);
    }
}
