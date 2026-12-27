#include "global.h"
#include "bg.h"
#include "dma3.h"
#include "gpu_regs.h"
#include "main.h"
#include "menu.h"
#include "multiverse_ui_world.h"
#include "nexus_dialogue.h"
#include "overworld.h"
#include "palette.h"
#include "sound.h"
#include "sprite.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/songs.h"
#include "constants/rgb.h"

// BG2: 8bpp scene, charblocks 0..2 (48 KiB). BG0: native 4bpp text,
// charblock 3; maps at screenblocks 30/31. No full-screen EWRAM buffers.
static const u32 sPrologueTiles[] = INCBIN_U32("graphics/multiverse_intro/prologue_tiles.bin");
static const u32 sPrologueMaps[] = INCBIN_U32("graphics/multiverse_intro/prologue_maps.bin");
static const u32 sProloguePal[] = INCBIN_U32("graphics/multiverse_intro/prologue_pal.bin");
static const u32 sDreamTiles[] = INCBIN_U32("graphics/multiverse_intro/dream_tiles.bin");
static const u32 sDreamMaps[] = INCBIN_U32("graphics/multiverse_intro/dream_maps.bin");
static const u32 sDreamPal[] = INCBIN_U32("graphics/multiverse_intro/dream_pal.bin");
static const u32 sChapterTiles[] = INCBIN_U32("graphics/multiverse_intro/chapter_tiles.bin");
static const u32 sChapterMaps[] = INCBIN_U32("graphics/multiverse_intro/chapter_maps.bin");
static const u32 sChapterPal[] = INCBIN_U32("graphics/multiverse_intro/chapter_pal.bin");
static const u32 sMaleTiles[] = INCBIN_U32("graphics/multiverse_intro/male_tiles.bin");
static const u32 sMaleMaps[] = INCBIN_U32("graphics/multiverse_intro/male_maps.bin");
static const u32 sMalePal[] = INCBIN_U32("graphics/multiverse_intro/male_pal.bin");
static const u32 sFemaleTiles[] = INCBIN_U32("graphics/multiverse_intro/female_tiles.bin");
static const u32 sFemaleMaps[] = INCBIN_U32("graphics/multiverse_intro/female_maps.bin");
static const u32 sFemalePal[] = INCBIN_U32("graphics/multiverse_intro/female_pal.bin");
struct IntroScene
{
    const u32 *tiles;
    const u32 *maps;
    const u32 *pal;
    u16 tileBytes;
    u8 frames;
};
#define SCENE(n) { s##n##Tiles, s##n##Maps, s##n##Pal, sizeof(s##n##Tiles), sizeof(s##n##Maps) / 2048 }
static const struct IntroScene sScenes[] = { SCENE(Prologue), SCENE(Dream), SCENE(Male), SCENE(Chapter), SCENE(Female) };
static const struct BgTemplate sBgs[] =
{
    { .bg = 0, .charBaseIndex = 3, .mapBaseIndex = 31, .screenSize = 0, .paletteMode = 0, .priority = 0 },
    { .bg = 2, .charBaseIndex = 0, .mapBaseIndex = 30, .screenSize = 0, .paletteMode = 1, .priority = 2 },
};
static const struct WindowTemplate sWindows[] =
{
    { .bg = 0, .tilemapLeft = 1, .tilemapTop = 14, .width = 28, .height = 5, .paletteNum = 15, .baseBlock = 1 },
    DUMMY_WIN_TEMPLATE,
};
// Index 0 transparent; shared frame palette with reserved text ink.
static const u16 sTextInk[] __attribute__((aligned(4))) = { RGB(31,31,29), RGB(3,4,6) };
static const u8 sTextColors[] = { 0, 8, 9 };
static const u8 sFallbackTextColors[] = { 2, 8, 9 };
static bool8 sSharedFrame;
#define INTRO_FRAME_TILE 160
static u8 sEndPhase;
static const u8 sDream0[] = _("???: So... You have come\nthis far.");
static const u8 sDream1[] = _("Do you really believe you\ncan save the Multiverse?");
static const u8 sDream2[] = _("There are worlds beyond\nyour understanding.");
static const u8 sDream3[] = _("And still, you dare stand\nin my way?");
static const u8 sDream4[] = _("Then come. Let us see how\nfar your hope will carry you.");
static const u8 sSleep0[] = _("Mmm... No... Wait...");
static const u8 sSleep1[] = _("...Huh? That dream...\nIt felt so real.");
static const u8 sSleep2[] = _("Wait! Did I fall asleep\nat my computer again?");
static const u8 *const sDreamLines[] = {sDream0,sDream1,sDream2,sDream3,sDream4};
static const u8 *const sSleepLines[] = {sSleep0,sSleep1,sSleep2};
static void (*sExit)(void);
static const struct IntroScene *sCurrent;
static const u32 *volatile sPendingMap;
static u16 sAge, sAnimAge;
static u8 sPhase, sStage, sBrightness, sLine, sLastFrame;
static bool8 sTextVisible, sAdvanceShown;
static void IntroTick(void);

