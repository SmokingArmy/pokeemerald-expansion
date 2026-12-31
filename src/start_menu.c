#include "global.h"
#include "nexus_travel.h"
#include "config/save.h"
#include "config/summary_screen.h"
#include "battle_pike.h"
#include "battle_factory.h"
#include "battle_tent.h"
#include "battle_pyramid.h"
#include "battle_pyramid_bag.h"
#include "bg.h"
#include "dma3.h"
#include "multiverse_menu_assets.h"
#include "multiverse_hud.h"
#include "nexus_missions.h"
#include "nexus_field_moves.h"
#include "item_icon.h"
#include "sprite.h"
#include "data.h"
#include "battle_main.h"
#include "decompress.h"
#include "constants/event_objects.h"
#include "constants/characters.h"
#include "constants/moves.h"
#include "constants/egg_ids.h"
#include "item.h"
#include "item_use.h"
#include "constants/item_effects.h"
#include "mail.h"
#include "secret_base.h"
#include "region_map.h"
#include "rtc.h"
#include "pokemon.h"
#include "move_relearner.h"
#include "pokemon_icon.h"
#include "move.h"
#include "config/contest.h"
#include "contest_effect.h"
#include "malloc.h"
#include "debug.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "event_object_lock.h"
#include "event_scripts.h"
#include "fieldmap.h"
#include "field_effect.h"
#include "field_player_avatar.h"
#include "field_specials.h"
#include "field_weather.h"
#include "field_screen_effect.h"
#include "frontier_pass.h"
#include "frontier_util.h"
#include "gpu_regs.h"
#include "international_string_util.h"
#include "item_menu.h"
#include "link.h"
#include "load_save.h"
#include "main.h"
#include "menu.h"
#include "map_name_popup.h"
#include "new_game.h"
#include "option_menu.h"
#include "overworld.h"
#include "palette.h"
#include "party_menu.h"
#include "pokedex.h"
#include "pokenav.h"
#include "safari_zone.h"
#include "save.h"
#include "scanline_effect.h"
#include "script.h"
#include "sound.h"
#include "start_menu.h"
#include "strings.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "text_window.h"
#include "trainer_card.h"
#include "easy_chat.h"
#include "money.h"
#include "constants/game_stat.h"
#include "gba/m4a_internal.h"
#include "window.h"
#include "union_room.h"
#include "dexnav.h"
#include "wild_encounter.h"
#include "constants/battle_frontier.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "constants/weather.h"
#include "constants/regions.h"

// Nexus animation rendering is frame-time sensitive. Keep this translation
// unit at speed optimization even when the rest of the ROM is built -Os.
#if defined(__GNUC__) && !defined(__clang__)
#pragma GCC optimize ("O2")
#endif

// Menu actions
enum
{
    MENU_ACTION_POKEDEX,
    MENU_ACTION_POKEMON,
    MENU_ACTION_BAG,
    MENU_ACTION_POKENAV,
    MENU_ACTION_PLAYER,
    MENU_ACTION_SAVE,
    MENU_ACTION_OPTION,
    MENU_ACTION_EXIT,
    MENU_ACTION_RETIRE_SAFARI,
    MENU_ACTION_PLAYER_LINK,
    MENU_ACTION_REST_FRONTIER,
    MENU_ACTION_RETIRE_FRONTIER,
    MENU_ACTION_PYRAMID_BAG,
    MENU_ACTION_DEBUG,
    MENU_ACTION_DEXNAV,
};

// Save status
enum
{
    SAVE_IN_PROGRESS,
    SAVE_SUCCESS,
    SAVE_CANCELED,
    SAVE_ERROR
};

// IWRAM common
COMMON_DATA bool8 (*gMenuCallback)(void) = NULL;

// EWRAM
EWRAM_DATA static u8 sSafariBallsWindowId = 0;
EWRAM_DATA static u8 sBattlePyramidFloorWindowId = 0;
EWRAM_DATA static u8 sStartMenuCursorPos = 0;
EWRAM_DATA static u8 sNumStartMenuActions = 0;
EWRAM_DATA static u8 sCurrentStartMenuActions[9] = {0};
EWRAM_DATA static s8 sInitStartMenuData[2] = {0};

EWRAM_DATA static u8 (*sSaveDialogCallback)(void) = NULL;
EWRAM_DATA static u8 sSaveDialogTimer = 0;
EWRAM_DATA static bool8 sSavingComplete = FALSE;
EWRAM_DATA static u8 sSaveInfoWindowId = 0;

// Menu action callbacks
static bool8 StartMenuPokedexCallback(void);
static bool8 StartMenuPokemonCallback(void);
static bool8 StartMenuBagCallback(void);
static bool8 StartMenuPokeNavCallback(void);
static bool8 StartMenuPlayerNameCallback(void);
static bool8 StartMenuSaveCallback(void);
static bool8 StartMenuOptionCallback(void);
static bool8 StartMenuExitCallback(void);
static bool8 StartMenuSafariZoneRetireCallback(void);
static bool8 StartMenuLinkModePlayerNameCallback(void);
static bool8 StartMenuBattlePyramidRetireCallback(void);
static bool8 StartMenuBattlePyramidBagCallback(void);
static bool8 StartMenuDebugCallback(void);
static bool8 StartMenuDexNavCallback(void);

// Menu callbacks
static bool8 SaveStartCallback(void);
static bool8 SaveCallback(void);
static bool8 BattlePyramidRetireStartCallback(void);
static bool8 BattlePyramidRetireReturnCallback(void);
static bool8 BattlePyramidRetireCallback(void);
static bool8 HandleStartMenuInput(void);

// Save dialog callbacks
static u8 SaveConfirmSaveCallback(void);
static u8 SaveYesNoCallback(void);
static u8 SaveConfirmInputCallback(void);
static u8 SaveFileExistsCallback(void);
static u8 SaveConfirmOverwriteDefaultNoCallback(void);
static u8 SaveConfirmOverwriteCallback(void);
static u8 SaveOverwriteInputCallback(void);
static u8 SaveSavingMessageCallback(void);
static u8 SaveDoSaveCallback(void);
static u8 SaveSuccessCallback(void);
static u8 SaveReturnSuccessCallback(void);
static u8 SaveErrorCallback(void);
static u8 SaveReturnErrorCallback(void);
static u8 BattlePyramidConfirmRetireCallback(void);
static u8 BattlePyramidRetireYesNoCallback(void);
static u8 BattlePyramidRetireInputCallback(void);

// Task callbacks
static void StartMenuTask(u8 taskId);
static void SaveGameTask(u8 taskId);
static void Task_SaveAfterLinkBattle(u8 taskId);
static void Task_WaitForBattleTowerLinkSave(u8 taskId);
static bool8 FieldCB_ReturnToFieldStartMenu(void);

static const struct WindowTemplate sWindowTemplate_SafariBalls = {
    .bg = 0,
    .tilemapLeft = 1,
    .tilemapTop = 1,
    .width = 9,
    .height = 4,
    .paletteNum = 15,
    .baseBlock = 0x8
};

static const u8 *const sPyramidFloorNames[FRONTIER_STAGES_PER_CHALLENGE + 1] =
{
    gText_Floor1,
    gText_Floor2,
    gText_Floor3,
    gText_Floor4,
    gText_Floor5,
    gText_Floor6,
    gText_Floor7,
    gText_Peak
};

static const struct WindowTemplate sWindowTemplate_PyramidFloor = {
    .bg = 0,
    .tilemapLeft = 1,
    .tilemapTop = 1,
    .width = 10,
    .height = 4,
    .paletteNum = 15,
    .baseBlock = 0x8
};

static const struct WindowTemplate sWindowTemplate_PyramidPeak = {
    .bg = 0,
    .tilemapLeft = 1,
    .tilemapTop = 1,
    .width = 12,
    .height = 4,
    .paletteNum = 15,
    .baseBlock = 0x8
};

static const u8 sText_MenuDebug[] = _("DEBUG");

static const struct MenuAction sStartMenuItems[] =
{
    [MENU_ACTION_POKEDEX]         = {gText_MenuPokedex, {.u8_void = StartMenuPokedexCallback}},
    [MENU_ACTION_POKEMON]         = {gText_MenuPokemon, {.u8_void = StartMenuPokemonCallback}},
    [MENU_ACTION_BAG]             = {gText_MenuBag,     {.u8_void = StartMenuBagCallback}},
    [MENU_ACTION_POKENAV]         = {gText_MenuPokenav, {.u8_void = StartMenuPokeNavCallback}},
    [MENU_ACTION_PLAYER]          = {gText_MenuPlayer,  {.u8_void = StartMenuPlayerNameCallback}},
    [MENU_ACTION_SAVE]            = {gText_MenuSave,    {.u8_void = StartMenuSaveCallback}},
    [MENU_ACTION_OPTION]          = {gText_MenuOption,  {.u8_void = StartMenuOptionCallback}},
    [MENU_ACTION_EXIT]            = {gText_MenuExit,    {.u8_void = StartMenuExitCallback}},
    [MENU_ACTION_RETIRE_SAFARI]   = {gText_MenuRetire,  {.u8_void = StartMenuSafariZoneRetireCallback}},
    [MENU_ACTION_PLAYER_LINK]     = {gText_MenuPlayer,  {.u8_void = StartMenuLinkModePlayerNameCallback}},
    [MENU_ACTION_REST_FRONTIER]   = {gText_MenuRest,    {.u8_void = StartMenuSaveCallback}},
    [MENU_ACTION_RETIRE_FRONTIER] = {gText_MenuRetire,  {.u8_void = StartMenuBattlePyramidRetireCallback}},
    [MENU_ACTION_PYRAMID_BAG]     = {gText_MenuBag,     {.u8_void = StartMenuBattlePyramidBagCallback}},
    [MENU_ACTION_DEBUG]           = {sText_MenuDebug,   {.u8_void = StartMenuDebugCallback}},
    [MENU_ACTION_DEXNAV]          = {gText_MenuDexNav,  {.u8_void = StartMenuDexNavCallback}},
};

static const struct BgTemplate sBgTemplates_LinkBattleSave[] =
{
    {
        .bg = 0,
        .charBaseIndex = 2,
        .mapBaseIndex = 31,
        .screenSize = 0,
        .paletteMode = 0,
        .priority = 0,
        .baseTile = 0
    }
};

static const struct WindowTemplate sWindowTemplates_LinkBattleSave[] =
{
    {
        .bg = 0,
        .tilemapLeft = 2,
        .tilemapTop = 15,
        .width = 26,
        .height = 4,
        .paletteNum = 15,
        .baseBlock = 0x194
    },
    DUMMY_WIN_TEMPLATE
};

static const struct WindowTemplate sSaveInfoWindowTemplate = {
    .bg = 0,
    .tilemapLeft = 1,
    .tilemapTop = 1,
    .width = 14,
    .height = 10,
    .paletteNum = 15,
    .baseBlock = 8
};

// Local functions
static void BuildStartMenuActions(void);
static void AddStartMenuAction(u8 action);
static void BuildNormalStartMenu(void);
static void BuildDebugStartMenu(void);
static void BuildSafariZoneStartMenu(void);
static void BuildLinkModeStartMenu(void);
static void BuildUnionRoomStartMenu(void);
static void BuildBattlePikeStartMenu(void);
static void BuildBattlePyramidStartMenu(void);
static void BuildMultiPartnerRoomStartMenu(void);
static void ShowSafariBallsWindow(void);
static void ShowPyramidFloorWindow(void);
static void RemoveExtraStartMenuWindows(void);
static bool32 PrintStartMenuActions(s8 *pIndex, u32 count);
static bool32 InitStartMenuStep(void);
static void InitStartMenu(void);
static void CreateStartMenuTask(TaskFunc followupFunc);
static void InitSave(void);
static u8 RunSaveCallback(void);
static void ShowSaveMessage(const u8 *message, u8 (*saveCallback)(void));
static void HideSaveMessageWindow(void);
static void HideSaveInfoWindow(void);
static void SaveStartTimer(void);
static bool8 SaveSuccesTimer(void);
static bool8 SaveErrorTimer(void);
static void InitBattlePyramidRetire(void);
static void VBlankCB_LinkBattleSave(void);
static bool32 InitSaveWindowAfterLinkBattle(u8 *par1);
static void CB2_SaveAfterLinkBattle(void);
static void ShowSaveInfoWindow(void);
static void RemoveSaveInfoWindow(void);
static void HideStartMenuWindow(void);
static void HideStartMenuDebug(void);

