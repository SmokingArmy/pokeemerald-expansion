#include "global.h"
#include "nexus_dialogue.h"
#include "sprite.h"
#include "palette.h"
#include "gpu_regs.h"
#include "main.h"
#include "overworld.h"
#include "field_weather.h"
#include "portal_storm.h"
#include "constants/weather.h"
#include "menu.h"
#include "text_window.h"
#include "blue_world.h"
#include "silver_world.h"
#include "window.h"
#include "script.h"

// Separate normal OBJ frame and semi-transparent OBJ glass, both behind BG0 text.
// The first field test deliberately only claims the blend registers in clear weather.
#define NEXUS_PAL_TAG 0x6D51
#define NEXUS_TILE_TAG 0x6D60
#define NEXUS_MAX_CHUNKS 32
#define NEXUS_BLEND (BLDCNT_EFFECT_BLEND | BLDCNT_TGT2_BG1 | BLDCNT_TGT2_BG2 | BLDCNT_TGT2_BG3 | BLDCNT_TGT2_BD)
#define NEXUS_ALPHA BLDALPHA_BLEND(12, 4)
struct NexusChunk { const u8 *data; u16 bytes; s16 x, y; u8 shape, size, glass; };
#include "nexus_dialogue_assets.h"
static EWRAM_DATA struct SpriteTemplate sTemplates[NEXUS_MAX_CHUNKS] = {0};
static EWRAM_DATA struct OamData sOam[NEXUS_MAX_CHUNKS] = {0};
static EWRAM_DATA u8 sIds[NEXUS_MAX_CHUNKS] = {0};
static EWRAM_DATA u8 sCount = 0;
static EWRAM_DATA bool8 sActive = FALSE, sNamed = FALSE, sOwnBlend = FALSE, sOwnPal = FALSE;
static EWRAM_DATA u16 sOldBlend, sOldAlpha, sOldWinIn, sOldWinOut, sOldWinH, sOldWinV;
static EWRAM_DATA u16 sNewWinIn, sNewWinOut;
static EWRAM_DATA u16 sOldTextPal[16];

