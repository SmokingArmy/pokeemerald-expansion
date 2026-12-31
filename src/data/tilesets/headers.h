#include "fieldmap.h"

// Whether a palette has a night version, located at ((x + 9) % 16).pal
#define SWAP_PAL(x) ((x) < NUM_PALS_IN_PRIMARY ? 1 << (x) : 1 << ((x) - NUM_PALS_IN_PRIMARY))

const struct Tileset gTileset_SecretBase =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_SecretBase,
    .palettes = gTilesetPalettes_SecretBase,
    .metatiles = gMetatiles_SecretBasePrimary,
    .metatileAttributes = gMetatileAttributes_SecretBasePrimary,
    .callback = NULL,
};

const struct Tileset gTileset_SecretBaseRedCave =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SecretBaseRedCave,
    .palettes = gTilesetPalettes_SecretBaseRedCave,
    .metatiles = gMetatiles_SecretBaseSecondary,
    .metatileAttributes = gMetatileAttributes_SecretBaseSecondary,
    .callback = NULL,
};

const struct Tileset *const gTilesetPointer_SecretBase = &gTileset_SecretBase;
const struct Tileset *const gTilesetPointer_SecretBaseRedCave = &gTileset_SecretBaseRedCave;

#if !IS_FRLG

// Bellin replacement

// Evermere permanent tilesets
const struct Tileset gTileset_TidehavenHarbor =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_TidehavenHarbor,
    .palettes = gTilesetPalettes_TidehavenHarbor,
    .metatiles = gMetatiles_TidehavenHarbor,
    .metatileAttributes = gMetatileAttributes_TidehavenHarbor,
    .callback = InitTilesetAnim_Evermere,
};

const struct Tileset gTileset_EvermereCoast =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EvermereCoast,
    .palettes = gTilesetPalettes_EvermereCoast,
    .metatiles = gMetatiles_EvermereCoast,
    .metatileAttributes = gMetatileAttributes_EvermereCoast,
    .callback = NULL,
};

const struct Tileset gTileset_BellinHarvest =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_BellinHarvest,
    .palettes = gTilesetPalettes_BellinHarvest,
    .metatiles = gMetatiles_BellinHarvest,
    .metatileAttributes = gMetatileAttributes_BellinHarvest,
    .callback = InitTilesetAnim_Evermere,
};

const struct Tileset gTileset_BellinHarvestB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BellinHarvestB,
    .palettes = gTilesetPalettes_BellinHarvestB,
    .metatiles = gMetatiles_BellinHarvestB,
    .metatileAttributes = gMetatileAttributes_BellinHarvestB,
    .callback = NULL,
};

const struct Tileset gTileset_EvermereAutumn =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_EvermereAutumn,
    .palettes = gTilesetPalettes_EvermereAutumn,
    .metatiles = gMetatiles_EvermereAutumn,
    .metatileAttributes = gMetatileAttributes_EvermereAutumn,
    .callback = InitTilesetAnim_Evermere,
};

const struct Tileset gTileset_GlimmerCave =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_GlimmerCave,
    .palettes = gTilesetPalettes_GlimmerCave,
    .metatiles = gMetatiles_GlimmerCave,
    .metatileAttributes = gMetatileAttributes_GlimmerCave,
    .callback = InitTilesetAnim_GlimmerCave,
};

const struct Tileset gTileset_TideGym =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_TideGym,
    .palettes = gTilesetPalettes_TideGym,
    .metatiles = gMetatiles_TideGym,
    .metatileAttributes = gMetatileAttributes_TideGym,
    .callback = InitTilesetAnim_TideGym,
};

const struct Tileset gTileset_TideGymB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_TideGymB,
    .palettes = gTilesetPalettes_TideGymB,
    .metatiles = gMetatiles_TideGymB,
    .metatileAttributes = gMetatileAttributes_TideGymB,
    .callback = NULL,
};

const struct Tileset gTileset_SignalPlatform =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SignalPlatform,
    .palettes = gTilesetPalettes_SignalPlatform,
    .metatiles = gMetatiles_SignalPlatform,
    .metatileAttributes = gMetatileAttributes_SignalPlatform,
    .callback = InitTilesetAnim_SignalPlatform,
};

const struct Tileset gTileset_RiverRoad =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_RiverRoad,
    .palettes = gTilesetPalettes_RiverRoad,
    .metatiles = gMetatiles_RiverRoad,
    .metatileAttributes = gMetatileAttributes_RiverRoad,
    .callback = InitTilesetAnim_RiverRoad,
};

const struct Tileset gTileset_WillowmereFields =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_WillowmereFields,
    .palettes = gTilesetPalettes_WillowmereFields,
    .metatiles = gMetatiles_WillowmereFields,
    .metatileAttributes = gMetatileAttributes_WillowmereFields,
    .callback = InitTilesetAnim_Willowmere,
};

const struct Tileset gTileset_WillowmereVillage =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_WillowmereVillage,
    .palettes = gTilesetPalettes_WillowmereVillage,
    .metatiles = gMetatiles_WillowmereVillage,
    .metatileAttributes = gMetatileAttributes_WillowmereVillage,
    .callback = NULL,
};

const struct Tileset gTileset_BloomGym =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_BloomGym,
    .palettes = gTilesetPalettes_BloomGym,
    .metatiles = gMetatiles_BloomGym,
    .metatileAttributes = gMetatileAttributes_BloomGym,
    .callback = InitTilesetAnim_BloomGym,
};

const struct Tileset gTileset_BloomGymB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BloomGymB,
    .palettes = gTilesetPalettes_BloomGymB,
    .metatiles = gMetatiles_BloomGymB,
    .metatileAttributes = gMetatileAttributes_BloomGymB,
    .callback = NULL,
};

const struct Tileset gTileset_MountainRoad =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_MountainRoad,
    .palettes = gTilesetPalettes_MountainRoad,
    .metatiles = gMetatiles_MountainRoad,
    .metatileAttributes = gMetatileAttributes_MountainRoad,
    .callback = InitTilesetAnim_MountainRoad,
};

const struct Tileset gTileset_MountainRoadB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MountainRoadB,
    .palettes = gTilesetPalettes_MountainRoadB,
    .metatiles = gMetatiles_MountainRoadB,
    .metatileAttributes = gMetatileAttributes_MountainRoadB,
    .callback = NULL,
};

const struct Tileset gTileset_CrystalCavern =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_CrystalCavern,
    .palettes = gTilesetPalettes_CrystalCavern,
    .metatiles = gMetatiles_CrystalCavern,
    .metatileAttributes = gMetatileAttributes_CrystalCavern,
    .callback = InitTilesetAnim_CrystalCavern,
};

const struct Tileset gTileset_CrystalCavernB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CrystalCavernB,
    .palettes = gTilesetPalettes_CrystalCavernB,
    .metatiles = gMetatiles_CrystalCavernB,
    .metatileAttributes = gMetatileAttributes_CrystalCavernB,
    .callback = NULL,
};

const struct Tileset gTileset_Emberline =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_Emberline,
    .palettes = gTilesetPalettes_Emberline,
    .metatiles = gMetatiles_Emberline,
    .metatileAttributes = gMetatileAttributes_Emberline,
    .callback = InitTilesetAnim_Emberline,
};

const struct Tileset gTileset_EmberlineB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EmberlineB,
    .palettes = gTilesetPalettes_EmberlineB,
    .metatiles = gMetatiles_EmberlineB,
    .metatileAttributes = gMetatileAttributes_EmberlineB,
    .callback = NULL,
};

const struct Tileset gTileset_EmberGym =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_EmberGym,
    .palettes = gTilesetPalettes_EmberGym,
    .metatiles = gMetatiles_EmberGym,
    .metatileAttributes = gMetatileAttributes_EmberGym,
    .callback = InitTilesetAnim_EmberGym,
};

const struct Tileset gTileset_EmberGymB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EmberGymB,
    .palettes = gTilesetPalettes_EmberGymB,
    .metatiles = gMetatiles_EmberGymB,
    .metatileAttributes = gMetatileAttributes_EmberGymB,
    .callback = NULL,
};

const struct Tileset gTileset_EmberlineTunnel =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_EmberlineTunnel,
    .palettes = gTilesetPalettes_EmberlineTunnel,
    .metatiles = gMetatiles_EmberlineTunnel,
    .metatileAttributes = gMetatileAttributes_EmberlineTunnel,
    .callback = InitTilesetAnim_EmberlineTunnel,
};

const struct Tileset gTileset_EmberlineTunnelB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EmberlineTunnelB,
    .palettes = gTilesetPalettes_EmberlineTunnelB,
    .metatiles = gMetatiles_EmberlineTunnelB,
    .metatileAttributes = gMetatileAttributes_EmberlineTunnelB,
    .callback = NULL,
};

const struct Tileset gTileset_EmberlineOldLab =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_EmberlineOldLab,
    .palettes = gTilesetPalettes_EmberlineOldLab,
    .metatiles = gMetatiles_EmberlineOldLab,
    .metatileAttributes = gMetatileAttributes_EmberlineOldLab,
    .callback = InitTilesetAnim_EmberlineOldLab,
};

const struct Tileset gTileset_EmberlineOldLabB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EmberlineOldLabB,
    .palettes = gTilesetPalettes_EmberlineOldLabB,
    .metatiles = gMetatiles_EmberlineOldLabB,
    .metatileAttributes = gMetatileAttributes_EmberlineOldLabB,
    .callback = NULL,
};

const struct Tileset gTileset_Meridian =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_Meridian,
    .palettes = gTilesetPalettes_Meridian,
    .metatiles = gMetatiles_Meridian,
    .metatileAttributes = gMetatileAttributes_Meridian,
    .callback = InitTilesetAnim_Meridian,
};

const struct Tileset gTileset_MeridianB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MeridianB,
    .palettes = gTilesetPalettes_MeridianB,
    .metatiles = gMetatiles_MeridianB,
    .metatileAttributes = gMetatileAttributes_MeridianB,
    .callback = NULL,
};

const struct Tileset gTileset_MeridianMuseum =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_MeridianMuseum,
    .palettes = gTilesetPalettes_MeridianMuseum,
    .metatiles = gMetatiles_MeridianMuseum,
    .metatileAttributes = gMetatileAttributes_MeridianMuseum,
    .callback = InitTilesetAnim_MeridianMuseum,
};

const struct Tileset gTileset_MeridianMuseumB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MeridianMuseumB,
    .palettes = gTilesetPalettes_MeridianMuseumB,
    .metatiles = gMetatiles_MeridianMuseumB,
    .metatileAttributes = gMetatileAttributes_MeridianMuseumB,
    .callback = NULL,
};

const struct Tileset gTileset_StarGym =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_StarGym,
    .palettes = gTilesetPalettes_StarGym,
    .metatiles = gMetatiles_StarGym,
    .metatileAttributes = gMetatileAttributes_StarGym,
    .callback = InitTilesetAnim_StarGym,
};

const struct Tileset gTileset_StarGymB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_StarGymB,
    .palettes = gTilesetPalettes_StarGymB,
    .metatiles = gMetatiles_StarGymB,
    .metatileAttributes = gMetatileAttributes_StarGymB,
    .callback = NULL,
};

const struct Tileset gTileset_Thalassa =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_Thalassa,
    .palettes = gTilesetPalettes_Thalassa,
    .metatiles = gMetatiles_Thalassa,
    .metatileAttributes = gMetatileAttributes_Thalassa,
    .callback = InitTilesetAnim_Thalassa,
};