// Multiverse normal-field menu. SELECT opens the original utility list.
#define MvCopy16(src, dst, size) CPU_COPY_UNCHECKED((const u16 *)(src), (u16 *)(dst), size, 16)
// Only for 4-byte aligned sources/destinations and multiples of 32 bytes.
#define MvCopyFast(src,dst,size) CpuFastCopy((const u32 *)(src),(u32 *)(dst),size)
#define MV_HUD_TILE_LIMIT 100
#define MV_SELECTION_FIRST (MV_TILE_COUNT + MV_HUD_TILE_LIMIT)
#define MV_TOTAL_TILES (MV_SELECTION_FIRST + MV_SELECTION_MAX)
#define MV_TILE_BYTES (MV_TOTAL_TILES * 32)
STATIC_ASSERT(MV_TILE_BYTES <= 0x4000, NexusBgCharblockBudget);
STATIC_ASSERT(MV_TOTAL_TILES < 1024, NexusBgTileIndexBudget);
// The field backup is only live while Nexus owns BG0. Allocate it before
// touching any field graphics; low heap space leaves the native menu intact.
struct NexusFieldBackup
{
    u16 tiles[MV_TILE_BYTES / 2];
    u16 map[1024];
};
EWRAM_DATA static struct NexusFieldBackup *sMvFieldBackup = NULL;
EWRAM_DATA static ALIGNED(4) u16 sMvMap[1024] = {0};
// Selection only edits the entries named by the ROM patch table. Keep just
// those entries rather than a second 32x32 copy of the entire main map.
EWRAM_DATA static u16 sMvSelectionBase[MV_ICON_COUNT][MV_SELECTION_MAX] = {0};
EWRAM_DATA static u16 sMvSavedPal[48] = {0};
EWRAM_DATA static u16 sMvSavedFaded[48] = {0};
EWRAM_DATA static bool8 sMvActive = FALSE;
EWRAM_DATA static bool8 sMvUtility = FALSE;
// Temporary RC4 runtime diagnostic; zero means no rejection.
EWRAM_DATA static u8 sNexusReject = 0;
EWRAM_DATA static u8 sMvSelected = 0;
EWRAM_DATA static u8 sMvPulse = 0; // Selection age, not a looping brightness pulse.
#define NX_SELECT_SURGE_FRAMES 16
#include "../graphics/multiverse/start_menu/matrix_rain.inc"
EWRAM_DATA static u8 sNxRainPhase[4]={0};
EWRAM_DATA static volatile u8 sNxRainPending=0;
EWRAM_DATA static u8 sNxRainClock=0;
EWRAM_DATA static u16 sNxRainHudFirst=0;
EWRAM_DATA static u8 sMvCoreTick = 0;
#define MV_PROJECT_FRAMES 24
EWRAM_DATA static u8 sMvTransition = 0;
EWRAM_DATA static u8 sNxCoreProjectionLevel = 0;
EWRAM_DATA static bool8 sMvClosing = FALSE;
EWRAM_DATA static bool8 sMvSystem = FALSE;
EWRAM_DATA static bool8 sNexusSavePage = FALSE;
EWRAM_DATA static u8 sNexusUtilityPage=0;
EWRAM_DATA static bool8 sMvPartyPage = FALSE;
EWRAM_DATA static bool8 sMvCatalogPage = FALSE;
EWRAM_DATA static bool8 sMvNavPage = FALSE;
EWRAM_DATA static bool8 sMvMissionPage = FALSE;
EWRAM_DATA static bool8 sMvDexPortrait = FALSE;
EWRAM_DATA static bool8 sNxTrainerBadgeBank=FALSE;
EWRAM_DATA static u8 sMvSystemCursor = 0;
EWRAM_DATA static u8 sMvNexusLogoTick = 0;
// Field presentation fence. Bulk redraws borrow the existing BG/OBJ resources
// with both layers hidden; the field VBlank publishes the finished map only
// after the native OAM and palette upload. No new full-screen framebuffer.
#define NX_RENDER_HIDE (DISPCNT_BG0_ON | DISPCNT_OBJ_ON | DISPCNT_OBJWIN_ON)
#define NX_ANIM_BYTES (MV_CORE_BYTES + MV_SELECTION_MAX * 32)
EWRAM_DATA static ALIGNED(4) u8 sMvSystemGlassScratch[NX_ANIM_BYTES] = {0};
EWRAM_DATA static volatile bool8 sNxRenderHeld = FALSE, sNxRenderReady = FALSE;
EWRAM_DATA static volatile bool8 sNxMapDirty = FALSE, sNxCoreDirty = FALSE;
EWRAM_DATA static volatile u32 sNxSelectDirty = 0;
EWRAM_DATA static u16 sNxDisplayWanted = 0, sNxLogoTile = 0;
EWRAM_DATA static const u8 * volatile sNxLogoSource = NULL;
static void NexusRainUpload(u8 group)
{
    u8 i;
    for(i=sNxRainOffsets[group];i<sNxRainOffsets[group+1];i++)
    {
        u16 tile=sNxRainIds[i];
        if(tile>=MV_TILE_COUNT)
        {
            if(!sNxRainHudFirst)continue;
            tile=sNxRainHudFirst+tile-MV_TILE_COUNT;
        }
        MvCopyFast(sNxRainTiles[sNxRainPhase[group]][i],(void *)(BG_CHAR_ADDR(2)+tile*32),32);
    }
}
static void NexusRainReset(void)
{
    u8 g;
    sNxRainPending=0;sNxRainClock=0;
    for(g=0;g<NX_RAIN_GROUPS;g++){sNxRainPhase[g]=0;NexusRainUpload(g);}
}
static bool8 NexusReducedMotion(void);
static void NexusRainStep(void)
{
    u8 g;
    if(NexusReducedMotion())return;
    if(sNxRainPending)return;
    // One bounded group each completed field frame. A lane advances two
    // pixels every four frames, with no larger per-VBlank upload.
    g=sNxRainClock;
    sNxRainClock=(g+1)&(NX_RAIN_GROUPS-1);
    sNxRainPhase[g]=(sNxRainPhase[g]+1)&(NX_RAIN_PHASES-1);
    sNxRainPending=g+1;
}
static u16 NexusRenderDisplay(void)
{
    return sNxRenderHeld ? sNxDisplayWanted : GetGpuReg(REG_OFFSET_DISPCNT);
}
static void NexusRenderSetDisplay(u16 value)
{
    if (sNxRenderHeld)
    {
        sNxDisplayWanted = value;
        value &= ~NX_RENDER_HIDE;
    }
    SetGpuReg(REG_OFFSET_DISPCNT,value);
}
static void NexusRenderBegin(void)
{
    u16 ime;
    sNxRenderReady = FALSE;
    asm volatile("" ::: "memory");
    // The scratch buffer changes role from animation staging to OBJ masks.
    sNxCoreDirty = FALSE; sNxSelectDirty = 0; sNxLogoSource = NULL; sNxRainPending=0;
    if (!sNxRenderHeld)
    {
        sNxDisplayWanted = GetGpuReg(REG_OFFSET_DISPCNT);
        sNxRenderHeld = TRUE;
        // This is a real page/resource change, not a cursor update. Preserve
        // the complete old visible frame until a blanking interval begins.
        // Interrupts remain enabled while waiting (audio and field VBlank).
        for(;;)
        {
            while(REG_VCOUNT<160 || REG_VCOUNT>220) {}
            ime=REG_IME; REG_IME=0;
            if(REG_VCOUNT>=160 && REG_VCOUNT<=220)break;
            REG_IME=ime;
        }
        REG_DISPCNT &= ~NX_RENDER_HIDE;
        SetGpuReg(REG_OFFSET_DISPCNT,sNxDisplayWanted & ~NX_RENDER_HIDE);
        REG_IME=ime;
    }
    // Nested redraws already own a hidden frame. Do not wait a second time.
}
// Only for the exceptional native save-recovery handoff which replaces CB2
// synchronously: do not leave a field presentation pending in another screen.
static void NexusRenderReleaseToNative(void)
{
    sNxRenderReady=FALSE;
    asm volatile("" ::: "memory");
    sNxMapDirty=FALSE;sNxCoreDirty=FALSE;sNxSelectDirty=0;sNxLogoSource=NULL;sNxRainPending=0;
    if(sNxRenderHeld)
    {
        sNxRenderHeld=FALSE;
        SetGpuReg(REG_OFFSET_DISPCNT,sNxDisplayWanted);
    }
}
static void NexusRenderCoreTile(u8 i,const u8 *tile)
{
    if (sNxRenderHeld)
        MvCopy16(tile,(void *)(BG_CHAR_ADDR(2)+(MV_CORE_FIRST+i)*32),32);
    else
    {
        MvCopy16(tile,sMvSystemGlassScratch+i*32,32);
        sNxCoreDirty=TRUE;
    }
}
static void NexusRenderSelectionTile(u8 i,const u8 *tile)
{
    if (sNxRenderHeld)
        MvCopy16(tile,(void *)(BG_CHAR_ADDR(2)+(MV_SELECTION_FIRST+i)*32),32);
    else
    {
        MvCopy16(tile,sMvSystemGlassScratch+MV_CORE_BYTES+i*32,32);
        sNxSelectDirty |= 1u<<i;
    }
}
static void NexusRenderLogo(u16 first,const u8 *data)
{
    if (sNxRenderHeld) MvCopy16(data,(void *)(BG_CHAR_ADDR(2)+first*32),MV_NEXUS_LOGO_BYTES);
    else {sNxLogoTile=first;sNxLogoSource=data;}
}
// Called after the field main loop has built OAM and finished drawing.
void NexusRenderFrameReady(void)
{
    asm volatile("" ::: "memory");
    if (sNxRenderHeld || sNxMapDirty || sNxCoreDirty || sNxSelectDirty || sNxLogoSource || sNxRainPending)
        sNxRenderReady=TRUE;
}
// Called from the native field VBlank after OAM, palettes, and tileset uploads.
// Use a conservative VBlank cutoff; keep a pending frame hidden if late.
void NexusRenderVBlank(void)
{
    u8 i;
    u16 *map;
    if (!sNxRenderReady || gMain.oamLoadDisabled || REG_VCOUNT<160 || REG_VCOUNT>201) return;
    map=GetBgTilemapBuffer(0);
    if (map==NULL || GetBgAttribute(0,BG_ATTR_CHARBASEINDEX)!=2 || GetBgAttribute(0,BG_ATTR_MAPBASEINDEX)!=31)
    {
        // A new screen owns the BG configuration. Do not touch its graphics.
        sNxRenderHeld=FALSE;sNxMapDirty=FALSE;sNxCoreDirty=FALSE;sNxSelectDirty=0;sNxLogoSource=NULL;sNxRainPending=0;sNxRenderReady=FALSE;
        return;
    }
    if(sNxRainPending) NexusRainUpload(sNxRainPending-1);
    if(sNxCoreDirty) MvCopyFast(sMvSystemGlassScratch,(void *)(BG_CHAR_ADDR(2)+MV_CORE_FIRST*32),MV_CORE_BYTES);
    for(i=0;i<MV_SELECTION_MAX;i++) if(sNxSelectDirty & (1u<<i))
        MvCopyFast(sMvSystemGlassScratch+MV_CORE_BYTES+i*32,(void *)(BG_CHAR_ADDR(2)+(MV_SELECTION_FIRST+i)*32),32);
    if(sNxLogoSource) MvCopy16(sNxLogoSource,(void *)(BG_CHAR_ADDR(2)+sNxLogoTile*32),MV_NEXUS_LOGO_BYTES);
    if(sNxMapDirty) MvCopy16(map,(void *)BG_SCREEN_ADDR(31),sizeof(sMvMap));
    sNxMapDirty=FALSE;sNxCoreDirty=FALSE;sNxSelectDirty=0;sNxLogoSource=NULL;sNxRainPending=0;sNxRenderReady=FALSE;
    if(sNxRenderHeld)
    {
        sNxRenderHeld=FALSE;
        SetGpuReg(REG_OFFSET_DISPCNT,sNxDisplayWanted);
    }
}
#include "nexus_theme.inc"
static const u8 sMvActions[6] = {MENU_ACTION_POKEMON, MENU_ACTION_BAG, 255, MENU_ACTION_OPTION, 254, MENU_ACTION_POKEDEX};
// Logical order is clockwise; sprite sheet order differs. Cache availability
// only at radial entry/return, not on every animation tick.
static const u8 sMvLogicalToSprite[6]={0,2,4,5,3,1};
EWRAM_DATA static u8 sMvLockedIcons=0;
static const u8 sMvX[6] = {15, 19, 19, 15, 10, 10};
static const u8 sMvY[6] = {4, 7, 12, 15, 12, 7};
static bool8 MvAvailable(u8 slot)
{
    u8 i;
    if (slot >= MV_ICON_COUNT) return FALSE;
    if (slot == 2) return TRUE; // Empty mission ledger available before story content.
    if (slot == 4) return TRUE; // the device has the map built in
    for (i = 0; i < sNumStartMenuActions; i++)
        if (sCurrentStartMenuActions[i] == sMvActions[slot])
            return TRUE;
    return FALSE;
}
static u8 MvLockedIconMask(void)
{
    u8 slot, mask=0;
    for(slot=0;slot<MV_ICON_COUNT;slot++)
        if(!MvAvailable(slot))mask|=1u<<sMvLogicalToSprite[slot];
    return mask;
}
static bool8 MvNormal(void)
{
    return FlagGet(FLAG_NEXUS_DEVICE) // before the professor hands it over, START opens the plain list
        && !IsOverworldLinkActive() && !InUnionRoom() && !GetSafariZoneFlag()
        && !InBattlePike() && CurrentBattlePyramidLocation() == PYRAMID_LOCATION_NONE
        && !InMultiPartnerRoom() && !(DEBUG_OVERWORLD_MENU && DEBUG_OVERWORLD_IN_MENU);
}
static void MvDrawMap(void)
{
    u16 *map = GetBgTilemapBuffer(0);
    if (map != NULL)
        MvCopy16(sMvMap, map, sizeof(sMvMap));
    sNxMapDirty=TRUE;
}
EWRAM_DATA static struct MultiverseHudData sMvHud = {0};
// The HUD cache is read only on the radial page. The party relearner is
// a separate page, and MvSystemReturn always rebuilds the HUD before the
// radial renderer can read it again. Preserve the complete list capacity.
STATIC_ASSERT(MOVES_COUNT * sizeof(u16) <= MV_HUD_TILE_LIMIT * 32, NexusSharedWorkSize);
EWRAM_DATA static ALIGNED(4) union
{
    u8 hudTiles[MV_HUD_TILE_LIMIT][32];
    u16 relearnMoves[MOVES_COUNT];
} sNexusWork = {0};
#define sMvHudTiles (sNexusWork.hudTiles)
#define sNexusRelearnMoves (sNexusWork.relearnMoves)
EWRAM_DATA static u8 sMvHudSprites[8] = {0};
EWRAM_DATA static u8 sMvHudTileCount = 0;
static const struct OamData sMvHudOam = {.shape = 0, .size = 2, .priority = 0};
EWRAM_DATA static struct SpriteTemplate sMvHudTemplates[8] = {0}; // not IWRAM: that is also the stack
// Party array indices 0-2 are left, 3-5 are right; never compact by species.
static const u8 sMvHudX[PARTY_SIZE] = {16, 34, 52, 188, 206, 224};
#define MV_HUD_TAG(i) (0xD780 + (i))
static bool8 MvCreatePaletteSprite(u16 tag, struct SpriteTemplate *t, u8 *spriteId, const void *tiles, const u16 *pal, s16 x, s16 y)
{
    struct SpriteSheet sheet = {tiles, 512, tag};
    struct SpritePalette palette = {pal, tag};
    u32 id;
    if (GetSpriteTileStartByTag(tag) != TAG_NONE || IndexOfSpriteTileTag(TAG_NONE) == 0xFF || IndexOfSpritePaletteTag(tag) != 0xFF || IndexOfSpritePaletteTag(TAG_NONE) == 0xFF) return FALSE;
    LoadSpriteSheet(&sheet);
    if (GetSpriteTileStartByTag(tag) == TAG_NONE) return FALSE;
    if (IndexOfSpritePaletteTag(TAG_NONE) == 0xFF) { FreeSpriteTilesByTag(tag); return FALSE; }
    if (LoadSpritePalette(&palette) == 0xFF) { FreeSpriteTilesByTag(tag); return FALSE; }
    *t = (struct SpriteTemplate){.tileTag=tag,.paletteTag=tag,.oam=&sMvHudOam,
        .anims=gDummySpriteAnimTable,.affineAnims=gDummySpriteAffineAnimTable,.callback=SpriteCallbackDummy};
    id = CreateSpriteUnchecked(t, x, y, 0);
    if (id >= MAX_SPRITES) { FreeSpriteTilesByTag(tag); FreeSpritePaletteByTag(tag); return FALSE; }
    *spriteId = id;
    return TRUE;
}
// Party/HUD sprites may share identical native palettes. No art is recolored.
EWRAM_DATA static u8 sMvHudBank[8] = {0};
EWRAM_DATA static u8 sMvHudOwner[8] = {0};
EWRAM_DATA static bool8 sMvHudBorrowed[8] = {0};
EWRAM_DATA static u16 sMvHudSavedPal[8][16] = {0};
EWRAM_DATA static u16 sMvHudSavedFaded[8][16] = {0};
EWRAM_DATA static u16 sMvHudExpectedPal[8][16] = {0};
// Busy places leave too few colour slots for the pictures in the menu. While it is open it
// takes the slots of people standing outside the picture; if that is still not enough, the people
// closest to the middle, behind the menu, step out of sight. MvReturnSlots undoes all of it.
#define MV_LENT_MAX 10
struct NexusLentSlots
{
    u16 colors[MV_LENT_MAX][32]; // unfaded, then faded
    u16 tags[MV_LENT_MAX];
    u8 slots[MV_LENT_MAX];
    u8 count;
    u32 hidden; // object events the menu made invisible
};
EWRAM_DATA static struct NexusLentSlots *sMvLent = NULL;
static bool8 MvIconPaletteUsed(u8 pal, u8 except);
static u8 MvFreeSlots(void)
{
    u8 i, n = 0;
    for (i = 1; i < 16; i++)
        if (i < gReservedSpritePaletteCount ? !MvIconPaletteUsed(i, MAX_SPRITES) : GetSpritePaletteTagByPaletteNum(i) == TAG_NONE)
            n++;
    return n;
}
// 0xFFFF: somebody else needs this slot. Otherwise how far its nearest user is from the middle, 1000 outside the picture
static u16 MvSlotDistance(u8 pal)
{
    u16 best = 0xFFFF;
    u8 i, j;
    for (i = 0; i < MAX_SPRITES; i++)
    {
        const struct Sprite *s = &gSprites[i];
        s16 x, y;
        u16 d;
        if (!s->inUse || (s->oam.paletteNum != pal && !s->oam.bpp)) continue;
        for (j = 0; j < OBJECT_EVENTS_COUNT; j++)
            if (gObjectEvents[j].active && gObjectEvents[j].spriteId == i) break;
        if (j == OBJECT_EVENTS_COUNT || j == gPlayerAvatar.objectEventId || gObjectEvents[j].localId == OBJ_EVENT_ID_FOLLOWER) return 0xFFFF;
        x = s->x + s->x2 + (s->coordOffsetEnabled ? gSpriteCoordOffsetX : 0) - 120;
        y = s->y + s->y2 + (s->coordOffsetEnabled ? gSpriteCoordOffsetY : 0) - 80;
        if (x < 0) x = -x;
        if (y < 0) y = -y;
        d = (gObjectEvents[j].invisible || x >= 120 + 32 || y >= 80 + 32) ? 1000 : x + y;
        if (d < best) best = d;
    }
    return best;
}
static void MvLendSlot(u8 pal)
{
    u8 i, n = sMvLent->count++;
    sMvLent->slots[n] = pal;
    sMvLent->tags[n] = GetSpritePaletteTagByPaletteNum(pal);
    MvCopy16(gPlttBufferUnfaded + OBJ_PLTT_ID(pal), sMvLent->colors[n], 32);
    MvCopy16(gPlttBufferFaded + OBJ_PLTT_ID(pal), sMvLent->colors[n] + 16, 32);
    for (i = 0; i < OBJECT_EVENTS_COUNT; i++)
        if (gObjectEvents[i].active && !gObjectEvents[i].invisible && gSprites[gObjectEvents[i].spriteId].oam.paletteNum == pal)
        {
            gObjectEvents[i].invisible = TRUE;
            gSprites[gObjectEvents[i].spriteId].invisible = TRUE;
            sMvLent->hidden |= 1u << i;
        }
    SetSpritePaletteTagByPaletteNum(pal, TAG_NONE);
}
static void MvBorrowSlots(void)
{
    u8 want = min(MV_ICON_COUNT + CalculatePlayerPartyCount() + 1, 15);
    sMvLent = AllocZeroed(sizeof(*sMvLent));
    if (sMvLent == NULL) return;
    while (sMvLent->count < MV_LENT_MAX && MvFreeSlots() < want)
    {
        u8 pal, pick = 0;
        u16 rank = 0xFFFF;
        for (pal = max(1, gReservedSpritePaletteCount); pal < 16; pal++)
        {
            u16 d;
            if (GetSpritePaletteTagByPaletteNum(pal) == TAG_NONE) continue;
            d = MvSlotDistance(pal);
            if (d == 0xFFFF) continue;
            d = d == 1000 ? 0 : d + 1; // people nobody can see come first
            if (d < rank) { rank = d; pick = pal; }
        }
        if (pick == 0) break;
        MvLendSlot(pick);
    }
}
static void MvReturnSlots(void)
{
    u8 i, j;
    if (sMvLent == NULL) return;
    for (i = 0; i < sMvLent->count; i++)
    {
        u8 pal = sMvLent->slots[i];
        if (GetSpritePaletteTagByPaletteNum(pal) != TAG_NONE) // taken meanwhile: move to another free slot
        {
            u8 to;
            for (to = max(1, gReservedSpritePaletteCount); to < 16; to++)
                if (GetSpritePaletteTagByPaletteNum(to) == TAG_NONE) break;
            if (to == 16) continue;
            for (j = 0; j < OBJECT_EVENTS_COUNT; j++)
                if (gObjectEvents[j].active && gSprites[gObjectEvents[j].spriteId].oam.paletteNum == pal)
                    gSprites[gObjectEvents[j].spriteId].oam.paletteNum = to;
            pal = to;
        }
        SetSpritePaletteTagByPaletteNum(pal, sMvLent->tags[i]);
        MvCopy16(sMvLent->colors[i], gPlttBufferUnfaded + OBJ_PLTT_ID(pal), 32);
        MvCopy16(sMvLent->colors[i] + 16, gPlttBufferFaded + OBJ_PLTT_ID(pal), 32);
    }
    for (i = 0; i < OBJECT_EVENTS_COUNT; i++)
        if (sMvLent->hidden & (1u << i))
        {
            gObjectEvents[i].invisible = FALSE;
            gSprites[gObjectEvents[i].spriteId].invisible = FALSE;
        }
    FREE_AND_SET_NULL(sMvLent);
}
static bool8 MvHudSprite(u8 i, const void *tiles, const u16 *pal, s16 x, s16 y)
{
    struct SpriteSheet sheet = {tiles,512,MV_HUD_TAG(i)};
    struct SpriteTemplate *t = &sMvHudTemplates[i];
    u8 j, owner = i, bank = 0xFF;
    s16 slot;
    u32 id;
    if (tiles == NULL || pal == NULL || GetSpriteTileStartByTag(MV_HUD_TAG(i)) != TAG_NONE || IndexOfSpriteTileTag(TAG_NONE) == 0xFF) return FALSE;
    for (j=0;j<8;j++)
        if (sMvHudSprites[j]<MAX_SPRITES && !memcmp(sMvHudExpectedPal[j],pal,32))
        { owner=sMvHudOwner[j]; bank=sMvHudBank[j]; break; }
    LoadSpriteSheet(&sheet);
    if (GetSpriteTileStartByTag(MV_HUD_TAG(i))==TAG_NONE) return FALSE;
    if (bank==0xFF)
    {
        for (slot=min(gReservedSpritePaletteCount,16)-1;slot>0;slot--)
            if (!MvIconPaletteUsed(slot,MAX_SPRITES)) break;
        if (slot>0)
        {
            bank=slot;
            sMvHudBorrowed[i]=TRUE;
            MvCopy16(gPlttBufferUnfaded+OBJ_PLTT_ID(bank),sMvHudSavedPal[i],32);
            MvCopy16(gPlttBufferFaded+OBJ_PLTT_ID(bank),sMvHudSavedFaded[i],32);
        }
        else if (IndexOfSpritePaletteTag(MV_HUD_TAG(i))==0xFF)
            bank=AllocSpritePalette(MV_HUD_TAG(i));
        if (bank==0xFF) { FreeSpriteTilesByTag(MV_HUD_TAG(i)); return FALSE; }
        LoadPalette(pal,OBJ_PLTT_ID(bank),32);
    }
    *t=(struct SpriteTemplate){.tileTag=MV_HUD_TAG(i),.paletteTag=TAG_NONE,.oam=&sMvHudOam,
        .anims=gDummySpriteAnimTable,.affineAnims=gDummySpriteAffineAnimTable,.callback=SpriteCallbackDummy};
    id=CreateSpriteUnchecked(t,x,y,0);
    if (id>=MAX_SPRITES)
    {
        if (owner==i)
        {
            if (sMvHudBorrowed[i])
            {
                MvCopy16(sMvHudSavedPal[i],gPlttBufferUnfaded+OBJ_PLTT_ID(bank),32);
                MvCopy16(sMvHudSavedFaded[i],gPlttBufferFaded+OBJ_PLTT_ID(bank),32);
                sMvHudBorrowed[i]=FALSE;
            }
            else FreeSpritePaletteByTag(MV_HUD_TAG(i));
        }
        FreeSpriteTilesByTag(MV_HUD_TAG(i)); return FALSE;
    }
    gSprites[id].oam.paletteNum=bank;
    sMvHudSprites[i]=id; sMvHudOwner[i]=owner; sMvHudBank[i]=bank;
    MvCopy16(pal,sMvHudExpectedPal[i],32);
    return TRUE;
}
// A sprite index can be recycled by the engine. Never mistake a foreign
// sprite for one of our menu sprites after a resource conflict.
static bool8 MvOwnsSprite(u8 id, const struct SpriteTemplate *t)
{
    return id<MAX_SPRITES && gSprites[id].inUse && gSprites[id].template==t;
}
static bool8 MvHudStillSafe(void)
{
    u8 i,j,k;
    for(i=0;i<8;i++) if(sMvHudSprites[i]<MAX_SPRITES)
    {
        u8 owner=sMvHudOwner[i];
        if (!MvOwnsSprite(sMvHudSprites[i], &sMvHudTemplates[i])
            || owner>=8 || sMvHudSprites[owner]>=MAX_SPRITES
            || sMvHudBank[i]>=16 || gSprites[sMvHudSprites[i]].oam.paletteNum!=sMvHudBank[i]
            || GetSpriteTileStartByTag(MV_HUD_TAG(i))!=gSprites[sMvHudSprites[i]].sheetTileStart)
            return FALSE;
        if (!sMvHudBorrowed[owner] && IndexOfSpritePaletteTag(MV_HUD_TAG(owner))!=sMvHudBank[i]) return FALSE;
    }
    for(i=0;i<8;i++) if(sMvHudSprites[i]<MAX_SPRITES && sMvHudOwner[i]==i)
    {
        u8 bank=sMvHudBank[i];
        if (memcmp(gPlttBufferUnfaded+OBJ_PLTT_ID(bank),sMvHudExpectedPal[i],32)) return FALSE;
        if (!sMvHudBorrowed[i]) continue;
        if (bank>=gReservedSpritePaletteCount) return FALSE;
        for(j=0;j<MAX_SPRITES;j++)
        {
            if (!gSprites[j].inUse || gSprites[j].oam.objMode==ST_OAM_OBJ_WINDOW) continue;
            if (!gSprites[j].oam.bpp && gSprites[j].oam.paletteNum!=bank) continue;
            for(k=0;k<8;k++) if(sMvHudSprites[k]==j && sMvHudOwner[k]==i) break;
            if(k==8) return FALSE;
        }
    }
    return TRUE;
}
#define MV_ICON_TAG(i) (0xD7A0 + (i))
EWRAM_DATA static u8 sMvIconSprites[MV_ICON_COUNT] = {0};
EWRAM_DATA static u8 sMvIconBorrowed[MV_ICON_COUNT] = {0};
EWRAM_DATA static u16 sMvIconSavedPal[MV_ICON_COUNT][16] = {0};
EWRAM_DATA static u16 sMvIconSavedFaded[MV_ICON_COUNT][16] = {0};
EWRAM_DATA static struct SpriteTemplate sMvIconTemplates[MV_ICON_COUNT] = {0}; // not IWRAM: that is also the stack
// Field reserves 13 OBJ palettes. Temporarily borrow only reserved slots not
// referenced by ANY allocated sprite, leaving ordinary allocator slots for HUD.
static bool8 MvIconPaletteUsed(u8 pal, u8 except)
{
    u8 i;
    for (i=0;i<MAX_SPRITES;i++)
        if (i!=except && gSprites[i].inUse && gSprites[i].oam.objMode!=ST_OAM_OBJ_WINDOW
            && (gSprites[i].oam.bpp || gSprites[i].oam.paletteNum==pal)) return TRUE;
    return FALSE;
}
// Draw a compact LOCKED label into an existing 32x32 sprite. No new OBJ
// tiles, palettes, or persistent image buffer. Original graphics remain in ROM.
static void MvIconLabel(u8 *tiles,const u16 *pal)
{
    static const u8 glyphs[6][5]={{4,4,4,4,7},{7,5,5,5,7},{7,4,4,4,7},{5,5,6,5,5},{7,4,6,4,7},{6,5,5,5,6}};
    u8 i,x,y,ink=1,shadow=1;
    u16 brightest=0,darkest=0xFFFF;
    for(i=1;i<16;i++)
    {
        u16 c=pal[i],lum=(c&31)*3+((c>>5)&31)*6+((c>>10)&31);
        if(lum>brightest){brightest=lum;ink=i;}
        if(lum<darkest){darkest=lum;shadow=i;}
    }
    for(y=23;y<30;y++)for(x=3;x<29;x++)
    {
        u8 col=shadow;
        if(y>=24 && y<29 && x>=5 && x<28)
        {
            u8 glyph=(x-5)/4,bit=(x-5)%4;
            if(bit<3 && (glyphs[glyph][y-24]&(4>>bit)))col=ink;
        }
        u8 *dst=&tiles[((y/8)*4+x/8)*32+(y%8)*4+(x%8)/2];
        *dst=(x&1)?((*dst&15)|(col<<4)):((*dst&240)|col);
    }
}
static void MvRefreshIconLocks(void)
{
    u8 mask=MvLockedIconMask(),i,changed=mask^sMvLockedIcons;
    // Called inside the hidden radial return render fence, never during idle.
    for(i=0;i<MV_ICON_COUNT;i++)if((changed&(1u<<i)) && sMvIconSprites[i]<MAX_SPRITES)
    {
        ALIGNED(4) u8 tiles[512];
        MvCopy16(gMultiverseIconTiles[i],tiles,sizeof(tiles));
        if(mask&(1u<<i))MvIconLabel(tiles,gMultiverseIconPalettes[i]);
        MvCopy16(tiles,(u8 *)OBJ_VRAM0+gSprites[sMvIconSprites[i]].sheetTileStart*32,sizeof(tiles));
    }
    sMvLockedIcons=mask;
}
static bool8 MvIconOpen(u8 i)
{
    const struct MultiverseIconPosition *p=&gMultiverseIconPositions[i];
    const u16 tag=MV_ICON_TAG(i);
    const u16 *pal=gMultiverseIconPalettes[i];
    struct SpriteTemplate *t=&sMvIconTemplates[i];
    ALIGNED(4) u8 lockedTiles[512];
    const u8 *tiles=gMultiverseIconTiles[i];
    if(sMvLockedIcons&(1u<<i))
    {
        MvCopy16(tiles,lockedTiles,sizeof(lockedTiles));
        MvIconLabel(lockedTiles,pal);tiles=lockedTiles;
    }
    struct SpriteSheet sheet={tiles,512,tag};
    s16 slot;
    u32 id;
    // Never borrow the player's main palette (slot zero).
    for (slot=min(gReservedSpritePaletteCount,16)-1;slot>0;slot--)
        if (!MvIconPaletteUsed(slot,MAX_SPRITES)) break;
    if (slot<=0)
        return MvCreatePaletteSprite(tag,t,&sMvIconSprites[i],tiles,pal,p->x,p->y);
    if (GetSpriteTileStartByTag(tag)!=TAG_NONE || IndexOfSpriteTileTag(TAG_NONE)==0xFF) return FALSE;
    LoadSpriteSheet(&sheet);
    if (GetSpriteTileStartByTag(tag)==TAG_NONE) return FALSE;
    *t=(struct SpriteTemplate){.tileTag=tag,.paletteTag=TAG_NONE,.oam=&sMvHudOam,
        .anims=gDummySpriteAnimTable,.affineAnims=gDummySpriteAffineAnimTable,.callback=SpriteCallbackDummy};
    id=CreateSpriteUnchecked(t,p->x,p->y,0);
    if (id>=MAX_SPRITES) { FreeSpriteTilesByTag(tag); return FALSE; }
    MvCopy16(gPlttBufferUnfaded+OBJ_PLTT_ID(slot),sMvIconSavedPal[i],32);
    MvCopy16(gPlttBufferFaded+OBJ_PLTT_ID(slot),sMvIconSavedFaded[i],32);
    LoadPalette(pal,OBJ_PLTT_ID(slot),32);
    gSprites[id].oam.paletteNum=slot;
    sMvIconSprites[i]=id;
    sMvIconBorrowed[i]=slot;
    return TRUE;
}
static bool8 MvIconsOpen(void)
{
    u8 i;
    for (i=0;i<MV_ICON_COUNT;i++) if (!MvIconOpen(i)) { sNexusReject=40+i; return FALSE; }
    return TRUE;
}
static bool8 MvIconsStillSafe(void)
{
    u8 i;
    for (i=0;i<MV_ICON_COUNT;i++)
    {
        u8 pal=sMvIconBorrowed[i];
        if (!MvOwnsSprite(sMvIconSprites[i], &sMvIconTemplates[i])
            || GetSpriteTileStartByTag(MV_ICON_TAG(i))!=gSprites[sMvIconSprites[i]].sheetTileStart) return FALSE;
        if (pal==0xFF)
        {
            pal=IndexOfSpritePaletteTag(MV_ICON_TAG(i));
            if (pal>=16 || gSprites[sMvIconSprites[i]].oam.paletteNum!=pal
                || memcmp(gPlttBufferUnfaded+OBJ_PLTT_ID(pal),gMultiverseIconPalettes[i],32)!=0) return FALSE;
            continue;
        }
        if (pal>=gReservedSpritePaletteCount || gSprites[sMvIconSprites[i]].oam.paletteNum!=pal || MvIconPaletteUsed(pal,sMvIconSprites[i])
            || memcmp(gPlttBufferUnfaded+OBJ_PLTT_ID(pal),gMultiverseIconPalettes[i],32)!=0)
            return FALSE;
    }
    return TRUE;
}
static void MvIconsClose(void)
{
    u8 i;
    for (i=0;i<MV_ICON_COUNT;i++) if (sMvIconSprites[i]<MAX_SPRITES)
    {
        u8 pal=sMvIconBorrowed[i];
        if (MvOwnsSprite(sMvIconSprites[i], &sMvIconTemplates[i]))
            DestroySprite(&gSprites[sMvIconSprites[i]]);
        FreeSpriteTilesByTag(MV_ICON_TAG(i));
        if (pal==0xFF) FreeSpritePaletteByTag(MV_ICON_TAG(i));
        else if (memcmp(gPlttBufferUnfaded+OBJ_PLTT_ID(pal),gMultiverseIconPalettes[i],32)==0)
        {
            // If the field already replaced the palette, retain the new field colors.
            MvCopy16(sMvIconSavedPal[i],gPlttBufferUnfaded+OBJ_PLTT_ID(pal),32);
            MvCopy16(sMvIconSavedFaded[i],gPlttBufferFaded+OBJ_PLTT_ID(pal),32);
        }
        sMvIconBorrowed[i]=0xFF;
        sMvIconSprites[i]=MAX_SPRITES;
    }
}
static void MvHudClose(void)
{
    u8 i;
    for(i=0;i<8;i++) if(sMvHudSprites[i]<MAX_SPRITES)
    {
        if (MvOwnsSprite(sMvHudSprites[i], &sMvHudTemplates[i]))
            DestroySprite(&gSprites[sMvHudSprites[i]]);
        FreeSpriteTilesByTag(MV_HUD_TAG(i));
    }
    for(i=0;i<8;i++) if(sMvHudSprites[i]<MAX_SPRITES)
    {
        if(sMvHudOwner[i]==i)
        {
            u8 bank=sMvHudBank[i];
            if (!sMvHudBorrowed[i]) FreeSpritePaletteByTag(MV_HUD_TAG(i));
            else if (!memcmp(gPlttBufferUnfaded+OBJ_PLTT_ID(bank),sMvHudExpectedPal[i],32))
            {
                MvCopy16(sMvHudSavedPal[i],gPlttBufferUnfaded+OBJ_PLTT_ID(bank),32);
                MvCopy16(sMvHudSavedFaded[i],gPlttBufferFaded+OBJ_PLTT_ID(bank),32);
            }
        }
        sMvHudBorrowed[i]=FALSE; sMvHudSprites[i]=MAX_SPRITES;
    }
}
// Each invisible OBJ-window sprite marks ONLY translucent panel pixels.
// Dynamic HUD glyphs remove their pixels from the mask before it is uploaded.
#define MV_GLASS_TAG(i) (0xD790 + (i))
// Track protected pixels only in the unique dynamic HUD tiles. Every
// MvHudPixel call allocates one tile per map cell; the later rain pass only
// replaces immutable tile 7, so these entries remain stable until masks upload.
// 100 * 8 = 800 bytes instead of 11 * 256 = 2816 bytes of EWRAM.
EWRAM_DATA static u8 sMvHudProtected[MV_HUD_TILE_LIMIT][8] = {0};
STATIC_ASSERT(sizeof(sMvSystemGlassScratch) >= 2048, NexusGlassScratchSize);
EWRAM_DATA static u8 sMvGlassSprites[MV_GLASS_COUNT] = {0};
EWRAM_DATA static bool8 sMvGlassRegsOwned = FALSE;
EWRAM_DATA static bool8 sNxOpaqueFallback=FALSE;
EWRAM_DATA static u16 sMvSavedDispCnt = 0, sMvSavedWinOut = 0, sMvSavedBlend = 0, sMvSavedAlpha = 0;
static const struct OamData sMvGlassOam32 = {.shape=0,.size=2,.objMode=ST_OAM_OBJ_WINDOW,.priority=0};
static const struct OamData sMvGlassOam64 = {.shape=1,.size=3,.objMode=ST_OAM_OBJ_WINDOW,.priority=0};
EWRAM_DATA static struct SpriteTemplate sMvGlassTemplates[MV_GLASS_COUNT] = {0}; // not IWRAM: that is also the stack