static bool32 ClearWeather(void)
{
    u8 weather = GetCurrentWeather();
    return (weather == WEATHER_NONE || weather == WEATHER_SUNNY || weather == WEATHER_SNOW) && (IsWeatherChangeComplete() || gWeather.currWeather == gWeather.nextWeather) && !GetFlashLevel() && !gPaletteFade.active;
}
// In the portal storm the clouds own the blend registers, so the glass is drawn solid.
static bool32 InPortalStorm(void)
{
    return PortalStorm_Level() && GetCurrentWeather() == WEATHER_FOG_HORIZONTAL && !GetFlashLevel() && !gPaletteFade.active;
}
static bool32 CanClaim(void)
{
    u16 cnt = GetGpuReg(REG_OFFSET_BLDCNT);
    return !InOldWorld() && (gMain.callback2 == CB2_Overworld || gMain.callback2 == CB2_OverworldBasic)
        && !gMsgIsSignPost && (ClearWeather() || InPortalStorm())
        && (GetGpuReg(REG_OFFSET_DISPCNT) & (DISPCNT_WIN0_ON | DISPCNT_WIN1_ON | DISPCNT_OBJ_1D_MAP)) == (DISPCNT_WIN0_ON | DISPCNT_WIN1_ON | DISPCNT_OBJ_1D_MAP)
        && GetGpuReg(REG_OFFSET_WIN0H) == WIN_RANGE(0, 255)
        && GetGpuReg(REG_OFFSET_WIN0V) == WIN_RANGE(0, 255)
        && GetGpuReg(REG_OFFSET_WIN1H) == WIN_RANGE(255, 255)
        && GetGpuReg(REG_OFFSET_WIN1V) == WIN_RANGE(255, 255)
        && (GetGpuReg(REG_OFFSET_WININ) & 0x1F) == (WININ_WIN0_BG_ALL | WININ_WIN0_OBJ)
        && (cnt == (BLDCNT_TGT2_BG1 | BLDCNT_TGT2_BG2 | BLDCNT_TGT2_BG3 | BLDCNT_TGT2_OBJ | BLDCNT_EFFECT_BLEND)
         || (cnt & BLDCNT_EFFECT_DARKEN) == BLDCNT_EFFECT_NONE) // nobody is blending, as after a fade in a script
        && IndexOfSpritePaletteTag(NEXUS_PAL_TAG) == 0xFF
        && IndexOfSpritePaletteTag(TAG_NONE) != 0xFF;
}
static void ClaimBlend(void)
{
    sOldBlend = GetGpuReg(REG_OFFSET_BLDCNT); sOldAlpha = GetGpuReg(REG_OFFSET_BLDALPHA);
    sOldWinIn = GetGpuReg(REG_OFFSET_WININ); sOldWinOut = GetGpuReg(REG_OFFSET_WINOUT);
    sOldWinH = GetGpuReg(REG_OFFSET_WIN0H); sOldWinV = GetGpuReg(REG_OFFSET_WIN0V);
    sNewWinIn = sOldWinIn | WININ_WIN0_CLR;
    sNewWinOut = (sOldWinOut & ~0x3F) | (sOldWinIn & 0x3F);
    SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(0, DISPLAY_WIDTH));
    SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(94, DISPLAY_HEIGHT));
    SetGpuReg(REG_OFFSET_WININ, sNewWinIn); SetGpuReg(REG_OFFSET_WINOUT, sNewWinOut);
    SetGpuReg(REG_OFFSET_BLDCNT, NEXUS_BLEND); SetGpuReg(REG_OFFSET_BLDALPHA, NEXUS_ALPHA);
    sOwnBlend = TRUE;
}
static void ReleaseBlend(void)
{
    if (!sOwnBlend) return;
    // Never overwrite a register another effect has already changed.
    if (GetGpuReg(REG_OFFSET_WIN0H) == WIN_RANGE(0, DISPLAY_WIDTH)) SetGpuReg(REG_OFFSET_WIN0H, sOldWinH);
    if (GetGpuReg(REG_OFFSET_WIN0V) == WIN_RANGE(94, DISPLAY_HEIGHT)) SetGpuReg(REG_OFFSET_WIN0V, sOldWinV);
    if (GetGpuReg(REG_OFFSET_WININ) == sNewWinIn) SetGpuReg(REG_OFFSET_WININ, sOldWinIn);
    if (GetGpuReg(REG_OFFSET_WINOUT) == sNewWinOut) SetGpuReg(REG_OFFSET_WINOUT, sOldWinOut);
    if (GetGpuReg(REG_OFFSET_BLDCNT) == NEXUS_BLEND) SetGpuReg(REG_OFFSET_BLDCNT, sOldBlend);
    if (GetGpuReg(REG_OFFSET_BLDALPHA) == NEXUS_ALPHA) SetGpuReg(REG_OFFSET_BLDALPHA, sOldAlpha);
    sOwnBlend = FALSE;
}
static void FreeChunks(void)
{
    for (u32 i = 0; i < sCount; i++)
    {
        u8 id = sIds[i];
        if (id < MAX_SPRITES && gSprites[id].inUse && gSprites[id].template == &sTemplates[i])
            DestroySprite(&gSprites[id]);
        if (GetSpriteTileStartByTag(NEXUS_TILE_TAG + i) != TAG_NONE)
            FreeSpriteTilesByTag(NEXUS_TILE_TAG + i);
    }
    sCount = 0;
    if (sOwnPal) FreeSpritePaletteByTag(NEXUS_PAL_TAG);
    sOwnPal = FALSE;
}
void NexusDialogue_End(void)
{
    ReleaseBlend();
    FreeChunks();
    if (sActive) LoadPalette(sOldTextPal, BG_PLTT_ID(DLG_WINDOW_PALETTE_NUM), PLTT_SIZE_4BPP);
    sActive = sNamed = FALSE;
}
bool32 NexusDialogue_Active(void) { return sActive; }
bool32 NexusDialogue_Named(void) { return sActive && sNamed; }
void NexusDialogue_LoadTextPalette(void)
{
    if (sActive)
    {
        // Native FONT_NORMAL unchanged. Index 0 is transparent; 1 white, 2 navy shadow.
        const u16 ink[] = {0x77FF, 0x1883};
        LoadPalette(ink, BG_PLTT_ID(DLG_WINDOW_PALETTE_NUM) + 1, sizeof(ink));
    }
}
static bool32 AllocateChunks(bool32 named)
{
    const struct NexusChunk *chunks = named ? sNamedChunks : sPlainChunks;
    u32 count = named ? ARRAY_COUNT(sNamedChunks) : ARRAY_COUNT(sPlainChunks);
    struct SpritePalette pal = {sNexusPalette, NEXUS_PAL_TAG};
    if (count > NEXUS_MAX_CHUNKS) return FALSE;
    u32 freeSprites = 0;
    for (u32 i = 0; i < MAX_SPRITES; i++) if (!gSprites[i].inUse) freeSprites++;
    if (freeSprites < count) return FALSE;
    for (u32 i = 0; i < count; i++)
        if (GetSpriteTileStartByTag(NEXUS_TILE_TAG + i) != TAG_NONE) return FALSE;
    if (LoadSpritePalette(&pal) == 0xFF) return FALSE;
    sOwnPal = TRUE;
    for (u32 i = 0; i < count; i++)
    {
        const struct NexusChunk *c = &chunks[i];
        struct SpriteSheet sheet = {c->data, c->bytes, NEXUS_TILE_TAG + i};
        struct OamData *o = &sOam[i];
        struct SpriteTemplate *t = &sTemplates[i];
        u32 id;
        // LoadSpriteSheet can return 0 both on failure and success. Check registered tag.
        if (IndexOfSpriteTileTag(TAG_NONE) == 0xFF || !CanAllocSpriteTiles(c->bytes / TILE_SIZE_4BPP)) goto fail;
        LoadSpriteSheet(&sheet);
        if (GetSpriteTileStartByTag(sheet.tag) == TAG_NONE) goto fail;
        sIds[i] = MAX_SPRITES; sCount = i + 1;
        *o = (struct OamData){.shape = c->shape, .size = c->size, .priority = 1, .objMode = c->glass ? ST_OAM_OBJ_BLEND : ST_OAM_OBJ_NORMAL};
        *t = (struct SpriteTemplate){.tileTag = sheet.tag, .paletteTag = NEXUS_PAL_TAG, .oam = o, .anims = gDummySpriteAnimTable, .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy};
        id = CreateSpriteAtEndUnchecked(t, c->x, c->y, c->glass ? 1 : 0);
        if (id >= MAX_SPRITES) goto fail;
        sIds[i] = id;
    }
    return TRUE;
fail:
    FreeChunks();
    return FALSE;
}
bool32 NexusDialogue_Begin(bool32 named)
{
    bool32 wasActive = sActive;
    // One box after another keeps its text colours: going back to the old ones in between would flash on a slow frame
    ReleaseBlend();
    FreeChunks();
    if (!CanClaim() || !AllocateChunks(named))
    {
        NexusDialogue_End();
        return FALSE;
    }
    if (!wasActive)
        for (u32 i = 0; i < 16; i++) sOldTextPal[i] = gPlttBufferUnfaded[BG_PLTT_ID(DLG_WINDOW_PALETTE_NUM) + i];
    sActive = TRUE; sNamed = named;
    if (InPortalStorm())
    {
        for (u32 i = 0; i < sCount; i++)
            gSprites[sIds[i]].oam.objMode = ST_OAM_OBJ_NORMAL;
    }
    else
    {
        ClaimBlend();
    }
    NexusDialogue_LoadTextPalette();
    return TRUE;
}
// Cinematic owns the display and its blend registers; do not claim field state.
bool32 NexusDialogue_CinematicPrepare(void)
{
    if (!AllocateChunks(FALSE)) return FALSE;
    NexusDialogue_CinematicVisible(FALSE);
    return TRUE;
}
void NexusDialogue_CinematicVisible(bool32 visible)
{
    for (u32 i = 0; i < sCount; i++)
        if (sIds[i] < MAX_SPRITES && gSprites[sIds[i]].inUse)
            gSprites[sIds[i]].invisible = !visible;
}
void NexusDialogue_CinematicFree(void)
{
    FreeChunks();
}
void NexusDialogue_Update(void)
{
    if (!sActive || !sOwnBlend) return;
    // During a fade or competing effect, retain readable art but relinquish alpha.
    if (!ClearWeather() || GetGpuReg(REG_OFFSET_BLDCNT) != NEXUS_BLEND || GetGpuReg(REG_OFFSET_BLDALPHA) != NEXUS_ALPHA
        || GetGpuReg(REG_OFFSET_WININ) != sNewWinIn || GetGpuReg(REG_OFFSET_WINOUT) != sNewWinOut
        || GetGpuReg(REG_OFFSET_WIN0H) != WIN_RANGE(0, DISPLAY_WIDTH) || GetGpuReg(REG_OFFSET_WIN0V) != WIN_RANGE(94, DISPLAY_HEIGHT))
    {
        ReleaseBlend();
        for (u32 i = 0; i < sCount; i++)
            if (sIds[i] < MAX_SPRITES && gSprites[sIds[i]].inUse && gSprites[sIds[i]].template == &sTemplates[i])
                gSprites[sIds[i]].oam.objMode = ST_OAM_OBJ_NORMAL;
    }
}