const struct Tileset gTileset_ThalassaB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_ThalassaB,
    .palettes = gTilesetPalettes_ThalassaB,
    .metatiles = gMetatiles_ThalassaB,
    .metatileAttributes = gMetatileAttributes_ThalassaB,
    .callback = NULL,
};

const struct Tileset gTileset_ThalassaDeck =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_ThalassaDeck,
    .palettes = gTilesetPalettes_ThalassaDeck,
    .metatiles = gMetatiles_ThalassaDeck,
    .metatileAttributes = gMetatileAttributes_ThalassaDeck,
    .callback = InitTilesetAnim_ThalassaDeck,
};

const struct Tileset gTileset_ThalassaDeckB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_ThalassaDeckB,
    .palettes = gTilesetPalettes_ThalassaDeckB,
    .metatiles = gMetatiles_ThalassaDeckB,
    .metatileAttributes = gMetatileAttributes_ThalassaDeckB,
    .callback = NULL,
};

const struct Tileset gTileset_ThalassaHall =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_ThalassaHall,
    .palettes = gTilesetPalettes_ThalassaHall,
    .metatiles = gMetatiles_ThalassaHall,
    .metatileAttributes = gMetatileAttributes_ThalassaHall,
    .callback = InitTilesetAnim_ThalassaHall,
};

const struct Tileset gTileset_ThalassaHallB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_ThalassaHallB,
    .palettes = gTilesetPalettes_ThalassaHallB,
    .metatiles = gMetatiles_ThalassaHallB,
    .metatileAttributes = gMetatileAttributes_ThalassaHallB,
    .callback = NULL,
};

const struct Tileset gTileset_BlueTown =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_BlueTown,
    .palettes = gTilesetPalettes_BlueTown,
    .metatiles = gMetatiles_BlueTown,
    .metatileAttributes = gMetatileAttributes_BlueTown,
    .callback = InitTilesetAnim_BlueTown,
};

const struct Tileset gTileset_BlueTownB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BlueTownB,
    .palettes = gTilesetPalettes_BlueTownB,
    .metatiles = gMetatiles_BlueTownB,
    .metatileAttributes = gMetatileAttributes_BlueTownB,
    .callback = NULL,
};

const struct Tileset gTileset_BlueCenter =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_BlueCenter,
    .palettes = gTilesetPalettes_BlueCenter,
    .metatiles = gMetatiles_BlueCenter,
    .metatileAttributes = gMetatileAttributes_BlueCenter,
    .callback = NULL,
};

const struct Tileset gTileset_BlueCenterB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BlueCenterB,
    .palettes = gTilesetPalettes_BlueCenterB,
    .metatiles = gMetatiles_BlueCenterB,
    .metatileAttributes = gMetatileAttributes_BlueCenterB,
    .callback = NULL,
};

const struct Tileset gTileset_BlueOldMan =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_BlueOldMan,
    .palettes = gTilesetPalettes_BlueOldMan,
    .metatiles = gMetatiles_BlueOldMan,
    .metatileAttributes = gMetatileAttributes_BlueOldMan,
    .callback = NULL,
};

const struct Tileset gTileset_BlueOldManB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BlueOldManB,
    .palettes = gTilesetPalettes_BlueOldManB,
    .metatiles = gMetatiles_BlueOldManB,
    .metatileAttributes = gMetatileAttributes_BlueOldManB,
    .callback = NULL,
};

const struct Tileset gTileset_BlueRater =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_BlueRater,
    .palettes = gTilesetPalettes_BlueRater,
    .metatiles = gMetatiles_BlueRater,
    .metatileAttributes = gMetatileAttributes_BlueRater,
    .callback = NULL,
};

const struct Tileset gTileset_BlueRaterB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BlueRaterB,
    .palettes = gTilesetPalettes_BlueRaterB,
    .metatiles = gMetatiles_BlueRaterB,
    .metatileAttributes = gMetatileAttributes_BlueRaterB,
    .callback = NULL,
};

const struct Tileset gTileset_BlueTower1F =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_BlueTower1F,
    .palettes = gTilesetPalettes_BlueTower1F,
    .metatiles = gMetatiles_BlueTower1F,
    .metatileAttributes = gMetatileAttributes_BlueTower1F,
    .callback = NULL,
};

const struct Tileset gTileset_BlueTower1FB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BlueTower1FB,
    .palettes = gTilesetPalettes_BlueTower1FB,
    .metatiles = gMetatiles_BlueTower1FB,
    .metatileAttributes = gMetatileAttributes_BlueTower1FB,
    .callback = NULL,
};

const struct Tileset gTileset_BlueTower2F =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_BlueTower2F,
    .palettes = gTilesetPalettes_BlueTower2F,
    .metatiles = gMetatiles_BlueTower2F,
    .metatileAttributes = gMetatileAttributes_BlueTower2F,
    .callback = NULL,
};

const struct Tileset gTileset_BlueTower2FB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BlueTower2FB,
    .palettes = gTilesetPalettes_BlueTower2FB,
    .metatiles = gMetatiles_BlueTower2FB,
    .metatileAttributes = gMetatileAttributes_BlueTower2FB,
    .callback = NULL,
};

const struct Tileset gTileset_BlueTower3F =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_BlueTower3F,
    .palettes = gTilesetPalettes_BlueTower3F,
    .metatiles = gMetatiles_BlueTower3F,
    .metatileAttributes = gMetatileAttributes_BlueTower3F,
    .callback = NULL,
};

const struct Tileset gTileset_BlueTower3FB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BlueTower3FB,
    .palettes = gTilesetPalettes_BlueTower3FB,
    .metatiles = gMetatiles_BlueTower3FB,
    .metatileAttributes = gMetatileAttributes_BlueTower3FB,
    .callback = NULL,
};

const struct Tileset gTileset_BlueTowerTop =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_BlueTowerTop,
    .palettes = gTilesetPalettes_BlueTowerTop,
    .metatiles = gMetatiles_BlueTowerTop,
    .metatileAttributes = gMetatileAttributes_BlueTowerTop,
    .callback = InitTilesetAnim_BlueTowerTop,
};

const struct Tileset gTileset_BlueTowerTopB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BlueTowerTopB,
    .palettes = gTilesetPalettes_BlueTowerTopB,
    .metatiles = gMetatiles_BlueTowerTopB,
    .metatileAttributes = gMetatileAttributes_BlueTowerTopB,
    .callback = NULL,
};

const struct Tileset gTileset_SkybreakEdge =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_SkybreakEdge,
    .palettes = gTilesetPalettes_SkybreakEdge,
    .metatiles = gMetatiles_SkybreakEdge,
    .metatileAttributes = gMetatileAttributes_SkybreakEdge,
    .callback = InitTilesetAnim_SkybreakEdge,
};

const struct Tileset gTileset_SkybreakEdgeB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SkybreakEdgeB,
    .palettes = gTilesetPalettes_SkybreakEdgeB,
    .metatiles = gMetatiles_SkybreakEdgeB,
    .metatileAttributes = gMetatileAttributes_SkybreakEdgeB,
    .callback = NULL,
};

const struct Tileset gTileset_SkybreakIsles =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_SkybreakIsles,
    .palettes = gTilesetPalettes_SkybreakIsles,
    .metatiles = gMetatiles_SkybreakIsles,
    .metatileAttributes = gMetatileAttributes_SkybreakIsles,
    .callback = InitTilesetAnim_SkybreakIsles,
};

const struct Tileset gTileset_SkybreakIslesB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SkybreakIslesB,
    .palettes = gTilesetPalettes_SkybreakIslesB,
    .metatiles = gMetatiles_SkybreakIslesB,
    .metatileAttributes = gMetatileAttributes_SkybreakIslesB,
    .callback = NULL,
};

const struct Tileset gTileset_SilverLake =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_SilverLake,
    .palettes = gTilesetPalettes_SilverLake,
    .metatiles = gMetatiles_SilverLake,
    .metatileAttributes = gMetatileAttributes_SilverLake,
    .callback = InitTilesetAnim_SilverLake,
};

const struct Tileset gTileset_SilverLakeB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SilverLakeB,
    .palettes = gTilesetPalettes_SilverLakeB,
    .metatiles = gMetatiles_SilverLakeB,
    .metatileAttributes = gMetatileAttributes_SilverLakeB,
    .callback = NULL,
};

const struct Tileset gTileset_SilverCenter =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_SilverCenter,
    .palettes = gTilesetPalettes_SilverCenter,
    .metatiles = gMetatiles_SilverCenter,
    .metatileAttributes = gMetatileAttributes_SilverCenter,
    .callback = NULL,
};

const struct Tileset gTileset_SilverCenterB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SilverCenterB,
    .palettes = gTilesetPalettes_SilverCenterB,
    .metatiles = gMetatiles_SilverCenterB,
    .metatileAttributes = gMetatileAttributes_SilverCenterB,
    .callback = NULL,
};

const struct Tileset gTileset_SilverHut =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_SilverHut,
    .palettes = gTilesetPalettes_SilverHut,
    .metatiles = gMetatiles_SilverHut,
    .metatileAttributes = gMetatileAttributes_SilverHut,
    .callback = NULL,
};

const struct Tileset gTileset_SilverHutB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SilverHutB,
    .palettes = gTilesetPalettes_SilverHutB,
    .metatiles = gMetatiles_SilverHutB,
    .metatileAttributes = gMetatileAttributes_SilverHutB,
    .callback = NULL,
};

const struct Tileset gTileset_MirrorPlain =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_MirrorPlain,
    .palettes = gTilesetPalettes_MirrorPlain,
    .metatiles = gMetatiles_MirrorPlain,
    .metatileAttributes = gMetatileAttributes_MirrorPlain,
    .callback = InitTilesetAnim_MirrorPlain,
};

const struct Tileset gTileset_MirrorPlainB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MirrorPlainB,
    .palettes = gTilesetPalettes_MirrorPlainB,
    .metatiles = gMetatiles_MirrorPlainB,
    .metatileAttributes = gMetatileAttributes_MirrorPlainB,
    .callback = NULL,
};

const struct Tileset gTileset_MirrorStation =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_MirrorStation,
    .palettes = gTilesetPalettes_MirrorStation,
    .metatiles = gMetatiles_MirrorStation,
    .metatileAttributes = gMetatileAttributes_MirrorStation,
    .callback = InitTilesetAnim_MirrorStation,
};

const struct Tileset gTileset_MirrorStationB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MirrorStationB,
    .palettes = gTilesetPalettes_MirrorStationB,
    .metatiles = gMetatiles_MirrorStationB,
    .metatileAttributes = gMetatileAttributes_MirrorStationB,
    .callback = NULL,
};

const struct Tileset gTileset_Windward =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_Windward,
    .palettes = gTilesetPalettes_Windward,
    .metatiles = gMetatiles_Windward,
    .metatileAttributes = gMetatileAttributes_Windward,
    .callback = InitTilesetAnim_Windward,
};

const struct Tileset gTileset_WindwardB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_WindwardB,
    .palettes = gTilesetPalettes_WindwardB,
    .metatiles = gMetatiles_WindwardB,
    .metatileAttributes = gMetatileAttributes_WindwardB,
    .callback = NULL,
};

const struct Tileset gTileset_Aerie =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_Aerie,
    .palettes = gTilesetPalettes_Aerie,
    .metatiles = gMetatiles_Aerie,
    .metatileAttributes = gMetatileAttributes_Aerie,
    .callback = InitTilesetAnim_Aerie,
};