static void MvGlassPrepare(void)
{
    u8 i;
    memset(sMvHudProtected, 0, sizeof(sMvHudProtected));
    for (i=0;i<MV_GLASS_COUNT;i++) sMvGlassSprites[i] = MAX_SPRITES;
}
// Return the protected bits for one screen-aligned 8-pixel row.
static u8 MvGlassProtectedRow(u16 x, u16 y)
{
    u16 tile;
    if (x >= 240 || y >= 160) return 0;
    tile = sMvMap[(y / 8) * 32 + x / 8] & 0x3FF;
    if (tile < MV_TILE_COUNT || tile >= MV_TILE_COUNT + MV_HUD_TILE_LIMIT) return 0;
    return sMvHudProtected[tile - MV_TILE_COUNT][y & 7];
}
// The rectangles need not align to screen tiles. Combine the two adjacent
// screen rows, then clear the original mask nibbles, with no extra scratch.
static void MvGlassBuildMask(u8 i, u16 size)
{
    const struct MultiverseGlassRect *r = &gMultiverseGlassRects[i];
    u8 tx, ty, row, pair;
    u16 offset = 0;
    MvCopy16(gMultiverseGlassMasks[i], sMvSystemGlassScratch, size);
    for (ty = 0; ty < 4; ty++)
        for (tx = 0; tx < r->width / 8; tx++)
            for (row = 0; row < 8; row++)
            {
                u16 x = r->x + tx * 8, y = r->y + ty * 8 + row;
                u8 shift = x & 7;
                u8 bits = MvGlassProtectedRow(x, y) >> shift;
                if (shift) bits |= MvGlassProtectedRow((x & ~7) + 8, y) << (8 - shift);
                for (pair = 0; pair < 4; pair++, offset++, bits >>= 2)
                {
                    if (bits & 1) sMvSystemGlassScratch[offset] &= 0xF0;
                    if (bits & 2) sMvSystemGlassScratch[offset] &= 0x0F;
                }
            }
}
static void MvGlassApply(void)
{
    if (!sMvGlassRegsOwned) return;
    // WIN0/1 otherwise take precedence over the object-window mask.
    NexusRenderSetDisplay((NexusRenderDisplay()&~(DISPCNT_WIN0_ON|DISPCNT_WIN1_ON))|DISPCNT_OBJWIN_ON);
    SetGpuReg(REG_OFFSET_WINOUT,WINOUT_WIN01_BG_ALL|WINOUT_WIN01_OBJ|WINOUT_WINOBJ_ALL);
    SetGpuReg(REG_OFFSET_BLDCNT,BLDCNT_TGT1_BG0|BLDCNT_EFFECT_BLEND|BLDCNT_TGT2_BG1|BLDCNT_TGT2_BG2|BLDCNT_TGT2_BG3|BLDCNT_TGT2_OBJ|BLDCNT_TGT2_BD);
    SetGpuReg(REG_OFFSET_BLDALPHA,BLDALPHA_BLEND(NexusGlassAlpha(),16-NexusGlassAlpha()));
}
static void MvGlassAcquireRegs(void)
{
    sMvSavedDispCnt=NexusRenderDisplay();
    sMvSavedWinOut=GetGpuReg(REG_OFFSET_WINOUT);
    sMvSavedBlend=GetGpuReg(REG_OFFSET_BLDCNT);
    sMvSavedAlpha=GetGpuReg(REG_OFFSET_BLDALPHA);
    sMvGlassRegsOwned=TRUE;
    MvGlassApply();
}
static void MvGlassClose(void)
{
    u8 i;
    NexusRenderBegin();
    sNxOpaqueFallback=FALSE;
    for (i=0;i<MV_GLASS_COUNT;i++)
    {
        if (sMvGlassSprites[i]>=MAX_SPRITES) continue;
        if (MvOwnsSprite(sMvGlassSprites[i], &sMvGlassTemplates[i]))
            DestroySprite(&gSprites[sMvGlassSprites[i]]);
        FreeSpriteTilesByTag(MV_GLASS_TAG(i));
        sMvGlassSprites[i]=MAX_SPRITES;
    }
    if (!sMvGlassRegsOwned) return;
    SetGpuReg(REG_OFFSET_WINOUT,sMvSavedWinOut);
    SetGpuReg(REG_OFFSET_BLDCNT,sMvSavedBlend);
    SetGpuReg(REG_OFFSET_BLDALPHA,sMvSavedAlpha);
    NexusRenderSetDisplay(sMvSavedDispCnt);
    sMvGlassRegsOwned=FALSE;
}
static bool8 MvGlassStillSafe(void)
{
    u8 i;
    if (!sMvGlassRegsOwned) return sNxOpaqueFallback;
    for(i=0;i<MV_GLASS_COUNT;i++) if(sMvGlassSprites[i]<MAX_SPRITES)
        if(!MvOwnsSprite(sMvGlassSprites[i],&sMvGlassTemplates[i])
           || GetSpriteTileStartByTag(MV_GLASS_TAG(i))!=gSprites[sMvGlassSprites[i]].sheetTileStart)
            return FALSE;
    return TRUE;
}
static bool8 MvGlassOpen(void)
{
    u8 i;
    for (i=0;i<MV_GLASS_COUNT;i++)
    {
        const struct MultiverseGlassRect *r=&gMultiverseGlassRects[i];
        u16 tag=MV_GLASS_TAG(i);
        struct SpriteSheet sheet={sMvSystemGlassScratch,r->width*16,tag};
        struct SpriteTemplate *t=&sMvGlassTemplates[i];
        u32 id;
        if (GetSpriteTileStartByTag(tag)!=TAG_NONE || IndexOfSpriteTileTag(TAG_NONE)==0xFF) goto fail;
        MvGlassBuildMask(i,sheet.size);
        LoadSpriteSheet(&sheet);
        if (GetSpriteTileStartByTag(tag)==TAG_NONE) goto fail;
        *t=(struct SpriteTemplate){.tileTag=tag,.paletteTag=TAG_NONE,
            .oam=r->width==32?&sMvGlassOam32:&sMvGlassOam64,
            .anims=gDummySpriteAnimTable,.affineAnims=gDummySpriteAffineAnimTable,.callback=SpriteCallbackDummy};
        id=CreateSpriteUnchecked(t,r->x+r->width/2,r->y+16,0);
        if (id>=MAX_SPRITES) { FreeSpriteTilesByTag(tag); goto fail; }
        sMvGlassSprites[i]=id;
    }
    MvGlassAcquireRegs();
    return TRUE;
fail:
    // Glass is optional; preserve the custom interface on crowded maps.
    DebugPrintf("NX radial glass unavailable at %d", i);
    MvGlassClose();
    sNxOpaqueFallback=TRUE;
    return TRUE;
}