static void IntroVBlank(void)
{
    if (sPendingMap != NULL)
    {
        CpuCopy32((const void *)sPendingMap, (void *)BG_SCREEN_ADDR(30), 2048);
        sPendingMap = NULL;
    }
    LoadOam();
    TransferPlttBuffer();
}
static void SetDarkness(u8 value)
{
    SetGpuReg(REG_OFFSET_BLDY, value);
}
static void HideText(void)
{
    DeactivateAllTextPrinters();
    if (sSharedFrame) NexusDialogue_CinematicVisible(FALSE);
    FillBgTilemapBufferRect(0, 0, 0, 13, 30, 7, 0);
    ClearWindowTilemap(0);
    CopyWindowToVram(0, COPYWIN_MAP);
    sTextVisible = FALSE;
}
static void ShowLine(const u8 *str)
{
    if (sSharedFrame)
    {
        NexusDialogue_CinematicVisible(TRUE);
        SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_EFFECT_BLEND | BLDCNT_TGT2_BG2);
        SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(12, 4));
        FillWindowPixelBuffer(0, PIXEL_FILL(0));
    }
    else
    {
        FillWindowPixelBuffer(0, PIXEL_FILL(2));
        MultiverseUI_DrawFrame(0, INTRO_FRAME_TILE, 15, 1, 14, 28, 5);
    }
    PutWindowTilemap(0);
    CopyWindowToVram(0, COPYWIN_FULL);
    AddTextPrinterParameterized4(0, FONT_NORMAL, 9, 9, 0, 1, sSharedFrame ? sTextColors : sFallbackTextColors, 1, str);
    sTextVisible = TRUE;
    sAdvanceShown = FALSE;
}
static void LoadScene(void)
{
    u8 index = sPhase;
    if (sPhase == 2 && gSaveBlock2Ptr->playerGender == FEMALE)
        index = 4;
    sCurrent = &sScenes[index];
    // Hide all layers against a darkened backdrop during the scene upload.
    SetVBlankCallback(NULL);
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG0 | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_OBJ | BLDCNT_TGT1_BD | BLDCNT_EFFECT_DARKEN);
    SetDarkness(16);
    REG_BLDCNT = BLDCNT_TGT1_BG0 | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_OBJ | BLDCNT_TGT1_BD | BLDCNT_EFFECT_DARKEN;
    REG_BLDY = 16;
    REG_DISPCNT = DISPCNT_FORCED_BLANK;
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_FORCED_BLANK);
    sPendingMap = NULL;
    DmaCopy32(3, sCurrent->tiles, (void *)BG_CHAR_ADDR(0), sCurrent->tileBytes);
    CpuCopy32(sCurrent->maps, (void *)BG_SCREEN_ADDR(30), 2048);
    LoadPalette(sCurrent->pal, 0, 480);
    MultiverseUI_LoadFrame(0, INTRO_FRAME_TILE, 15);
    LoadPalette(sTextInk, 248, sizeof(sTextInk));
    if (sPhase == 0 || sPhase == 3)
        FillPalette(0, 6, sizeof(u16));
    TransferPlttBuffer();
    sAge = 0;
    sAnimAge = 0;
    sLastFrame = 0;
    sLine = 0;
    sBrightness = 16;
    sStage = 0;
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG0 | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_OBJ | BLDCNT_TGT1_BD | BLDCNT_EFFECT_DARKEN);
    SetDarkness(16);
    SetVBlankCallback(IntroVBlank);
    BuildOamBuffer();
    LoadOam();
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_BG0_ON | DISPCNT_BG2_ON | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
}
static void IntroStartRange(void (*exitCallback)(void), u8 first, u8 end)
{
    SetMainCallback1(NULL);
    SetVBlankCallback(NULL);
    SetHBlankCallback(NULL);
    REG_DISPCNT = DISPCNT_FORCED_BLANK;
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_FORCED_BLANK);
    SetGpuReg(REG_OFFSET_WININ, 0);
    SetGpuReg(REG_OFFSET_WINOUT, 0);
    ClearDma3Requests();
    ResetTasks();
    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetPaletteFade();
    DeactivateAllTextPrinters();
    gDisableTextPrinters = FALSE;
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgs, ARRAY_COUNT(sBgs));
    ChangeBgX(0, 0, BG_COORD_SET); ChangeBgY(0, 0, BG_COORD_SET);
    ChangeBgX(2, 0, BG_COORD_SET); ChangeBgY(2, 0, BG_COORD_SET);
    CpuFill32(0, (void *)BG_CHAR_ADDR(3), 32);
    CpuFill32(0, (void *)BG_SCREEN_ADDR(31), 2048);
    sExit = exitCallback;
    if (!InitWindowsUnchecked(sWindows))
    {
        FreeAllWindowBuffers();
        SetMainCallback2(sExit);
        return;
    }
    sSharedFrame = NexusDialogue_CinematicPrepare();
    ShowBg(0); ShowBg(2);
    sTextVisible = FALSE;
    sPhase = first;
    sEndPhase = end;
    PlayBGM(first == 0 ? MUS_SEALED_CHAMBER : MUS_LITTLEROOT);
    LoadScene();
    SetMainCallback2(IntroTick);
}
void MultiverseIntro_StartPrologue(void (*exitCallback)(void))
{
    IntroStartRange(exitCallback, 0, 2);
}