const struct Tileset gTileset_AerieB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_AerieB,
    .palettes = gTilesetPalettes_AerieB,
    .metatiles = gMetatiles_AerieB,
    .metatileAttributes = gMetatileAttributes_AerieB,
    .callback = NULL,
};

const struct Tileset gTileset_AeriePeak =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_AeriePeak,
    .palettes = gTilesetPalettes_AeriePeak,
    .metatiles = gMetatiles_AeriePeak,
    .metatileAttributes = gMetatileAttributes_AeriePeak,
    .callback = InitTilesetAnim_AeriePeak,
};

const struct Tileset gTileset_AeriePeakB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_AeriePeakB,
    .palettes = gTilesetPalettes_AeriePeakB,
    .metatiles = gMetatiles_AeriePeakB,
    .metatileAttributes = gMetatileAttributes_AeriePeakB,
    .callback = NULL,
};

const struct Tileset gTileset_AerieGym =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_AerieGym,
    .palettes = gTilesetPalettes_AerieGym,
    .metatiles = gMetatiles_AerieGym,
    .metatileAttributes = gMetatileAttributes_AerieGym,
    .callback = InitTilesetAnim_AerieGym,
};

const struct Tileset gTileset_AerieGymB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_AerieGymB,
    .palettes = gTilesetPalettes_AerieGymB,
    .metatiles = gMetatiles_AerieGymB,
    .metatileAttributes = gMetatileAttributes_AerieGymB,
    .callback = NULL,
};

const struct Tileset gTileset_FrostlinePass =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_FrostlinePass,
    .palettes = gTilesetPalettes_FrostlinePass,
    .metatiles = gMetatiles_FrostlinePass,
    .metatileAttributes = gMetatileAttributes_FrostlinePass,
    .callback = InitTilesetAnim_FrostlinePass,
};

const struct Tileset gTileset_FrostlinePassB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_FrostlinePassB,
    .palettes = gTilesetPalettes_FrostlinePassB,
    .metatiles = gMetatiles_FrostlinePassB,
    .metatileAttributes = gMetatileAttributes_FrostlinePassB,
    .callback = NULL,
};

const struct Tileset gTileset_Northveil =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_Northveil,
    .palettes = gTilesetPalettes_Northveil,
    .metatiles = gMetatiles_Northveil,
    .metatileAttributes = gMetatileAttributes_Northveil,
    .callback = InitTilesetAnim_Northveil,
};

const struct Tileset gTileset_NorthveilB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_NorthveilB,
    .palettes = gTilesetPalettes_NorthveilB,
    .metatiles = gMetatiles_NorthveilB,
    .metatileAttributes = gMetatileAttributes_NorthveilB,
    .callback = NULL,
};

const struct Tileset gTileset_SummitRoad =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_SummitRoad,
    .palettes = gTilesetPalettes_SummitRoad,
    .metatiles = gMetatiles_SummitRoad,
    .metatileAttributes = gMetatileAttributes_SummitRoad,
    .callback = InitTilesetAnim_SummitRoad,
};

const struct Tileset gTileset_SummitRoadB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SummitRoadB,
    .palettes = gTilesetPalettes_SummitRoadB,
    .metatiles = gMetatiles_SummitRoadB,
    .metatileAttributes = gMetatileAttributes_SummitRoadB,
    .callback = NULL,
};

const struct Tileset gTileset_Crownreach =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_Crownreach,
    .palettes = gTilesetPalettes_Crownreach,
    .metatiles = gMetatiles_Crownreach,
    .metatileAttributes = gMetatileAttributes_Crownreach,
    .callback = InitTilesetAnim_Crownreach,
};

const struct Tileset gTileset_CrownreachB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CrownreachB,
    .palettes = gTilesetPalettes_CrownreachB,
    .metatiles = gMetatiles_CrownreachB,
    .metatileAttributes = gMetatileAttributes_CrownreachB,
    .callback = NULL,
};

const struct Tileset gTileset_CrownGym =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_CrownGym,
    .palettes = gTilesetPalettes_CrownGym,
    .metatiles = gMetatiles_CrownGym,
    .metatileAttributes = gMetatileAttributes_CrownGym,
    .callback = InitTilesetAnim_CrownGym,
};

const struct Tileset gTileset_CrownGymB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CrownGymB,
    .palettes = gTilesetPalettes_CrownGymB,
    .metatiles = gMetatiles_CrownGymB,
    .metatileAttributes = gMetatileAttributes_CrownGymB,
    .callback = NULL,
};

const struct Tileset gTileset_Stillworld =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_Stillworld,
    .palettes = gTilesetPalettes_Stillworld,
    .metatiles = gMetatiles_Stillworld,
    .metatileAttributes = gMetatileAttributes_Stillworld,
    .callback = InitTilesetAnim_Stillworld,
};

const struct Tileset gTileset_StillworldB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_StillworldB,
    .palettes = gTilesetPalettes_StillworldB,
    .metatiles = gMetatiles_StillworldB,
    .metatileAttributes = gMetatileAttributes_StillworldB,
    .callback = NULL,
};

const struct Tileset gTileset_StillHouse =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_StillHouse,
    .palettes = gTilesetPalettes_StillHouse,
    .metatiles = gMetatiles_StillHouse,
    .metatileAttributes = gMetatileAttributes_StillHouse,
    .callback = NULL,
};

const struct Tileset gTileset_StillHouseB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_StillHouseB,
    .palettes = gTilesetPalettes_StillHouseB,
    .metatiles = gMetatiles_StillHouseB,
    .metatileAttributes = gMetatileAttributes_StillHouseB,
    .callback = NULL,
};

const struct Tileset gTileset_StillControl =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_StillControl,
    .palettes = gTilesetPalettes_StillControl,
    .metatiles = gMetatiles_StillControl,
    .metatileAttributes = gMetatileAttributes_StillControl,
    .callback = NULL,
};

const struct Tileset gTileset_StillControlB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_StillControlB,
    .palettes = gTilesetPalettes_StillControlB,
    .metatiles = gMetatiles_StillControlB,
    .metatileAttributes = gMetatileAttributes_StillControlB,
    .callback = NULL,
};

const struct Tileset gTileset_ChampionHalls =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_ChampionHalls,
    .palettes = gTilesetPalettes_ChampionHalls,
    .metatiles = gMetatiles_ChampionHalls,
    .metatileAttributes = gMetatileAttributes_ChampionHalls,
    .callback = NULL,
};

const struct Tileset gTileset_ChampionHallsB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_ChampionHallsB,
    .palettes = gTilesetPalettes_ChampionHallsB,
    .metatiles = gMetatiles_ChampionHallsB,
    .metatileAttributes = gMetatileAttributes_ChampionHallsB,
    .callback = NULL,
};

const struct Tileset gTileset_LeagueSquare =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_LeagueSquare,
    .palettes = gTilesetPalettes_LeagueSquare,
    .metatiles = gMetatiles_LeagueSquare,
    .metatileAttributes = gMetatileAttributes_LeagueSquare,
    .callback = InitTilesetAnim_LeagueSquare,
};

const struct Tileset gTileset_LeagueSquareB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_LeagueSquareB,
    .palettes = gTilesetPalettes_LeagueSquareB,
    .metatiles = gMetatiles_LeagueSquareB,
    .metatileAttributes = gMetatileAttributes_LeagueSquareB,
    .callback = NULL,
};

const struct Tileset gTileset_PalaceLobby =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_PalaceLobby,
    .palettes = gTilesetPalettes_PalaceLobby,
    .metatiles = gMetatiles_PalaceLobby,
    .metatileAttributes = gMetatileAttributes_PalaceLobby,
    .callback = NULL,
};

const struct Tileset gTileset_PalaceLobbyB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PalaceLobbyB,
    .palettes = gTilesetPalettes_PalaceLobbyB,
    .metatiles = gMetatiles_PalaceLobbyB,
    .metatileAttributes = gMetatileAttributes_PalaceLobbyB,
    .callback = NULL,
};

const struct Tileset gTileset_PalaceStone =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_PalaceStone,
    .palettes = gTilesetPalettes_PalaceStone,
    .metatiles = gMetatiles_PalaceStone,
    .metatileAttributes = gMetatileAttributes_PalaceStone,
    .callback = NULL,
};

const struct Tileset gTileset_PalaceStoneB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PalaceStoneB,
    .palettes = gTilesetPalettes_PalaceStoneB,
    .metatiles = gMetatiles_PalaceStoneB,
    .metatileAttributes = gMetatileAttributes_PalaceStoneB,
    .callback = NULL,
};

const struct Tileset gTileset_PalaceDojo =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_PalaceDojo,
    .palettes = gTilesetPalettes_PalaceDojo,
    .metatiles = gMetatiles_PalaceDojo,
    .metatileAttributes = gMetatileAttributes_PalaceDojo,
    .callback = NULL,
};

const struct Tileset gTileset_PalaceDojoB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PalaceDojoB,
    .palettes = gTilesetPalettes_PalaceDojoB,
    .metatiles = gMetatiles_PalaceDojoB,
    .metatileAttributes = gMetatileAttributes_PalaceDojoB,
    .callback = NULL,
};

const struct Tileset gTileset_PalaceBooks =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_PalaceBooks,
    .palettes = gTilesetPalettes_PalaceBooks,
    .metatiles = gMetatiles_PalaceBooks,
    .metatileAttributes = gMetatileAttributes_PalaceBooks,
    .callback = NULL,
};

const struct Tileset gTileset_PalaceBooksB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PalaceBooksB,
    .palettes = gTilesetPalettes_PalaceBooksB,
    .metatiles = gMetatiles_PalaceBooksB,
    .metatileAttributes = gMetatileAttributes_PalaceBooksB,
    .callback = NULL,
};

const struct Tileset gTileset_PalaceStage =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_PalaceStage,
    .palettes = gTilesetPalettes_PalaceStage,
    .metatiles = gMetatiles_PalaceStage,
    .metatileAttributes = gMetatileAttributes_PalaceStage,
    .callback = NULL,
};

const struct Tileset gTileset_PalaceStageB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PalaceStageB,
    .palettes = gTilesetPalettes_PalaceStageB,
    .metatiles = gMetatiles_PalaceStageB,
    .metatileAttributes = gMetatileAttributes_PalaceStageB,
    .callback = NULL,
};

const struct Tileset gTileset_PalaceGarden =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_PalaceGarden,
    .palettes = gTilesetPalettes_PalaceGarden,
    .metatiles = gMetatiles_PalaceGarden,
    .metatileAttributes = gMetatileAttributes_PalaceGarden,
    .callback = NULL,
};

const struct Tileset gTileset_PalaceGardenB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PalaceGardenB,
    .palettes = gTilesetPalettes_PalaceGardenB,
    .metatiles = gMetatiles_PalaceGardenB,
    .metatileAttributes = gMetatileAttributes_PalaceGardenB,
    .callback = NULL,
};

const struct Tileset gTileset_EvermereOutdoors =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_EvermereOutdoors,
    .palettes = gTilesetPalettes_EvermereOutdoors,
    .metatiles = gMetatiles_EvermereOutdoors,
    .metatileAttributes = gMetatileAttributes_EvermereOutdoors,
    .callback = InitTilesetAnim_Evermere,
};

const struct Tileset gTileset_DrescoHideout =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_DrescoHideout,
    .palettes = gTilesetPalettes_DrescoHideout,
    .metatiles = gMetatiles_DrescoHideout,
    .metatileAttributes = gMetatileAttributes_DrescoHideout,
    .callback = NULL,
};