static void MvHudPixel(u8 x, u8 y, u8 color)
{
    u16 *entry;
    u16 tile;
    u8 *pixel;
    if (x>=240 || y>=160) return;
    entry=&sMvMap[(y/8)*32+x/8];
    tile=*entry & 0x3FF;
    if (tile < MV_TILE_COUNT)
    {
        if (sMvHudTileCount >= MV_HUD_TILE_LIMIT) return;
        MvCopy16(gMultiverseMenuFrameTiles+tile*32,sMvHudTiles[sMvHudTileCount],32);
        tile = MV_TILE_COUNT+sMvHudTileCount++;
        *entry = tile | 0xD000;
    }
    pixel = &sMvHudTiles[tile-MV_TILE_COUNT][(y%8)*4+(x%8)/2];
    if (x&1) *pixel = (*pixel&15)|(color<<4); else *pixel = (*pixel&240)|color;
    sMvHudProtected[tile - MV_TILE_COUNT][y & 7] |= 1u << (x & 7);
}
static const u16 sMvGlyphs[] = {31599,11415,29671,29647,23497,31183,31215,29330,31727,31695,11245,27566,31015,27502,31143,31140,14699,23533,29847,4719,23469,18727,24557,27501,11114,27556,31609,27565,14478,29842,23407,23378,23549,23213,23186,29351,1040,448,0};
static void MvHudText(u8 x,u8 y,const u8 *str,u8 limit,bool8 value)
{
    u8 i,j,k,c,g,pass;
    for(pass=0;pass<2;pass++)
    for(i=0;i<limit && str[i]!=EOS;i++)
    {
        c=str[i]; g=38;
        if(c>=CHAR_0 && c<=CHAR_9) g=c-CHAR_0;
        else if(c>=CHAR_A && c<=CHAR_Z) g=10+c-CHAR_A;
        else if(c>=CHAR_a && c<=CHAR_z) g=10+c-CHAR_a;
        else if(c==CHAR_COLON) g=36; else if(c==CHAR_HYPHEN) g=37;
        for(j=0;j<5;j++) for(k=0;k<3;k++)
            if((sMvGlyphs[g] & (1<<(14-j*3-k))) || (c==CHAR_PLUS && (j==2 || (k==1 && j>=1 && j<=3)))) MvHudPixel(x+i*4+k+(pass==0),y+j+(pass==0),pass==0?13:(value?15:(j<2?1:3)));
    }
}
// The location compartment is 56 pixels wide. Use narrow I/space advances
// so LITTLEROOT TOWN fits, and a real ellipsis for longer names.
static void MvHudLocation(const u8 *str)
{
    u8 i,pass,x,j,k,c,g,w;
    u16 width=0;
    for(i=0;i<63 && str[i]!=EOS;i++) width+=(str[i]==CHAR_SPACE || str[i]==CHAR_I || str[i]==CHAR_i)?2:4;
    for(pass=0;pass<2;pass++)
    {
        x=39;
        for(i=0;i<63 && str[i]!=EOS;i++)
        {
            c=str[i];w=(c==CHAR_SPACE || c==CHAR_I || c==CHAR_i)?2:4;
            if(x+w>(width>56?89:95)) break;
            g=38;
            if(c>=CHAR_0 && c<=CHAR_9)g=c-CHAR_0;
            else if(c>=CHAR_A && c<=CHAR_Z)g=10+c-CHAR_A;
            else if(c>=CHAR_a && c<=CHAR_z)g=10+c-CHAR_a;
            else if(c==CHAR_HYPHEN)g=37;
            if(c==CHAR_I || c==CHAR_i)
                for(j=0;j<5;j++) MvHudPixel(x+(pass==0),7+j+(pass==0),pass==0?13:15);
            else if(c!=CHAR_SPACE)
                for(j=0;j<5;j++)for(k=0;k<3;k++)if(sMvGlyphs[g]&(1<<(14-j*3-k)))
                    MvHudPixel(x+k+(pass==0),7+j+(pass==0),pass==0?13:15);
            x+=w;
        }
        if(str[i]!=EOS)
            for(k=0;k<3;k++) MvHudPixel(89+k*2+(pass==0),11+(pass==0),pass==0?13:15);
    }
}
static const u32 sMvClockGlyphs[] = {261724575,39985703,252835983,252834079,161083665,260632863,260635039,252781636,261749151,261746975,263168};
static void MvHudClock(u8 x,u8 y,const u8 *str)
{
    u8 pass,i,j,k,g;
    for(pass=0;pass<2;pass++)
    for(i=0;i<5;i++)
    {
        g=str[i]==CHAR_COLON?10:str[i]-CHAR_0;
        if(g>10) continue;
        for(j=0;j<7;j++) for(k=0;k<4;k++)
            if(sMvClockGlyphs[g] & (1u<<(27-j*4-k)))
                MvHudPixel(x+i*5+k+(pass==0),y+j+(pass==0),pass==0?13:15);
    }
}
static void MvMiniPixel(u8 *tiles, u8 x, u8 y, u8 color)
{
    u8 *p=&tiles[((y/8)*4+x/8)*32+(y%8)*4+(x%8)/2];
    if (x&1) *p=(*p&15)|(color<<4); else *p=(*p&240)|color;
}
static bool8 MvMiniMapOpen(void)
{
    ALIGNED(4) u8 tiles[512];
    u8 region,x,y;
    bool8 marker;
    if (!sMvHud.mapUnlocked) return TRUE;
    marker=MultiverseHud_GetMapPosition(&region,&x,&y);
    if (region>=MV_REGION_COUNT) return FALSE;
    MvCopy16(gMultiverseMiniMapTiles[region],tiles,sizeof(tiles));
    if (marker && x<28 && y<15)
    {
        x+=2; y+=8;
        // The marker is clamped to the geographic crop, not the adjacent panel.
        if (x>2) MvMiniPixel(tiles,x-1,y,15);
        if (x<29) MvMiniPixel(tiles,x+1,y,15);
        if (y>8) MvMiniPixel(tiles,x,y-1,15);
        if (y<22) MvMiniPixel(tiles,x,y+1,15);
        MvMiniPixel(tiles,x,y,14);
    }
    return MvHudSprite(7,tiles,gMultiverseMiniMapPalettes[region],21,16);
}
// Palette-preserving area sampling: keep small icons at native size and
// fit large icons proportionally. No recoloring or source asset edits.
static u8 MvPartyReadPixel(const u8 *tiles, u8 x, u8 y)
{
    u16 offset = ((y / 8) * 4 + x / 8) * 32 + (y % 8) * 4 + (x % 8) / 2;
    return (tiles[offset] >> ((x & 1) * 4)) & 15;
}
static void MvFitPartyIcon(const u8 *source, u8 *out)
{
    u8 x,y,left=32,top=32,right=0,bottom=0,w,h,dw,dh,ox,oy;
    memset(out,0,512);
    for(y=0;y<32;y++) for(x=0;x<32;x++) if(MvPartyReadPixel(source,x,y))
    { if(x<left) left=x; if(y<top) top=y; if(x>right) right=x; if(y>bottom) bottom=y; }
    if(left==32) return;
    w=right-left+1; h=bottom-top+1;
    if(w<=17 && h<=18) { dw=w; dh=h; }
    else if(w*18 >= h*17) { dw=17; dh=max(1,(h*17+w/2)/w); }
    else { dh=18; dw=max(1,(w*18+h/2)/h); }
    ox=(32-dw)/2; oy=(32-dh)/2;
    for(y=0;y<dh;y++) for(x=0;x<dw;x++)
    {
        // Integer overlap of each source pixel with the destination cell.
        // Select the dominant original opaque color; the center breaks ties.
        u16 scores[16]={0}, best=0, opaque=0;
        u16 l=x*w,r=(x+1)*w,t=y*h,b=(y+1)*h;
        u8 sx,sy,c,value=0;
        u8 center=MvPartyReadPixel(source,left+(l+r)/(2*dw),top+(t+b)/(2*dh));
        for(sy=t/dh;sy<(b+dh-1)/dh;sy++)
            for(sx=l/dw;sx<(r+dw-1)/dw;sx++)
            {
                u16 area=(min(r,(sx+1)*dw)-max(l,sx*dw))*(min(b,(sy+1)*dh)-max(t,sy*dh));
                c=MvPartyReadPixel(source,left+sx,top+sy);
                scores[c]+=area;
                if(c) opaque+=area;
            }
        if(opaque*2>=w*h || (center && opaque*3>=w*h))
            for(c=1;c<16;c++)
                if(scores[c]>best || (scores[c] && scores[c]==best && c==center))
                { best=scores[c]; value=c; }
        {
            u8 px=ox+x,py=oy+y;
            u16 offset=((py/8)*4+px/8)*32+(py%8)*4+(px%8)/2;
            out[offset] |= value << ((px&1)*4);
        }
    }
    // A very sparse source must not disappear entirely.
    for(x=0;x<32;x++) for(y=0;y<16;y++) if(out[x*16+y]) return;
    for(y=top;y<=bottom;y++) for(x=left;x<=right;x++) if(MvPartyReadPixel(source,x,y))
    { out[((15/8)*4+15/8)*32+(15%8)*4+(15%8)/2]=MvPartyReadPixel(source,x,y)<<4; return; }
}
// Up to four characters. Larger totals use a conservative thousands display.
static void MvHudCount(u8 x,u32 count)
{
    u8 txt[5];
    if(count<=9999)ConvertIntToDecimalStringN(txt,count,STR_CONV_MODE_LEFT_ALIGN,4);
    else
    {
        u32 k=min(count/1000,99);
        txt[0]=CHAR_0+k/10;txt[1]=CHAR_0+k%10;txt[2]=CHAR_K;txt[3]=CHAR_PLUS;txt[4]=EOS;
    }
    MvHudText(x,13,txt,4,TRUE);
}
static u8 NexusHudHealthInk(u16 hp,u16 maxHp)
{
    if(!hp || !maxHp)return 13;
    if((u32)hp*2>maxHp)return 6;
    if((u32)hp*5>maxHp)return 7;
    return 10;
}
// Small binary-like code columns in otherwise flat party-panel glass.
// Unique dynamic tiles preserve native text/HP pixels and use the existing
// HUD budget. Never remove the glass mask: the code is part of the glass.
static void MvHudCode(void)
{
    u8 x,y,g;
    sNxRainHudFirst=0;
    if(sMvHudTileCount+4>MV_HUD_TILE_LIMIT)return;
    sNxRainHudFirst=MV_TILE_COUNT+sMvHudTileCount;
    for(g=0;g<4;g++)
    {
        u8 i=sNxRainLookup[MV_TILE_COUNT+g]-1;
        MvCopy16(sNxRainTiles[0][i],sMvHudTiles[sMvHudTileCount++],32);
    }
    for(y=0;y<20;y++)for(x=0;x<30;x++)
    {
        u16 *entry=&sMvMap[y*32+x];
        // A few isolated falling symbols in the side glass, never on text or bars.
        if((*entry&0x3FF)==7 && (x==2 || x==5 || x==24 || x==27)
            && y%3==(x/2)%3)
            *entry=0xD000|(sNxRainHudFirst+(x&3));
    }
}
// One-based lookup; zero means this tile is not animated rain.
static u8 NexusRainIndex(u16 tile)
{
    if(tile>=MV_TILE_COUNT)
    {
        if(!sNxRainHudFirst || tile<sNxRainHudFirst || tile>=sNxRainHudFirst+4)return 0;
        tile=MV_TILE_COUNT+tile-sNxRainHudFirst;
    }
    if(tile>=MV_TILE_COUNT+4)return 0;
    return sNxRainLookup[tile];
}
static const u8 sNxOmnexionHudIcon[512] __attribute__((aligned(4))) = {
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,16,1,0,0,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,16,0,0,0,16,0,0,0,16,0,0,0,16,0,0,0,16,
    0,112,1,0,0,103,1,112,112,86,1,103,103,33,113,86,22,188,113,118,193,178,97,103,43,178,114,86,43,43,98,21,
    103,1,0,0,86,1,0,0,21,16,1,0,113,102,1,0,102,21,0,0,86,161,1,0,17,154,26,0,209,169,153,1,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
    177,43,85,17,33,178,28,209,17,34,17,213,16,17,101,21,0,81,86,129,0,97,23,152,0,81,198,129,0,16,102,23,
    221,223,169,1,253,158,153,1,253,223,170,1,221,159,233,31,169,249,157,1,250,253,26,0,249,159,1,0,17,1,0,0,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
    0,0,17,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
};
static const u16 sNxOmnexionHudShinyPalette[16] __attribute__((aligned(4))) = { 0x03E0, 0x0C22, 0x1464, 0x20A7, 0x312B, 0x49D1, 0x62D7, 0x7B9D, 0x04CA, 0x0996, 0x0E3B, 0x1AFE, 0x3F9F, 0x050F, 0x1E9B, 0x57DF };
static bool8 MvHudOpen(void)
{
    u8 i,j,txt[12];
    ALIGNED(4) u8 partyTiles[512];
    MultiverseHud_Read(&sMvHud);
    sMvHudTileCount=0;
    for(i=0;i<8;i++) sMvHudSprites[i]=MAX_SPRITES;
    MvHudLocation(sMvHud.location);
    txt[0]=CHAR_0+sMvHud.hours/10; txt[1]=CHAR_0+sMvHud.hours%10; txt[2]=CHAR_COLON;
    txt[3]=CHAR_0+sMvHud.minutes/10; txt[4]=CHAR_0+sMvHud.minutes%10; txt[5]=EOS;
    MvHudClock(40,17,txt);
    for(i=0;i<PARTY_SIZE;i++)
    {
        const struct MultiversePartySlot *slot=&sMvHud.party[i];
        u8 x=sMvHudX[i];
        const u16 *palette=NULL;
        const u8 *tiles;
        if(!slot->species) continue;
        tiles=MultiverseHud_GetPartyPortrait(slot,&palette);
        // Compact display of native artwork; keep its original palette.
        if(tiles==NULL) continue;
        if (slot->species == SPECIES_OMNEXION && !slot->isEgg)
        {
            MvCopy16(sNxOmnexionHudIcon, partyTiles, sizeof(partyTiles));
            if (IsMonShiny(&gParties[B_TRAINER_PLAYER][i]))
                palette = sNxOmnexionHudShinyPalette;
        }
        else
            MvFitPartyIcon(tiles,partyTiles);
        // Crowded scene, no colours left: this picture stays away, the menu opens all the same
        MvHudSprite(i,partyTiles,palette,x,76);
        if(!slot->isEgg)
        {
            u8 fill = slot->maxHp ? min(10, (slot->hp * 10u + slot->maxHp - 1) / slot->maxHp) : 0;
            ConvertIntToDecimalStringN(txt,slot->level,STR_CONV_MODE_LEFT_ALIGN,3);
            MvHudText(x-5,85,txt,3,TRUE);
            for(j=0;j<10;j++) MvHudPixel(x-5+j,91,j<fill?NexusHudHealthInk(slot->hp,slot->maxHp):13);
        }
    }
    // One palette/OBJ for both counters, replacing the previous first-item OBJ.
    MvHudSprite(6,gNexusCounterIcons,gNexusCounterPalette,202,16);
    MvMiniMapOpen(); // last, so it only takes colours nothing else needs
    MvHudCount(193,sMvHud.ballCount);
    MvHudCount(218,sMvHud.potionCount);
    MvHudCode();
    MvCopy16(sMvHudTiles,(void *)(BG_CHAR_ADDR(2)+MV_TILE_COUNT*32),sMvHudTileCount*32);
    return TRUE;
}

// Rebuild the entire live HUD from the game, including clock and inventory.
// Called only with the menu owning its BG resources. Close old sprites first
// and start from the immutable frame map/masks, not stale dynamic glyphs.
static void MvRememberSelectionBase(void)
{
    u8 slot, i;
    for (slot = 0; slot < MV_ICON_COUNT; slot++)
        for (i = 0; i < gMultiverseSelectionCounts[slot]; i++)
            sMvSelectionBase[slot][i] = sMvMap[gMultiverseSelectionPatches[slot][i].mapIndex];
}

static void MvRestoreSelectionBase(void)
{
    u8 slot, i;
    for (slot = 0; slot < MV_ICON_COUNT; slot++)
        for (i = 0; i < gMultiverseSelectionCounts[slot]; i++)
            sMvMap[gMultiverseSelectionPatches[slot][i].mapIndex] = sMvSelectionBase[slot][i];
}