void MultiverseIntro_Start(void (*exitCallback)(void))
{
    IntroStartRange(exitCallback, 2, 4);
}

static void IntroTick(void)
{
    u8 frame;
    sAge++;
    sAnimAge++;
    frame = (sAnimAge / ((sPhase == 0 || sPhase == 3) ? 3 : 8)) % sCurrent->frames;
    if (frame != sLastFrame)
    {
        sPendingMap = sCurrent->maps + frame * (2048 / sizeof(u32));
        sLastFrame = frame;
    }
    RunTextPrinters();
    switch (sStage)
    {
    case 0: // 32-frame fade-in, no inactive black interval.
        if ((sAge & 1) == 0 && sBrightness != 0)
            SetDarkness(--sBrightness);
        if ((sPhase == 0 || sPhase == 3) && sAge >= 12)
        {
            u8 ink = (sAge - 12) * 31 / 20;
            u16 color = RGB(ink, ink, ink);
            LoadPalette(&color, 6, sizeof(color));
        }
        if (sBrightness == 0) { sStage = 1; sAge = 0; }
        break;
    case 1:
        if (sPhase == 0 || sPhase == 3)
        {
            if (sAge >= 110) { sStage = 2; sAge = 0; }
        }
        else if (!sTextVisible)
        {
            if (sAge >= 45)
                ShowLine(sPhase == 1 ? sDreamLines[0] : sSleepLines[0]);
        }
        else if (!IsTextPrinterActiveOnWindow(0))
        {
            if (!sAdvanceShown)
            {
                FillWindowPixelRect(0, 7, 212, 31, 5, 1);
                FillWindowPixelRect(0, 7, 213, 32, 3, 1);
                FillWindowPixelRect(0, 7, 214, 33, 1, 1);
                CopyWindowToVram(0, COPYWIN_GFX);
                sAdvanceShown = TRUE;
            }
            if (!(JOY_NEW(A_BUTTON) || JOY_NEW(B_BUTTON))) break;
            sLine++;
            if (sLine < (sPhase == 1 ? ARRAY_COUNT(sDreamLines) : ARRAY_COUNT(sSleepLines)))
                ShowLine(sPhase == 1 ? sDreamLines[sLine] : sSleepLines[sLine]);
            else { sStage = 2; sAge = 0; }
        }
        break;
    case 2:
        SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG0 | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_OBJ | BLDCNT_TGT1_BD | BLDCNT_EFFECT_DARKEN);
        if ((sAge & 1) == 0 && sBrightness < 16)
            SetDarkness(++sBrightness);
        if (sBrightness == 16)
        {
            if (sTextVisible) HideText();
            sStage = 3; sAge = 0;
        }
        break;
    case 3: // Wait for the final text tilemap DMA before freeing any window buffers.
        if (IsDma3ManagerBusyWithBgCopy()) break;
        if (++sPhase < sEndPhase)
        {
            if (sPhase == 3) FadeOutBGM(4);
            LoadScene();
        }
        else
        {
            SetVBlankCallback(NULL);
            sPendingMap = NULL;
            REG_DISPCNT = 0;
            SetGpuReg(REG_OFFSET_DISPCNT, 0);
            FillPalette(0, 0, sizeof(u16));
            TransferPlttBuffer();
            if (sSharedFrame) NexusDialogue_CinematicFree();
            FreeAllWindowBuffers();
            ResetBgsAndClearDma3BusyFlags(0);
            SetGpuReg(REG_OFFSET_BLDCNT, 0);
            SetGpuReg(REG_OFFSET_BLDY, 0);
            SetMainCallback2(sExit);
        }
        break;
    }
    BuildOamBuffer();
}
