#ifndef GUARD_MULTIVERSE_MENU_ASSETS_H
#define GUARD_MULTIVERSE_MENU_ASSETS_H
extern const unsigned short gNexusNativeWindowPalette[16];
#define MV_TILE_COUNT 233
#define MV_CORE_FIRST 197
#define MV_CORE_BYTES 1152
#define MV_GLASS_COUNT 11
#define MV_GLASS_BYTES 1024
#define MV_REGION_COUNT 5
#define MV_ICON_COUNT 6
#define MV_SELECTION_MAX 29
struct MultiverseSelectionPatch { unsigned short mapIndex; unsigned char mask[32]; };
extern const unsigned char gMultiverseSelectionCounts[MV_ICON_COUNT];
extern const struct MultiverseSelectionPatch gMultiverseSelectionPatches[MV_ICON_COUNT][MV_SELECTION_MAX];
struct MultiverseIconPosition { unsigned char x, y; };
extern const struct MultiverseIconPosition gMultiverseIconPositions[MV_ICON_COUNT];
extern const unsigned char gMultiverseIconTiles[MV_ICON_COUNT][512];
extern const unsigned short gMultiverseIconPalettes[MV_ICON_COUNT][16];
struct MultiverseGlassRect { unsigned char x, y, width; };
extern const unsigned char gMultiverseMenuFrameTiles[7456];
extern const unsigned short gMultiverseMenuFrameMap[1024];
extern const unsigned short gMultiverseMenuFramePalette[16];
extern const unsigned char gMultiverseCoreFrames[24][MV_CORE_BYTES];
extern const struct MultiverseGlassRect gMultiverseGlassRects[MV_GLASS_COUNT];
extern const unsigned char gMultiverseGlassMasks[MV_GLASS_COUNT][MV_GLASS_BYTES];
extern const unsigned char gMultiverseMiniMapTiles[MV_REGION_COUNT][512];
extern const unsigned short gMultiverseMiniMapPalettes[MV_REGION_COUNT][16];
#define MV_SYSTEM_TILE_COUNT 206
extern const unsigned char gMultiverseSystemTiles[MV_SYSTEM_TILE_COUNT*32];
extern const unsigned short gMultiverseSystemMap[1024];
extern const unsigned short gMultiverseSystemLocked[2][36];
#define MV_NEXUS_LOGO_FIRST 186
#define MV_NEXUS_LOGO_BYTES 640
extern const unsigned char gNexusDriveLogoFrames[16][MV_NEXUS_LOGO_BYTES];
#define MV_PARTY_PAGE_COUNT 2
#define MV_PARTY_LOGO_FIRST 1
extern const unsigned char *const gNexusPartyPageTiles[MV_PARTY_PAGE_COUNT];
extern const unsigned short *const gNexusPartyPageMaps[MV_PARTY_PAGE_COUNT];
extern const unsigned short gNexusPartyPageTileCounts[MV_PARTY_PAGE_COUNT];
extern const unsigned char *const gNexusDexTiles[3];
extern const unsigned short *const gNexusDexMaps[3];
extern const unsigned short gNexusDexCounts[3];
extern const unsigned char gNexusDisplayTilesLz[];
extern const unsigned short gNexusDisplayMap[1024], gNexusDisplayTileCount;
extern const unsigned char *const gNexusLineageTiles[2];
extern const unsigned short *const gNexusLineageMaps[2];
extern const unsigned short gNexusLineageCounts[2];
extern const unsigned char *const gNexusHabitatTiles[2];
extern const unsigned short *const gNexusHabitatMaps[2];
extern const unsigned short gNexusHabitatCounts[2];
extern const unsigned char *const gNexusNavTiles[5];
extern const unsigned short *const gNexusNavMaps[5];
extern const unsigned short gNexusNavCounts[5];
extern const unsigned char gNexusNavZoomShellTiles[];
extern const unsigned short gNexusNavZoomShellMap[1024];
extern const unsigned short gNexusNavZoomShellCount;
extern const unsigned char *const gNexusNavZoomTiles[5];
extern const unsigned char *const gNexusNavZoomCells[5];
extern const unsigned char gNexusInventoryTiles[];
extern const unsigned short gNexusInventoryMap[1024], gNexusInventoryCount;
extern const unsigned char gNexusTrainerTilesLz[],gNexusOptionsTilesLz[];
extern const unsigned short gNexusTrainerMap[1024],gNexusOptionsMap[1024],gNexusTrainerCount,gNexusOptionsCount;
extern const unsigned char gNexusTrainerBadgeTiles[2][1024];
extern const unsigned short gNexusTrainerBadgePal[2][16];
extern const unsigned char gNexusMissionTilesLz[];
extern const unsigned short gNexusMissionMap[1024],gNexusMissionTileCount;
extern const unsigned char gNexusSaveTilesLz[];
extern const unsigned short gNexusSaveMap[1024], gNexusSaveTileCount;
extern const unsigned char gNexusCounterIcons[512];
extern const unsigned short gNexusCounterPalette[16];
#endif