static bool8 MvRebuildHud(void)
{
    u16 i;
    MvGlassClose();
    MvHudClose();
    MvGlassPrepare();
    MvCopy16(gMultiverseMenuFrameMap,sMvMap,sizeof(sMvMap));
    for(i=0;i<1024;i++)
    {
        u16 tile=sMvMap[i]&0x3FF;
        sMvMap[i]=(sMvMap[i]&0x0FFF)|((tile>=MV_CORE_FIRST && tile<MV_TILE_COUNT)?0xF000:0xD000);
    }
    if(!MvHudOpen()) return FALSE;
    MvRememberSelectionBase();
    return TRUE;
}

// Halo indices 9 and 14 are exclusive to the ambient backlight in both
// banks. Only selected mask index 4 pulses more brightly in bank 14;
// neighboring hexes in shared tiles retain their ordinary ambient colors.
// Opening: core charges before the ring, then the code surges and settles.
// Closing: the code dims monotonically, with a small final core-only pulse.
static const u8 sNxOpenRim[25]={0,0,0,0,0,0,0,0,6,9,12,14,16,16,16,16,16,16,16,16,16,16,16,16,16};
static const u8 sNxOpenCore[25]={0,4,7,11,15,19,22,24,23,21,19,18,17,16,16,16,16,16,16,16,16,16,16,16,16};
static const u8 sNxOpenCode[25]={0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,4,7,16,16,15,15,15};
static const u8 sNxCloseRim[25]={0,0,0,0,0,0,0,0,6,8,9,10,11,12,12,13,13,14,14,15,15,15,16,16,16};
static const u8 sNxCloseCore[25]={0,2,10,5,6,7,8,9,10,11,12,12,13,13,14,14,15,15,15,16,16,16,16,16,16};
static const u8 sNxCloseCode[25]={0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,2,3,5,8,11,13,15};
static void MvPulsePalette(void)
{
    u8 ambient = sMvCoreTick < 48 ? sMvCoreTick / 3 : (95 - sMvCoreTick) / 3;
    // Keep the selected rim bright after the clockwise surge settles.
    u8 phase = sMvPulse<NX_SELECT_SURGE_FRAMES ? 15-sMvPulse/2 : 4+ambient/3;
    u8 step=NexusReducedMotion()?MV_PROJECT_FRAMES:sMvTransition;
    const u8 *rim=sMvClosing?sNxCloseRim:sNxOpenRim;
    const u8 *core=sMvClosing?sNxCloseCore:sNxOpenCore;
    const u8 *code=sMvClosing?sNxCloseCode:sNxOpenCode;
    // A small synchronized core response starts the one-shot selection surge.
    // Do not restart the boot animation or brighten the glass background.
    u8 corePower=core[step];
    if(!NexusReducedMotion() && !sMvClosing && step==MV_PROJECT_FRAMES && sMvPulse<4)
        corePower+=2-sMvPulse/2;
    NexusMainPalettes(NexusReducedMotion()?6:phase,NexusReducedMotion()?6:ambient,rim[step],corePower,code[step]);
}
// rainGroup=0 redraws the entire selected rim; otherwise redraw only tiles
// that mirror the pending rain batch. Preserve the existing dirty tile fence.
static void MvRefreshSelectedTilesForGroup(bool8 rebuildMap,u8 rainGroup)
{
    u8 i, j;
    bool8 motion=!NexusReducedMotion();
    u8 head=sMvPulse<NX_SELECT_SURGE_FRAMES?(sMvPulse*32/NX_SELECT_SURGE_FRAMES):sMvCoreTick/3;
    u8 width=sMvPulse<NX_SELECT_SURGE_FRAMES?12:3;
    if (rebuildMap)
        MvRestoreSelectionBase();
    for (i = 0; i < gMultiverseSelectionCounts[sMvSelected]; i++)
    {
        const struct MultiverseSelectionPatch *patch = &gMultiverseSelectionPatches[sMvSelected][i];
        u16 tile = sMvSelectionBase[sMvSelected][i] & 0x3FF;
        const u8 *source;
        bool8 isCore=tile>=MV_CORE_FIRST && tile<MV_TILE_COUNT;
        u8 rainIndex=isCore?0:NexusRainIndex(tile);
        ALIGNED(4) u8 out[32], coreTile[32];
        if(rainGroup && (!rainIndex || sNxRainGroup[rainIndex-1]+1!=rainGroup))continue;
        if (tile >= MV_TILE_COUNT)
            source = sMvHudTiles[tile - MV_TILE_COUNT];
        else if (tile >= MV_CORE_FIRST)
        {
            NexusCoreTile(sMvCoreTick/4,tile-MV_CORE_FIRST,coreTile); source=coreTile;
        }
        else
        {
            source = &gMultiverseMenuFrameTiles[tile * 32];
        }
        if(rainIndex)
        {
            u8 index=rainIndex-1;
            source=sNxRainTiles[sNxRainPhase[sNxRainGroup[index]]][index];
        }
        for (j = 0; j < sizeof(out); j++)
        {
            u8 m = patch->mask[j];
            // A directional input restarts a clockwise one-shot energy trace.
            // Once locked, the rim remains bright with a small slow-moving head.
            if(!isCore)
            {
                u8 a=m&15,b=m>>4;
                if(motion)
                {
                    if(a==4 && ((head-sNxRimAngle[sMvSelected][i][j*2])&31)<width)a=6;
                    if(b==4 && ((head-sNxRimAngle[sMvSelected][i][j*2+1])&31)<width)b=6;
                }
                m=a|(b<<4);
            }
            if(isCore)
            {
                u8 gate=NexusCoreProjectionMask(tile-MV_CORE_FIRST,j/4);
                if(!(gate&(1<<((j%4)*2))))m&=0xF0;
                if(!(gate&(1<<((j%4)*2+1))))m&=0x0F;
            }
            u8 keep = (m & 15 ? 0 : 15) | (m & 240 ? 0 : 240);
            out[j] = (source[j] & keep) | m;
        }
        NexusRenderSelectionTile(i,out);
        if (rebuildMap)
            sMvMap[patch->mapIndex] = (MV_SELECTION_FIRST + i) | ((tile >= MV_CORE_FIRST && tile < MV_TILE_COUNT)?0xF000:0xE000);
    }
    if (rebuildMap) MvDrawMap();
}
static void MvRefreshSelectedTiles(bool8 rebuildMap)
{
    MvRefreshSelectedTilesForGroup(rebuildMap,0);
}
static void MvSelectionIcons(void)
{
    u8 i,j,selected=sMvLogicalToSprite[sMvSelected];
    u8 strength=NexusReducedMotion()?0:(sMvPulse<NX_SELECT_SURGE_FRAMES?min(3,(NX_SELECT_SURGE_FRAMES-sMvPulse+1)/4):0);
    for(i=0;i<6;i++)if(sMvIconSprites[i]<MAX_SPRITES)
    {
        u8 bank=gSprites[sMvIconSprites[i]].oam.paletteNum;
        for(j=1;j<16;j++)
        {
            u16 c=gPlttBufferUnfaded[OBJ_PLTT_ID(bank)+j];
            gPlttBufferFaded[OBJ_PLTT_ID(bank)+j]=i==selected && !(sMvLockedIcons&(1u<<i))?NexusPowerMix(c,RGB(31,31,31),strength):c;
        }
    }
}
static void MvHighlight(void)
{
    MvRefreshSelectedTiles(TRUE);
    MvPulsePalette();
    if(sMvTransition>=MV_PROJECT_FRAMES && !sMvClosing)MvSelectionIcons();
}

static void MvClose(void);