const struct Tileset gTileset_DrescoHideoutLab =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_DrescoHideoutLab,
    .palettes = gTilesetPalettes_DrescoHideoutLab,
    .metatiles = gMetatiles_DrescoHideoutLab,
    .metatileAttributes = gMetatileAttributes_DrescoHideoutLab,
    .callback = NULL,
};

const struct Tileset gTileset_GalaxyRoute =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_GalaxyRoute,
    .palettes = gTilesetPalettes_GalaxyRoute,
    .metatiles = gMetatiles_GalaxyRoute,
    .metatileAttributes = gMetatileAttributes_GalaxyRoute,
    .callback = InitTilesetAnim_GalaxyRoute,
};

const struct Tileset gTileset_GalaxyRouteSky =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_GalaxyRouteSky,
    .palettes = gTilesetPalettes_GalaxyRouteSky,
    .metatiles = gMetatiles_GalaxyRouteSky,
    .metatileAttributes = gMetatileAttributes_GalaxyRouteSky,
    .callback = NULL,
};

const struct Tileset gTileset_NebulaneBase =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_NebulaneBase,
    .palettes = gTilesetPalettes_NebulaneBase,
    .metatiles = gMetatiles_NebulaneBase,
    .metatileAttributes = gMetatileAttributes_NebulaneBase,
    .callback = NULL,
};

const struct Tileset gTileset_NebulaneBaseTown =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_NebulaneBaseTown,
    .palettes = gTilesetPalettes_NebulaneBaseTown,
    .metatiles = gMetatiles_NebulaneBaseTown,
    .metatileAttributes = gMetatileAttributes_NebulaneBaseTown,
    .callback = NULL,
};

const struct Tileset gTileset_CorruptedWorld =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_CorruptedWorld,
    .palettes = gTilesetPalettes_CorruptedWorld,
    .metatiles = gMetatiles_CorruptedWorld,
    .metatileAttributes = gMetatileAttributes_CorruptedWorld,
    .callback = NULL,
};

const struct Tileset gTileset_CorruptedWorldSky =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CorruptedWorldSky,
    .palettes = gTilesetPalettes_CorruptedWorldSky,
    .metatiles = gMetatiles_CorruptedWorldSky,
    .metatileAttributes = gMetatileAttributes_CorruptedWorldSky,
    .callback = NULL,
};

const struct Tileset gTileset_NebulaneHQ =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_NebulaneHQ,
    .palettes = gTilesetPalettes_NebulaneHQ,
    .metatiles = gMetatiles_NebulaneHQ,
    .metatileAttributes = gMetatileAttributes_NebulaneHQ,
    .callback = InitTilesetAnim_NebulaneHQ,
};

const struct Tileset gTileset_NebulaneHQLab =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_NebulaneHQLab,
    .palettes = gTilesetPalettes_NebulaneHQLab,
    .metatiles = gMetatiles_NebulaneHQLab,
    .metatileAttributes = gMetatileAttributes_NebulaneHQLab,
    .callback = NULL,
};

const struct Tileset gTileset_NebulaneLaunchPad =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_NebulaneLaunchPad,
    .palettes = gTilesetPalettes_NebulaneLaunchPad,
    .metatiles = gMetatiles_NebulaneLaunchPad,
    .metatileAttributes = gMetatileAttributes_NebulaneLaunchPad,
    .callback = NULL,
};

const struct Tileset gTileset_NebulaneLaunchPadShip =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_NebulaneLaunchPadShip,
    .palettes = gTilesetPalettes_NebulaneLaunchPadShip,
    .metatiles = gMetatiles_NebulaneLaunchPadShip,
    .metatileAttributes = gMetatileAttributes_NebulaneLaunchPadShip,
    .callback = NULL,
};

const struct Tileset gTileset_VerdantExpanse =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_VerdantExpanse,
    .palettes = gTilesetPalettes_VerdantExpanse,
    .metatiles = gMetatiles_VerdantExpanse,
    .metatileAttributes = gMetatileAttributes_VerdantExpanse,
    .callback = InitTilesetAnim_VerdantExpanse,
};

const struct Tileset gTileset_VerdantExpanseFlora =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_VerdantExpanseFlora,
    .palettes = gTilesetPalettes_VerdantExpanseFlora,
    .metatiles = gMetatiles_VerdantExpanseFlora,
    .metatileAttributes = gMetatileAttributes_VerdantExpanseFlora,
    .callback = NULL,
};

const struct Tileset gTileset_NeonCity =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_NeonCity,
    .palettes = gTilesetPalettes_NeonCity,
    .metatiles = gMetatiles_NeonCity,
    .metatileAttributes = gMetatileAttributes_NeonCity,
    .callback = NULL,
};

const struct Tileset gTileset_NeonCityLights =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_NeonCityLights,
    .palettes = gTilesetPalettes_NeonCityLights,
    .metatiles = gMetatiles_NeonCityLights,
    .metatileAttributes = gMetatileAttributes_NeonCityLights,
    .callback = NULL,
};

const struct Tileset gTileset_NeonCityPort =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_NeonCityPort,
    .palettes = gTilesetPalettes_NeonCityPort,
    .metatiles = gMetatiles_NeonCityPort,
    .metatileAttributes = gMetatileAttributes_NeonCityPort,
    .callback = NULL,
};

const struct Tileset gTileset_NeonCityPortShip =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_NeonCityPortShip,
    .palettes = gTilesetPalettes_NeonCityPortShip,
    .metatiles = gMetatiles_NeonCityPortShip,
    .metatileAttributes = gMetatileAttributes_NeonCityPortShip,
    .callback = NULL,
};

const struct Tileset gTileset_DrescoHangar =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_DrescoHangar,
    .palettes = gTilesetPalettes_DrescoHangar,
    .metatiles = gMetatiles_DrescoHangar,
    .metatileAttributes = gMetatileAttributes_DrescoHangar,
    .callback = NULL,
};

const struct Tileset gTileset_DrescoHangarShip =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_DrescoHangarShip,
    .palettes = gTilesetPalettes_DrescoHangarShip,
    .metatiles = gMetatiles_DrescoHangarShip,
    .metatileAttributes = gMetatileAttributes_DrescoHangarShip,
    .callback = NULL,
};

const struct Tileset gTileset_RiftPocket =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_RiftPocket,
    .palettes = gTilesetPalettes_RiftPocket,
    .metatiles = gMetatiles_RiftPocket,
    .metatileAttributes = gMetatileAttributes_RiftPocket,
    .callback = NULL,
};

const struct Tileset gTileset_RiftPocketB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_RiftPocketB,
    .palettes = gTilesetPalettes_RiftPocketB,
    .metatiles = gMetatiles_RiftPocketB,
    .metatileAttributes = gMetatileAttributes_RiftPocketB,
    .callback = NULL,
};

const struct Tileset gTileset_DrescoGym =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_DrescoGym,
    .palettes = gTilesetPalettes_DrescoGym,
    .metatiles = gMetatiles_DrescoGym,
    .metatileAttributes = gMetatileAttributes_DrescoGym,
    .callback = NULL,
};

const struct Tileset gTileset_DrescoGymB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_DrescoGymB,
    .palettes = gTilesetPalettes_DrescoGymB,
    .metatiles = gMetatiles_DrescoGymB,
    .metatileAttributes = gMetatileAttributes_DrescoGymB,
    .callback = NULL,
};

const struct Tileset gTileset_NeonRooms =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_NeonRooms,
    .palettes = gTilesetPalettes_NeonRooms,
    .metatiles = gMetatiles_NeonRooms,
    .metatileAttributes = gMetatileAttributes_NeonRooms,
    .callback = NULL,
};

const struct Tileset gTileset_NeonRoomsB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_NeonRoomsB,
    .palettes = gTilesetPalettes_NeonRoomsB,
    .metatiles = gMetatiles_NeonRoomsB,
    .metatileAttributes = gMetatileAttributes_NeonRoomsB,
    .callback = NULL,
};

const struct Tileset gTileset_DrescoGate =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_DrescoGate,
    .palettes = gTilesetPalettes_DrescoGate,
    .metatiles = gMetatiles_DrescoGate,
    .metatileAttributes = gMetatileAttributes_DrescoGate,
    .callback = NULL,
};

const struct Tileset gTileset_DrescoGateB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_DrescoGateB,
    .palettes = gTilesetPalettes_DrescoGateB,
    .metatiles = gMetatiles_DrescoGateB,
    .metatileAttributes = gMetatileAttributes_DrescoGateB,
    .callback = NULL,
};

const struct Tileset gTileset_NeonGym =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_NeonGym,
    .palettes = gTilesetPalettes_NeonGym,
    .metatiles = gMetatiles_NeonGym,
    .metatileAttributes = gMetatileAttributes_NeonGym,
    .callback = NULL,
};

const struct Tileset gTileset_NeonGymB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_NeonGymB,
    .palettes = gTilesetPalettes_NeonGymB,
    .metatiles = gMetatiles_NeonGymB,
    .metatileAttributes = gMetatileAttributes_NeonGymB,
    .callback = NULL,
};

const struct Tileset gTileset_NeonArena =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_NeonArena,
    .palettes = gTilesetPalettes_NeonArena,
    .metatiles = gMetatiles_NeonArena,
    .metatileAttributes = gMetatileAttributes_NeonArena,
    .callback = NULL,
};

const struct Tileset gTileset_NeonArenaB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_NeonArenaB,
    .palettes = gTilesetPalettes_NeonArenaB,
    .metatiles = gMetatiles_NeonArenaB,
    .metatileAttributes = gMetatileAttributes_NeonArenaB,
    .callback = NULL,
};

const struct Tileset gTileset_NeonLounge =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_NeonLounge,
    .palettes = gTilesetPalettes_NeonLounge,
    .metatiles = gMetatiles_NeonLounge,
    .metatileAttributes = gMetatileAttributes_NeonLounge,
    .callback = NULL,
};

const struct Tileset gTileset_NeonLoungeB =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_NeonLoungeB,
    .palettes = gTilesetPalettes_NeonLoungeB,
    .metatiles = gMetatiles_NeonLoungeB,
    .metatileAttributes = gMetatileAttributes_NeonLoungeB,
    .callback = NULL,
};

const struct Tileset gTileset_EvermereTown =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EvermereTown,
    .palettes = gTilesetPalettes_EvermereTown,
    .metatiles = gMetatiles_EvermereTown,
    .metatileAttributes = gMetatileAttributes_EvermereTown,
    .callback = NULL,
};

const struct Tileset gTileset_EvermereVillage =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EvermereVillage,
    .palettes = gTilesetPalettes_EvermereVillage,
    .metatiles = gMetatiles_EvermereVillage,
    .metatileAttributes = gMetatileAttributes_EvermereVillage,
    .callback = NULL,
};
const struct Tileset gTileset_EvermereRoute =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EvermereRoute,
    .palettes = gTilesetPalettes_EvermereRoute,
    .metatiles = gMetatiles_EvermereRoute,
    .metatileAttributes = gMetatileAttributes_EvermereRoute,
    .callback = InitTilesetAnim_EvermereRoute,
};

const struct Tileset gTileset_EvermereInterior =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_EvermereInterior,
    .palettes = gTilesetPalettes_EvermereInterior,
    .metatiles = gMetatiles_EvermereInterior,
    .metatileAttributes = gMetatileAttributes_EvermereInterior,
    .callback = NULL,
};

