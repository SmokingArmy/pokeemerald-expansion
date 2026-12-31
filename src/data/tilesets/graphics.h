const u32 gTilesetTiles_SecretBase[] = INCGFX_U32("data/tilesets/primary/secret_base/tiles.png", ".4bpp");

const u16 gTilesetPalettes_SecretBase[][16] =
{
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/secret_base/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SecretBaseRedCave[] = INCGFX_U32("data/tilesets/secondary/secret_base/red_cave/tiles.png", ".4bpp", "-num_tiles 83 -Wnum_tiles");
const u16 gTilesetPalettes_SecretBaseRedCave[][16] =
{
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/red_cave/palettes/15.pal", ".gbapal"),
};


#if !IS_FRLG

// Bellin replacement



// Evermere permanent tilesets
const u32 gTilesetTiles_TidehavenHarbor[] = INCGFX_U32("data/tilesets/primary/tidehaven_harbor/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_TidehavenHarbor[][16] =
{
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tidehaven_harbor/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EvermereCoast[] = INCGFX_U32("data/tilesets/secondary/evermere_coast/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EvermereCoast[][16] =
{
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_coast/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BellinHarvest[] = INCGFX_U32("data/tilesets/primary/bellin_harvest/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BellinHarvest[][16] =
{
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bellin_harvest/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BellinHarvestB[] = INCGFX_U32("data/tilesets/secondary/bellin_harvest_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BellinHarvestB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bellin_harvest_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EvermereAutumn[] = INCGFX_U32("data/tilesets/primary/evermere_autumn/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EvermereAutumn[][16] =
{
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_autumn/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_GlimmerCave[] = INCGFX_U32("data/tilesets/primary/glimmer_cave/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_GlimmerCave[][16] =
{
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/glimmer_cave/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_TideGym[] = INCGFX_U32("data/tilesets/primary/tide_gym/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_TideGym[][16] =
{
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/tide_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_TideGymB[] = INCGFX_U32("data/tilesets/secondary/tide_gym_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_TideGymB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tide_gym_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SignalPlatform[] = INCGFX_U32("data/tilesets/secondary/signal_platform/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_SignalPlatform[][16] =
{
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/signal_platform/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_RiverRoad[] = INCGFX_U32("data/tilesets/secondary/river_road/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_RiverRoad[][16] =
{
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/river_road/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_WillowmereFields[] = INCGFX_U32("data/tilesets/primary/willowmere_fields/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_WillowmereFields[][16] =
{
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/willowmere_fields/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_WillowmereVillage[] = INCGFX_U32("data/tilesets/secondary/willowmere_village/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_WillowmereVillage[][16] =
{
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/willowmere_village/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BloomGym[] = INCGFX_U32("data/tilesets/primary/bloom_gym/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BloomGym[][16] =
{
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/bloom_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BloomGymB[] = INCGFX_U32("data/tilesets/secondary/bloom_gym_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BloomGymB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bloom_gym_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MountainRoad[] = INCGFX_U32("data/tilesets/primary/mountain_road/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_MountainRoad[][16] =
{
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mountain_road/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MountainRoadB[] = INCGFX_U32("data/tilesets/secondary/mountain_road_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_MountainRoadB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mountain_road_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CrystalCavern[] = INCGFX_U32("data/tilesets/primary/crystal_cavern/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_CrystalCavern[][16] =
{
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/crystal_cavern/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CrystalCavernB[] = INCGFX_U32("data/tilesets/secondary/crystal_cavern_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_CrystalCavernB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/crystal_cavern_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Emberline[] = INCGFX_U32("data/tilesets/primary/emberline/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_Emberline[][16] =
{
    INCGFX_U16("data/tilesets/primary/emberline/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EmberlineB[] = INCGFX_U32("data/tilesets/secondary/emberline_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EmberlineB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EmberGym[] = INCGFX_U32("data/tilesets/primary/ember_gym/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EmberGym[][16] =
{
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EmberGymB[] = INCGFX_U32("data/tilesets/secondary/ember_gym_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EmberGymB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_gym_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EmberlineTunnel[] = INCGFX_U32("data/tilesets/primary/emberline_tunnel/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EmberlineTunnel[][16] =
{
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_tunnel/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EmberlineTunnelB[] = INCGFX_U32("data/tilesets/secondary/emberline_tunnel_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EmberlineTunnelB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_tunnel_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EmberlineOldLab[] = INCGFX_U32("data/tilesets/primary/emberline_old_lab/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EmberlineOldLab[][16] =
{
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/emberline_old_lab/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EmberlineOldLabB[] = INCGFX_U32("data/tilesets/secondary/emberline_old_lab_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EmberlineOldLabB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/emberline_old_lab_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Meridian[] = INCGFX_U32("data/tilesets/primary/meridian/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_Meridian[][16] =
{
    INCGFX_U16("data/tilesets/primary/meridian/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MeridianB[] = INCGFX_U32("data/tilesets/secondary/meridian_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_MeridianB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MeridianMuseum[] = INCGFX_U32("data/tilesets/primary/meridian_museum/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_MeridianMuseum[][16] =
{
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/meridian_museum/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MeridianMuseumB[] = INCGFX_U32("data/tilesets/secondary/meridian_museum_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_MeridianMuseumB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meridian_museum_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_StarGym[] = INCGFX_U32("data/tilesets/primary/star_gym/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_StarGym[][16] =
{
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/star_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_StarGymB[] = INCGFX_U32("data/tilesets/secondary/star_gym_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_StarGymB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/star_gym_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Thalassa[] = INCGFX_U32("data/tilesets/primary/thalassa/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_Thalassa[][16] =
{
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_ThalassaB[] = INCGFX_U32("data/tilesets/secondary/thalassa_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_ThalassaB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_ThalassaDeck[] = INCGFX_U32("data/tilesets/primary/thalassa_deck/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_ThalassaDeck[][16] =
{
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_deck/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_ThalassaDeckB[] = INCGFX_U32("data/tilesets/secondary/thalassa_deck_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_ThalassaDeckB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_deck_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_ThalassaHall[] = INCGFX_U32("data/tilesets/primary/thalassa_hall/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_ThalassaHall[][16] =
{
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/thalassa_hall/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_ThalassaHallB[] = INCGFX_U32("data/tilesets/secondary/thalassa_hall_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_ThalassaHallB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/thalassa_hall_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueTown[] = INCGFX_U32("data/tilesets/primary/blue_town/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueTown[][16] =
{
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_town/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueTownB[] = INCGFX_U32("data/tilesets/secondary/blue_town_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueTownB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_town_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueCenter[] = INCGFX_U32("data/tilesets/primary/blue_center/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueCenter[][16] =
{
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_center/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueCenterB[] = INCGFX_U32("data/tilesets/secondary/blue_center_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueCenterB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_center_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueOldMan[] = INCGFX_U32("data/tilesets/primary/blue_old_man/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueOldMan[][16] =
{
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_old_man/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueOldManB[] = INCGFX_U32("data/tilesets/secondary/blue_old_man_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueOldManB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_old_man_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueRater[] = INCGFX_U32("data/tilesets/primary/blue_rater/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueRater[][16] =
{
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_rater/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueRaterB[] = INCGFX_U32("data/tilesets/secondary/blue_rater_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueRaterB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_rater_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueTower1F[] = INCGFX_U32("data/tilesets/primary/blue_tower1_f/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueTower1F[][16] =
{
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower1_f/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueTower1FB[] = INCGFX_U32("data/tilesets/secondary/blue_tower1_f_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueTower1FB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower1_f_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueTower2F[] = INCGFX_U32("data/tilesets/primary/blue_tower2_f/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueTower2F[][16] =
{
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower2_f/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueTower2FB[] = INCGFX_U32("data/tilesets/secondary/blue_tower2_f_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueTower2FB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower2_f_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueTower3F[] = INCGFX_U32("data/tilesets/primary/blue_tower3_f/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueTower3F[][16] =
{
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower3_f/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueTower3FB[] = INCGFX_U32("data/tilesets/secondary/blue_tower3_f_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueTower3FB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower3_f_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueTowerTop[] = INCGFX_U32("data/tilesets/primary/blue_tower_top/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueTowerTop[][16] =
{
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/blue_tower_top/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BlueTowerTopB[] = INCGFX_U32("data/tilesets/secondary/blue_tower_top_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_BlueTowerTopB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/blue_tower_top_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SkybreakEdge[] = INCGFX_U32("data/tilesets/primary/skybreak_edge/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_SkybreakEdge[][16] =
{
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_edge/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SkybreakEdgeB[] = INCGFX_U32("data/tilesets/secondary/skybreak_edge_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_SkybreakEdgeB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_edge_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SkybreakIsles[] = INCGFX_U32("data/tilesets/primary/skybreak_isles/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_SkybreakIsles[][16] =
{
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/skybreak_isles/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SkybreakIslesB[] = INCGFX_U32("data/tilesets/secondary/skybreak_isles_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_SkybreakIslesB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/skybreak_isles_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SilverLake[] = INCGFX_U32("data/tilesets/primary/silver_lake/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_SilverLake[][16] =
{
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_lake/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SilverLakeB[] = INCGFX_U32("data/tilesets/secondary/silver_lake_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_SilverLakeB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_lake_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SilverCenter[] = INCGFX_U32("data/tilesets/primary/silver_center/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_SilverCenter[][16] =
{
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_center/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SilverCenterB[] = INCGFX_U32("data/tilesets/secondary/silver_center_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_SilverCenterB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_center_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SilverHut[] = INCGFX_U32("data/tilesets/primary/silver_hut/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_SilverHut[][16] =
{
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/silver_hut/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SilverHutB[] = INCGFX_U32("data/tilesets/secondary/silver_hut_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_SilverHutB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/silver_hut_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MirrorPlain[] = INCGFX_U32("data/tilesets/primary/mirror_plain/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_MirrorPlain[][16] =
{
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_plain/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MirrorPlainB[] = INCGFX_U32("data/tilesets/secondary/mirror_plain_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_MirrorPlainB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_plain_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MirrorStation[] = INCGFX_U32("data/tilesets/primary/mirror_station/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_MirrorStation[][16] =
{
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/mirror_station/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MirrorStationB[] = INCGFX_U32("data/tilesets/secondary/mirror_station_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_MirrorStationB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirror_station_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Windward[] = INCGFX_U32("data/tilesets/primary/windward/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_Windward[][16] =
{
    INCGFX_U16("data/tilesets/primary/windward/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/windward/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_WindwardB[] = INCGFX_U32("data/tilesets/secondary/windward_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_WindwardB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/windward_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Aerie[] = INCGFX_U32("data/tilesets/primary/aerie/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_Aerie[][16] =
{
    INCGFX_U16("data/tilesets/primary/aerie/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_AerieB[] = INCGFX_U32("data/tilesets/secondary/aerie_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_AerieB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_AeriePeak[] = INCGFX_U32("data/tilesets/primary/aerie_peak/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_AeriePeak[][16] =
{
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_peak/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_AeriePeakB[] = INCGFX_U32("data/tilesets/secondary/aerie_peak_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_AeriePeakB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_peak_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_AerieGym[] = INCGFX_U32("data/tilesets/primary/aerie_gym/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_AerieGym[][16] =
{
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/aerie_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_AerieGymB[] = INCGFX_U32("data/tilesets/secondary/aerie_gym_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_AerieGymB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/aerie_gym_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EvermereOutdoors[] = INCGFX_U32("data/tilesets/primary/evermere_outdoors/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EvermereOutdoors[][16] =
{
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_outdoors/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DrescoCity[] = INCGFX_U32("data/tilesets/primary/dresco_city/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_DrescoCity[][16] =
{
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_city/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DrescoCityBlocks[] = INCGFX_U32("data/tilesets/secondary/dresco_city_blocks/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_DrescoCityBlocks[][16] =
{
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_city_blocks/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DrescoHideout[] = INCGFX_U32("data/tilesets/primary/dresco_hideout/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_DrescoHideout[][16] =
{
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hideout/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DrescoHideoutLab[] = INCGFX_U32("data/tilesets/secondary/dresco_hideout_lab/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_DrescoHideoutLab[][16] =
{
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hideout_lab/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_GalaxyRoute[] = INCGFX_U32("data/tilesets/primary/galaxy_route/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_GalaxyRoute[][16] =
{
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/galaxy_route/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_GalaxyRouteSky[] = INCGFX_U32("data/tilesets/secondary/galaxy_route_sky/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_GalaxyRouteSky[][16] =
{
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/galaxy_route_sky/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NebulaneBase[] = INCGFX_U32("data/tilesets/primary/nebulane_base/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NebulaneBase[][16] =
{
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_base/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NebulaneBaseTown[] = INCGFX_U32("data/tilesets/secondary/nebulane_base_town/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NebulaneBaseTown[][16] =
{
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_base_town/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CorruptedWorld[] = INCGFX_U32("data/tilesets/primary/corrupted_world/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_CorruptedWorld[][16] =
{
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/corrupted_world/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CorruptedWorldSky[] = INCGFX_U32("data/tilesets/secondary/corrupted_world_sky/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_CorruptedWorldSky[][16] =
{
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/corrupted_world_sky/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NebulaneHQ[] = INCGFX_U32("data/tilesets/primary/nebulane_hq/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NebulaneHQ[][16] =
{
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_hq/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NebulaneHQLab[] = INCGFX_U32("data/tilesets/secondary/nebulane_hq_lab/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NebulaneHQLab[][16] =
{
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_hq_lab/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NebulaneLaunchPad[] = INCGFX_U32("data/tilesets/primary/nebulane_launch_pad/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NebulaneLaunchPad[][16] =
{
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/nebulane_launch_pad/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NebulaneLaunchPadShip[] = INCGFX_U32("data/tilesets/secondary/nebulane_launch_pad_ship/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NebulaneLaunchPadShip[][16] =
{
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/nebulane_launch_pad_ship/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_VerdantExpanse[] = INCGFX_U32("data/tilesets/primary/verdant_expanse/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_VerdantExpanse[][16] =
{
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/verdant_expanse/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_VerdantExpanseFlora[] = INCGFX_U32("data/tilesets/secondary/verdant_expanse_flora/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_VerdantExpanseFlora[][16] =
{
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/verdant_expanse_flora/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NeonCity[] = INCGFX_U32("data/tilesets/primary/neon_city/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NeonCity[][16] =
{
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NeonCityLights[] = INCGFX_U32("data/tilesets/secondary/neon_city_lights/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NeonCityLights[][16] =
{
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_lights/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NeonCityPort[] = INCGFX_U32("data/tilesets/primary/neon_city_port/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NeonCityPort[][16] =
{
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_city_port/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NeonCityPortShip[] = INCGFX_U32("data/tilesets/secondary/neon_city_port_ship/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NeonCityPortShip[][16] =
{
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_city_port_ship/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DrescoHangar[] = INCGFX_U32("data/tilesets/primary/dresco_hangar/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_DrescoHangar[][16] =
{
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_hangar/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DrescoHangarShip[] = INCGFX_U32("data/tilesets/secondary/dresco_hangar_ship/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_DrescoHangarShip[][16] =
{
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_hangar_ship/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_RiftPocket[] = INCGFX_U32("data/tilesets/primary/rift_pocket/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_RiftPocket[][16] =
{
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/rift_pocket/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_RiftPocketB[] = INCGFX_U32("data/tilesets/secondary/rift_pocket_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_RiftPocketB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rift_pocket_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DrescoGym[] = INCGFX_U32("data/tilesets/primary/dresco_gym/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_DrescoGym[][16] =
{
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DrescoGymB[] = INCGFX_U32("data/tilesets/secondary/dresco_gym_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_DrescoGymB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gym_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NeonRooms[] = INCGFX_U32("data/tilesets/primary/neon_rooms/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NeonRooms[][16] =
{
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_rooms/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NeonRoomsB[] = INCGFX_U32("data/tilesets/secondary/neon_rooms_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NeonRoomsB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_rooms_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DrescoGate[] = INCGFX_U32("data/tilesets/primary/dresco_gate/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_DrescoGate[][16] =
{
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/dresco_gate/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DrescoGateB[] = INCGFX_U32("data/tilesets/secondary/dresco_gate_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_DrescoGateB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dresco_gate_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NeonGym[] = INCGFX_U32("data/tilesets/primary/neon_gym/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NeonGym[][16] =
{
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NeonGymB[] = INCGFX_U32("data/tilesets/secondary/neon_gym_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NeonGymB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_gym_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NeonArena[] = INCGFX_U32("data/tilesets/primary/neon_arena/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NeonArena[][16] =
{
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/neon_arena/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NeonArenaB[] = INCGFX_U32("data/tilesets/secondary/neon_arena_b/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_NeonArenaB[][16] =
{
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/neon_arena_b/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EvermereTown[] = INCGFX_U32("data/tilesets/secondary/evermere_town/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EvermereTown[][16] =
{
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_town/palettes/15.pal", ".gbapal"),
};
const u32 gTilesetTiles_EvermereVillage[] = INCGFX_U32("data/tilesets/secondary/evermere_village/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EvermereVillage[][16] =
{
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_village/palettes/15.pal", ".gbapal"),
};
const u32 gTilesetTiles_EvermereRoute[] = INCGFX_U32("data/tilesets/secondary/evermere_route/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EvermereRoute[][16] =
{
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_route/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EvermereInterior[] = INCGFX_U32("data/tilesets/primary/evermere_interior/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EvermereInterior[][16] =
{
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EvermereBedroomMale[] = INCGFX_U32("data/tilesets/secondary/evermere_bedroom_male/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EvermereBedroomMale[][16] =
{
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_male/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EvermereInteriorFemale[] = INCGFX_U32("data/tilesets/primary/evermere_interior_female/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EvermereInteriorFemale[][16] =
{
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/evermere_interior_female/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EvermereBedroomFemale[] = INCGFX_U32("data/tilesets/secondary/evermere_bedroom_female/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EvermereBedroomFemale[][16] =
{
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_bedroom_female/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EvermereHouse[] = INCGFX_U32("data/tilesets/secondary/evermere_house/tiles.png", ".4bpp");
const u16 ALIGNED(4) gTilesetPalettes_EvermereHouse[][16] =
{
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/evermere_house/palettes/15.pal", ".gbapal"),
};


const u32 gTilesetTiles_MultiverseGeneral[] = INCGFX_U32("data/tilesets/primary/multiverse_general/tiles.png", ".4bpp.fastSmol");
const u16 gTilesetPalettes_MultiverseGeneral[][16] =
{
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/multiverse_general/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MultiverseGeneralCompanion[] = INCGFX_U32("data/tilesets/secondary/multiverse_general_companion/tiles.png", ".4bpp.fastSmol");
const u16 gTilesetPalettes_MultiverseGeneralCompanion[][16] =
{
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/multiverse_general_companion/palettes/15.pal", ".gbapal"),
};




const u32 gTilesetTiles_Petalburg[] = INCGFX_U32("data/tilesets/secondary/petalburg/tiles.png", ".4bpp.fastSmol", "-num_tiles 159 -Wnum_tiles");

const u16 gTilesetPalettes_Petalburg[][16] =
{
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Rustboro[] = INCGFX_U32("data/tilesets/secondary/rustboro/tiles.png", ".4bpp.fastSmol", "-num_tiles 498 -Wnum_tiles");

const u16 gTilesetPalettes_Rustboro[][16] =
{
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Dewford[] = INCGFX_U32("data/tilesets/secondary/dewford/tiles.png", ".4bpp.fastSmol", "-num_tiles 503 -Wnum_tiles");

const u16 gTilesetPalettes_Dewford[][16] =
{
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Slateport[] = INCGFX_U32("data/tilesets/secondary/slateport/tiles.png", ".4bpp.fastSmol", "-num_tiles 504 -Wnum_tiles");

const u16 gTilesetPalettes_Slateport[][16] =
{
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/slateport/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Mauville[] = INCGFX_U32("data/tilesets/secondary/mauville/tiles.png", ".4bpp.fastSmol", "-num_tiles 503 -Wnum_tiles");

const u16 gTilesetPalettes_Mauville[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Lavaridge[] = INCGFX_U32("data/tilesets/secondary/lavaridge/tiles.png", ".4bpp.fastSmol", "-num_tiles 450 -Wnum_tiles");

const u16 gTilesetPalettes_Lavaridge[][16] =
{
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Fallarbor[] = INCGFX_U32("data/tilesets/secondary/fallarbor/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_Fallarbor[][16] =
{
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fallarbor/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Fortree[] = INCGFX_U32("data/tilesets/secondary/fortree/tiles.png", ".4bpp.fastSmol", "-num_tiles 493 -Wnum_tiles");

const u16 gTilesetPalettes_Fortree[][16] =
{
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Lilycove[] = INCGFX_U32("data/tilesets/secondary/lilycove/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_Lilycove[][16] =
{
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Mossdeep[] = INCGFX_U32("data/tilesets/secondary/mossdeep/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_Mossdeep[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EverGrande[] = INCGFX_U32("data/tilesets/secondary/ever_grande/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_EverGrande[][16] =
{
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ever_grande/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Pacifidlog[] = INCGFX_U32("data/tilesets/secondary/pacifidlog/tiles.png", ".4bpp.fastSmol", "-num_tiles 504 -Wnum_tiles");

const u16 gTilesetPalettes_Pacifidlog[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pacifidlog/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Sootopolis[] = INCGFX_U32("data/tilesets/secondary/sootopolis/tiles.png", ".4bpp.fastSmol", "-num_tiles 328 -Wnum_tiles");

const u16 gTilesetPalettes_Sootopolis[][16] =
{
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BattleFrontierOutsideWest[] = INCGFX_U32("data/tilesets/secondary/battle_frontier_outside_west/tiles.png", ".4bpp.fastSmol", "-num_tiles 508 -Wnum_tiles");

const u16 gTilesetPalettes_BattleFrontierOutsideWest[][16] =
{
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_west/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BattleFrontierOutsideEast[] = INCGFX_U32("data/tilesets/secondary/battle_frontier_outside_east/tiles.png", ".4bpp.fastSmol", "-num_tiles 508 -Wnum_tiles");

const u16 gTilesetPalettes_BattleFrontierOutsideEast[][16] =
{
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_outside_east/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_InsideBuilding[] = INCGFX_U32("data/tilesets/primary/building/tiles.png", ".4bpp.smol", "-num_tiles 502 -Wnum_tiles");

const u16 gTilesetPalettes_InsideBuilding[][16] =
{
    INCGFX_U16("data/tilesets/primary/building/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/15.pal", ".gbapal"),
};

const u16 gTilesetPalettes_EmberBuilding[][16] =
{
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/ember_building/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Shop[] = INCGFX_U32("data/tilesets/secondary/shop/tiles.png", ".4bpp.fastSmol", "-num_tiles 502 -Wnum_tiles");

const u16 gTilesetPalettes_Shop[][16] =
{
    INCGFX_U16("data/tilesets/secondary/shop/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/shop/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PokemonCenter[] = INCGFX_U32("data/tilesets/secondary/pokemon_center/tiles.png", ".4bpp.fastSmol", "-num_tiles 478 -Wnum_tiles");

const u16 gTilesetPalettes_PokemonCenter[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Cave[] = INCGFX_U32("data/tilesets/secondary/cave/tiles.png", ".4bpp.fastSmol", "-num_tiles 425 -Wnum_tiles");

const u16 gTilesetPalettes_Cave[][16] =
{
    INCGFX_U16("data/tilesets/secondary/cave/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PokemonSchool[] = INCGFX_U32("data/tilesets/secondary/pokemon_school/tiles.png", ".4bpp.fastSmol", "-num_tiles 278 -Wnum_tiles");

const u16 gTilesetPalettes_PokemonSchool[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_school/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PokemonFanClub[] = INCGFX_U32("data/tilesets/secondary/pokemon_fan_club/tiles.png", ".4bpp.fastSmol", "-num_tiles 319 -Wnum_tiles");

const u16 gTilesetPalettes_PokemonFanClub[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_fan_club/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Unused1[] = INCGFX_U32("data/tilesets/secondary/unused_1/tiles.png", ".4bpp.fastSmol", "-num_tiles 17 -Wnum_tiles");

const u16 gTilesetPalettes_Unused1[][16] =
{
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_1/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MeteorFalls[] = INCGFX_U32("data/tilesets/secondary/meteor_falls/tiles.png", ".4bpp.fastSmol", "-num_tiles 460 -Wnum_tiles");

const u16 gTilesetPalettes_MeteorFalls[][16] =
{
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/meteor_falls/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_OceanicMuseum[] = INCGFX_U32("data/tilesets/secondary/oceanic_museum/tiles.png", ".4bpp.fastSmol", "-num_tiles 319 -Wnum_tiles");

const u16 gTilesetPalettes_OceanicMuseum[][16] =
{
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/oceanic_museum/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CableClub[] = INCGFX_U32("data/tilesets/secondary/cable_club/tiles.png", ".4bpp");
const u32 gTilesetTiles_UnknownCableClub[] = INCGFX_U32("data/tilesets/secondary/cable_club/unknown_tiles.png", ".4bpp", "-num_tiles 120 -Wnum_tiles");

const u16 gTilesetPalettes_CableClub[][16] =
{
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SeashoreHouse[] = INCGFX_U32("data/tilesets/secondary/seashore_house/tiles.png", ".4bpp.fastSmol", "-num_tiles 312 -Wnum_tiles");

const u16 gTilesetPalettes_SeashoreHouse[][16] =
{
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seashore_house/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PrettyPetalFlowerShop[] = INCGFX_U32("data/tilesets/secondary/pretty_petal_flower_shop/tiles.png", ".4bpp.fastSmol", "-num_tiles 345 -Wnum_tiles");

const u16 gTilesetPalettes_PrettyPetalFlowerShop[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pretty_petal_flower_shop/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PokemonDayCare[] = INCGFX_U32("data/tilesets/secondary/pokemon_day_care/tiles.png", ".4bpp.fastSmol", "-num_tiles 355 -Wnum_tiles");

const u16 gTilesetPalettes_PokemonDayCare[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_day_care/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Facility[] = INCGFX_U32("data/tilesets/secondary/facility/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_Facility[][16] =
{
    INCGFX_U16("data/tilesets/secondary/facility/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/facility/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BikeShop[] = INCGFX_U32("data/tilesets/secondary/bike_shop/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_BikeShop[][16] =
{
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_RusturfTunnel[] = INCGFX_U32("data/tilesets/secondary/rusturf_tunnel/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_RusturfTunnel[][16] =
{
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rusturf_tunnel/palettes/15.pal", ".gbapal"),
};

const u16 gTilesetPalettes_SecretBaseBrownCave[][16] =
{
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/brown_cave/palettes/15.pal", ".gbapal"),
};

const u16 gTilesetPalettes_SecretBaseTree[][16] =
{
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/tree/palettes/15.pal", ".gbapal"),
};

const u16 gTilesetPalettes_SecretBaseShrub[][16] =
{
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/shrub/palettes/15.pal", ".gbapal"),
};

const u16 gTilesetPalettes_SecretBaseBlueCave[][16] =
{
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/blue_cave/palettes/15.pal", ".gbapal"),
};

const u16 gTilesetPalettes_SecretBaseYellowCave[][16] =
{
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/secret_base/yellow_cave/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SecretBaseBrownCave[] = INCGFX_U32("data/tilesets/secondary/secret_base/brown_cave/tiles.png", ".4bpp", "-num_tiles 83 -Wnum_tiles");
const u32 gTilesetTiles_SecretBaseTree[] = INCGFX_U32("data/tilesets/secondary/secret_base/tree/tiles.png", ".4bpp", "-num_tiles 83 -Wnum_tiles");
const u32 gTilesetTiles_SecretBaseShrub[] = INCGFX_U32("data/tilesets/secondary/secret_base/shrub/tiles.png", ".4bpp", "-num_tiles 83 -Wnum_tiles");
const u32 gTilesetTiles_SecretBaseBlueCave[] = INCGFX_U32("data/tilesets/secondary/secret_base/blue_cave/tiles.png", ".4bpp", "-num_tiles 83 -Wnum_tiles");
const u32 gTilesetTiles_SecretBaseYellowCave[] = INCGFX_U32("data/tilesets/secondary/secret_base/yellow_cave/tiles.png", ".4bpp", "-num_tiles 83 -Wnum_tiles");

const u32 gTilesetTiles_InsideOfTruck[] = INCGFX_U32("data/tilesets/secondary/inside_of_truck/tiles.png", ".4bpp.fastSmol", "-num_tiles 62 -Wnum_tiles");

const u16 gTilesetPalettes_InsideOfTruck[][16] =
{
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_of_truck/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Contest[] = INCGFX_U32("data/tilesets/secondary/contest/tiles.png", ".4bpp.fastSmol", "-num_tiles 430 -Wnum_tiles");

const u16 gTilesetPalettes_Contest[][16] =
{
    INCGFX_U16("data/tilesets/secondary/contest/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/contest/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_LilycoveMuseum[] = INCGFX_U32("data/tilesets/secondary/lilycove_museum/tiles.png", ".4bpp.fastSmol", "-num_tiles 431 -Wnum_tiles");

const u16 gTilesetPalettes_LilycoveMuseum[][16] =
{
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lilycove_museum/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BrendansMaysHouse[] = INCGFX_U32("data/tilesets/secondary/brendans_mays_house/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_BrendansMaysHouse[][16] =
{
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/brendans_mays_house/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Lab[] = INCGFX_U32("data/tilesets/secondary/lab/tiles.png", ".4bpp.fastSmol", "-num_tiles 500 -Wnum_tiles");

const u16 gTilesetPalettes_Lab[][16] =
{
    INCGFX_U16("data/tilesets/secondary/lab/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Underwater[] = INCGFX_U32("data/tilesets/secondary/underwater/tiles.png", ".4bpp.fastSmol", "-num_tiles 500 -Wnum_tiles");

const u16 gTilesetPalettes_Underwater[][16] =
{
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underwater/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_GenericBuilding[] = INCGFX_U32("data/tilesets/secondary/generic_building/tiles.png", ".4bpp.fastSmol", "-num_tiles 509 -Wnum_tiles");

const u16 gTilesetPalettes_GenericBuilding[][16] =
{
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building/palettes/15.pal", ".gbapal"),
};

const u16 gTilesetPalettes_EmberGeneric[][16] =
{
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ember_generic/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MauvilleGameCorner[] = INCGFX_U32("data/tilesets/secondary/mauville_game_corner/tiles.png", ".4bpp.fastSmol", "-num_tiles 469 -Wnum_tiles");

const u16 gTilesetPalettes_MauvilleGameCorner[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_game_corner/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Unused2[] = INCGFX_U32("data/tilesets/secondary/unused_2/tiles.png", ".4bpp.fastSmol", "-num_tiles 150 -Wnum_tiles");

const u16 gTilesetPalettes_Unused2[][16] =
{
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_2/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_RustboroGym[] = INCGFX_U32("data/tilesets/secondary/rustboro_gym/tiles.png", ".4bpp.fastSmol", "-num_tiles 60 -Wnum_tiles");

const u16 gTilesetPalettes_RustboroGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rustboro_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DewfordGym[] = INCGFX_U32("data/tilesets/secondary/dewford_gym/tiles.png", ".4bpp.fastSmol", "-num_tiles 61 -Wnum_tiles");

const u16 gTilesetPalettes_DewfordGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/dewford_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MauvilleGym[] = INCGFX_U32("data/tilesets/secondary/mauville_gym/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_MauvilleGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mauville_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_LavaridgeGym[] = INCGFX_U32("data/tilesets/secondary/lavaridge_gym/tiles.png", ".4bpp.fastSmol", "-num_tiles 54 -Wnum_tiles");

const u16 gTilesetPalettes_LavaridgeGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavaridge_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PetalburgGym[] = INCGFX_U32("data/tilesets/secondary/petalburg_gym/tiles.png", ".4bpp.fastSmol", "-num_tiles 148 -Wnum_tiles");

const u16 gTilesetPalettes_PetalburgGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/petalburg_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_FortreeGym[] = INCGFX_U32("data/tilesets/secondary/fortree_gym/tiles.png", ".4bpp.fastSmol", "-num_tiles 61 -Wnum_tiles");

const u16 gTilesetPalettes_FortreeGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fortree_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MossdeepGym[] = INCGFX_U32("data/tilesets/secondary/mossdeep_gym/tiles.png", ".4bpp.fastSmol", "-num_tiles 82 -Wnum_tiles");

const u16 gTilesetPalettes_MossdeepGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SootopolisGym[] = INCGFX_U32("data/tilesets/secondary/sootopolis_gym/tiles.png", ".4bpp.fastSmol", "-num_tiles 484 -Wnum_tiles");

const u16 gTilesetPalettes_SootopolisGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sootopolis_gym/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_TrickHousePuzzle[] = INCGFX_U32("data/tilesets/secondary/trick_house_puzzle/tiles.png", ".4bpp.fastSmol", "-num_tiles 294 -Wnum_tiles");

const u16 gTilesetPalettes_TrickHousePuzzle[][16] =
{
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trick_house_puzzle/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_InsideShip[] = INCGFX_U32("data/tilesets/secondary/inside_ship/tiles.png", ".4bpp.fastSmol", "-num_tiles 342 -Wnum_tiles");

const u16 gTilesetPalettes_InsideShip[][16] =
{
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/inside_ship/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_EliteFour[] = INCGFX_U32("data/tilesets/secondary/elite_four/tiles.png", ".4bpp.fastSmol", "-num_tiles 505 -Wnum_tiles");

const u16 gTilesetPalettes_EliteFour[][16] =
{
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/elite_four/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BattleFrontier[] = INCGFX_U32("data/tilesets/secondary/battle_frontier/tiles.png", ".4bpp.fastSmol", "-num_tiles 310 -Wnum_tiles");

const u16 gTilesetPalettes_BattleFrontier[][16] =
{
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BattlePalace[] = INCGFX_U32("data/tilesets/secondary/battle_palace/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_BattlePalace[][16] =
{
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_palace/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BattleDome[] = INCGFX_U32("data/tilesets/secondary/battle_dome/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_BattleDome[][16] =
{
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_dome/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BattleFactory[] = INCGFX_U32("data/tilesets/secondary/battle_factory/tiles.png", ".4bpp.fastSmol", "-num_tiles 424 -Wnum_tiles");

const u16 gTilesetPalettes_BattleFactory[][16] =
{
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_factory/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BattlePike[] = INCGFX_U32("data/tilesets/secondary/battle_pike/tiles.png", ".4bpp.fastSmol", "-num_tiles 382 -Wnum_tiles");

const u16 gTilesetPalettes_BattlePike[][16] =
{
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pike/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BattleArena[] = INCGFX_U32("data/tilesets/secondary/battle_arena/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_BattleArena[][16] =
{
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_arena/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BattlePyramid[] = INCGFX_U32("data/tilesets/secondary/battle_pyramid/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_BattlePyramid[][16] =
{
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_pyramid/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MirageTower[] = INCGFX_U32("data/tilesets/secondary/mirage_tower/tiles.png", ".4bpp.fastSmol", "-num_tiles 420 -Wnum_tiles");

const u16 gTilesetPalettes_MirageTower[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mirage_tower/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MossdeepGameCorner[] = INCGFX_U32("data/tilesets/secondary/mossdeep_game_corner/tiles.png", ".4bpp.fastSmol", "-num_tiles 95 -Wnum_tiles");

const u16 gTilesetPalettes_MossdeepGameCorner[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mossdeep_game_corner/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_IslandHarbor[] = INCGFX_U32("data/tilesets/secondary/island_harbor/tiles.png", ".4bpp.fastSmol", "-num_tiles 503 -Wnum_tiles");

const u16 gTilesetPalettes_IslandHarbor[][16] =
{
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_TrainerHill[] = INCGFX_U32("data/tilesets/secondary/trainer_hill/tiles.png", ".4bpp.fastSmol", "-num_tiles 374 -Wnum_tiles");

const u16 gTilesetPalettes_TrainerHill[][16] =
{
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_hill/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NavelRock[] = INCGFX_U32("data/tilesets/secondary/navel_rock/tiles.png", ".4bpp.fastSmol", "-num_tiles 420 -Wnum_tiles");

const u16 gTilesetPalettes_NavelRock[][16] =
{
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BattleFrontierRankingHall[] = INCGFX_U32("data/tilesets/secondary/battle_frontier_ranking_hall/tiles.png", ".4bpp.fastSmol", "-num_tiles 136 -Wnum_tiles");

const u16 gTilesetPalettes_BattleFrontierRankingHall[][16] =
{
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_frontier_ranking_hall/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BattleTent[] = INCGFX_U32("data/tilesets/secondary/battle_tent/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_BattleTent[][16] =
{
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/battle_tent/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MysteryEventsHouse[] = INCGFX_U32("data/tilesets/secondary/mystery_events_house/tiles.png", ".4bpp.fastSmol", "-num_tiles 509 -Wnum_tiles");

const u16 gTilesetPalettes_MysteryEventsHouse[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mystery_events_house/palettes/15.pal", ".gbapal"),
};

const u16 gTilesetPalettes_UnionRoom[][16] =
{
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/union_room/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_UnionRoom[] = INCGFX_U32("data/tilesets/secondary/union_room/tiles.png", ".4bpp.fastSmol");

#else

const u32 gTilesetTiles_Building_Frlg[] = INCGFX_U32("data/tilesets/primary/building_frlg/tiles.png", ".4bpp.smol");

const u16 gTilesetPalettes_Building_Frlg[][16] =
{
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/15.pal", ".gbapal"),
};

const u16 gTilesetPalettes_GenericBuilding1[][16] =
{
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_1_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_GenericBuilding1[] = INCGFX_U32("data/tilesets/secondary/generic_building_1_frlg/tiles.png", ".4bpp.fastSmol");

const u32 gTilesetTiles_PalletTown[] = INCGFX_U32("data/tilesets/secondary/pallet_town_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_PalletTown[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pallet_town_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_ViridianCity[] = INCGFX_U32("data/tilesets/secondary/viridian_city_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_ViridianCity[][16] =
{
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_city_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PewterCity[] = INCGFX_U32("data/tilesets/secondary/pewter_city_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_PewterCity[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_city_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CeruleanCity[] = INCGFX_U32("data/tilesets/secondary/cerulean_city_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_CeruleanCity[][16] =
{
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_city_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_LavenderTown[] = INCGFX_U32("data/tilesets/secondary/lavender_town_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_LavenderTown[][16] =
{
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lavender_town_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_VermilionCity[] = INCGFX_U32("data/tilesets/secondary/vermilion_city_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_VermilionCity[][16] =
{
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_city_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CeladonCity[] = INCGFX_U32("data/tilesets/secondary/celadon_city_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_CeladonCity[][16] =
{
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_city_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_FuchsiaCity[] = INCGFX_U32("data/tilesets/secondary/fuchsia_city_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_FuchsiaCity[][16] =
{
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_city_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CinnabarIsland[] = INCGFX_U32("data/tilesets/secondary/cinnabar_island_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_CinnabarIsland[][16] =
{
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_island_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_IndigoPlateau[] = INCGFX_U32("data/tilesets/secondary/indigo_plateau_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_IndigoPlateau[][16] =
{
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/indigo_plateau_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SaffronCity[] = INCGFX_U32("data/tilesets/secondary/saffron_city_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_SaffronCity[][16] =
{
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Building[] = INCGFX_U32("data/tilesets/primary/building/tiles.png", ".4bpp.smol", "-num_tiles 502 -Wnum_tiles");

const u16 gTilesetPalettes_Building[][16] =
{
    INCGFX_U16("data/tilesets/primary/building/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Mart[] = INCGFX_U32("data/tilesets/secondary/mart_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_Mart[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mart_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PokemonCenter_Frlg[] = INCGFX_U32("data/tilesets/secondary/pokemon_center_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_PokemonCenter_Frlg[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Cave_Frlg[] = INCGFX_U32("data/tilesets/secondary/cave_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_Cave_Frlg[][16] =
{
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cave_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Museum[] = INCGFX_U32("data/tilesets/secondary/museum_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_Museum[][16] =
{
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/museum_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CableClub_Frlg[] = INCGFX_U32("data/tilesets/secondary/cable_club_frlg/tiles.png", ".4bpp");

const u16 gTilesetPalettes_CableClub_Frlg[][16] =
{
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cable_club_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BikeShop_Frlg[] = INCGFX_U32("data/tilesets/secondary/bike_shop_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_BikeShop_Frlg[][16] =
{
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/bike_shop_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_Lab_Frlg[] = INCGFX_U32("data/tilesets/secondary/lab_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_Lab_Frlg[][16] =
{
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/lab_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_HoennBuilding[] = INCGFX_U32("data/tilesets/secondary/hoenn_building_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_HoennBuilding[][16] =
{
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hoenn_building_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_GameCorner[] = INCGFX_U32("data/tilesets/secondary/game_corner_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_GameCorner[][16] =
{
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/game_corner_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PewterGym[] = INCGFX_U32("data/tilesets/secondary/pewter_gym_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_PewterGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pewter_gym_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CeruleanGym[] = INCGFX_U32("data/tilesets/secondary/cerulean_gym_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_CeruleanGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_gym_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_VermilionGym[] = INCGFX_U32("data/tilesets/secondary/vermilion_gym_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_VermilionGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/vermilion_gym_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CeladonGym[] = INCGFX_U32("data/tilesets/secondary/celadon_gym_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_CeladonGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/celadon_gym_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_FuchsiaGym[] = INCGFX_U32("data/tilesets/secondary/fuchsia_gym_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_FuchsiaGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fuchsia_gym_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SaffronGym[] = INCGFX_U32("data/tilesets/secondary/saffron_gym_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_SaffronGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_gym_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CinnabarGym[] = INCGFX_U32("data/tilesets/secondary/cinnabar_gym_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_CinnabarGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cinnabar_gym_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_ViridianGym[] = INCGFX_U32("data/tilesets/secondary/viridian_gym_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_ViridianGym[][16] =
{
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_gym_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SSAnne[] = INCGFX_U32("data/tilesets/secondary/ss_anne_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_SSAnne[][16] =
{
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/ss_anne_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_ViridianForest[] = INCGFX_U32("data/tilesets/secondary/viridian_forest_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_ViridianForest[][16] =
{
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/viridian_forest_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_UnusedGatehouse1[] = INCGFX_U32("data/tilesets/secondary/unused_gatehouse_1_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_UnusedGatehouse1[][16] =
{
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_1_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_RockTunnel[] = INCGFX_U32("data/tilesets/secondary/rock_tunnel_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_RockTunnel[][16] =
{
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/rock_tunnel_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DiglettsCave[] = INCGFX_U32("data/tilesets/secondary/digletts_cave_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_DiglettsCave[][16] =
{
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/digletts_cave_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SeafoamIslands[] = INCGFX_U32("data/tilesets/secondary/seafoam_islands_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_SeafoamIslands[][16] =
{
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/seafoam_islands_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_UnusedGatehouse2[] = INCGFX_U32("data/tilesets/secondary/unused_gatehouse_2_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_UnusedGatehouse2[][16] =
{
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/unused_gatehouse_2_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_CeruleanCave[] = INCGFX_U32("data/tilesets/secondary/cerulean_cave_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_CeruleanCave[][16] =
{
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/cerulean_cave_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_GenericBuilding2[] = INCGFX_U32("data/tilesets/secondary/generic_building_2_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_GenericBuilding2[][16] =
{
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/generic_building_2_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PowerPlant[] = INCGFX_U32("data/tilesets/secondary/power_plant_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_PowerPlant[][16] =
{
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/power_plant_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SeaCottage[] = INCGFX_U32("data/tilesets/secondary/sea_cottage_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_SeaCottage[][16] =
{
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sea_cottage_frlg/palettes/15.pal", ".gbapal"),
};

// Shared by SilphCo
const u32 gTilesetTiles_Condominiums[] = INCGFX_U32("data/tilesets/secondary/condominiums_frlg/tiles.png", ".4bpp.fastSmol");

// Shared by SilphCo
const u16 gTilesetPalettes_Condominiums[][16] =
{
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_UndergroundPath[] = INCGFX_U32("data/tilesets/secondary/underground_path_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_UndergroundPath[][16] =
{
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/underground_path_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PokemonTower[] = INCGFX_U32("data/tilesets/secondary/pokemon_tower_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_PokemonTower[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_tower_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SafariZoneBuilding[] = INCGFX_U32("data/tilesets/secondary/safari_zone_building_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_SafariZoneBuilding[][16] =
{
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/safari_zone_building_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PokemonMansion[] = INCGFX_U32("data/tilesets/secondary/pokemon_mansion_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_PokemonMansion[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_mansion_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_RestaurantHotel[] = INCGFX_U32("data/tilesets/secondary/restaurant_hotel_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_RestaurantHotel[][16] =
{
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/restaurant_hotel_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_School[] = INCGFX_U32("data/tilesets/secondary/school_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_School[][16] =
{
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/school_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_FanClubDaycare[] = INCGFX_U32("data/tilesets/secondary/fan_club_daycare_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_FanClubDaycare[][16] =
{
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/fan_club_daycare_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BurgledHouse[] = INCGFX_U32("data/tilesets/secondary/burgled_house_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_BurgledHouse[][16] =
{
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/burgled_house_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_MtEmber[] = INCGFX_U32("data/tilesets/secondary/mt_ember_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_MtEmber[][16] =
{
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/mt_ember_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_BerryForest[] = INCGFX_U32("data/tilesets/secondary/berry_forest_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_BerryForest[][16] =
{
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/berry_forest_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_NavelRock_Frlg[] = INCGFX_U32("data/tilesets/secondary/navel_rock_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_NavelRock_Frlg[][16] =
{
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/navel_rock_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_TanobyRuins[] = INCGFX_U32("data/tilesets/secondary/tanoby_ruins_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_TanobyRuins[][16] =
{
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/tanoby_ruins_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SeviiIslands123[] = INCGFX_U32("data/tilesets/secondary/sevii_islands_123_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_SeviiIslands123[][16] =
{
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_123_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SeviiIslands45[] = INCGFX_U32("data/tilesets/secondary/sevii_islands_45_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_SeviiIslands45[][16] =
{
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_45_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_SeviiIslands67[] = INCGFX_U32("data/tilesets/secondary/sevii_islands_67_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_SeviiIslands67[][16] =
{
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/sevii_islands_67_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_TrainerTower[] = INCGFX_U32("data/tilesets/secondary/trainer_tower_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_TrainerTower[][16] =
{
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/trainer_tower_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_IslandHarbor_Frlg[] = INCGFX_U32("data/tilesets/secondary/island_harbor_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_IslandHarbor_Frlg[][16] =
{
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/island_harbor_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_PokemonLeague[] = INCGFX_U32("data/tilesets/secondary/pokemon_league_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_PokemonLeague[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_league_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_HallOfFame[] = INCGFX_U32("data/tilesets/secondary/hall_of_fame_frlg/tiles.png", ".4bpp.fastSmol");

const u16 gTilesetPalettes_HallOfFame[][16] =
{
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/hall_of_fame_frlg/palettes/15.pal", ".gbapal"),
};

const u16 gTilesetPalettes_DepartmentStore[][16] =
{
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/department_store_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_DepartmentStore[] = INCGFX_U32("data/tilesets/secondary/department_store_frlg/tiles.png", ".4bpp.fastSmol");

const u16 ALIGNED(4) gTilesetPalettes_General_Frlg[][16] =
{
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/15.pal", ".gbapal"),
};

const u32 gTilesetTiles_General_Frlg[] = INCGFX_U32("data/tilesets/primary/general_frlg/tiles.png", ".4bpp.smol");

#endif // IS_FRLG

#if !IS_FRLG // Kanto, for the jumps into another universe
const u32 gTilesetTiles_Building_Frlg[] = INCGFX_U32("data/tilesets/primary/building_frlg/tiles.png", ".4bpp.smol");
const u16 gTilesetPalettes_Building_Frlg[][16] =
{
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/building_frlg/palettes/15.pal", ".gbapal"),
};
const u32 gTilesetTiles_General_Frlg[] = INCGFX_U32("data/tilesets/primary/general_frlg/tiles.png", ".4bpp.smol");
const u16 ALIGNED(4) gTilesetPalettes_General_Frlg[][16] =
{
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/primary/general_frlg/palettes/15.pal", ".gbapal"),
};
const u32 gTilesetTiles_SaffronCity[] = INCGFX_U32("data/tilesets/secondary/saffron_city_frlg/tiles.png", ".4bpp.fastSmol");
const u16 gTilesetPalettes_SaffronCity[][16] =
{
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/saffron_city_frlg/palettes/15.pal", ".gbapal"),
};
const u32 gTilesetTiles_PokemonCenter_Frlg[] = INCGFX_U32("data/tilesets/secondary/pokemon_center_frlg/tiles.png", ".4bpp.fastSmol");
const u16 gTilesetPalettes_PokemonCenter_Frlg[][16] =
{
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/pokemon_center_frlg/palettes/15.pal", ".gbapal"),
};
const u32 gTilesetTiles_Condominiums[] = INCGFX_U32("data/tilesets/secondary/condominiums_frlg/tiles.png", ".4bpp.fastSmol");
const u16 gTilesetPalettes_Condominiums[][16] =
{
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/00.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/01.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/02.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/03.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/04.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/05.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/06.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/07.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/08.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/09.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/10.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/11.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/12.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/13.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/14.pal", ".gbapal"),
    INCGFX_U16("data/tilesets/secondary/condominiums_frlg/palettes/15.pal", ".gbapal"),
};
#endif