static void MvProject(u8 step);
EWRAM_DATA static u8 sNxLastProfilePage=0;
static void NexusLogMemory(const char *stage)
{
#if !defined(NDEBUG)
    const struct MemBlock *head=HeapHead(), *block=head;
    u32 total=0, largest=0, used=0;
    u16 tile, objFree=0, objRun=0, objLargest=0;
    if (!head) return;
    do {
        if (block->allocated) used+=block->size;
        else {total+=block->size; if(block->size>largest)largest=block->size;}
        block=block->next;
    } while (block!=head);
    for(tile=gReservedSpriteTileCount;tile<TOTAL_OBJ_TILE_COUNT;tile++)
    {
        if(SpriteTileAllocBitmapOp(tile,2))objRun=0;
        else {objFree++;objRun++;if(objRun>objLargest)objLargest=objRun;}
    }
    DebugPrintf("NX %s heap used=%d free=%d largest=%d", stage, used, total, largest);
    DebugPrintf("NX %s OBJ free=%d bytes largest=%d bytes",stage,objFree*32,objLargest*32);
#else
    (void)stage;
#endif
}
static bool8 MvOpen(void)
{
    u16 *map = GetBgTilemapBuffer(0);
    u8 i;
    u16 mapIndex;
    if (sMvUtility) return FALSE; // Keep the reason from a forced fallback.
    sNexusReject=0;
#define NX_REQUIRE(condition, code) do { if (!(condition)) { sNexusReject=(code); return FALSE; } } while (0)
    NX_REQUIRE(MvNormal(), 1);
    if (!NexusCoreBankSafe()) return FALSE;
    NX_REQUIRE(map != NULL, 2);
    NX_REQUIRE(GetStartMenuWindowId() == WINDOW_NONE, 3);
    NX_REQUIRE(GetMapNamePopUpWindowId() == WINDOW_NONE, 4);
    NX_REQUIRE(GetBgAttribute(0, BG_ATTR_CHARBASEINDEX) == 2, 5);
    NX_REQUIRE(GetBgAttribute(0, BG_ATTR_MAPBASEINDEX) == 31, 6);
    NX_REQUIRE(!(GetGpuReg(REG_OFFSET_DISPCNT) & DISPCNT_OBJWIN_ON), 7);
    NX_REQUIRE(GetGpuReg(REG_OFFSET_DISPCNT) & DISPCNT_OBJ_1D_MAP, 8);
    NX_REQUIRE(GetGpuReg(REG_OFFSET_WIN0H) == 0x00FF, 9);
    NX_REQUIRE(GetGpuReg(REG_OFFSET_WIN0V) == 0x00FF, 10);
    NX_REQUIRE(GetGpuReg(REG_OFFSET_WIN1H) == 0xFFFF, 11);
    NX_REQUIRE(GetGpuReg(REG_OFFSET_WIN1V) == 0xFFFF, 12);
    NX_REQUIRE(GetBgAttribute(0, BG_ATTR_BASETILE) == 0, 13);
    NX_REQUIRE(GetBgAttribute(0, BG_ATTR_SCREENSIZE) == 0, 14);
    NX_REQUIRE(GetBgAttribute(0, BG_ATTR_PALETTEMODE) == 0, 15);
    NX_REQUIRE(sMvFieldBackup == NULL, 16);
    sNxLastProfilePage=0xFF;
    NexusLogMemory("before open");
    sMvFieldBackup = AllocUnchecked(sizeof(*sMvFieldBackup));
    NX_REQUIRE(sMvFieldBackup != NULL, 16);
#undef NX_REQUIRE
    NexusRenderBegin();
    NexusDisplayRead();
    sNexusDisplayPage=FALSE; sNexusUtilityPage=0; sNexusSavePage=FALSE;
    MvCopy16((void *)BG_CHAR_ADDR(2), sMvFieldBackup->tiles, MV_TILE_BYTES);
    MvCopy16(map, sMvFieldBackup->map, sizeof(sMvFieldBackup->map));
    MvCopy16(gPlttBufferUnfaded + 13 * 16, sMvSavedPal, sizeof(sMvSavedPal));
    MvCopy16(gPlttBufferFaded + 13 * 16, sMvSavedFaded, sizeof(sMvSavedFaded));
    sMvLockedIcons=MvLockedIconMask();
    for (i = 0; i < 6; i++) if (!(sMvLockedIcons&(1u<<sMvLogicalToSprite[i]))) { sMvSelected = i; break; }
    MvCopy16(gMultiverseMenuFrameMap, sMvMap, sizeof(sMvMap));
    for (mapIndex = 0; mapIndex < 1024; mapIndex++)
        {
        u16 tile=sMvMap[mapIndex]&0x3FF;
        sMvMap[mapIndex] = (sMvMap[mapIndex] & 0x0FFF) | ((tile>=MV_CORE_FIRST && tile<MV_TILE_COUNT)?0xF000:0xD000);
    }
    MvCopy16(gMultiverseMenuFrameTiles, (void *)BG_CHAR_ADDR(2), MV_TILE_COUNT * 32);
    NexusMainPalettes(0,0,16,16,15);
    sMvPulse = NX_SELECT_SURGE_FRAMES;
    sMvCoreTick = 0;
    sMvTransition = 0;
    sNxCoreProjectionLevel=0;
    NexusUploadCore(0);
    sMvClosing = FALSE;
    sMvSystem = FALSE;
    sMvPartyPage = FALSE;
    sMvCatalogPage = FALSE;
    sMvNavPage = FALSE;
    sMvMissionPage = FALSE;
    sMvDexPortrait = FALSE; sNxTrainerBadgeBank=FALSE;
    sMvActive = TRUE;
    MvGlassPrepare();
    for (i=0;i<8;i++) { sMvHudSprites[i]=MAX_SPRITES; sMvHudBorrowed[i]=FALSE; }
    for (i=0;i<MV_ICON_COUNT;i++) { sMvIconSprites[i]=MAX_SPRITES; sMvIconBorrowed[i]=0xFF; }
    MvBorrowSlots();
    if (!MvIconsOpen() || !MvHudOpen() || !MvGlassOpen())
    {
        MvClose();
        return FALSE;
    }
    MvRememberSelectionBase();
    NexusRainReset();
    MvHighlight();
    sMvTransition=NexusReducedMotion()?MV_PROJECT_FRAMES:0;
    MvProject(sMvTransition);
    sNxLastProfilePage=0;
    NexusLogMemory("radial open");
    return TRUE;
}
static void MvClose(void)
{
    u16 *map;
    if (!sMvActive) return;
    NexusRenderBegin();
    MvGlassClose();
    MvHudClose();
    MvIconsClose();
    MvReturnSlots();
    map = GetBgTilemapBuffer(0);
    MvCopy16(sMvFieldBackup->tiles, (void *)BG_CHAR_ADDR(2), MV_TILE_BYTES);
    if (map != NULL) MvCopy16(sMvFieldBackup->map, map, sizeof(sMvFieldBackup->map));
    sNxMapDirty=TRUE;
    MvCopy16(sMvSavedPal, gPlttBufferUnfaded + 13 * 16, sizeof(sMvSavedPal));
    MvCopy16(sMvSavedFaded, gPlttBufferFaded + 13 * 16, sizeof(sMvSavedFaded));
    sMvActive = FALSE;
    sNexusDisplayPage=FALSE; sNexusUtilityPage=0; sNexusSavePage=FALSE;
    sMvSystem = FALSE;
    sMvPartyPage = FALSE;
    sMvCatalogPage = FALSE;
    sMvNavPage = FALSE;
    sMvMissionPage = FALSE;
    sMvDexPortrait = FALSE; sNxTrainerBadgeBank=FALSE;
    sMvClosing = FALSE;
    // All restored tiles and the map are ready now. Do not carry a Nexus
    // presentation fence into native menus, saves, or a new field callback.
    if (map != NULL)
        MvCopy16(map, (void *)BG_SCREEN_ADDR(31), sizeof(sMvFieldBackup->map));
    NexusRenderReleaseToNative();
    FREE_AND_SET_NULL(sMvFieldBackup);
    NexusLogMemory("closed");
}
static void MvAnimate(void)
{
    MvGlassApply();
    if(NexusReducedMotion() && (gMain.vblankCounter1 & 1)) return;
    sMvCoreTick = (sMvCoreTick + 1) % 96;
    if ((sMvCoreTick & 3) == 0)NexusUploadCore(sMvCoreTick/4);
    if(sMvTransition>=MV_PROJECT_FRAMES && !sMvClosing)
    {
        NexusRainStep();
        bool8 selectionAnimating=sMvPulse<NX_SELECT_SURGE_FRAMES;
        if(selectionAnimating)sMvPulse++;
        // The steady rim head changes every three ticks and the core every
        // four. On other frames only mirror the rain tiles being uploaded.
        if(selectionAnimating || !(sMvCoreTick&3) || sMvCoreTick%3==0)
            MvRefreshSelectedTiles(FALSE);
        else if(sNxRainPending)
            MvRefreshSelectedTilesForGroup(FALSE,sNxRainPending);
        if(selectionAnimating || sMvCoreTick%3==0) MvPulsePalette();
        if(selectionAnimating) MvSelectionIcons();
    }
    else if(!(sMvCoreTick&3))MvRefreshSelectedTiles(FALSE);
}
// Device projection: reveal from the center, using existing map and sprites.
// No extra tile/palette allocation; closing reverses the same sequence.
#include "../graphics/multiverse/start_menu/projection_stages.inc"
// Dim only owned OBJ palettes in the display buffer; the authoritative
// unfaded palettes remain identical for the existing ownership checks.
static void MvProjectObj(u8 bank,u8 power)
{
    u8 i;
    if(bank>=16)return;
    for(i=1;i<16;i++)gPlttBufferFaded[OBJ_PLTT_ID(bank)+i]=NexusPowerScale(gPlttBufferUnfaded[OBJ_PLTT_ID(bank)+i],power);
}
static u8 MvProjectSpritePower(u8 step,u8 stage)
{
    u8 local=step<stage?0:min(16,4+(step-stage)*4);
    return sMvClosing?min(local,sNxCloseRim[step]):local;
}
static void MvProject(u8 step)
{
    static const u8 iconStage[6]={12,12,12,12,12,12};
    u16 *map=GetBgTilemapBuffer(0);u8 x,y,j;
    if(!map)return;
    if(sNxCoreProjectionLevel!=NexusCoreProjectionLevel(step))
    {
        sNxCoreProjectionLevel=NexusCoreProjectionLevel(step);
        NexusUploadCore(sMvCoreTick/4);
        MvRefreshSelectedTiles(FALSE);
    }
    if(step>=MV_PROJECT_FRAMES) MvCopy16(sMvMap,map,sizeof(sMvMap));
    else
    {
        for(y=0;y<32;y++)for(x=0;x<32;x++)
            map[y*32+x]=(x<30 && y<20 && sNexusProjectionStages[y][x] && step>=sNexusProjectionStages[y][x])?sMvMap[y*32+x]:0xD005;
    }
    for(j=0;j<MV_ICON_COUNT;j++)if(sMvIconSprites[j]<MAX_SPRITES)
    {
        struct Sprite *sprite=&gSprites[sMvIconSprites[j]];
        sprite->invisible=step<iconStage[j];
        MvProjectObj(sprite->oam.paletteNum,MvProjectSpritePower(step,iconStage[j]));
    }
    for(j=0;j<8;j++)if(sMvHudSprites[j]<MAX_SPRITES)
    {
        u8 stage=j<6?17:19;
        gSprites[sMvHudSprites[j]].invisible=step<stage;
        if(sMvHudOwner[j]==j)MvProjectObj(sMvHudBank[j],MvProjectSpritePower(step,stage));
    }
    MvPulsePalette();
    sNxMapDirty=TRUE;
}
static const u8 sMvSystemActions[] = {MENU_ACTION_SAVE,MENU_ACTION_OPTION,MENU_ACTION_PLAYER,MENU_ACTION_POKENAV,MENU_ACTION_DEXNAV,MENU_ACTION_EXIT};
static bool8 MvSystemAvailable(u8 row)
{
    u8 i;
    if (row==5) return TRUE;
    if (row==4 && MapHasNoEncounterData()) return FALSE;
    for (i=0;i<sNumStartMenuActions;i++)
        if (sCurrentStartMenuActions[i]==sMvSystemActions[row]) return TRUE;
    return FALSE;
}
static void MvSystemCompose(void)
{
    u8 row,x,y;
    MvCopy16(gMultiverseSystemMap,sMvMap,sizeof(sMvMap));
    for(row=0;row<6;row++)
        for(y=5+row*2;y<7+row*2;y++) for(x=6;x<24;x++)
            if(row==sMvSystemCursor) sMvMap[y*32+x]=(sMvMap[y*32+x]&0x0FFF)|0xF000;
            else if((row==3 || row==4) && !MvSystemAvailable(row))
                sMvMap[y*32+x]=gMultiverseSystemLocked[row-3][(y-5-row*2)*18+x-6];
}
static void MvSystemDraw(void)
{
    MvSystemCompose();
    NexusLoadOverlayPalette();
    NexusSelectionPalette(sMvNexusLogoTick);
    MvDrawMap();
}
// Nexus Drive system glass: mark fill pixels only, retaining opaque glyphs,
// row outlines and borders. Reuse the existing OBJ window tags after freeing
// the radial glass masks; no sprite palettes are allocated.
#define MV_SYSTEM_GLASS_COUNT 9
static const struct OamData sMvSystemGlassOam64Square = {.shape=0,.size=3,.objMode=ST_OAM_OBJ_WINDOW,.priority=0};
static const struct OamData sMvSystemGlassOamTall = {.shape=2,.size=3,.objMode=ST_OAM_OBJ_WINDOW,.priority=0};
static const struct { u8 x,y,w,h; } sMvSystemGlassRects[MV_SYSTEM_GLASS_COUNT] = {
    {40,8,64,64},{104,8,64,64},{168,8,32,64},
    {40,72,64,64},{104,72,64,64},{168,72,32,64},
    {40,136,64,32},{104,136,64,32},{168,136,32,32},
};
// One lookup per packed 4bpp byte, rather than two coordinate divisions
// and per-pixel branches. Only glass fill indices 8 and 13 blend.
static const u8 sNxGlassByte[256]={
0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,16,16,16,16,16,16,16,16,17,16,16,16,16,17,16,16,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,16,16,16,16,16,16,16,16,17,16,16,16,16,17,16,16,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0};
static u16 NexusPanelMaskSize(u8 i)
{
    return sMvSystemGlassRects[i].w*sMvSystemGlassRects[i].h/2;
}
static void NexusPanelBuildMask(u8 i,const u8 *tiles,u16 tileCount,u8 *out)
{
    u8 tx,ty,k,cols=sMvSystemGlassRects[i].w/8,rows=sMvSystemGlassRects[i].h/8;
    u8 left=sMvSystemGlassRects[i].x/8,top=sMvSystemGlassRects[i].y/8;
    for(ty=0;ty<rows;ty++) for(tx=0;tx<cols;tx++,out+=32)
    {
        u16 entry,tile;
        if(left+tx>=30 || top+ty>=20) {memset(out,0,32);continue;}
        entry=sMvMap[(top+ty)*32+left+tx];tile=entry&0x3FF;
        if(tile>=tileCount || (sMvDexPortrait && (entry&0xF000)==0xE000) || (sNxTrainerBadgeBank && (entry&0xF000)==0xF000))
        {memset(out,0,32);continue;}
        // The original panel mask renderer reads unflipped packed tiles.
        for(k=0;k<32;k++)out[k]=sNxGlassByte[tiles[tile*32+k]];
    }
}
static void NexusProfilePanel(void)
{
    u8 page=sNexusSavePage?8:sMvMissionPage?7:sNexusUtilityPage?4+sNexusUtilityPage:
        sNexusDisplayPage?4:sMvNavPage?3:sMvCatalogPage?2:sMvPartyPage?1:9;
    if(page!=sNxLastProfilePage)
    {
        sNxLastProfilePage=page;
        NexusLogMemory("panel open");
    }
}
static bool8 MvPanelGlassOpen(const u8 *tiles, u16 tileCount)
{
    u8 i;
    for (i=0;i<MV_SYSTEM_GLASS_COUNT;i++)
    {
        u8 w=sMvSystemGlassRects[i].w,h=sMvSystemGlassRects[i].h;
        u16 tag=MV_GLASS_TAG(i), size=NexusPanelMaskSize(i);
        struct SpriteSheet sheet={sMvSystemGlassScratch,size,tag};
        struct SpriteTemplate *t=&sMvGlassTemplates[i];
        u32 id;
        NexusPanelBuildMask(i,tiles,tileCount,sMvSystemGlassScratch);
        if(GetSpriteTileStartByTag(tag)!=TAG_NONE || IndexOfSpriteTileTag(TAG_NONE)==0xFF) goto fail;
        LoadSpriteSheet(&sheet);
        if(GetSpriteTileStartByTag(tag)==TAG_NONE) goto fail;
        *t=(struct SpriteTemplate){.tileTag=tag,.paletteTag=TAG_NONE,
            .oam=h==64?(w==64?&sMvSystemGlassOam64Square:&sMvSystemGlassOamTall):(w==64?&sMvGlassOam64:&sMvGlassOam32),
            .anims=gDummySpriteAnimTable,.affineAnims=gDummySpriteAffineAnimTable,.callback=SpriteCallbackDummy};
        id=CreateSpriteUnchecked(t,sMvSystemGlassRects[i].x+w/2,sMvSystemGlassRects[i].y+h/2,0);
        if(id>=MAX_SPRITES) { FreeSpriteTilesByTag(tag); goto fail; }
        sMvGlassSprites[i]=id;
    }
    MvGlassAcquireRegs();
    NexusProfilePanel();
    return TRUE;
fail:
    DebugPrintf("NX panel glass unavailable at %d", i);
    MvGlassClose();
    sNxOpaqueFallback=TRUE;
    NexusProfilePanel();
    return TRUE;
}
static void MvSystemFallback(void)
{
    // Keep a visible NX reason in the native safety menu so a renderer/heap
    // failure can be distinguished from an ordinary progression lock.
    if(!sNexusReject)
        sNexusReject=sMvPartyPage?90:sMvCatalogPage?(sMvSelected==5?92:91):sMvNavPage?93:sMvMissionPage?94:95;
    MvClose();
    sMvUtility=TRUE;
    InitStartMenu();
    sMvUtility=FALSE;
}
static void MvSystemOpen(void)
{
    u8 i;
    sMvSystem=TRUE; sMvSystemCursor=0; sMvNexusLogoTick=0;
    for(i=0;i<MV_ICON_COUNT;i++) if(sMvIconSprites[i]<MAX_SPRITES) gSprites[sMvIconSprites[i]].invisible=TRUE;
    for(i=0;i<8;i++) if(sMvHudSprites[i]<MAX_SPRITES) gSprites[sMvHudSprites[i]].invisible=TRUE;
    sMvDexPortrait=FALSE;
    MvSystemCompose();
    MvGlassClose();
    MvCopy16(gMultiverseSystemTiles,(void *)BG_CHAR_ADDR(2),MV_SYSTEM_TILE_COUNT*32);
    MvSystemDraw();
    if(!MvPanelGlassOpen(gMultiverseSystemTiles,MV_SYSTEM_TILE_COUNT)) MvSystemFallback();
}
static void MvSystemReturn(void)
{
    sMvSystem=FALSE;
    NexusRenderBegin();
    MvRefreshIconLocks();
    // The bag may have changed quantities/order and the clock may have advanced.
    if(!MvRebuildHud()) { MvSystemFallback(); return; }
    MvCopy16(gMultiverseMenuFrameTiles,(void *)BG_CHAR_ADDR(2),MV_TILE_COUNT*32);
    NexusUploadCore(sMvCoreTick/4);
    MvCopy16(sMvHudTiles,(void *)(BG_CHAR_ADDR(2)+MV_TILE_COUNT*32),sMvHudTileCount*32);
    if(!MvGlassOpen()) { MvSystemFallback(); return; }
    sNxLastProfilePage=0;
    NexusLogMemory("radial return");
    NexusRainReset(); sMvPulse=NX_SELECT_SURGE_FRAMES;
    MvHighlight(); sMvTransition=MV_PROJECT_FRAMES; MvProject(MV_PROJECT_FRAMES);
}
static void NexusSaveOpen(void);
static u8 CommitFieldSave(void);
static bool8 FieldSaveNeedsOverwrite(u16 status, bool8 different, bool8 protectDifferent)
{
    if (protectDifferent && different)
        return TRUE;
    if (SKIP_SAVE_CONFIRMATION)
        return FALSE;
    if (status == SAVE_STATUS_EMPTY || status == SAVE_STATUS_CORRUPT)
        return !different;
    return TRUE;
}
static void NexusDisplayOpen(void);
static void NexusTrainerOpen(void);
static void NexusGameplayOptionsOpen(void);
static bool8 MvSystemInput(void)
{
    u8 i,action;
    MvGlassApply();
    sMvNexusLogoTick=(sMvNexusLogoTick+(NexusReducedMotion()?0:1))%128;
    NexusSelectionPalette(sMvNexusLogoTick);
    if((sMvNexusLogoTick&7)==0)
        NexusRenderLogo(MV_NEXUS_LOGO_FIRST,gNexusDriveLogoFrames[sMvNexusLogoTick/8]);
    if(JOY_NEW(B_BUTTON|SELECT_BUTTON)) { MvSystemReturn(); return FALSE; }
    if(JOY_NEW(START_BUTTON)) { MvSystemReturn(); if(sMvActive) sMvClosing=TRUE; return FALSE; }
    if(JOY_NEW(DPAD_UP|DPAD_DOWN))
    {
        do { sMvSystemCursor=(sMvSystemCursor+(JOY_NEW(DPAD_UP)?5:1))%6; } while(!MvSystemAvailable(sMvSystemCursor));
        PlaySE(SE_SELECT); MvSystemDraw();
    }
    if(!JOY_NEW(A_BUTTON) || !MvSystemAvailable(sMvSystemCursor)) return FALSE;
    if(sMvSystemCursor==5) { MvSystemReturn(); return FALSE; }
    action=sMvSystemActions[sMvSystemCursor];
    if(action==MENU_ACTION_SAVE) {NexusSaveOpen(); return FALSE;}
    if(action==MENU_ACTION_OPTION) {NexusDisplayOpen(); return FALSE;}
    if(action==MENU_ACTION_PLAYER) {NexusTrainerOpen(); return FALSE;}
    for(i=0;i<sNumStartMenuActions;i++) if(sCurrentStartMenuActions[i]==action)
    {
        MvClose(); sStartMenuCursorPos=i; PlaySE(SE_SELECT);
        gMenuCallback=sStartMenuItems[action].func.u8_void; FadeScreen(FADE_TO_BLACK,0);
        return FALSE;
    }
    return FALSE;
}

#include "nexus_party_overlay.inc"
#include "nexus_display_overlay.inc"
#include "nexus_catalog_overlay.inc"
#include "nexus_navigation.inc"
#include "nexus_trainer_options.inc"
#include "nexus_mission_overlay.inc"
#include "nexus_save_overlay.inc"

static bool8 MvInput(void)
{
    int dx = 0, dy = 0, best = 32767;
    u8 i, next = sMvSelected;
    // Do not publish a partially prepared animation or map from this task.
    sNxRenderReady=FALSE;
    asm volatile("" ::: "memory");
    // One ownership check per resource, including on the failure path.
    u8 reject=!MvIconsStillSafe()?80:!MvHudStillSafe()?81:!MvGlassStillSafe()?82:0;
    if (reject)
    {
        sNexusReject=reject;
        MvClose(); sMvUtility = TRUE; InitStartMenu(); sMvUtility = FALSE; return FALSE;
    }
    if (sNexusSavePage) return NexusSaveInput();
    if (sMvMissionPage) return NexusMissionInput();
    if (sNexusUtilityPage) return NexusUtilityInput();
    if (sNexusDisplayPage) return NexusDisplayInput();
    if (sMvNavPage) return NexusNavInput();
    if (sMvCatalogPage) return NexusCatalogInput();
    if (sMvPartyPage) return NexusPartyInput();
    if (sMvSystem) return MvSystemInput();
    MvAnimate();
    if (sMvClosing)
    {
        if (sMvTransition && !NexusReducedMotion()) {sMvTransition=sMvTransition>1?sMvTransition-(sMvTransition%4==0?2:1):0;MvProject(sMvTransition);}
        else { MvClose(); ScriptUnfreezeObjectEvents(); UnlockPlayerFieldControls(); return TRUE; }
        return FALSE;
    }
    if (sMvTransition<MV_PROJECT_FRAMES) { MvProject(++sMvTransition); return FALSE; }
    if (JOY_NEW(DPAD_LEFT)) dx = -1;
    else if (JOY_NEW(DPAD_RIGHT)) dx = 1;
    else if (JOY_NEW(DPAD_UP)) dy = -1;
    else if (JOY_NEW(DPAD_DOWN)) dy = 1;
    if (dx || dy)
    {
        for (i = 0; i < 6; i++)
        {
            int x = (int)sMvX[i] - sMvX[sMvSelected], y = (int)sMvY[i] - sMvY[sMvSelected];
            int forward = x * dx + y * dy, side = x * dy - y * dx;
            int score = x*x + y*y + 3*side*side;
            if (forward > 0 && score < best) { best = score; next = i; }
        }
        if (next != sMvSelected) { sMvSelected = next; sMvPulse = 0; PlaySE(SE_SELECT); MvHighlight(); }
    }
    if (JOY_NEW(START_BUTTON | B_BUTTON)) { sMvClosing=TRUE; PlaySE(SE_SELECT); return FALSE; }
    if (JOY_NEW(SELECT_BUTTON)) { sNexusReject=0; MvClose(); sMvUtility = TRUE; InitStartMenu(); sMvUtility = FALSE; return FALSE; }
    if (JOY_NEW(A_BUTTON))
    {
        if(!MvAvailable(sMvSelected)){PlaySE(SE_FAILURE);return FALSE;}
        if (sMvSelected == 0) { PlaySE(SE_SELECT); NexusPartyOpen(); return FALSE; }
        if (sMvSelected == 1) { PlaySE(SE_SELECT); NexusCatalogOpen(FALSE); return FALSE; }
        if (sMvSelected == 5) { PlaySE(SE_SELECT); NexusCatalogOpen(TRUE); return FALSE; }
        if (sMvSelected == 2) { PlaySE(SE_SELECT); NexusMissionOpen(); return FALSE; }
        if (sMvSelected == 3) { PlaySE(SE_SELECT); MvSystemOpen(); return FALSE; }
        if (sMvSelected == 4) {PlaySE(SE_SELECT);NexusNavOpen();return FALSE;}
        // All six radial actions have explicit custom entry points. Never
        // silently dispatch to an unrelated original menu for a radial icon.
        PlaySE(SE_FAILURE);
    }
    return FALSE;
}

static void BuildStartMenuActions(void)
{
    sNumStartMenuActions = 0;

    if (IsOverworldLinkActive() == TRUE)
    {
        BuildLinkModeStartMenu();
    }
    else if (InUnionRoom() == TRUE)
    {
        BuildUnionRoomStartMenu();
    }
    else if (GetSafariZoneFlag() == TRUE)
    {
        BuildSafariZoneStartMenu();
    }
    else if (InBattlePike())
    {
        BuildBattlePikeStartMenu();
    }
    else if (CurrentBattlePyramidLocation() != PYRAMID_LOCATION_NONE)
    {
        BuildBattlePyramidStartMenu();
    }
    else if (InMultiPartnerRoom())
    {
        BuildMultiPartnerRoomStartMenu();
    }
    else
    {
        if (DEBUG_OVERWORLD_MENU == TRUE && DEBUG_OVERWORLD_IN_MENU == TRUE)
            BuildDebugStartMenu();
        else
            BuildNormalStartMenu();
    }
}

static void AddStartMenuAction(u8 action)
{
    AppendToList(sCurrentStartMenuActions, &sNumStartMenuActions, action);
}

static void BuildNormalStartMenu(void)
{
    if (FlagGet(FLAG_SYS_POKEDEX_GET) == TRUE)
        AddStartMenuAction(MENU_ACTION_POKEDEX);

    if (DN_FLAG_DEXNAV_GET != 0 && FlagGet(DN_FLAG_DEXNAV_GET))
        AddStartMenuAction(MENU_ACTION_DEXNAV);

    if (FlagGet(FLAG_SYS_POKEMON_GET) == TRUE)
        AddStartMenuAction(MENU_ACTION_POKEMON);

    AddStartMenuAction(MENU_ACTION_BAG);

    if (FlagGet(FLAG_SYS_POKENAV_GET) == TRUE)
        AddStartMenuAction(MENU_ACTION_POKENAV);

    AddStartMenuAction(MENU_ACTION_PLAYER);
    AddStartMenuAction(MENU_ACTION_SAVE);
    AddStartMenuAction(MENU_ACTION_OPTION);
    AddStartMenuAction(MENU_ACTION_EXIT);
}

static void BuildDebugStartMenu(void)
{
    AddStartMenuAction(MENU_ACTION_DEBUG);
    if (FlagGet(FLAG_SYS_POKEDEX_GET) == TRUE)
        AddStartMenuAction(MENU_ACTION_POKEDEX);
    if (FlagGet(FLAG_SYS_POKEMON_GET) == TRUE)
        AddStartMenuAction(MENU_ACTION_POKEMON);
    AddStartMenuAction(MENU_ACTION_BAG);
    if (FlagGet(FLAG_SYS_POKENAV_GET) == TRUE)
        AddStartMenuAction(MENU_ACTION_POKENAV);
    AddStartMenuAction(MENU_ACTION_PLAYER);
    AddStartMenuAction(MENU_ACTION_SAVE);
    AddStartMenuAction(MENU_ACTION_OPTION);
}