const struct Tileset gTileset_EvermereBedroomMale =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EvermereBedroomMale,
    .palettes = gTilesetPalettes_EvermereBedroomMale,
    .metatiles = gMetatiles_EvermereBedroomMale,
    .metatileAttributes = gMetatileAttributes_EvermereBedroomMale,
    .callback = NULL,
};

const struct Tileset gTileset_EvermereInteriorFemale =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_EvermereInteriorFemale,
    .palettes = gTilesetPalettes_EvermereInteriorFemale,
    .metatiles = gMetatiles_EvermereInteriorFemale,
    .metatileAttributes = gMetatileAttributes_EvermereInteriorFemale,
    .callback = NULL,
};

const struct Tileset gTileset_EvermereBedroomFemale =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EvermereBedroomFemale,
    .palettes = gTilesetPalettes_EvermereBedroomFemale,
    .metatiles = gMetatiles_EvermereBedroomFemale,
    .metatileAttributes = gMetatileAttributes_EvermereBedroomFemale,
    .callback = NULL,
};

const struct Tileset gTileset_EvermereHouse =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EvermereHouse,
    .palettes = gTilesetPalettes_EvermereHouse,
    .metatiles = gMetatiles_EvermereHouse,
    .metatileAttributes = gMetatileAttributes_EvermereHouse,
    .callback = NULL,
};


const struct Tileset gTileset_MultiverseGeneral =
{
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_MultiverseGeneral,
    .palettes = gTilesetPalettes_MultiverseGeneral,
    .metatiles = gMetatiles_MultiverseGeneral,
    .metatileAttributes = gMetatileAttributes_MultiverseGeneral,
    .callback = InitTilesetAnim_MultiverseGeneral,
};

const struct Tileset gTileset_MultiverseGeneralCompanion =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MultiverseGeneralCompanion,
    .palettes = gTilesetPalettes_MultiverseGeneralCompanion,
    .metatiles = gMetatiles_MultiverseGeneralCompanion,
    .metatileAttributes = gMetatileAttributes_MultiverseGeneralCompanion,
    .callback = NULL,
};




const struct Tileset gTileset_General =
{
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_General,
    .palettes = gTilesetPalettes_General,
    .metatiles = gMetatiles_General,
    .metatileAttributes = gMetatileAttributes_General,
    .callback = InitTilesetAnim_General,
};

const struct Tileset gTileset_Petalburg =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Petalburg,
    .palettes = gTilesetPalettes_Petalburg,
    .metatiles = gMetatiles_Petalburg,
    .metatileAttributes = gMetatileAttributes_Petalburg,
    .callback = InitTilesetAnim_Petalburg,
};

const struct Tileset gTileset_Rustboro =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Rustboro,
    .palettes = gTilesetPalettes_Rustboro,
    .metatiles = gMetatiles_Rustboro,
    .metatileAttributes = gMetatileAttributes_Rustboro,
    .callback = InitTilesetAnim_Rustboro,
};

const struct Tileset gTileset_Dewford =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Dewford,
    .palettes = gTilesetPalettes_Dewford,
    .metatiles = gMetatiles_Dewford,
    .metatileAttributes = gMetatileAttributes_Dewford,
    .callback = InitTilesetAnim_Dewford,
};

const struct Tileset gTileset_Slateport =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Slateport,
    .palettes = gTilesetPalettes_Slateport,
    .metatiles = gMetatiles_Slateport,
    .metatileAttributes = gMetatileAttributes_Slateport,
    .callback = InitTilesetAnim_Slateport,
};

const struct Tileset gTileset_Mauville =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Mauville,
    .palettes = gTilesetPalettes_Mauville,
    .metatiles = gMetatiles_Mauville,
    .metatileAttributes = gMetatileAttributes_Mauville,
    .callback = InitTilesetAnim_Mauville,
};

const struct Tileset gTileset_Lavaridge =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Lavaridge,
    .palettes = gTilesetPalettes_Lavaridge,
    .metatiles = gMetatiles_Lavaridge,
    .metatileAttributes = gMetatileAttributes_Lavaridge,
    .callback = InitTilesetAnim_Lavaridge,
};

const struct Tileset gTileset_Fallarbor =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Fallarbor,
    .palettes = gTilesetPalettes_Fallarbor,
    .metatiles = gMetatiles_Fallarbor,
    .metatileAttributes = gMetatileAttributes_Fallarbor,
    .callback = InitTilesetAnim_Fallarbor,
};

const struct Tileset gTileset_Fortree =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Fortree,
    .palettes = gTilesetPalettes_Fortree,
    .metatiles = gMetatiles_Fortree,
    .metatileAttributes = gMetatileAttributes_Fortree,
    .callback = InitTilesetAnim_Fortree,
};

const struct Tileset gTileset_Lilycove =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Lilycove,
    .palettes = gTilesetPalettes_Lilycove,
    .metatiles = gMetatiles_Lilycove,
    .metatileAttributes = gMetatileAttributes_Lilycove,
    .callback = InitTilesetAnim_Lilycove,
};

const struct Tileset gTileset_Mossdeep =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Mossdeep,
    .palettes = gTilesetPalettes_Mossdeep,
    .metatiles = gMetatiles_Mossdeep,
    .metatileAttributes = gMetatileAttributes_Mossdeep,
    .callback = InitTilesetAnim_Mossdeep,
};

const struct Tileset gTileset_EverGrande =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EverGrande,
    .palettes = gTilesetPalettes_EverGrande,
    .metatiles = gMetatiles_EverGrande,
    .metatileAttributes = gMetatileAttributes_EverGrande,
    .callback = InitTilesetAnim_EverGrande,
};

const struct Tileset gTileset_Pacifidlog =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Pacifidlog,
    .palettes = gTilesetPalettes_Pacifidlog,
    .metatiles = gMetatiles_Pacifidlog,
    .metatileAttributes = gMetatileAttributes_Pacifidlog,
    .callback = InitTilesetAnim_Pacifidlog,
};

const struct Tileset gTileset_Sootopolis =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Sootopolis,
    .palettes = gTilesetPalettes_Sootopolis,
    .metatiles = gMetatiles_Sootopolis,
    .metatileAttributes = gMetatileAttributes_Sootopolis,
    .callback = InitTilesetAnim_Sootopolis,
};

const struct Tileset gTileset_BattleFrontierOutsideWest =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BattleFrontierOutsideWest,
    .palettes = gTilesetPalettes_BattleFrontierOutsideWest,
    .metatiles = gMetatiles_BattleFrontierOutsideWest,
    .metatileAttributes = gMetatileAttributes_BattleFrontierOutsideWest,
    .callback = InitTilesetAnim_BattleFrontierOutsideWest,
};

const struct Tileset gTileset_BattleFrontierOutsideEast =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BattleFrontierOutsideEast,
    .palettes = gTilesetPalettes_BattleFrontierOutsideEast,
    .metatiles = gMetatiles_BattleFrontierOutsideEast,
    .metatileAttributes = gMetatileAttributes_BattleFrontierOutsideEast,
    .callback = InitTilesetAnim_BattleFrontierOutsideEast,
};

const struct Tileset gTileset_Building =
{
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_InsideBuilding,
    .palettes = gTilesetPalettes_InsideBuilding,
    .metatiles = gMetatiles_InsideBuilding,
    .metatileAttributes = gMetatileAttributes_InsideBuilding,
    .callback = InitTilesetAnim_Building,
};

const struct Tileset gTileset_EmberBuilding =
{
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_InsideBuilding,
    .palettes = gTilesetPalettes_EmberBuilding,
    .metatiles = gMetatiles_InsideBuilding,
    .metatileAttributes = gMetatileAttributes_InsideBuilding,
    .callback = InitTilesetAnim_Building,
};

const struct Tileset gTileset_Shop =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Shop,
    .palettes = gTilesetPalettes_Shop,
    .metatiles = gMetatiles_Shop,
    .metatileAttributes = gMetatileAttributes_Shop,
    .callback = NULL,
};

const struct Tileset gTileset_PokemonCenter =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PokemonCenter,
    .palettes = gTilesetPalettes_PokemonCenter,
    .metatiles = gMetatiles_PokemonCenter,
    .metatileAttributes = gMetatileAttributes_PokemonCenter,
    .callback = NULL,
};

const struct Tileset gTileset_Cave =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Cave,
    .palettes = gTilesetPalettes_Cave,
    .metatiles = gMetatiles_Cave,
    .metatileAttributes = gMetatileAttributes_Cave,
    .callback = InitTilesetAnim_Cave,
};

const struct Tileset gTileset_PokemonSchool =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PokemonSchool,
    .palettes = gTilesetPalettes_PokemonSchool,
    .metatiles = gMetatiles_PokemonSchool,
    .metatileAttributes = gMetatileAttributes_PokemonSchool,
    .callback = NULL,
};

const struct Tileset gTileset_PokemonFanClub =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PokemonFanClub,
    .palettes = gTilesetPalettes_PokemonFanClub,
    .metatiles = gMetatiles_PokemonFanClub,
    .metatileAttributes = gMetatileAttributes_PokemonFanClub,
    .callback = NULL,
};

const struct Tileset gTileset_Unused1 =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Unused1,
    .palettes = gTilesetPalettes_Unused1,
    .metatiles = gMetatiles_Unused1,
    .metatileAttributes = gMetatileAttributes_Unused1,
    .callback = NULL,
};

const struct Tileset gTileset_MeteorFalls =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MeteorFalls,
    .palettes = gTilesetPalettes_MeteorFalls,
    .metatiles = gMetatiles_MeteorFalls,
    .metatileAttributes = gMetatileAttributes_MeteorFalls,
    .callback = NULL,
};

const struct Tileset gTileset_OceanicMuseum =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_OceanicMuseum,
    .palettes = gTilesetPalettes_OceanicMuseum,
    .metatiles = gMetatiles_OceanicMuseum,
    .metatileAttributes = gMetatileAttributes_OceanicMuseum,
    .callback = NULL,
};

const struct Tileset gTileset_CableClub =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CableClub,
    .palettes = gTilesetPalettes_CableClub,
    .metatiles = gMetatiles_CableClub,
    .metatileAttributes = gMetatileAttributes_CableClub,
    .callback = NULL,
};

const struct Tileset gTileset_SeashoreHouse =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SeashoreHouse,
    .palettes = gTilesetPalettes_SeashoreHouse,
    .metatiles = gMetatiles_SeashoreHouse,
    .metatileAttributes = gMetatileAttributes_SeashoreHouse,
    .callback = NULL,
};

const struct Tileset gTileset_PrettyPetalFlowerShop =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PrettyPetalFlowerShop,
    .palettes = gTilesetPalettes_PrettyPetalFlowerShop,
    .metatiles = gMetatiles_PrettyPetalFlowerShop,
    .metatileAttributes = gMetatileAttributes_PrettyPetalFlowerShop,
    .callback = NULL,
};

const struct Tileset gTileset_PokemonDayCare =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PokemonDayCare,
    .palettes = gTilesetPalettes_PokemonDayCare,
    .metatiles = gMetatiles_PokemonDayCare,
    .metatileAttributes = gMetatileAttributes_PokemonDayCare,
    .callback = NULL,
};

const struct Tileset gTileset_Facility =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Facility,
    .palettes = gTilesetPalettes_Facility,
    .metatiles = gMetatiles_Facility,
    .metatileAttributes = gMetatileAttributes_Facility,
    .callback = NULL,
};

