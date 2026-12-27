#include "global.h"
#include "battle.h"
#include "config/quickstart.h"
#include "quickstart.h"
#include "title_screen.h"
#include "multiverse_title_screen.h"
#include "clear_save_data_menu.h"
#include "event_data.h"
#include "intro.h"
#include "m4a.h"
#include "gba/m4a_internal.h"
#include "main.h"
#include "main_menu.h"
#include "reset_rtc_screen.h"
#include "berry_fix_program.h"
#include "sound.h"
#include "task.h"
#include "sprite.h"
#include "palette.h"
#include "scanline_effect.h"
#include "gpu_regs.h"
#include "constants/rgb.h"
#include "constants/songs.h"

#define CLEAR_SAVE_BUTTON_COMBO (B_BUTTON | SELECT_BUTTON | DPAD_UP)
#define RESET_RTC_BUTTON_COMBO (B_BUTTON | SELECT_BUTTON | DPAD_LEFT)
#define BERRY_UPDATE_BUTTON_COMBO (B_BUTTON | SELECT_BUTTON)

static void MainCB2(void);
static void Task_TitleScreenPhase3(u8 taskId);
static void CB2_GoToMainMenu(void);
static void CB2_GoToClearSaveDataScreen(void);
static void CB2_GoToResetRtcScreen(void);
static void CB2_GoToBerryFixScreen(void);
static void CB2_GoToCopyrightScreen(void);

const u16 gTitleScreenAlphaBlend[64] =
{
    BLDALPHA_BLEND(16, 0), BLDALPHA_BLEND(16, 1),
    BLDALPHA_BLEND(16, 2), BLDALPHA_BLEND(16, 3),
    BLDALPHA_BLEND(16, 4), BLDALPHA_BLEND(16, 5),
    BLDALPHA_BLEND(16, 6), BLDALPHA_BLEND(16, 7),
    BLDALPHA_BLEND(16, 8), BLDALPHA_BLEND(16, 9),
    BLDALPHA_BLEND(16, 10), BLDALPHA_BLEND(16, 11),
    BLDALPHA_BLEND(16, 12), BLDALPHA_BLEND(16, 13),
    BLDALPHA_BLEND(16, 14), BLDALPHA_BLEND(16, 15),
    BLDALPHA_BLEND(15, 16), BLDALPHA_BLEND(14, 16),
    BLDALPHA_BLEND(13, 16), BLDALPHA_BLEND(12, 16),
    BLDALPHA_BLEND(11, 16), BLDALPHA_BLEND(10, 16),
    BLDALPHA_BLEND(9, 16), BLDALPHA_BLEND(8, 16),
    BLDALPHA_BLEND(7, 16), BLDALPHA_BLEND(6, 16),
    BLDALPHA_BLEND(5, 16), BLDALPHA_BLEND(4, 16),
    BLDALPHA_BLEND(3, 16), BLDALPHA_BLEND(2, 16),
    BLDALPHA_BLEND(1, 16), BLDALPHA_BLEND(0, 16),
    [32 ... 63] = BLDALPHA_BLEND(0, 16)
};

/*
 * This title-screen replacement intentionally keeps the Emerald input task
 * and its destination callbacks, but replaces the old tiled BG/OBJ intro.
 * The FRLG implementation remains owned by title_screen_frlg.c.
 */
void CB2_InitTitleScreen(void)
{
    if (IS_FRLG)
    {
        CB2_InitTitleScreenFrlg();
        return;
    }

    switch (gMain.state)
    {
    case 0:
    default:
        SetVBlankCallback(NULL);
        SetGpuReg(REG_OFFSET_DISPCNT, 0);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDALPHA, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
        DmaFill32(3, 0, (void *)OAM, OAM_SIZE);
        ResetPaletteFade();
        ResetTasks();
        ResetSpriteData();
        FreeAllSpritePalettes();
        ScanlineEffect_Stop();
        gMain.state = 1;
        break;
    case 1:
        MultiverseTitleScreen_Init();
        SetVBlankCallback(MultiverseTitleScreen_VBlank);
        m4aSongNumStart(MUS_TITLE);
        CreateTask(Task_TitleScreenPhase3, 0);
        gMain.state = 0;
        SetMainCallback2(MainCB2);
        break;
    }
}

static void MainCB2(void)
{
    RunTasks();
    MultiverseTitleScreen_Update();
}

static void Task_TitleScreenPhase3(u8 taskId)
{
    if (QUICKSTART && JOY_NEW(SELECT_BUTTON))
        Quickstart();

    if (JOY_NEW(A_BUTTON) || JOY_NEW(START_BUTTON))
    {
        FadeOutBGM(4);
        MultiverseTitleScreen_BeginFadeOut(RGB_WHITE);
        SetMainCallback2(CB2_GoToMainMenu);
    }
    else if (JOY_HELD(CLEAR_SAVE_BUTTON_COMBO) == CLEAR_SAVE_BUTTON_COMBO)
    {
        MultiverseTitleScreen_Shutdown();
        SetVBlankCallback(NULL);
        SetMainCallback2(CB2_GoToClearSaveDataScreen);
    }
    else if (JOY_HELD(RESET_RTC_BUTTON_COMBO) == RESET_RTC_BUTTON_COMBO
      && CanResetRTC() == TRUE)
    {
        FadeOutBGM(4);
        MultiverseTitleScreen_BeginFadeOut(RGB_BLACK);
        SetMainCallback2(CB2_GoToResetRtcScreen);
    }
    else if (JOY_HELD(BERRY_UPDATE_BUTTON_COMBO) == BERRY_UPDATE_BUTTON_COMBO)
    {
        FadeOutBGM(4);
        MultiverseTitleScreen_BeginFadeOut(RGB_BLACK);
        SetMainCallback2(CB2_GoToBerryFixScreen);
    }
    // Keep the approved title animation on screen after the music ends.
    // A/Start and the existing maintenance button combinations still work.
}

static void CB2_GoToMainMenu(void)
{
    MultiverseTitleScreen_Update();
    if (MultiverseTitleScreen_IsFadeComplete())
    {
        MultiverseTitleScreen_Shutdown();
        SetVBlankCallback(NULL);
        SetMainCallback2(CB2_InitMainMenu);
    }
}

static void CB2_GoToCopyrightScreen(void)
{
    MultiverseTitleScreen_Update();
    if (MultiverseTitleScreen_IsFadeComplete())
    {
        MultiverseTitleScreen_Shutdown();
        SetVBlankCallback(NULL);
        SetMainCallback2(CB2_InitCopyrightScreenAfterTitleScreen);
    }
}

static void CB2_GoToClearSaveDataScreen(void)
{
    SetMainCallback2(CB2_InitClearSaveDataScreen);
}

static void CB2_GoToResetRtcScreen(void)
{
    MultiverseTitleScreen_Update();
    if (MultiverseTitleScreen_IsFadeComplete())
    {
        MultiverseTitleScreen_Shutdown();
        SetVBlankCallback(NULL);
        SetMainCallback2(CB2_InitResetRtcScreen);
    }
}

static void CB2_GoToBerryFixScreen(void)
{
    MultiverseTitleScreen_Update();
    if (MultiverseTitleScreen_IsFadeComplete())
    {
        MultiverseTitleScreen_Shutdown();
        SetVBlankCallback(NULL);
        m4aMPlayAllStop();
        SetMainCallback2(CB2_InitBerryFixProgram);
    }
}