static void BuildSafariZoneStartMenu(void)
{
    AddStartMenuAction(MENU_ACTION_RETIRE_SAFARI);
    AddStartMenuAction(MENU_ACTION_POKEDEX);
    AddStartMenuAction(MENU_ACTION_POKEMON);
    AddStartMenuAction(MENU_ACTION_BAG);
    AddStartMenuAction(MENU_ACTION_PLAYER);
    AddStartMenuAction(MENU_ACTION_OPTION);
    AddStartMenuAction(MENU_ACTION_EXIT);
}

static void BuildLinkModeStartMenu(void)
{
    AddStartMenuAction(MENU_ACTION_POKEMON);
    AddStartMenuAction(MENU_ACTION_BAG);

    if (FlagGet(FLAG_SYS_POKENAV_GET) == TRUE)
    {
        AddStartMenuAction(MENU_ACTION_POKENAV);
    }

    AddStartMenuAction(MENU_ACTION_PLAYER_LINK);
    AddStartMenuAction(MENU_ACTION_OPTION);
    AddStartMenuAction(MENU_ACTION_EXIT);
}

static void BuildUnionRoomStartMenu(void)
{
    AddStartMenuAction(MENU_ACTION_POKEMON);
    AddStartMenuAction(MENU_ACTION_BAG);

    if (FlagGet(FLAG_SYS_POKENAV_GET) == TRUE)
    {
        AddStartMenuAction(MENU_ACTION_POKENAV);
    }

    AddStartMenuAction(MENU_ACTION_PLAYER);
    AddStartMenuAction(MENU_ACTION_OPTION);
    AddStartMenuAction(MENU_ACTION_EXIT);
}

static void BuildBattlePikeStartMenu(void)
{
    AddStartMenuAction(MENU_ACTION_POKEDEX);
    AddStartMenuAction(MENU_ACTION_POKEMON);
    AddStartMenuAction(MENU_ACTION_PLAYER);
    AddStartMenuAction(MENU_ACTION_OPTION);
    AddStartMenuAction(MENU_ACTION_EXIT);
}

static void BuildBattlePyramidStartMenu(void)
{
    AddStartMenuAction(MENU_ACTION_POKEMON);
    AddStartMenuAction(MENU_ACTION_PYRAMID_BAG);
    AddStartMenuAction(MENU_ACTION_PLAYER);
    AddStartMenuAction(MENU_ACTION_REST_FRONTIER);
    AddStartMenuAction(MENU_ACTION_RETIRE_FRONTIER);
    AddStartMenuAction(MENU_ACTION_OPTION);
    AddStartMenuAction(MENU_ACTION_EXIT);
}

static void BuildMultiPartnerRoomStartMenu(void)
{
    AddStartMenuAction(MENU_ACTION_POKEMON);
    AddStartMenuAction(MENU_ACTION_PLAYER);
    AddStartMenuAction(MENU_ACTION_OPTION);
    AddStartMenuAction(MENU_ACTION_EXIT);
}

static void ShowSafariBallsWindow(void)
{
    sSafariBallsWindowId = AddWindow(&sWindowTemplate_SafariBalls);
    PutWindowTilemap(sSafariBallsWindowId);
    DrawStdWindowFrame(sSafariBallsWindowId, FALSE);
    if (IS_FRLG)
    {
        ConvertIntToDecimalStringN(gStringVar1, gSafariZoneStepCounter, STR_CONV_MODE_RIGHT_ALIGN, 3);
        ConvertIntToDecimalStringN(gStringVar2, 600, STR_CONV_MODE_RIGHT_ALIGN, 3);
        ConvertIntToDecimalStringN(gStringVar3, gNumSafariBalls, STR_CONV_MODE_RIGHT_ALIGN, 2);
        StringExpandPlaceholders(gStringVar4, gText_MenuSafariStats);
        AddTextPrinterParameterized(sSafariBallsWindowId, FONT_NORMAL, gStringVar4, 4, 3, 0xFF, NULL);
    }
    else
    {
        ConvertIntToDecimalStringN(gStringVar1, gNumSafariBalls, STR_CONV_MODE_RIGHT_ALIGN, 2);
        StringExpandPlaceholders(gStringVar4, gText_SafariBallStock);
        AddTextPrinterParameterized(sSafariBallsWindowId, FONT_NORMAL, gStringVar4, 0, 1, TEXT_SKIP_DRAW, NULL);
    }
    CopyWindowToVram(sSafariBallsWindowId, COPYWIN_GFX);
}

static void ShowPyramidFloorWindow(void)
{
    if (gSaveBlock2Ptr->frontier.curChallengeBattleNum == FRONTIER_STAGES_PER_CHALLENGE)
        sBattlePyramidFloorWindowId = AddWindow(&sWindowTemplate_PyramidPeak);
    else
        sBattlePyramidFloorWindowId = AddWindow(&sWindowTemplate_PyramidFloor);

    PutWindowTilemap(sBattlePyramidFloorWindowId);
    DrawStdWindowFrame(sBattlePyramidFloorWindowId, FALSE);
    StringCopy(gStringVar1, sPyramidFloorNames[gSaveBlock2Ptr->frontier.curChallengeBattleNum]);
    StringExpandPlaceholders(gStringVar4, gText_BattlePyramidFloor);
    AddTextPrinterParameterized(sBattlePyramidFloorWindowId, FONT_NORMAL, gStringVar4, 0, 1, TEXT_SKIP_DRAW, NULL);
    CopyWindowToVram(sBattlePyramidFloorWindowId, COPYWIN_GFX);
}

static void RemoveExtraStartMenuWindows(void)
{
    if (GetSafariZoneFlag())
    {
        ClearStdWindowAndFrameToTransparent(sSafariBallsWindowId, FALSE);
        CopyWindowToVram(sSafariBallsWindowId, COPYWIN_GFX);
        RemoveWindow(sSafariBallsWindowId);
    }
    if (CurrentBattlePyramidLocation() != PYRAMID_LOCATION_NONE)
    {
        ClearStdWindowAndFrameToTransparent(sBattlePyramidFloorWindowId, FALSE);
        RemoveWindow(sBattlePyramidFloorWindowId);
    }
}

static bool32 PrintStartMenuActions(s8 *pIndex, u32 count)
{
    s8 index = *pIndex;

    do
    {
        if (sStartMenuItems[sCurrentStartMenuActions[index]].func.u8_void == StartMenuPlayerNameCallback)
        {
            PrintPlayerNameOnWindow(GetStartMenuWindowId(), sStartMenuItems[sCurrentStartMenuActions[index]].text, 8, (index << 4) + 9);
        }
        else
        {
            StringExpandPlaceholders(gStringVar4, sStartMenuItems[sCurrentStartMenuActions[index]].text);
            AddTextPrinterParameterized(GetStartMenuWindowId(), FONT_NORMAL, gStringVar4, 8, (index << 4) + 9, TEXT_SKIP_DRAW, NULL);
        }

        index++;
        if (index >= sNumStartMenuActions)
        {
            *pIndex = index;
            return TRUE;
        }

        count--;
    }
    while (count != 0);

    *pIndex = index;
    return FALSE;
}

static bool32 InitStartMenuStep(void)
{
    s8 state = sInitStartMenuData[0];

    switch (state)
    {
    case 0:
        // The pending town-name task can create a BG0 window even before
        // GetMapNamePopUpWindowId() reports one. Retire it before claiming BG0.
        if (MvNormal() && !sMvUtility)
            HideMapNamePopUpWindow();
        sInitStartMenuData[0]++;
        break;
    case 1:
        BuildStartMenuActions();
        sInitStartMenuData[0]++;
        break;
    case 2:
        if (MvOpen())
            return TRUE;
        LoadMessageBoxAndBorderGfx();
        DrawStdWindowFrame(AddStartMenuWindow(sNumStartMenuActions), FALSE);
        sInitStartMenuData[1] = 0;
        sInitStartMenuData[0]++;
        break;
    case 3:
        if (GetSafariZoneFlag())
            ShowSafariBallsWindow();
        if (CurrentBattlePyramidLocation() != PYRAMID_LOCATION_NONE)
            ShowPyramidFloorWindow();
        sInitStartMenuData[0]++;
        break;
    case 4:
        if (PrintStartMenuActions(&sInitStartMenuData[1], 2))
            sInitStartMenuData[0]++;
        break;
    case 5:
        sStartMenuCursorPos = InitMenuNormal(GetStartMenuWindowId(), FONT_NORMAL, 0, 9, 16, sNumStartMenuActions, sStartMenuCursorPos);
        CopyWindowToVram(GetStartMenuWindowId(), COPYWIN_MAP);
        return TRUE;
    }

    return FALSE;
}

static void InitStartMenu(void)
{
    // All synchronous callers are native-menu returns or explicit fallbacks.
    // Never start a Nexus graphics takeover without yielding to VBlank.
    bool8 previousUtility = sMvUtility;
    sMvUtility = TRUE;
    sInitStartMenuData[0] = 0;
    sInitStartMenuData[1] = 0;
    while (!InitStartMenuStep())
        ;
    sMvUtility = previousUtility;
}

// CopyBgTilemapBufferToVram uses LoadBgVram directly, so the BG busy
// bitfield alone cannot detect every pending transfer. Yield between steps
// until the actual DMA queue is empty, before freeing popup tiles and again
// before borrowing BG0. Never spin on DMA from a synchronous menu caller.
static bool8 NexusWaitForMenuDma(void)
{
    return MvNormal() && !sMvUtility
        && (sInitStartMenuData[0] == 0 || sInitStartMenuData[0] == 2)
        && CheckForSpaceForDma3Request(-1) == -1;
}

bool8 IsNexusStartMenuOpening(void)
{
    return MvNormal() && FuncIsActiveTask(StartMenuTask);
}

static void StartMenuTask(u8 taskId)
{
    if (NexusWaitForMenuDma())
        return;
    if (InitStartMenuStep() == TRUE)
        SwitchTaskToFollowupFunc(taskId);
}

static void CreateStartMenuTask(TaskFunc followupFunc)
{
    u8 taskId;

    sInitStartMenuData[0] = 0;
    sInitStartMenuData[1] = 0;
    taskId = CreateTask(StartMenuTask, 0x50);
    SetTaskFuncWithFollowupFunc(taskId, StartMenuTask, followupFunc);
}

static bool8 FieldCB_ReturnToFieldStartMenu(void)
{
    if (NexusWaitForMenuDma())
        return FALSE;
    if (InitStartMenuStep() == FALSE)
    {
        return FALSE;
    }

    ReturnToFieldOpenStartMenu();
    return TRUE;
}

void ShowReturnToFieldStartMenu(void)
{
    sInitStartMenuData[0] = 0;
    sInitStartMenuData[1] = 0;
    gFieldCallback2 = FieldCB_ReturnToFieldStartMenu;
}

void Task_ShowStartMenu(u8 taskId)
{
    struct Task *task = &gTasks[taskId];

    switch (task->data[0])
    {
    case 0:
        if (InUnionRoom() == TRUE)
            SetUsingUnionRoomStartMenu();

        gMenuCallback = HandleStartMenuInput;
        task->data[0]++;
        break;
    case 1:
        if (gMenuCallback() == TRUE)
            DestroyTask(taskId);
        break;
    }
}

void ShowStartMenu(void)
{
    if (!IsOverworldLinkActive())
    {
        FreezeObjectEvents();
        PlayerFreeze();
        StopPlayerAvatar();
    }
    CreateStartMenuTask(Task_ShowStartMenu);
    LockPlayerFieldControls();
}

static bool8 HandleStartMenuInput(void)
{
    if (sMvActive)
        return MvInput();
    if (JOY_NEW(DPAD_UP))
    {
        PlaySE(SE_SELECT);
        sStartMenuCursorPos = Menu_MoveCursor(-1);
    }

    if (JOY_NEW(DPAD_DOWN))
    {
        PlaySE(SE_SELECT);
        sStartMenuCursorPos = Menu_MoveCursor(1);
    }

    if (JOY_NEW(A_BUTTON))
    {
        PlaySE(SE_SELECT);
        if (sStartMenuItems[sCurrentStartMenuActions[sStartMenuCursorPos]].func.u8_void == StartMenuPokedexCallback)
        {
            if (GetNationalPokedexCount(FLAG_GET_SEEN) == 0)
                return FALSE;
        }
        if (sCurrentStartMenuActions[sStartMenuCursorPos] == MENU_ACTION_DEXNAV
          && MapHasNoEncounterData())
            return FALSE;

        gMenuCallback = sStartMenuItems[sCurrentStartMenuActions[sStartMenuCursorPos]].func.u8_void;

        if (gMenuCallback != StartMenuSaveCallback
            && gMenuCallback != StartMenuExitCallback
            && gMenuCallback != StartMenuDebugCallback
            && gMenuCallback != StartMenuSafariZoneRetireCallback
            && gMenuCallback != StartMenuBattlePyramidRetireCallback)
        {
           FadeScreen(FADE_TO_BLACK, 0);
        }

        return FALSE;
    }

    if (JOY_NEW(START_BUTTON | B_BUTTON))
    {
        RemoveExtraStartMenuWindows();
        HideStartMenu();
        return TRUE;
    }

    return FALSE;
}

bool8 StartMenuPokedexCallback(void)
{
    if (!gPaletteFade.active)
    {
        IncrementGameStat(GAME_STAT_CHECKED_POKEDEX);
        PlayRainStoppingSoundEffect();
        RemoveExtraStartMenuWindows();
        CleanupOverworldWindowsAndTilemaps();
        SetMainCallback2(CB2_OpenPokedex);

        return TRUE;
    }

    return FALSE;
}

static bool8 StartMenuPokemonCallback(void)
{
    if (!gPaletteFade.active)
    {
        PlayRainStoppingSoundEffect();
        RemoveExtraStartMenuWindows();
        CleanupOverworldWindowsAndTilemaps();
        SetMainCallback2(CB2_PartyMenuFromStartMenu); // Display party menu

        return TRUE;
    }

    return FALSE;
}

static bool8 StartMenuBagCallback(void)
{
    if (!gPaletteFade.active)
    {
        PlayRainStoppingSoundEffect();
        RemoveExtraStartMenuWindows();
        CleanupOverworldWindowsAndTilemaps();
        SetMainCallback2(CB2_BagMenuFromStartMenu); // Display bag menu

        return TRUE;
    }

    return FALSE;
}

static bool8 StartMenuPokeNavCallback(void)
{
    if (!gPaletteFade.active)
    {
        PlayRainStoppingSoundEffect();
        RemoveExtraStartMenuWindows();
        CleanupOverworldWindowsAndTilemaps();
        SetMainCallback2(CB2_InitPokeNav);  // Display PokéNav

        return TRUE;
    }

    return FALSE;
}

static bool8 StartMenuPlayerNameCallback(void)
{
    if (!gPaletteFade.active)
    {
        PlayRainStoppingSoundEffect();
        RemoveExtraStartMenuWindows();
        CleanupOverworldWindowsAndTilemaps();

        if (IsOverworldLinkActive() || InUnionRoom())
            ShowPlayerTrainerCard(CB2_ReturnToFieldWithOpenMenu); // Display trainer card
        else if (FlagGet(FLAG_SYS_FRONTIER_PASS))
            ShowFrontierPass(CB2_ReturnToFieldWithOpenMenu); // Display frontier pass
        else
            ShowPlayerTrainerCard(CB2_ReturnToFieldWithOpenMenu); // Display trainer card

        return TRUE;
    }

    return FALSE;
}

static bool8 StartMenuSaveCallback(void)
{
    if (CurrentBattlePyramidLocation() != PYRAMID_LOCATION_NONE)
        RemoveExtraStartMenuWindows();

    gMenuCallback = SaveStartCallback; // Display save menu

    return FALSE;
}

static bool8 StartMenuOptionCallback(void)
{
    if (!gPaletteFade.active)
    {
        PlayRainStoppingSoundEffect();
        RemoveExtraStartMenuWindows();
        CleanupOverworldWindowsAndTilemaps();
        SetMainCallback2(CB2_InitOptionMenu); // Display option menu
        gMain.savedCallback = CB2_ReturnToFieldWithOpenMenu;

        return TRUE;
    }

    return FALSE;
}

static bool8 StartMenuExitCallback(void)
{
    RemoveExtraStartMenuWindows();
    HideStartMenu(); // Hide start menu

    return TRUE;
}

static bool8 StartMenuDebugCallback(void)
{
    RemoveExtraStartMenuWindows();
    HideStartMenuDebug(); // Hide start menu without enabling movement

    if (DEBUG_OVERWORLD_MENU)
    {
        FreezeObjectEvents();
        Debug_ShowMainMenu();
    }

return TRUE;
}

static bool8 StartMenuSafariZoneRetireCallback(void)
{
    RemoveExtraStartMenuWindows();
    HideStartMenu();
    SafariZoneRetirePrompt();

    return TRUE;
}

static void HideStartMenuDebug(void)
{
    PlaySE(SE_SELECT);
    ClearStdWindowAndFrame(GetStartMenuWindowId(), TRUE);
    RemoveStartMenuWindow();
}

static bool8 StartMenuLinkModePlayerNameCallback(void)
{
    if (!gPaletteFade.active)
    {
        PlayRainStoppingSoundEffect();
        CleanupOverworldWindowsAndTilemaps();
        ShowTrainerCardInLink(gLocalLinkPlayerId, CB2_ReturnToFieldWithOpenMenu);

        return TRUE;
    }

    return FALSE;
}

static bool8 StartMenuBattlePyramidRetireCallback(void)
{
    gMenuCallback = BattlePyramidRetireStartCallback; // Confirm retire

    return FALSE;
}

// Functionally unused
void ShowBattlePyramidStartMenu(void)
{
    ClearDialogWindowAndFrameToTransparent(0, FALSE);
    ScriptUnfreezeObjectEvents();
    CreateStartMenuTask(Task_ShowStartMenu);
    LockPlayerFieldControls();
}

static bool8 StartMenuBattlePyramidBagCallback(void)
{
    if (!gPaletteFade.active)
    {
        PlayRainStoppingSoundEffect();
        RemoveExtraStartMenuWindows();
        CleanupOverworldWindowsAndTilemaps();
        SetMainCallback2(CB2_PyramidBagMenuFromStartMenu);

        return TRUE;
    }

    return FALSE;
}

static bool8 SaveStartCallback(void)
{
    InitSave();
    gMenuCallback = SaveCallback;

    return FALSE;
}