const struct Tileset gTileset_BikeShop =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BikeShop,
    .palettes = gTilesetPalettes_BikeShop,
    .metatiles = gMetatiles_BikeShop,
    .metatileAttributes = gMetatileAttributes_BikeShop,
    .callback = InitTilesetAnim_BikeShop,
};

const struct Tileset gTileset_RusturfTunnel =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_RusturfTunnel,
    .palettes = gTilesetPalettes_RusturfTunnel,
    .metatiles = gMetatiles_RusturfTunnel,
    .metatileAttributes = gMetatileAttributes_RusturfTunnel,
    .callback = NULL,
};

const struct Tileset gTileset_SecretBaseBrownCave =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SecretBaseBrownCave,
    .palettes = gTilesetPalettes_SecretBaseBrownCave,
    .metatiles = gMetatiles_SecretBaseSecondary,
    .metatileAttributes = gMetatileAttributes_SecretBaseSecondary,
    .callback = NULL,
};

const struct Tileset gTileset_SecretBaseTree =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SecretBaseTree,
    .palettes = gTilesetPalettes_SecretBaseTree,
    .metatiles = gMetatiles_SecretBaseSecondary,
    .metatileAttributes = gMetatileAttributes_SecretBaseSecondary,
    .callback = NULL,
};

const struct Tileset gTileset_SecretBaseShrub =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SecretBaseShrub,
    .palettes = gTilesetPalettes_SecretBaseShrub,
    .metatiles = gMetatiles_SecretBaseSecondary,
    .metatileAttributes = gMetatileAttributes_SecretBaseSecondary,
    .callback = NULL,
};

const struct Tileset gTileset_SecretBaseBlueCave =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SecretBaseBlueCave,
    .palettes = gTilesetPalettes_SecretBaseBlueCave,
    .metatiles = gMetatiles_SecretBaseSecondary,
    .metatileAttributes = gMetatileAttributes_SecretBaseSecondary,
    .callback = NULL,
};

const struct Tileset gTileset_SecretBaseYellowCave =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SecretBaseYellowCave,
    .palettes = gTilesetPalettes_SecretBaseYellowCave,
    .metatiles = gMetatiles_SecretBaseSecondary,
    .metatileAttributes = gMetatileAttributes_SecretBaseSecondary,
    .callback = NULL,
};

const struct Tileset gTileset_InsideOfTruck =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_InsideOfTruck,
    .palettes = gTilesetPalettes_InsideOfTruck,
    .metatiles = gMetatiles_InsideOfTruck,
    .metatileAttributes = gMetatileAttributes_InsideOfTruck,
    .callback = NULL,
};

const struct Tileset gTileset_Unused2 =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Unused2,
    .palettes = gTilesetPalettes_Unused2,
    .metatiles = gMetatiles_Unused2,
    .metatileAttributes = gMetatileAttributes_Unused2,
    .callback = NULL,
};

const struct Tileset gTileset_Contest =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Contest,
    .palettes = gTilesetPalettes_Contest,
    .metatiles = gMetatiles_Contest,
    .metatileAttributes = gMetatileAttributes_Contest,
    .callback = NULL,
};

const struct Tileset gTileset_LilycoveMuseum =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_LilycoveMuseum,
    .palettes = gTilesetPalettes_LilycoveMuseum,
    .metatiles = gMetatiles_LilycoveMuseum,
    .metatileAttributes = gMetatileAttributes_LilycoveMuseum,
    .callback = NULL,
};

const struct Tileset gTileset_BrendansMaysHouse =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BrendansMaysHouse,
    .palettes = gTilesetPalettes_BrendansMaysHouse,
    .metatiles = gMetatiles_BrendansMaysHouse,
    .metatileAttributes = gMetatileAttributes_BrendansMaysHouse,
    .callback = NULL,
};

const struct Tileset gTileset_Lab =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Lab,
    .palettes = gTilesetPalettes_Lab,
    .metatiles = gMetatiles_Lab,
    .metatileAttributes = gMetatileAttributes_Lab,
    .callback = NULL,
};

const struct Tileset gTileset_Underwater =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Underwater,
    .palettes = gTilesetPalettes_Underwater,
    .metatiles = gMetatiles_Underwater,
    .metatileAttributes = gMetatileAttributes_Underwater,
    .callback = InitTilesetAnim_Underwater,
};

const struct Tileset gTileset_PetalburgGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PetalburgGym,
    .palettes = gTilesetPalettes_PetalburgGym,
    .metatiles = gMetatiles_PetalburgGym,
    .metatileAttributes = gMetatileAttributes_PetalburgGym,
    .callback = NULL,
};

const struct Tileset gTileset_SootopolisGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SootopolisGym,
    .palettes = gTilesetPalettes_SootopolisGym,
    .metatiles = gMetatiles_SootopolisGym,
    .metatileAttributes = gMetatileAttributes_SootopolisGym,
    .callback = InitTilesetAnim_SootopolisGym,
};

const struct Tileset gTileset_GenericBuilding =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_GenericBuilding,
    .palettes = gTilesetPalettes_GenericBuilding,
    .metatiles = gMetatiles_GenericBuilding,
    .metatileAttributes = gMetatileAttributes_GenericBuilding,
    .callback = NULL,
};

const struct Tileset gTileset_EmberGeneric =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_GenericBuilding,
    .palettes = gTilesetPalettes_EmberGeneric,
    .metatiles = gMetatiles_GenericBuilding,
    .metatileAttributes = gMetatileAttributes_GenericBuilding,
    .callback = NULL,
};

const struct Tileset gTileset_MauvilleGameCorner =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MauvilleGameCorner,
    .palettes = gTilesetPalettes_MauvilleGameCorner,
    .metatiles = gMetatiles_MauvilleGameCorner,
    .metatileAttributes = gMetatileAttributes_MauvilleGameCorner,
    .callback = NULL,
};

const struct Tileset gTileset_RustboroGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_RustboroGym,
    .palettes = gTilesetPalettes_RustboroGym,
    .metatiles = gMetatiles_RustboroGym,
    .metatileAttributes = gMetatileAttributes_RustboroGym,
    .callback = NULL,
};

const struct Tileset gTileset_DewfordGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_DewfordGym,
    .palettes = gTilesetPalettes_DewfordGym,
    .metatiles = gMetatiles_DewfordGym,
    .metatileAttributes = gMetatileAttributes_DewfordGym,
    .callback = NULL,
};

const struct Tileset gTileset_MauvilleGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MauvilleGym,
    .palettes = gTilesetPalettes_MauvilleGym,
    .metatiles = gMetatiles_MauvilleGym,
    .metatileAttributes = gMetatileAttributes_MauvilleGym,
    .callback = InitTilesetAnim_MauvilleGym,
};

const struct Tileset gTileset_LavaridgeGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_LavaridgeGym,
    .palettes = gTilesetPalettes_LavaridgeGym,
    .metatiles = gMetatiles_LavaridgeGym,
    .metatileAttributes = gMetatileAttributes_LavaridgeGym,
    .callback = NULL,
};

const struct Tileset gTileset_TrickHousePuzzle =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_TrickHousePuzzle,
    .palettes = gTilesetPalettes_TrickHousePuzzle,
    .metatiles = gMetatiles_TrickHousePuzzle,
    .metatileAttributes = gMetatileAttributes_TrickHousePuzzle,
    .callback = NULL,
};

const struct Tileset gTileset_FortreeGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_FortreeGym,
    .palettes = gTilesetPalettes_FortreeGym,
    .metatiles = gMetatiles_FortreeGym,
    .metatileAttributes = gMetatileAttributes_FortreeGym,
    .callback = NULL,
};

const struct Tileset gTileset_MossdeepGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MossdeepGym,
    .palettes = gTilesetPalettes_MossdeepGym,
    .metatiles = gMetatiles_MossdeepGym,
    .metatileAttributes = gMetatileAttributes_MossdeepGym,
    .callback = NULL,
};

const struct Tileset gTileset_InsideShip =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_InsideShip,
    .palettes = gTilesetPalettes_InsideShip,
    .metatiles = gMetatiles_InsideShip,
    .metatileAttributes = gMetatileAttributes_InsideShip,
    .callback = NULL,
};

const struct Tileset gTileset_EliteFour =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_EliteFour,
    .palettes = gTilesetPalettes_EliteFour,
    .metatiles = gMetatiles_EliteFour,
    .metatileAttributes = gMetatileAttributes_EliteFour,
    .callback = InitTilesetAnim_EliteFour,
};

const struct Tileset gTileset_BattleFrontier =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BattleFrontier,
    .palettes = gTilesetPalettes_BattleFrontier,
    .metatiles = gMetatiles_BattleFrontier,
    .metatileAttributes = gMetatileAttributes_BattleFrontier,
    .callback = NULL,
};

const struct Tileset gTileset_BattlePalace =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BattlePalace,
    .palettes = gTilesetPalettes_BattlePalace,
    .metatiles = gMetatiles_BattlePalace,
    .metatileAttributes = gMetatileAttributes_BattlePalace,
    .callback = NULL,
};

const struct Tileset gTileset_BattleDome =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BattleDome,
    .palettes = gTilesetPalettes_BattleDome,
    .metatiles = gMetatiles_BattleDome,
    .metatileAttributes = gMetatileAttributes_BattleDome,
    .callback = InitTilesetAnim_BattleDome,
};

const struct Tileset gTileset_BattleFactory =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BattleFactory,
    .palettes = gTilesetPalettes_BattleFactory,
    .metatiles = gMetatiles_BattleFactory,
    .metatileAttributes = gMetatileAttributes_BattleFactory,
    .callback = NULL,
};

const struct Tileset gTileset_BattlePike =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BattlePike,
    .palettes = gTilesetPalettes_BattlePike,
    .metatiles = gMetatiles_BattlePike,
    .metatileAttributes = gMetatileAttributes_BattlePike,
    .callback = NULL,
};

const struct Tileset gTileset_BattleArena =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BattleArena,
    .palettes = gTilesetPalettes_BattleArena,
    .metatiles = gMetatiles_BattleArena,
    .metatileAttributes = gMetatileAttributes_BattleArena,
    .callback = NULL,
};

const struct Tileset gTileset_BattlePyramid =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BattlePyramid,
    .palettes = gTilesetPalettes_BattlePyramid,
    .metatiles = gMetatiles_BattlePyramid,
    .metatileAttributes = gMetatileAttributes_BattlePyramid,
    .callback = InitTilesetAnim_BattlePyramid,
};

const struct Tileset gTileset_MirageTower =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MirageTower,
    .palettes = gTilesetPalettes_MirageTower,
    .metatiles = gMetatiles_MirageTower,
    .metatileAttributes = gMetatileAttributes_MirageTower,
    .callback = NULL,
};

const struct Tileset gTileset_MossdeepGameCorner =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MossdeepGameCorner,
    .palettes = gTilesetPalettes_MossdeepGameCorner,
    .metatiles = gMetatiles_MossdeepGameCorner,
    .metatileAttributes = gMetatileAttributes_MossdeepGameCorner,
    .callback = NULL,
};

const struct Tileset gTileset_IslandHarbor =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_IslandHarbor,
    .palettes = gTilesetPalettes_IslandHarbor,
    .metatiles = gMetatiles_IslandHarbor,
    .metatileAttributes = gMetatileAttributes_IslandHarbor,
    .callback = NULL,
};

const struct Tileset gTileset_TrainerHill =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_TrainerHill,
    .palettes = gTilesetPalettes_TrainerHill,
    .metatiles = gMetatiles_TrainerHill,
    .metatileAttributes = gMetatileAttributes_TrainerHill,
    .callback = NULL,
};

const struct Tileset gTileset_NavelRock =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_NavelRock,
    .palettes = gTilesetPalettes_NavelRock,
    .metatiles = gMetatiles_NavelRock,
    .metatileAttributes = gMetatileAttributes_NavelRock,
    .callback = NULL,
};

const struct Tileset gTileset_BattleFrontierRankingHall =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BattleFrontierRankingHall,
    .palettes = gTilesetPalettes_BattleFrontierRankingHall,
    .metatiles = gMetatiles_BattleFrontierRankingHall,
    .metatileAttributes = gMetatileAttributes_BattleFrontierRankingHall,
    .callback = NULL,
};

const struct Tileset gTileset_BattleTent =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BattleTent,
    .palettes = gTilesetPalettes_BattleTent,
    .metatiles = gMetatiles_BattleTent,
    .metatileAttributes = gMetatileAttributes_BattleTent,
    .callback = NULL,
};

const struct Tileset gTileset_MysteryEventsHouse =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MysteryEventsHouse,
    .palettes = gTilesetPalettes_MysteryEventsHouse,
    .metatiles = gMetatiles_MysteryEventsHouse,
    .metatileAttributes = gMetatileAttributes_MysteryEventsHouse,
    .callback = NULL,
};

const struct Tileset gTileset_UnionRoom =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_UnionRoom,
    .palettes = gTilesetPalettes_UnionRoom,
    .metatiles = gMetatiles_UnionRoom,
    .metatileAttributes = gMetatileAttributes_UnionRoom,
    .callback = NULL,
};

#else

// FRLG tilesets
const struct Tileset gTileset_BuildingFrlg =
{
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_Building_Frlg,
    .palettes = gTilesetPalettes_Building_Frlg,
    .metatiles = gMetatiles_Building_Frlg,
    .metatileAttributes = gMetatileAttributes_Building_Frlg,
    .callback = NULL,
};

const struct Tileset gTileset_General_Frlg =
{
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_General_Frlg,
    .palettes = gTilesetPalettes_General_Frlg,
    .metatiles = gMetatiles_General_Frlg,
    .metatileAttributes = gMetatileAttributes_General_Frlg,
    .callback = InitTilesetAnim_General_Frlg,
};

const struct Tileset gTileset_PalletTown =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PalletTown,
    .palettes = gTilesetPalettes_PalletTown,
    .metatiles = gMetatiles_PalletTown,
    .metatileAttributes = gMetatileAttributes_PalletTown,
    .callback = NULL,
};

const struct Tileset gTileset_ViridianCity =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_ViridianCity,
    .palettes = gTilesetPalettes_ViridianCity,
    .metatiles = gMetatiles_ViridianCity,
    .metatileAttributes = gMetatileAttributes_ViridianCity,
    .callback = NULL,
};

const struct Tileset gTileset_PewterCity =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PewterCity,
    .palettes = gTilesetPalettes_PewterCity,
    .metatiles = gMetatiles_PewterCity,
    .metatileAttributes = gMetatileAttributes_PewterCity,
    .callback = NULL,
};

const struct Tileset gTileset_CeruleanCity =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CeruleanCity,
    .palettes = gTilesetPalettes_CeruleanCity,
    .metatiles = gMetatiles_CeruleanCity,
    .metatileAttributes = gMetatileAttributes_CeruleanCity,
    .callback = NULL,
};

const struct Tileset gTileset_LavenderTown =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_LavenderTown,
    .palettes = gTilesetPalettes_LavenderTown,
    .metatiles = gMetatiles_LavenderTown,
    .metatileAttributes = gMetatileAttributes_LavenderTown,
    .callback = NULL,
};

const struct Tileset gTileset_VermilionCity =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_VermilionCity,
    .palettes = gTilesetPalettes_VermilionCity,
    .metatiles = gMetatiles_VermilionCity,
    .metatileAttributes = gMetatileAttributes_VermilionCity,
    .callback = NULL,
};

const struct Tileset gTileset_CeladonCity =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CeladonCity,
    .palettes = gTilesetPalettes_CeladonCity,
    .metatiles = gMetatiles_CeladonCity,
    .metatileAttributes = gMetatileAttributes_CeladonCity,
    .callback = InitTilesetAnim_CeladonCity,
};

const struct Tileset gTileset_FuchsiaCity =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_FuchsiaCity,
    .palettes = gTilesetPalettes_FuchsiaCity,
    .metatiles = gMetatiles_FuchsiaCity,
    .metatileAttributes = gMetatileAttributes_FuchsiaCity,
    .callback = NULL,
};

const struct Tileset gTileset_CinnabarIsland =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CinnabarIsland,
    .palettes = gTilesetPalettes_CinnabarIsland,
    .metatiles = gMetatiles_CinnabarIsland,
    .metatileAttributes = gMetatileAttributes_CinnabarIsland,
    .callback = NULL,
};

const struct Tileset gTileset_IndigoPlateau =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_IndigoPlateau,
    .palettes = gTilesetPalettes_IndigoPlateau,
    .metatiles = gMetatiles_IndigoPlateau,
    .metatileAttributes = gMetatileAttributes_IndigoPlateau,
    .callback = NULL,
};

const struct Tileset gTileset_SaffronCity =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SaffronCity,
    .palettes = gTilesetPalettes_SaffronCity,
    .metatiles = gMetatiles_SaffronCity,
    .metatileAttributes = gMetatileAttributes_SaffronCity,
    .callback = NULL,
};

const struct Tileset gTileset_Mart =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Mart,
    .palettes = gTilesetPalettes_Mart,
    .metatiles = gMetatiles_Mart,
    .metatileAttributes = gMetatileAttributes_Mart,
    .callback = NULL,
};

const struct Tileset gTileset_PokemonCenterFrlg =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PokemonCenter_Frlg,
    .palettes = gTilesetPalettes_PokemonCenter_Frlg,
    .metatiles = gMetatiles_PokemonCenter_Frlg,
    .metatileAttributes = gMetatileAttributes_PokemonCenter_Frlg,
    .callback = NULL,
};

const struct Tileset gTileset_Cave_Frlg =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Cave_Frlg,
    .palettes = gTilesetPalettes_Cave_Frlg,
    .metatiles = gMetatiles_Cave_Frlg,
    .metatileAttributes = gMetatileAttributes_Cave_Frlg,
    .callback = NULL,
};

const struct Tileset gTileset_Museum =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Museum,
    .palettes = gTilesetPalettes_Museum,
    .metatiles = gMetatiles_Museum,
    .metatileAttributes = gMetatileAttributes_Museum,
    .callback = NULL,
};

const struct Tileset gTileset_CableClub_Frlg =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CableClub_Frlg,
    .palettes = gTilesetPalettes_CableClub_Frlg,
    .metatiles = gMetatiles_CableClub_Frlg,
    .metatileAttributes = gMetatileAttributes_CableClub_Frlg,
    .callback = NULL,
};

const struct Tileset gTileset_BikeShop_Frlg =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BikeShop_Frlg,
    .palettes = gTilesetPalettes_BikeShop_Frlg,
    .metatiles = gMetatiles_BikeShop_Frlg,
    .metatileAttributes = gMetatileAttributes_BikeShop_Frlg,
    .callback = NULL,
};

const struct Tileset gTileset_GenericBuilding1 =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_GenericBuilding1,
    .palettes = gTilesetPalettes_GenericBuilding1,
    .metatiles = gMetatiles_GenericBuilding1,
    .metatileAttributes = gMetatileAttributes_GenericBuilding1,
    .callback = NULL,
};

const struct Tileset gTileset_Lab_Frlg =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Lab_Frlg,
    .palettes = gTilesetPalettes_Lab_Frlg,
    .metatiles = gMetatiles_Lab_Frlg,
    .metatileAttributes = gMetatileAttributes_Lab_Frlg,
    .callback = NULL,
};

const struct Tileset gTileset_FuchsiaGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_FuchsiaGym,
    .palettes = gTilesetPalettes_FuchsiaGym,
    .metatiles = gMetatiles_FuchsiaGym,
    .metatileAttributes = gMetatileAttributes_FuchsiaGym,
    .callback = NULL,
};

const struct Tileset gTileset_ViridianGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_ViridianGym,
    .palettes = gTilesetPalettes_ViridianGym,
    .metatiles = gMetatiles_ViridianGym,
    .metatileAttributes = gMetatileAttributes_ViridianGym,
    .callback = NULL,
};

const struct Tileset gTileset_HoennBuilding =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_HoennBuilding,
    .palettes = gTilesetPalettes_HoennBuilding,
    .metatiles = gMetatiles_HoennBuilding,
    .metatileAttributes = gMetatileAttributes_HoennBuilding,
    .callback = NULL,
};

const struct Tileset gTileset_GameCorner =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_GameCorner,
    .palettes = gTilesetPalettes_GameCorner,
    .metatiles = gMetatiles_GameCorner,
    .metatileAttributes = gMetatileAttributes_GameCorner,
    .callback = NULL,
};

const struct Tileset gTileset_PewterGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PewterGym,
    .palettes = gTilesetPalettes_PewterGym,
    .metatiles = gMetatiles_PewterGym,
    .metatileAttributes = gMetatileAttributes_PewterGym,
    .callback = NULL,
};

const struct Tileset gTileset_CeruleanGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CeruleanGym,
    .palettes = gTilesetPalettes_CeruleanGym,
    .metatiles = gMetatiles_CeruleanGym,
    .metatileAttributes = gMetatileAttributes_CeruleanGym,
    .callback = NULL,
};

const struct Tileset gTileset_VermilionGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_VermilionGym,
    .palettes = gTilesetPalettes_VermilionGym,
    .metatiles = gMetatiles_VermilionGym,
    .metatileAttributes = gMetatileAttributes_VermilionGym,
    .callback = InitTilesetAnim_VermilionGym,
};

const struct Tileset gTileset_CeladonGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CeladonGym,
    .palettes = gTilesetPalettes_CeladonGym,
    .metatiles = gMetatiles_CeladonGym,
    .metatileAttributes = gMetatileAttributes_CeladonGym,
    .callback = InitTilesetAnim_CeladonGym,
};

const struct Tileset gTileset_SaffronGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SaffronGym,
    .palettes = gTilesetPalettes_SaffronGym,
    .metatiles = gMetatiles_SaffronGym,
    .metatileAttributes = gMetatileAttributes_SaffronGym,
    .callback = NULL,
};

const struct Tileset gTileset_CinnabarGym =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CinnabarGym,
    .palettes = gTilesetPalettes_CinnabarGym,
    .metatiles = gMetatiles_CinnabarGym,
    .metatileAttributes = gMetatileAttributes_CinnabarGym,
    .callback = NULL,
};

const struct Tileset gTileset_SSAnne =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SSAnne,
    .palettes = gTilesetPalettes_SSAnne,
    .metatiles = gMetatiles_SSAnne,
    .metatileAttributes = gMetatileAttributes_SSAnne,
    .callback = NULL,
};

const struct Tileset gTileset_ViridianForest =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_ViridianForest,
    .palettes = gTilesetPalettes_ViridianForest,
    .metatiles = gMetatiles_ViridianForest,
    .metatileAttributes = gMetatileAttributes_ViridianForest,
    .callback = NULL,
};

const struct Tileset gTileset_UnusedGatehouse1 =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_UnusedGatehouse1,
    .palettes = gTilesetPalettes_UnusedGatehouse1,
    .metatiles = gMetatiles_UnusedGatehouse1,
    .metatileAttributes = gMetatileAttributes_UnusedGatehouse1,
    .callback = NULL,
};