static bool8 SaveCallback(void)
{
    switch (RunSaveCallback())
    {
    case SAVE_IN_PROGRESS:
        return FALSE;
    case SAVE_CANCELED: // Back to start menu
        ClearDialogWindowAndFrameToTransparent(0, FALSE);
        InitStartMenu();
        gMenuCallback = HandleStartMenuInput;
        return FALSE;
    case SAVE_SUCCESS:
    case SAVE_ERROR:    // Close start menu
        ClearDialogWindowAndFrameToTransparent(0, TRUE);
        ScriptUnfreezeObjectEvents();
        UnlockPlayerFieldControls();
        SoftResetInBattlePyramid();
        return TRUE;
    }

    return FALSE;
}

static bool8 BattlePyramidRetireStartCallback(void)
{
    InitBattlePyramidRetire();
    gMenuCallback = BattlePyramidRetireCallback;

    return FALSE;
}

static bool8 BattlePyramidRetireReturnCallback(void)
{
    InitStartMenu();
    gMenuCallback = HandleStartMenuInput;

    return FALSE;
}

static bool8 BattlePyramidRetireCallback(void)
{
    switch (RunSaveCallback())
    {
    case SAVE_SUCCESS: // No (Stay in battle pyramid)
        RemoveExtraStartMenuWindows();
        gMenuCallback = BattlePyramidRetireReturnCallback;
        return FALSE;
    case SAVE_IN_PROGRESS:
        return FALSE;
    case SAVE_CANCELED: // Yes (Retire from battle pyramid)
        ClearDialogWindowAndFrameToTransparent(0, TRUE);
        ScriptUnfreezeObjectEvents();
        UnlockPlayerFieldControls();
        ScriptContext_SetupScript(BattlePyramid_Retire);
        return TRUE;
    }

    return FALSE;
}

static void InitSave(void)
{
    SaveMapView();
    sSaveDialogCallback = SaveConfirmSaveCallback;
    sSavingComplete = FALSE;
}

static u8 RunSaveCallback(void)
{
    // True if text is still printing
    if (RunTextPrintersAndIsPrinter0Active() == TRUE)
    {
        return SAVE_IN_PROGRESS;
    }

    sSavingComplete = FALSE;
    return sSaveDialogCallback();
}

void SaveGame(void)
{
    InitSave();
    CreateTask(SaveGameTask, 0x50);
}

static void ShowSaveMessage(const u8 *message, u8 (*saveCallback)(void))
{
    StringExpandPlaceholders(gStringVar4, message);
    LoadMessageBoxAndFrameGfx(0, TRUE);
    AddTextPrinterForMessage(TRUE);
    sSavingComplete = TRUE;
    sSaveDialogCallback = saveCallback;
}

static void SaveGameTask(u8 taskId)
{
    u8 status = RunSaveCallback();

    switch (status)
    {
    case SAVE_CANCELED:
    case SAVE_ERROR:
        gSpecialVar_Result = 0;
        break;
    case SAVE_SUCCESS:
        gSpecialVar_Result = status;
        break;
    case SAVE_IN_PROGRESS:
        return;
    }

    DestroyTask(taskId);
    ScriptContext_Enable();
}

static void HideSaveMessageWindow(void)
{
    ClearDialogWindowAndFrame(0, TRUE);
}

static void HideSaveInfoWindow(void)
{
    RemoveSaveInfoWindow();
}

static void SaveStartTimer(void)
{
    sSaveDialogTimer = 60;
}

static bool8 SaveSuccesTimer(void)
{
    sSaveDialogTimer--;

    if (JOY_HELD(A_BUTTON))
    {
        PlaySE(SE_SELECT);
        return TRUE;
    }
    if (sSaveDialogTimer == 0)
    {
        return TRUE;
    }

    return FALSE;
}

static bool8 SaveErrorTimer(void)
{
    if (sSaveDialogTimer != 0)
    {
        sSaveDialogTimer--;
    }
    else if (JOY_HELD(A_BUTTON))
    {
        return TRUE;
    }

    return FALSE;
}

static u8 SaveConfirmSaveCallback(void)
{
    ClearStdWindowAndFrame(GetStartMenuWindowId(), FALSE);
    RemoveStartMenuWindow();
    ShowSaveInfoWindow();

    if (CurrentBattlePyramidLocation() != PYRAMID_LOCATION_NONE)
    {
        ShowSaveMessage(gText_BattlePyramidConfirmRest, SaveYesNoCallback);
    }
    else
    {
        ShowSaveMessage(gText_ConfirmSave, SaveYesNoCallback);
    }

    return SAVE_IN_PROGRESS;
}

static u8 SaveYesNoCallback(void)
{
    DisplayYesNoMenuDefaultYes(); // Show Yes/No menu
    sSaveDialogCallback = SaveConfirmInputCallback;
    return SAVE_IN_PROGRESS;
}

static u8 SaveConfirmInputCallback(void)
{
    switch (Menu_ProcessInputNoWrapClearOnChoose())
    {
    case 0: // Yes
        sSaveDialogCallback = FieldSaveNeedsOverwrite(gSaveFileStatus, gDifferentSaveFile, FALSE)
            ? SaveFileExistsCallback : SaveSavingMessageCallback;
        return SAVE_IN_PROGRESS;
    case MENU_B_PRESSED:
    case 1: // No
        HideSaveInfoWindow();
        HideSaveMessageWindow();
        return SAVE_CANCELED;
    }

    return SAVE_IN_PROGRESS;
}

// A different save file exists
static u8 SaveFileExistsCallback(void)
{
    if (gDifferentSaveFile == TRUE)
    {
        ShowSaveMessage(gText_DifferentSaveFile, SaveConfirmOverwriteDefaultNoCallback);
    }
    else
    {
        ShowSaveMessage(gText_AlreadySavedFile, SaveConfirmOverwriteCallback);
    }

    return SAVE_IN_PROGRESS;
}

static u8 SaveConfirmOverwriteDefaultNoCallback(void)
{
    DisplayYesNoMenuWithDefault(1); // Show Yes/No menu (No selected as default)
    sSaveDialogCallback = SaveOverwriteInputCallback;
    return SAVE_IN_PROGRESS;
}

static u8 SaveConfirmOverwriteCallback(void)
{
    DisplayYesNoMenuDefaultYes(); // Show Yes/No menu
    sSaveDialogCallback = SaveOverwriteInputCallback;
    return SAVE_IN_PROGRESS;
}

static u8 SaveOverwriteInputCallback(void)
{
    switch (Menu_ProcessInputNoWrapClearOnChoose())
    {
    case 0: // Yes
        sSaveDialogCallback = SaveSavingMessageCallback;
        return SAVE_IN_PROGRESS;
    case MENU_B_PRESSED:
    case 1: // No
        HideSaveInfoWindow();
        HideSaveMessageWindow();
        return SAVE_CANCELED;
    }

    return SAVE_IN_PROGRESS;
}

static u8 SaveSavingMessageCallback(void)
{
    ShowSaveMessage(gText_SavingDontTurnOff, SaveDoSaveCallback);
    return SAVE_IN_PROGRESS;
}

static u8 CommitFieldSave(void)
{
    u8 saveStatus;

    IncrementGameStat(GAME_STAT_SAVED_GAME);
    PausePyramidChallenge();

    if (gDifferentSaveFile == TRUE)
    {
        saveStatus = TrySavingData(SAVE_OVERWRITE_DIFFERENT_FILE);
        gDifferentSaveFile = FALSE;
    }
    else
    {
        saveStatus = TrySavingData(SAVE_NORMAL);
    }

    return saveStatus;
}

static u8 SaveDoSaveCallback(void)
{
    u8 saveStatus = CommitFieldSave();

    if (saveStatus == SAVE_STATUS_OK)
        ShowSaveMessage(gText_PlayerSavedGame, SaveSuccessCallback);
    else
        ShowSaveMessage(gText_SaveError, SaveErrorCallback);

    SaveStartTimer();
    return SAVE_IN_PROGRESS;
}

static u8 SaveSuccessCallback(void)
{
    if (!IsTextPrinterActiveOnWindow(0))
    {
        PlaySE(SE_SAVE);
        sSaveDialogCallback = SaveReturnSuccessCallback;
    }

    return SAVE_IN_PROGRESS;
}

static u8 SaveReturnSuccessCallback(void)
{
    if (!IsSEPlaying() && SaveSuccesTimer())
    {
        HideSaveInfoWindow();
        return SAVE_SUCCESS;
    }
    else
    {
        return SAVE_IN_PROGRESS;
    }
}

static u8 SaveErrorCallback(void)
{
    if (!IsTextPrinterActiveOnWindow(0))
    {
        PlaySE(SE_BOO);
        sSaveDialogCallback = SaveReturnErrorCallback;
    }

    return SAVE_IN_PROGRESS;
}

static u8 SaveReturnErrorCallback(void)
{
    if (!SaveErrorTimer())
    {
        return SAVE_IN_PROGRESS;
    }
    else
    {
        HideSaveInfoWindow();
        return SAVE_ERROR;
    }
}

static void InitBattlePyramidRetire(void)
{
    sSaveDialogCallback = BattlePyramidConfirmRetireCallback;
    sSavingComplete = FALSE;
}

static u8 BattlePyramidConfirmRetireCallback(void)
{
    ClearStdWindowAndFrame(GetStartMenuWindowId(), FALSE);
    RemoveStartMenuWindow();
    ShowSaveMessage(gText_BattlePyramidConfirmRetire, BattlePyramidRetireYesNoCallback);

    return SAVE_IN_PROGRESS;
}

static u8 BattlePyramidRetireYesNoCallback(void)
{
    DisplayYesNoMenuWithDefault(1); // Show Yes/No menu (No selected as default)
    sSaveDialogCallback = BattlePyramidRetireInputCallback;

    return SAVE_IN_PROGRESS;
}

static u8 BattlePyramidRetireInputCallback(void)
{
    switch (Menu_ProcessInputNoWrapClearOnChoose())
    {
    case 0: // Yes
        return SAVE_CANCELED;
    case MENU_B_PRESSED:
    case 1: // No
        HideSaveMessageWindow();
        return SAVE_SUCCESS;
    }

    return SAVE_IN_PROGRESS;
}

static void VBlankCB_LinkBattleSave(void)
{
    TransferPlttBuffer();
}

static bool32 InitSaveWindowAfterLinkBattle(u8 *state)
{
    switch (*state)
    {
    case 0:
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0);
        SetVBlankCallback(NULL);
        ScanlineEffect_Stop();
        DmaClear16(3, PLTT, PLTT_SIZE);
        DmaClearLarge16(3, (void *)VRAM, VRAM_SIZE, 0x1000);
        break;
    case 1:
        ResetSpriteData();
        ResetTasks();
        ResetPaletteFade();
        ScanlineEffect_Clear();
        break;
    case 2:
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sBgTemplates_LinkBattleSave, ARRAY_COUNT(sBgTemplates_LinkBattleSave));
        InitWindows(sWindowTemplates_LinkBattleSave);
        LoadUserWindowBorderGfx_(0, 8, BG_PLTT_ID(14));
        Menu_LoadStdPalAt(BG_PLTT_ID(15));
        break;
    case 3:
        ShowBg(0);
        BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
        SetVBlankCallback(VBlankCB_LinkBattleSave);
        EnableInterrupts(1);
        break;
    case 4:
        return TRUE;
    }

    (*state)++;
    return FALSE;
}

void CB2_SetUpSaveAfterLinkBattle(void)
{
    if (InitSaveWindowAfterLinkBattle(&gMain.state))
    {
        CreateTask(Task_SaveAfterLinkBattle, 0x50);
        SetMainCallback2(CB2_SaveAfterLinkBattle);
    }
}

static void CB2_SaveAfterLinkBattle(void)
{
    RunTasks();
    UpdatePaletteFade();
}

static void Task_SaveAfterLinkBattle(u8 taskId)
{
    s16 *state = gTasks[taskId].data;

    if (!gPaletteFade.active)
    {
        switch (*state)
        {
        case 0:
            FillWindowPixelBuffer(0, PIXEL_FILL(1));
            AddTextPrinterParameterized2(0,
                                        FONT_NORMAL,
                                        gText_SavingDontTurnOffPower,
                                        TEXT_SKIP_DRAW,
                                        NULL,
                                        TEXT_COLOR_DARK_GRAY,
                                        TEXT_COLOR_WHITE,
                                        TEXT_COLOR_LIGHT_GRAY);
            DrawTextBorderOuter(0, 8, 14);
            PutWindowTilemap(0);
            CopyWindowToVram(0, COPYWIN_FULL);
            BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);

            if (gWirelessCommType != 0 && InUnionRoom())
            {
                if (Link_AnyPartnersPlayingFRLG_JP())
                {
                    *state = 1;
                }
                else
                {
                    *state = 5;
                }
            }
            else
            {
                gSoftResetDisabled = TRUE;
                *state = 1;
            }
            break;
        case 1:
            SetContinueGameWarpStatusToDynamicWarp();
            WriteSaveBlock2();
            *state = 2;
            break;
        case 2:
            if (WriteSaveBlock1Sector())
            {
                ClearContinueGameWarpStatus2();
                *state = 3;
                gSoftResetDisabled = FALSE;
            }
            break;
        case 3:
            BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
            *state = 4;
            break;
        case 4:
            FreeAllWindowBuffers();
            SetMainCallback2(gMain.savedCallback);
            DestroyTask(taskId);
            break;
        case 5:
            CreateTask(Task_LinkFullSave, 5);
            *state = 6;
            break;
        case 6:
            if (!FuncIsActiveTask(Task_LinkFullSave))
            {
                *state = 3;
            }
            break;
        }
    }
}

static void ShowSaveInfoWindow(void)
{
    struct WindowTemplate saveInfoWindow = sSaveInfoWindowTemplate;
    enum Gender gender;
    u8 color;
    u32 xOffset;
    u32 yOffset;

    if (!FlagGet(FLAG_SYS_POKEDEX_GET))
    {
        saveInfoWindow.height -= 2;
    }

    sSaveInfoWindowId = AddWindow(&saveInfoWindow);
    DrawStdWindowFrame(sSaveInfoWindowId, FALSE);

    gender = gSaveBlock2Ptr->playerGender;
    color = TEXT_COLOR_RED;  // Red when female, blue when male.

    if (gender == MALE)
        color = TEXT_COLOR_BLUE;

    // Print region name
    yOffset = 1;
    BufferSaveMenuText(SAVE_MENU_LOCATION, gStringVar4, TEXT_COLOR_GREEN);
    AddTextPrinterParameterized(sSaveInfoWindowId, FONT_NORMAL, gStringVar4, 0, yOffset, TEXT_SKIP_DRAW, NULL);

    // Print player name
    yOffset += 16;
    AddTextPrinterParameterized(sSaveInfoWindowId, FONT_NORMAL, gText_SavingPlayer, 0, yOffset, TEXT_SKIP_DRAW, NULL);
    BufferSaveMenuText(SAVE_MENU_NAME, gStringVar4, color);
    xOffset = GetStringRightAlignXOffset(FONT_NORMAL, gStringVar4, 0x70);
    PrintPlayerNameOnWindow(sSaveInfoWindowId, gStringVar4, xOffset, yOffset);

    // Print badge count
    yOffset += 16;
    AddTextPrinterParameterized(sSaveInfoWindowId, FONT_NORMAL, gText_SavingBadges, 0, yOffset, TEXT_SKIP_DRAW, NULL);
    BufferSaveMenuText(SAVE_MENU_BADGES, gStringVar4, color);
    xOffset = GetStringRightAlignXOffset(FONT_NORMAL, gStringVar4, 0x70);
    AddTextPrinterParameterized(sSaveInfoWindowId, FONT_NORMAL, gStringVar4, xOffset, yOffset, TEXT_SKIP_DRAW, NULL);

    if (FlagGet(FLAG_SYS_POKEDEX_GET) == TRUE)
    {
        // Print Pokédex count
        yOffset += 16;
        AddTextPrinterParameterized(sSaveInfoWindowId, FONT_NORMAL, gText_SavingPokedex, 0, yOffset, TEXT_SKIP_DRAW, NULL);
        BufferSaveMenuText(SAVE_MENU_CAUGHT, gStringVar4, color);
        xOffset = GetStringRightAlignXOffset(FONT_NORMAL, gStringVar4, 0x70);
        AddTextPrinterParameterized(sSaveInfoWindowId, FONT_NORMAL, gStringVar4, xOffset, yOffset, TEXT_SKIP_DRAW, NULL);
    }

    // Print play time
    yOffset += 16;
    AddTextPrinterParameterized(sSaveInfoWindowId, FONT_NORMAL, gText_SavingTime, 0, yOffset, TEXT_SKIP_DRAW, NULL);
    BufferSaveMenuText(SAVE_MENU_PLAY_TIME, gStringVar4, color);
    xOffset = GetStringRightAlignXOffset(FONT_NORMAL, gStringVar4, 0x70);
    AddTextPrinterParameterized(sSaveInfoWindowId, FONT_NORMAL, gStringVar4, xOffset, yOffset, TEXT_SKIP_DRAW, NULL);

    CopyWindowToVram(sSaveInfoWindowId, COPYWIN_GFX);
}

static void RemoveSaveInfoWindow(void)
{
    ClearStdWindowAndFrame(sSaveInfoWindowId, FALSE);
    RemoveWindow(sSaveInfoWindowId);
}

static void Task_WaitForBattleTowerLinkSave(u8 taskId)
{
    if (!FuncIsActiveTask(Task_LinkFullSave))
    {
        DestroyTask(taskId);
        ScriptContext_Enable();
    }
}

#define tInBattleTower data[2]

void SaveForBattleTowerLink(void)
{
    u8 taskId = CreateTask(Task_LinkFullSave, 5);
    gTasks[taskId].tInBattleTower = TRUE;
    gTasks[CreateTask(Task_WaitForBattleTowerLinkSave, 6)].data[1] = taskId;
}

#undef tInBattleTower

static void HideStartMenuWindow(void)
{
    if (sMvActive)
        MvClose();
    else
    {
        ClearStdWindowAndFrame(GetStartMenuWindowId(), TRUE);
        RemoveStartMenuWindow();
    }
    ScriptUnfreezeObjectEvents();
    UnlockPlayerFieldControls();
}

void HideStartMenu(void)
{
    PlaySE(SE_SELECT);
    HideStartMenuWindow();
}

void AppendToList(u8 *list, u8 *pos, u8 newEntry)
{
    list[*pos] = newEntry;
    (*pos)++;
}

static bool8 StartMenuDexNavCallback(void)
{
    CreateTask(Task_OpenDexNavFromStartMenu, 0);
    return TRUE;
}

void Script_ForceSaveGame(struct ScriptContext *ctx)
{
    SaveGame();
    ShowSaveInfoWindow();
    gMenuCallback = SaveCallback;
    sSaveDialogCallback = SaveSavingMessageCallback;
}