const struct Tileset gTileset_RockTunnel =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_RockTunnel,
    .palettes = gTilesetPalettes_RockTunnel,
    .metatiles = gMetatiles_RockTunnel,
    .metatileAttributes = gMetatileAttributes_RockTunnel,
    .callback = NULL,
};

const struct Tileset gTileset_DiglettsCave =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_DiglettsCave,
    .palettes = gTilesetPalettes_DiglettsCave,
    .metatiles = gMetatiles_DiglettsCave,
    .metatileAttributes = gMetatileAttributes_DiglettsCave,
    .callback = NULL,
};

const struct Tileset gTileset_SeafoamIslands =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SeafoamIslands,
    .palettes = gTilesetPalettes_SeafoamIslands,
    .metatiles = gMetatiles_SeafoamIslands,
    .metatileAttributes = gMetatileAttributes_SeafoamIslands,
    .callback = NULL,
};

const struct Tileset gTileset_UnusedGatehouse2 =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_UnusedGatehouse2,
    .palettes = gTilesetPalettes_UnusedGatehouse2,
    .metatiles = gMetatiles_UnusedGatehouse2,
    .metatileAttributes = gMetatileAttributes_UnusedGatehouse2,
    .callback = NULL,
};

const struct Tileset gTileset_CeruleanCave =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_CeruleanCave,
    .palettes = gTilesetPalettes_CeruleanCave,
    .metatiles = gMetatiles_CeruleanCave,
    .metatileAttributes = gMetatileAttributes_CeruleanCave,
    .callback = NULL,
};

const struct Tileset gTileset_DepartmentStore =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_DepartmentStore,
    .palettes = gTilesetPalettes_DepartmentStore,
    .metatiles = gMetatiles_DepartmentStore,
    .metatileAttributes = gMetatileAttributes_DepartmentStore,
    .callback = NULL,
};

const struct Tileset gTileset_GenericBuilding2 =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_GenericBuilding2,
    .palettes = gTilesetPalettes_GenericBuilding2,
    .metatiles = gMetatiles_GenericBuilding2,
    .metatileAttributes = gMetatileAttributes_GenericBuilding2,
    .callback = NULL,
};

const struct Tileset gTileset_PowerPlant =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PowerPlant,
    .palettes = gTilesetPalettes_PowerPlant,
    .metatiles = gMetatiles_PowerPlant,
    .metatileAttributes = gMetatileAttributes_PowerPlant,
    .callback = NULL,
};

const struct Tileset gTileset_SeaCottage =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SeaCottage,
    .palettes = gTilesetPalettes_SeaCottage,
    .metatiles = gMetatiles_SeaCottage,
    .metatileAttributes = gMetatileAttributes_SeaCottage,
    .callback = NULL,
};

const struct Tileset gTileset_SilphCo =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Condominiums,
    .palettes = gTilesetPalettes_Condominiums,
    .metatiles = gMetatiles_SilphCo,
    .metatileAttributes = gMetatileAttributes_SilphCo,
    .callback = InitTilesetAnim_SilphCo,
};

const struct Tileset gTileset_UndergroundPath =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_UndergroundPath,
    .palettes = gTilesetPalettes_UndergroundPath,
    .metatiles = gMetatiles_UndergroundPath,
    .metatileAttributes = gMetatileAttributes_UndergroundPath,
    .callback = NULL,
};

const struct Tileset gTileset_PokemonTower =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PokemonTower,
    .palettes = gTilesetPalettes_PokemonTower,
    .metatiles = gMetatiles_PokemonTower,
    .metatileAttributes = gMetatileAttributes_PokemonTower,
    .callback = NULL,
};

const struct Tileset gTileset_SafariZoneBuilding =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SafariZoneBuilding,
    .palettes = gTilesetPalettes_SafariZoneBuilding,
    .metatiles = gMetatiles_SafariZoneBuilding,
    .metatileAttributes = gMetatileAttributes_SafariZoneBuilding,
    .callback = NULL,
};

const struct Tileset gTileset_PokemonMansion =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PokemonMansion,
    .palettes = gTilesetPalettes_PokemonMansion,
    .metatiles = gMetatiles_PokemonMansion,
    .metatileAttributes = gMetatileAttributes_PokemonMansion,
    .callback = NULL,
};

const struct Tileset gTileset_RestaurantHotel =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_RestaurantHotel,
    .palettes = gTilesetPalettes_RestaurantHotel,
    .metatiles = gMetatiles_RestaurantHotel,
    .metatileAttributes = gMetatileAttributes_RestaurantHotel,
    .callback = NULL,
};

const struct Tileset gTileset_School =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_School,
    .palettes = gTilesetPalettes_School,
    .metatiles = gMetatiles_School,
    .metatileAttributes = gMetatileAttributes_School,
    .callback = NULL,
};

const struct Tileset gTileset_FanClubDaycare =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_FanClubDaycare,
    .palettes = gTilesetPalettes_FanClubDaycare,
    .metatiles = gMetatiles_FanClubDaycare,
    .metatileAttributes = gMetatileAttributes_FanClubDaycare,
    .callback = NULL,
};

const struct Tileset gTileset_Condominiums =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Condominiums,
    .palettes = gTilesetPalettes_Condominiums,
    .metatiles = gMetatiles_Condominiums,
    .metatileAttributes = gMetatileAttributes_Condominiums,
    .callback = NULL,
};

const struct Tileset gTileset_BurgledHouse =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BurgledHouse,
    .palettes = gTilesetPalettes_BurgledHouse,
    .metatiles = gMetatiles_BurgledHouse,
    .metatileAttributes = gMetatileAttributes_BurgledHouse,
    .callback = NULL,
};

const struct Tileset gTileset_MtEmber =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_MtEmber,
    .palettes = gTilesetPalettes_MtEmber,
    .metatiles = gMetatiles_MtEmber,
    .metatileAttributes = gMetatileAttributes_MtEmber,
    .callback = InitTilesetAnim_MtEmber,
};

const struct Tileset gTileset_BerryForest =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_BerryForest,
    .palettes = gTilesetPalettes_BerryForest,
    .metatiles = gMetatiles_BerryForest,
    .metatileAttributes = gMetatileAttributes_BerryForest,
    .callback = NULL,
};

const struct Tileset gTileset_NavelRock_Frlg =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_NavelRock_Frlg,
    .palettes = gTilesetPalettes_NavelRock_Frlg,
    .metatiles = gMetatiles_NavelRock_Frlg,
    .metatileAttributes = gMetatileAttributes_NavelRock_Frlg,
    .callback = NULL,
};

const struct Tileset gTileset_TanobyRuins =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_TanobyRuins,
    .palettes = gTilesetPalettes_TanobyRuins,
    .metatiles = gMetatiles_TanobyRuins,
    .metatileAttributes = gMetatileAttributes_TanobyRuins,
    .callback = NULL,
};

const struct Tileset gTileset_SeviiIslands123 =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SeviiIslands123,
    .palettes = gTilesetPalettes_SeviiIslands123,
    .metatiles = gMetatiles_SeviiIslands123,
    .metatileAttributes = gMetatileAttributes_SeviiIslands123,
    .callback = NULL,
};

const struct Tileset gTileset_SeviiIslands45 =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SeviiIslands45,
    .palettes = gTilesetPalettes_SeviiIslands45,
    .metatiles = gMetatiles_SeviiIslands45,
    .metatileAttributes = gMetatileAttributes_SeviiIslands45,
    .callback = NULL,
};

const struct Tileset gTileset_SeviiIslands67 =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SeviiIslands67,
    .palettes = gTilesetPalettes_SeviiIslands67,
    .metatiles = gMetatiles_SeviiIslands67,
    .metatileAttributes = gMetatileAttributes_SeviiIslands67,
    .callback = NULL,
};

const struct Tileset gTileset_TrainerTower =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_TrainerTower,
    .palettes = gTilesetPalettes_TrainerTower,
    .metatiles = gMetatiles_TrainerTower,
    .metatileAttributes = gMetatileAttributes_TrainerTower,
    .callback = NULL,
};

const struct Tileset gTileset_IslandHarbor_Frlg =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_IslandHarbor_Frlg,
    .palettes = gTilesetPalettes_IslandHarbor_Frlg,
    .metatiles = gMetatiles_IslandHarbor_Frlg,
    .metatileAttributes = gMetatileAttributes_IslandHarbor_Frlg,
    .callback = NULL,
};

const struct Tileset gTileset_PokemonLeague =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PokemonLeague,
    .palettes = gTilesetPalettes_PokemonLeague,
    .metatiles = gMetatiles_PokemonLeague,
    .metatileAttributes = gMetatileAttributes_PokemonLeague,
    .callback = NULL,
};

const struct Tileset gTileset_HallOfFame =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_HallOfFame,
    .palettes = gTilesetPalettes_HallOfFame,
    .metatiles = gMetatiles_HallOfFame,
    .metatileAttributes = gMetatileAttributes_HallOfFame,
    .callback = NULL,
};

#endif // IS_FRLG

const struct Tileset gTileset_DrescoCity =
{
    .isCompressed = FALSE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_DrescoCity,
    .palettes = gTilesetPalettes_DrescoCity,
    .metatiles = gMetatiles_DrescoCity,
    .metatileAttributes = gMetatileAttributes_DrescoCity,
    .callback = NULL,
};

const struct Tileset gTileset_DrescoCityBlocks =
{
    .isCompressed = FALSE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_DrescoCityBlocks,
    .palettes = gTilesetPalettes_DrescoCityBlocks,
    .metatiles = gMetatiles_DrescoCityBlocks,
    .metatileAttributes = gMetatileAttributes_DrescoCityBlocks,
    .callback = NULL,
};

#if !IS_FRLG // Kanto, for the jumps into another universe
const struct Tileset gTileset_BuildingFrlg =
{
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_Building_Frlg,
    .palettes = gTilesetPalettes_Building_Frlg,
    .metatiles = gMetatiles_Building_Frlg,
    .metatileAttributes = gMetatileAttributes_Building_Frlg,
    .callback = NULL,
};

const struct Tileset gTileset_General_Frlg =
{
    .isCompressed = TRUE,
    .isSecondary = FALSE,
    .tiles = gTilesetTiles_General_Frlg,
    .palettes = gTilesetPalettes_General_Frlg,
    .metatiles = gMetatiles_General_Frlg,
    .metatileAttributes = gMetatileAttributes_General_Frlg,
    .callback = InitTilesetAnim_General_Frlg,
};

const struct Tileset gTileset_SaffronCity =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_SaffronCity,
    .palettes = gTilesetPalettes_SaffronCity,
    .metatiles = gMetatiles_SaffronCity,
    .metatileAttributes = gMetatileAttributes_SaffronCity,
    .callback = NULL,
};

const struct Tileset gTileset_PokemonCenterFrlg =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_PokemonCenter_Frlg,
    .palettes = gTilesetPalettes_PokemonCenter_Frlg,
    .metatiles = gMetatiles_PokemonCenter_Frlg,
    .metatileAttributes = gMetatileAttributes_PokemonCenter_Frlg,
    .callback = NULL,
};

const struct Tileset gTileset_SilphCo =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_Condominiums,
    .palettes = gTilesetPalettes_Condominiums,
    .metatiles = gMetatiles_SilphCo,
    .metatileAttributes = gMetatileAttributes_SilphCo,
    .callback = InitTilesetAnim_SilphCo,
};

#endif
