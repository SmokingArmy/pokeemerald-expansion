// The Nexus ship: leave the planet, steer through the warp tunnel, then fly up to the next world and land.
#include "global.h"
#include "bg.h"
#include "decompress.h"
#include "event_data.h"
#include "field_weather.h"
#include "gpu_regs.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "overworld.h"
#include "palette.h"
#include "random.h"
#include "scanline_effect.h"
#include "script.h"
#include "ship_flight.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "international_string_util.h"
#include "task.h"
#include "text.h"
#include "trig.h"
#include "window.h"
#include "constants/map_groups.h"
#include "constants/rgb.h"
#include "constants/songs.h"

#define TAG_SHIP      0x5300
#define TAG_FIRE      0x5301
#define TAG_ORB       0x5302
#define TAG_SPARK     0x5303
#define TAG_ROCK      0x5304
#define TAG_STAR      0x5305
#define TAG_ALIEN     0x5306
#define TAG_VERDANT   0x5307
#define TAG_HOME      0x5308
#define TAG_NEBULANE  0x5309
#define TAG_NEON      0x530A
#define TAG_TARGET    0x5309
#define TAG_THALASSA  0x530E

#define TAG_SHIP_SIDE 0x530A
#define TAG_SHADOW    0x530B
#define TAG_FLAME_PAL 0x530C
#define TAG_BOLT      0x530D

#define COURSE_SPRITES 14
#define SPARK_SPRITES  12
#define STAR_SPRITES   14
#define METEOR_SPRITES 5
#define ALIEN_SPRITES  3

#define TUNNEL_HALF    74   // how far the ship's centre may drift from the middle of the tunnel
#define SPACE_WIDTH    520
#define SPACE_HEIGHT   240
#define GOAL_X         430
#define GOAL_Y         92
#define START_X        44
#define START_Y        168
#define LAND_RANGE     50

#define ARCADE_BOLTS   5
#define ARCADE_SHIELDS 3

enum { SCENE_LAUNCH, SCENE_LEAVE, SCENE_WARP, SCENE_SPACE, SCENE_ENTER, SCENE_LAND };
enum { COURSE_ORB, COURSE_ROCK_A, COURSE_ROCK_B };
enum { VIEW_UP, VIEW_DOWN, VIEW_LEFT, VIEW_RIGHT, VIEW_UP_LEFT, VIEW_UP_RIGHT, VIEW_DOWN_LEFT, VIEW_DOWN_RIGHT };
enum { MATRIX_SHIP, MATRIX_FIRE, MATRIX_ROCK_A, MATRIX_ROCK_B, MATRIX_COUNT };
enum { WIN_LEFT, WIN_RIGHT, WIN_BOTTOM };

struct CourseObject
{
    u16 distance;
    s8 offset;
    u8 kind;
};

#include "data/ship_flight_course.h"

struct ShipFlight
{
    MainCallback exitCallback;
    u8 scene;
    u8 firstScene;
    u8 lastScene;
    u8 origin;
    u8 destination;
    u8 newView;
    u8 newViewTimer;
    bool8 leaving;
    bool8 landing;
    u8 view;
    u16 timer;
    s32 distance;       // 24.8
    s32 speed;          // 24.8
    s32 x, y;           // 24.8
    s32 vx, vy;         // 24.8
    s16 bank;           // 1/256 turn
    s16 scale;          // 8.8, bigger is smaller
    s16 cameraX, cameraY;
    s16 bgX, bgY;
    u8 invulnerable;
    u8 shake;
    u8 nextObject;
    u8 barWidth;
    u8 orbs;
    bool8 hintShown;
    bool8 inRange;
    bool8 boosting;
    u8 shipSprites[6];
    u8 fireSprites[2];
    u8 courseSprites[COURSE_SPRITES];
    u8 courseIds[COURSE_SPRITES];
    u8 sparkSprites[SPARK_SPRITES];
    u8 starSprites[STAR_SPRITES];
    u8 meteorSprites[METEOR_SPRITES];
    u8 alienSprites[ALIEN_SPRITES];
    u8 planetSprites[2];
    u8 targetSprites[4];
    bool8 arcade;       // the STAR PILOT cabinet: no end, rocks to shoot, three shields
    u8 shields;
    u8 fireDelay;
    u8 scoreDrawn;
    u16 score;
    u16 gameOver;       // frames since the last shield went
    s32 nextSpawn;
    struct { s32 distance; s8 offset; u8 kind; u8 rows; } arcadeObjects[COURSE_SPRITES];
    u8 boltSprites[ARCADE_BOLTS];
    bool8 demo;         // part of the opening: flies itself, no panels, any key ends it
    bool8 demoSkip;
    u32 demoEnd;
    u16 tilemaps[3][0x400];
};

static EWRAM_DATA struct ShipFlight *sFlight = NULL;

static const u32 sWalls_Gfx[] = INCBIN_U32("graphics/ship_flight/walls_tiles.bin");
static const u16 sWalls_Map[] = INCBIN_U16("graphics/ship_flight/walls_map.bin");
static const u16 sWalls_Pal[] = INCGFX_U16("graphics/ship_flight/walls.pal", ".gbapal");
static const u32 sStreaks_Gfx[] = INCBIN_U32("graphics/ship_flight/streaks_tiles.bin");
static const u16 sStreaks_Map[] = INCBIN_U16("graphics/ship_flight/streaks_map.bin");
static const u16 sStreaks_Pal[] = INCGFX_U16("graphics/ship_flight/streaks.pal", ".gbapal");
const u32 gShipSpace_Gfx[] = INCBIN_U32("graphics/ship_flight/space_tiles.bin");
const u16 gShipSpace_Map[] = INCBIN_U16("graphics/ship_flight/space_map.bin");
const u16 gShipSpace_Pal[] = INCGFX_U16("graphics/ship_flight/space.pal", ".gbapal");
static const u32 sLeave_Gfx[] = INCBIN_U32("graphics/ship_flight/leave_tiles.bin");
static const u16 sLeave_Map[] = INCBIN_U16("graphics/ship_flight/leave_map.bin");
static const u16 sLeave_Pal[] = INCGFX_U16("graphics/ship_flight/leave.pal", ".gbapal");
static const u32 sEnter_Gfx[] = INCBIN_U32("graphics/ship_flight/enter_tiles.bin");
static const u16 sEnter_Map[] = INCBIN_U16("graphics/ship_flight/enter_map.bin");
static const u16 sEnter_Pal[] = INCGFX_U16("graphics/ship_flight/enter.pal", ".gbapal");

static const u32 sPad_Gfx[] = INCBIN_U32("graphics/ship_flight/pad_tiles.bin");
static const u16 sPad_Map[] = INCBIN_U16("graphics/ship_flight/pad_map.bin");
static const u16 sPad_Pal[] = INCGFX_U16("graphics/ship_flight/pad.pal", ".gbapal");
static const u32 sPadVerdant_Gfx[] = INCBIN_U32("graphics/ship_flight/pad_verdant_tiles.bin");
static const u16 sPadVerdant_Map[] = INCBIN_U16("graphics/ship_flight/pad_verdant_map.bin");
static const u32 sPadNeon_Gfx[] = INCBIN_U32("graphics/ship_flight/pad_neon_tiles.bin");
static const u16 sPadNeon_Map[] = INCBIN_U16("graphics/ship_flight/pad_neon_map.bin");
static const u16 sPadNeon_Pal[] = INCGFX_U16("graphics/ship_flight/pad_neon.pal", ".gbapal");
static const u32 sPadDresco_Gfx[] = INCBIN_U32("graphics/ship_flight/pad_dresco_tiles.bin");
static const u16 sPadDresco_Map[] = INCBIN_U16("graphics/ship_flight/pad_dresco_map.bin");
static const u16 sPadDresco_Pal[] = INCGFX_U16("graphics/ship_flight/pad_dresco.pal", ".gbapal");
static const u32 sPadThalassa_Gfx[] = INCBIN_U32("graphics/ship_flight/pad_thalassa_tiles.bin");
static const u16 sPadThalassa_Map[] = INCBIN_U16("graphics/ship_flight/pad_thalassa_map.bin");
static const u16 sPadThalassa_Pal[] = INCGFX_U16("graphics/ship_flight/pad_thalassa.pal", ".gbapal");
static const u16 sEnterThalassa_Pal[] = INCGFX_U16("graphics/ship_flight/enter_thalassa.pal", ".gbapal");
static const u32 sThalassa_Gfx[] = INCGFX_U32("graphics/ship_flight/planet_thalassa.png", ".4bpp");
static const u16 sThalassa_Pal[] = INCGFX_U16("graphics/ship_flight/planet_thalassa.pal", ".gbapal");
static const u32 sSkyNeon_Gfx[] = INCBIN_U32("graphics/ship_flight/sky_neon_tiles.bin");
static const u16 sSkyNeon_Map[] = INCBIN_U16("graphics/ship_flight/sky_neon_map.bin");
static const u16 sSkyNeon_Pal[] = INCGFX_U16("graphics/ship_flight/sky_neon.pal", ".gbapal");
static const u16 sPadVerdant_Pal[] = INCGFX_U16("graphics/ship_flight/pad_verdant.pal", ".gbapal");
static const u32 sPadShip_Gfx[] = INCGFX_U32("graphics/ship_flight/pad_ship.png", ".4bpp");
static const u32 sPadShipSide_Gfx[] = INCGFX_U32("graphics/ship_flight/pad_ship_side.png", ".4bpp");
static const u32 sPadShadow_Gfx[] = INCGFX_U32("graphics/ship_flight/pad_shadow.png", ".4bpp");
static const u16 sPadShip_Pal[] = INCGFX_U16("graphics/ship_flight/pad_ship.pal", ".gbapal");

static const u32 sShip_Gfx[] = INCGFX_U32("graphics/ship_flight/ship.png", ".4bpp");
static const u16 sShip_Pal[] = INCGFX_U16("graphics/ship_flight/ship.pal", ".gbapal");
static const u32 sFire_Gfx[] = INCGFX_U32("graphics/ship_flight/fire.png", ".4bpp");
static const u32 sOrb_Gfx[] = INCGFX_U32("graphics/ship_flight/orb.png", ".4bpp");
static const u32 sBolt_Gfx[] = INCGFX_U32("graphics/ship_flight/bolt.png", ".4bpp");
static const u32 sSpark_Gfx[] = INCGFX_U32("graphics/ship_flight/spark.png", ".4bpp");
static const u32 sTarget_Gfx[] = INCGFX_U32("graphics/ship_flight/target.png", ".4bpp");
static const u32 sRock_Gfx[] = INCGFX_U32("graphics/ship_flight/asteroid.png", ".4bpp");
static const u16 sRock_Pal[] = INCGFX_U16("graphics/ship_flight/asteroid.pal", ".gbapal");
static const u32 sStar_Gfx[] = INCGFX_U32("graphics/ship_flight/star.png", ".4bpp");
static const u16 sStar_Pal[] = INCGFX_U16("graphics/ship_flight/star.pal", ".gbapal");
static const u32 sAlien_Gfx[] = INCGFX_U32("graphics/ship_flight/alien.png", ".4bpp");
static const u16 sAlien_Pal[] = INCGFX_U16("graphics/ship_flight/alien.pal", ".gbapal");
static const u32 sVerdant_Gfx[] = INCGFX_U32("graphics/ship_flight/planet_verdant.png", ".4bpp");
static const u32 sNebulane_Gfx[] = INCGFX_U32("graphics/ship_flight/planet_nebulane.png", ".4bpp");
static const u16 sNebulane_Pal[] = INCGFX_U16("graphics/ship_flight/planet_nebulane.pal", ".gbapal");
static const u32 sNeon_Gfx[] = INCGFX_U32("graphics/ship_flight/planet_neon.png", ".4bpp");
static const u16 sNeon_Pal[] = INCGFX_U16("graphics/ship_flight/planet_neon.pal", ".gbapal");
static const u16 sVerdant_Pal[] = INCGFX_U16("graphics/ship_flight/planet_verdant.pal", ".gbapal");
static const u32 sHome_Gfx[] = INCGFX_U32("graphics/ship_flight/planet_home.png", ".4bpp");
static const u16 sHome_Pal[] = INCGFX_U16("graphics/ship_flight/planet_home.pal", ".gbapal");
static const u32 sLeaveShip_Gfx[] = INCGFX_U32("graphics/ship_flight/leave_ship.png", ".4bpp");
static const u32 sLeaveFire_Gfx[] = INCGFX_U32("graphics/ship_flight/leave_fire.png", ".4bpp");
static const u16 sLeaveShip_Pal[] = INCGFX_U16("graphics/ship_flight/leave_ship.pal", ".gbapal");
static const u32 sEnterShip_Gfx[] = INCGFX_U32("graphics/ship_flight/enter_ship.png", ".4bpp");
static const u32 sEnterFire_Gfx[] = INCGFX_U32("graphics/ship_flight/enter_fire.png", ".4bpp");
static const u16 sEnterShip_Pal[] = INCGFX_U16("graphics/ship_flight/enter_ship.pal", ".gbapal");

// 1 panel, 2 bright edge and labels, 3 white, 4 text shadow, 5 empty bar
static const u16 sPanel_Pal[16] =
{
    RGB(0, 0, 0), RGB(2, 3, 9), RGB(5, 28, 30), RGB(31, 31, 31), RGB(4, 9, 16), RGB(4, 7, 14),
};

static const u8 sTextColor_Label[] = {TEXT_COLOR_TRANSPARENT, 2, 4};
static const u8 sTextColor_White[] = {TEXT_COLOR_TRANSPARENT, 3, 4};

static const u8 sText_Steer[] = _("D-PAD: Steer     {B_BUTTON}: Boost");
static const u8 sText_Land[] = _("{A_BUTTON}: Land");
static const u8 sText_Orbs[] = _("{STR_VAR_1}");

struct Destination
{
    const u8 *name;
    const u8 *hint;
    // The view over this world: leaving it, and coming in to land
    const u32 *skyTiles;
    u32 skySize;
    const u16 *skyMap;
    const u16 *skyPal;
    u32 skyPalSize;
    bool8 horizonOnLeft; // which way round the picture was painted
    const u32 *padTiles;
    u32 padSize;
    const u16 *padMap;
    const u16 *padPal;
    u32 padPalSize;
    u16 planetTag;
    // Where the ship's hatch is
    u16 map;
    u8 x, y;
};

// Indexed by VAR_SHIP_LOCATION. A new world needs an entry here and a map with a pad.
static const struct Destination sDestinations[] =
{
    [SHIP_AT_NEBULANE] =
    {
        .name = COMPOUND_STRING("NEBULANE BASE"),
        .hint = COMPOUND_STRING("Fly to the violet moon!"),
        .skyTiles = sLeave_Gfx,
        .skySize = sizeof(sLeave_Gfx),
        .skyMap = sLeave_Map,
        .skyPal = sLeave_Pal,
        .skyPalSize = sizeof(sLeave_Pal),
        .horizonOnLeft = TRUE,
        .padTiles = sPad_Gfx,
        .padSize = sizeof(sPad_Gfx),
        .padMap = sPad_Map,
        .padPal = sPad_Pal,
        .padPalSize = sizeof(sPad_Pal),
        .planetTag = TAG_NEBULANE,
        .map = MAP_NEBULANE_BASE_LAUNCH_PAD,
        .x = 12,
        .y = 10,
    },
    [SHIP_AT_VERDANT] =
    {
        .name = COMPOUND_STRING("VERDANT EXPANSE"),
        .hint = COMPOUND_STRING("Fly to the green planet!"),
        .skyTiles = sEnter_Gfx,
        .skySize = sizeof(sEnter_Gfx),
        .skyMap = sEnter_Map,
        .skyPal = sEnter_Pal,
        .skyPalSize = sizeof(sEnter_Pal),
        .horizonOnLeft = FALSE,
        .padTiles = sPadVerdant_Gfx,
        .padSize = sizeof(sPadVerdant_Gfx),
        .padMap = sPadVerdant_Map,
        .padPal = sPadVerdant_Pal,
        .padPalSize = sizeof(sPadVerdant_Pal),
        .planetTag = TAG_VERDANT,
        .map = MAP_VERDANT_EXPANSE,
        .x = 20,
        .y = 13,
    },
    [SHIP_AT_NEON_CITY] =
    {
        .name = COMPOUND_STRING("NEON CITY"),
        .hint = COMPOUND_STRING("Fly to the city lights!"),
        .skyTiles = sSkyNeon_Gfx,
        .skySize = sizeof(sSkyNeon_Gfx),
        .skyMap = sSkyNeon_Map,
        .skyPal = sSkyNeon_Pal,
        .skyPalSize = sizeof(sSkyNeon_Pal),
        .horizonOnLeft = TRUE,
        .padTiles = sPadNeon_Gfx,
        .padSize = sizeof(sPadNeon_Gfx),
        .padMap = sPadNeon_Map,
        .padPal = sPadNeon_Pal,
        .padPalSize = sizeof(sPadNeon_Pal),
        .planetTag = TAG_NEON,
        .map = MAP_NEON_CITY_PORT,
        .x = 15,
        .y = 13,
    },
    [SHIP_AT_DRESCO] =
    {
        .name = COMPOUND_STRING("DRESCO CITY"),
        .hint = COMPOUND_STRING("Fly to the blue planet!"),
        .skyTiles = sLeave_Gfx,
        .skySize = sizeof(sLeave_Gfx),
        .skyMap = sLeave_Map,
        .skyPal = sLeave_Pal,
        .skyPalSize = sizeof(sLeave_Pal),
        .horizonOnLeft = TRUE,
        .padTiles = sPadDresco_Gfx,
        .padSize = sizeof(sPadDresco_Gfx),
        .padMap = sPadDresco_Map,
        .padPal = sPadDresco_Pal,
        .padPalSize = sizeof(sPadDresco_Pal),
        .planetTag = TAG_HOME,
        .map = MAP_DRESCO_CITY_HANGAR,
        .x = 12,
        .y = 10,
    },
    [SHIP_AT_THALASSA] =
    {
        .name = COMPOUND_STRING("THALASSA"),
        .hint = COMPOUND_STRING("Fly to the sea planet!"),
        .skyTiles = sEnter_Gfx,
        .skySize = sizeof(sEnter_Gfx),
        .skyMap = sEnter_Map,
        .skyPal = sEnterThalassa_Pal,
        .skyPalSize = sizeof(sEnterThalassa_Pal),
        .horizonOnLeft = FALSE,
        .padTiles = sPadThalassa_Gfx,
        .padSize = sizeof(sPadThalassa_Gfx),
        .padMap = sPadThalassa_Map,
        .padPal = sPadThalassa_Pal,
        .padPalSize = sizeof(sPadThalassa_Pal),
        .planetTag = TAG_THALASSA,
        .map = MAP_THALASSA_DECK,
        .x = 16,
        .y = 11,
    },
};

static const struct BgTemplate sBgTemplates_Warp[] =
{
    {.bg = 0, .charBaseIndex = 2, .mapBaseIndex = 31, .priority = 0},
    {.bg = 1, .charBaseIndex = 0, .mapBaseIndex = 29, .priority = 3},
    {.bg = 2, .charBaseIndex = 1, .mapBaseIndex = 30, .priority = 2},
};

static const struct BgTemplate sBgTemplates_Picture[] =
{
    {.bg = 0, .charBaseIndex = 3, .mapBaseIndex = 31, .priority = 0},
    {.bg = 1, .charBaseIndex = 0, .mapBaseIndex = 30, .priority = 3, .paletteMode = 1},
};

static const struct WindowTemplate sWindowTemplates[] =
{
    [WIN_LEFT] =   {.bg = 0, .tilemapLeft = 1,  .tilemapTop = 0, .width = 19, .height = 2, .paletteNum = 15, .baseBlock = 1},
    [WIN_RIGHT] =  {.bg = 0, .tilemapLeft = 22, .tilemapTop = 0, .width = 7,  .height = 2, .paletteNum = 15, .baseBlock = 39},
    [WIN_BOTTOM] = {.bg = 0, .tilemapLeft = 3,  .tilemapTop = 17, .width = 24, .height = 2, .paletteNum = 15, .baseBlock = 53},
    DUMMY_WIN_TEMPLATE,
};

static const struct WindowTemplate sWindowTemplates_Space[] =
{
    [WIN_LEFT] = {.bg = 0, .tilemapLeft = 1, .tilemapTop = 15, .width = 17, .height = 4, .paletteNum = 15, .baseBlock = 1},
    DUMMY_WIN_TEMPLATE,
};

static const struct SpriteSheet sSheets_Common[] =
{
    {sShip_Gfx, sizeof(sShip_Gfx), TAG_SHIP},
    {sFire_Gfx, sizeof(sFire_Gfx), TAG_FIRE},
    {sSpark_Gfx, sizeof(sSpark_Gfx), TAG_SPARK},
    {}
};

static const struct SpriteSheet sSheets_Warp[] =
{
    {sOrb_Gfx, sizeof(sOrb_Gfx), TAG_ORB},
    {sRock_Gfx, sizeof(sRock_Gfx), TAG_ROCK},
    {sBolt_Gfx, sizeof(sBolt_Gfx), TAG_BOLT},
    {}
};

static const struct SpriteSheet sSheets_Space[] =
{
    {sStar_Gfx, sizeof(sStar_Gfx), TAG_STAR},
    {sAlien_Gfx, sizeof(sAlien_Gfx), TAG_ALIEN},
    {sVerdant_Gfx, sizeof(sVerdant_Gfx), TAG_VERDANT},
    {sHome_Gfx, sizeof(sHome_Gfx), TAG_HOME},
    {sNebulane_Gfx, sizeof(sNebulane_Gfx), TAG_NEBULANE},
    {sNeon_Gfx, sizeof(sNeon_Gfx), TAG_NEON},
    {sThalassa_Gfx, sizeof(sThalassa_Gfx), TAG_THALASSA},
    {sTarget_Gfx, sizeof(sTarget_Gfx), TAG_TARGET},
    {}
};

static const struct SpriteSheet sSheets_Pad[] =
{
    {sPadShip_Gfx, sizeof(sPadShip_Gfx), TAG_SHIP},
    {sPadShipSide_Gfx, sizeof(sPadShipSide_Gfx), TAG_SHIP_SIDE},
    {sPadShadow_Gfx, sizeof(sPadShadow_Gfx), TAG_SHADOW},
    {sFire_Gfx, sizeof(sFire_Gfx), TAG_FIRE},
    {sSpark_Gfx, sizeof(sSpark_Gfx), TAG_SPARK},
    {}
};

static const struct SpriteSheet sSheets_Leave[] =
{
    {sLeaveShip_Gfx, sizeof(sLeaveShip_Gfx), TAG_SHIP},
    {sLeaveFire_Gfx, sizeof(sLeaveFire_Gfx), TAG_FIRE},
    {}
};

static const struct SpriteSheet sSheets_Enter[] =
{
    {sEnterShip_Gfx, sizeof(sEnterShip_Gfx), TAG_SHIP},
    {sEnterFire_Gfx, sizeof(sEnterFire_Gfx), TAG_FIRE},
    {}
};

static const struct SpritePalette sPalettes_Flight[] =
{
    {sShip_Pal, TAG_SHIP},
    {sRock_Pal, TAG_ROCK},
    {sStar_Pal, TAG_STAR},
    {sAlien_Pal, TAG_ALIEN},
    {sVerdant_Pal, TAG_VERDANT},
    {sHome_Pal, TAG_HOME},
    {sNebulane_Pal, TAG_NEBULANE},
    {sNeon_Pal, TAG_NEON},
    {sThalassa_Pal, TAG_THALASSA},
    {}
};

static const struct SpritePalette sPalettes_Pad[] =
{
    {sPadShip_Pal, TAG_SHIP},
    {sShip_Pal, TAG_FLAME_PAL},
    {}
};

static const struct SpritePalette sPalette_Leave = {sLeaveShip_Pal, TAG_SHIP};
static const struct SpritePalette sPalette_Enter = {sEnterShip_Pal, TAG_SHIP};

static const struct OamData sOam_64x64 = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
static const struct OamData sOam_32x64 = {.shape = SPRITE_SHAPE(32x64), .size = SPRITE_SIZE(32x64), .priority = 1};
static const struct OamData sOam_64x32 = {.shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 2};
static const struct OamData sOam_32x32 = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};
static const struct OamData sOam_16x32 = {.shape = SPRITE_SHAPE(16x32), .size = SPRITE_SIZE(16x32), .priority = 1};
static const struct OamData sOam_16x16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
static const struct OamData sOam_32x16 = {.shape = SPRITE_SHAPE(32x16), .size = SPRITE_SIZE(32x16), .priority = 2};
static const struct OamData sOam_8x8 = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};

static void CB2_LoadScene(void);

static u8 AddSprite(u16 tag, u16 paletteTag, const struct OamData *oam, s16 x, s16 y, u8 subpriority)
{
    struct SpriteTemplate template =
    {
        .tileTag = tag,
        .paletteTag = paletteTag,
        .oam = oam,
        .callback = SpriteCallbackDummy,
    };
    return CreateSprite(&template, x, y, subpriority);
}

static void UseMatrix(u8 spriteId, u32 matrix, u32 mode)
{
    struct Sprite *sprite = &gSprites[spriteId];

    sprite->affineAnims = gDummySpriteAffineAnimTable;
    sprite->oam.affineMode = mode;
    sprite->oam.matrixNum = matrix;
    CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, mode);
}

static void SetFrame(u8 spriteId, u32 tile)
{
    gSprites[spriteId].oam.tileNum = gSprites[spriteId].sheetTileStart + tile;
}

static void SetRotation(u32 matrix, s32 angle, s32 scale)
{
    s32 cos = (gSineTable[((angle + 64) & 0xFF)] * scale) >> 8;
    s32 sin = (gSineTable[(angle & 0xFF)] * scale) >> 8;

    SetOamMatrix(matrix, cos, sin, -sin, cos);
}

// ---- panels ----

static void DrawPanel(u32 window)
{
    u32 width = GetWindowAttribute(window, WINDOW_WIDTH) * 8;
    u32 height = GetWindowAttribute(window, WINDOW_HEIGHT) * 8;

    FillWindowPixelBuffer(window, PIXEL_FILL(0));
    FillWindowPixelRect(window, PIXEL_FILL(2), 2, 0, width - 4, height);
    FillWindowPixelRect(window, PIXEL_FILL(2), 0, 2, width, height - 4);
    FillWindowPixelRect(window, PIXEL_FILL(2), 1, 1, width - 2, height - 2);
    FillWindowPixelRect(window, PIXEL_FILL(1), 2, 1, width - 4, height - 2);
    FillWindowPixelRect(window, PIXEL_FILL(1), 1, 2, width - 2, height - 4);
}

static void DrawOrbCount(void)
{
    DrawPanel(WIN_RIGHT);
    // A small orb in front of the number
    FillWindowPixelRect(WIN_RIGHT, PIXEL_FILL(2), 6, 5, 6, 6);
    FillWindowPixelRect(WIN_RIGHT, PIXEL_FILL(2), 7, 4, 4, 8);
    FillWindowPixelRect(WIN_RIGHT, PIXEL_FILL(2), 5, 6, 8, 4);
    FillWindowPixelRect(WIN_RIGHT, PIXEL_FILL(3), 7, 6, 3, 3);
    ConvertIntToDecimalStringN(gStringVar1, sFlight->orbs, STR_CONV_MODE_RIGHT_ALIGN, 2);
    StringExpandPlaceholders(gStringVar4, sText_Orbs);
    AddTextPrinterParameterized4(WIN_RIGHT, FONT_NORMAL, 22, 1, 0, 0, sTextColor_White, TEXT_SKIP_DRAW, gStringVar4);
    CopyWindowToVram(WIN_RIGHT, COPYWIN_GFX);
}

static void DrawProgress(void)
{
    u32 width = ((sFlight->distance >> 8) * 136) / SHIP_WARP_LENGTH;

    if (width > 136)
        width = 136;
    if (width == sFlight->barWidth)
        return;
    FillWindowPixelRect(WIN_LEFT, PIXEL_FILL(5), 8 + width, 6, 136 - width, 4);
    if (width != 0)
        FillWindowPixelRect(WIN_LEFT, PIXEL_FILL(2), 8, 6, width, 4);
    if (width > 2)
        FillWindowPixelRect(WIN_LEFT, PIXEL_FILL(3), 8 + width - 2, 5, 2, 6);
    if (width > 4)
        FillWindowPixelRect(WIN_LEFT, PIXEL_FILL(1), 8, 5, width - 2, 1);
    if (width > 4)
        FillWindowPixelRect(WIN_LEFT, PIXEL_FILL(1), 8, 10, width - 2, 1);
    sFlight->barWidth = width;
    CopyWindowToVram(WIN_LEFT, COPYWIN_GFX);
}

static void DrawPlanetPanel(bool32 inRange)
{
    DrawPanel(WIN_LEFT);
    AddTextPrinterParameterized4(WIN_LEFT, FONT_NORMAL, 7, 1, 0, 0, sTextColor_Label, TEXT_SKIP_DRAW, sDestinations[sFlight->destination].name);
    AddTextPrinterParameterized4(WIN_LEFT, inRange ? FONT_NORMAL : FONT_SMALL, 7, 16, 0, 0, sTextColor_White, TEXT_SKIP_DRAW, inRange ? sText_Land : sDestinations[sFlight->destination].hint);
    CopyWindowToVram(WIN_LEFT, COPYWIN_GFX);
    sFlight->inRange = inRange;
}

// ---- sparks ----

static void SpawnSparks(s32 x, s32 y, u32 count)
{
    for (u32 i = 0; i < SPARK_SPRITES && count != 0; i++)
    {
        struct Sprite *sprite = &gSprites[sFlight->sparkSprites[i]];

        if (!sprite->invisible)
            continue;
        sprite->invisible = FALSE;
        sprite->data[0] = 0;
        sprite->data[1] = x << 4;
        sprite->data[2] = y << 4;
        sprite->data[3] = Sin((count * 43 + sFlight->timer * 7) & 0xFF, 38);
        sprite->data[4] = Cos((count * 43 + sFlight->timer * 7) & 0xFF, 38);
        count--;
    }
}

static void UpdateSparks(void)
{
    for (u32 i = 0; i < SPARK_SPRITES; i++)
    {
        struct Sprite *sprite = &gSprites[sFlight->sparkSprites[i]];

        if (sprite->invisible)
            continue;
        sprite->data[1] += sprite->data[3];
        sprite->data[2] += sprite->data[4];
        sprite->x = sprite->data[1] >> 4;
        sprite->y = sprite->data[2] >> 4;
        if (++sprite->data[0] >= 18)
            sprite->invisible = TRUE;
    }
}

// ---- the ship ----

static s32 Clamp(s32 value, s32 low, s32 high)
{
    return max(low, min(value, high));
}

static s32 Approach(s32 value, s32 target, s32 step)
{
    if (value < target)
        return min(value + step, target);
    return max(value - step, target);
}

static void PlaceShip(s32 x, s32 y)
{
    static const s8 sNozzles[][2][2] =
    {
        [VIEW_UP] = {{-14, 33}, {13, 33}},
        [VIEW_DOWN] = {{-14, -33}, {13, -33}},
        [VIEW_LEFT] = {{38, 0}, {38, 0}},
        [VIEW_RIGHT] = {{-38, 0}, {-38, 0}},
        [VIEW_UP_LEFT] = {{20, 25}, {35, 18}},
        [VIEW_UP_RIGHT] = {{-20, 25}, {-35, 18}},
        [VIEW_DOWN_LEFT] = {{13, -29}, {28, -22}},
        [VIEW_DOWN_RIGHT] = {{-13, -29}, {-28, -22}},
    };
    struct Sprite *ship = &gSprites[sFlight->shipSprites[0]];
    s32 cos = gSineTable[(sFlight->bank + 64) & 0xFF];
    s32 sin = gSineTable[sFlight->bank & 0xFF];

    ship->x = x;
    ship->y = y;
    ship->invisible = (sFlight->invulnerable & 4) != 0;
    for (u32 i = 0; i < 2; i++)
    {
        struct Sprite *fire = &gSprites[sFlight->fireSprites[i]];
        s32 dx = sNozzles[sFlight->view][i][0];
        s32 dy = sNozzles[sFlight->view][i][1];

        if (sFlight->scale != 0)
        {
            dx = dx * 256 / sFlight->scale;
            dy = dy * 256 / sFlight->scale;
        }
        fire->x = x + ((dx * cos - dy * sin) >> 8);
        fire->y = y + ((dx * sin + dy * cos) >> 8);
        fire->invisible = ship->invisible || (i == 1 && (sFlight->view == VIEW_LEFT || sFlight->view == VIEW_RIGHT));
    }
}

// ---- first and last scene: the pad ----

// Matches the field's view while the player stands on top of the ramp
#define PAD_BG_Y       56
#define PAD_SHIP_X     48
#define PAD_SHIP_Y     (-9)
#define PAD_DOOR_SHUT  34
#define PAD_IGNITE     58
#define PAD_LIFT       96
#define PAD_GO         170
#define PAD_GONE       222

static void InitPadScene(void)
{
    LoadSpriteSheets(sSheets_Pad);
    LoadSpritePalettes(sPalettes_Pad);
    for (u32 i = 0; i < 4; i++)
        sFlight->shipSprites[i] = AddSprite(TAG_SHIP, TAG_SHIP, &sOam_64x64, 0, -64, 1);
    for (u32 i = 4; i < 6; i++)
        sFlight->shipSprites[i] = AddSprite(TAG_SHIP_SIDE, TAG_SHIP, &sOam_32x64, 0, -64, 1);
    for (u32 i = 0; i < 2; i++)
    {
        sFlight->fireSprites[i] = AddSprite(TAG_FIRE, TAG_FLAME_PAL, &sOam_16x32, 0, -64, 2);
        sFlight->targetSprites[i] = AddSprite(TAG_SHADOW, TAG_SHIP, &sOam_64x32, 0, -64, 8);
        gSprites[sFlight->targetSprites[i]].oam.matrixNum = i << 3; // the right half is flipped
        gSprites[sFlight->targetSprites[i]].hFlip = i;
    }
    for (u32 i = 0; i < SPARK_SPRITES; i++)
    {
        sFlight->sparkSprites[i] = AddSprite(TAG_SPARK, TAG_FLAME_PAL, &sOam_8x8, 0, 0, 0);
        gSprites[sFlight->sparkSprites[i]].invisible = TRUE;
    }
    sFlight->bgY = PAD_BG_Y;
}

// How far into the lift-off the ship is. Landing plays it backwards.
static s32 PadTime(void)
{
    if (sFlight->scene == SCENE_LAUNCH)
        return sFlight->timer;
    return max(0, PAD_GONE - (s32)sFlight->timer);
}

static void UpdatePadScene(void)
{
    s32 time = PadTime();
    s32 rise = 0;
    s32 x = PAD_SHIP_X;
    s32 y;
    bool32 launch = sFlight->scene == SCENE_LAUNCH;

    if (sFlight->timer > 1)
    {
        if (time == PAD_DOOR_SHUT)
            PlaySE(SE_SLIDING_DOOR);
        if (time == PAD_IGNITE)
            PlaySE(launch ? SE_SHIP : SE_BANG);
        if (time == PAD_GO)
            PlaySE(SE_M_HYPER_BEAM);
    }

    // Shudder, float up and hang there, then climb out
    if (time > PAD_IGNITE && time < PAD_LIFT)
        x += (time & 2) ? 1 : 0;
    if (time >= PAD_LIFT)
    {
        s32 t = min(time - PAD_LIFT, 48);

        rise = (t * t * (144 - 2 * t) * 18) / (48 * 48 * 48); // eases in and out over 18 pixels
        if (time < PAD_GO)
            rise += Sin(((time - PAD_LIFT) * 4) & 0xFF, 2);
    }
    if (time >= PAD_GO)
        rise += ((time - PAD_GO) * (time - PAD_GO)) >> 4;

    // The camera follows a little way
    sFlight->bgY = PAD_BG_Y - min(rise / 2, PAD_BG_Y);
    y = PAD_SHIP_Y - rise + (PAD_BG_Y - sFlight->bgY);
    for (u32 i = 0; i < 6; i++)
    {
        struct Sprite *sprite = &gSprites[sFlight->shipSprites[i]];

        sprite->x = x + (i < 4 ? 32 + (i % 2) * 64 : 144);
        sprite->y = y + 32 + (i < 4 ? i / 2 : i - 4) * 64;
        sprite->invisible = sprite->y < -32;
    }
    for (u32 i = 0; i < 2; i++)
    {
        struct Sprite *fire = &gSprites[sFlight->fireSprites[i]];
        struct Sprite *shadow = &gSprites[sFlight->targetSprites[i]];

        fire->x = x + 72 + (i ? 21 : -21);
        fire->y = y + 102;
        fire->invisible = time < PAD_IGNITE || (time < PAD_LIFT && (time & 4)) || fire->y < -16;
        shadow->x = PAD_SHIP_X + 72 + (i ? 32 : -32);
        shadow->y = 160 - sFlight->bgY;
    }
    // Dust off the deck
    if (time > PAD_IGNITE && time < PAD_GO + 10 && time % 6 == 0)
        SpawnSparks(PAD_SHIP_X + 72 + ((time / 6) & 1 ? 24 : -24), 156 - sFlight->bgY, 2);
    UpdateSparks();

    if (launch ? time > PAD_GONE : sFlight->timer > PAD_GONE + 6)
        sFlight->leaving = TRUE;
    if (sFlight->timer > 20 && JOY_NEW(B_BUTTON | START_BUTTON))
        sFlight->leaving = TRUE;
}

// ---- second and second to last scene: painted shots ----

static void InitPictureScene(void)
{
    bool32 leave = sFlight->scene == SCENE_LEAVE;

    LoadSpriteSheets(leave ? sSheets_Leave : sSheets_Enter);
    LoadSpritePalette(leave ? &sPalette_Leave : &sPalette_Enter);
    for (u32 i = 0; i < (leave ? 4 : 2); i++)
        sFlight->shipSprites[i] = AddSprite(TAG_SHIP, TAG_SHIP, &sOam_64x64, -64, -64, 1);
    sFlight->fireSprites[0] = AddSprite(TAG_FIRE, TAG_SHIP, &sOam_64x64, -64, -64, 2);
}

// Glide in, hang in front of the planet, then shoot off
static s32 PictureOffset(u32 timer)
{
    s32 t;

    if (timer < 50)
    {
        t = 50 - timer;
        return -((t * t) >> 4);
    }
    if (timer < 110)
        return (timer - 50) >> 3;
    t = timer - 110;
    return 7 + ((t * t) >> 3);
}

static void UpdatePictureScene(void)
{
    bool32 leave = sFlight->scene == SCENE_LEAVE;
    s32 offset = PictureOffset(sFlight->timer);
    s32 x, y;

    sFlight->bgX = 0;
    sFlight->bgY = leave ? 40 - min(sFlight->timer / 6, 40) : min(sFlight->timer / 6, 40);
    if (leave)
    {
        x = 62 + offset;
        y = 40 - offset * 9 / 16 + (Sin((sFlight->timer * 4) & 0xFF, 3));
        for (u32 i = 0; i < 4; i++)
        {
            gSprites[sFlight->shipSprites[i]].x = x + 32 + (i % 2) * 64;
            gSprites[sFlight->shipSprites[i]].y = y + 32 + (i / 2) * 64;
        }
        gSprites[sFlight->fireSprites[0]].x = x - 28 + 32;
        gSprites[sFlight->fireSprites[0]].y = y + 40 + 32;
    }
    else
    {
        x = 50 + offset;
        y = 40 + offset * 9 / 16 + (Sin((sFlight->timer * 4) & 0xFF, 3));
        for (u32 i = 0; i < 2; i++)
        {
            gSprites[sFlight->shipSprites[i]].x = x + 32 + i * 64;
            gSprites[sFlight->shipSprites[i]].y = y + 32;
        }
        gSprites[sFlight->fireSprites[0]].x = x - 12 + 32;
        gSprites[sFlight->fireSprites[0]].y = y - 17 + 32;
    }
    if (sFlight->timer == 1 && !sFlight->demo)
        PlaySE(SE_SHIP);
    if (sFlight->timer == 108 && !sFlight->demo)
        PlaySE(SE_M_HYPER_BEAM);
    if (sFlight->timer >= 138 || (sFlight->demo && sFlight->timer >= 132) || (!sFlight->demo && JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON)))
        sFlight->leaving = TRUE;
}

// ---- scene 2: the warp tunnel ----

// Where the middle of the tunnel is, in screen pixels, this far along
static s32 TunnelCentre(s32 distance)
{
    s32 amount = 256;
    s32 bend;

    if (sFlight->arcade)
    {
        amount = min(384, max(0, distance - 300) / 8);
        return 120 + (Sin((distance >> 3) & 0xFF, 22) + Sin((distance * 3 >> 5) & 0xFF, 8)) * amount / 256;
    }
    if (distance < 300)
        return 120;
    if (distance < 700)
        amount = (distance - 300) * 256 / 400;
    if (distance > SHIP_WARP_LENGTH - 400)
        amount = max(0, (SHIP_WARP_LENGTH - distance) * 256 / 400);
    bend = Sin((distance >> 3) & 0xFF, 22) + Sin((distance * 3 >> 5) & 0xFF, 8);
    return 120 + bend * amount / 256;
}

static void InitArcade(void);

static void InitWarpScene(void)
{
    LoadSpriteSheets(sSheets_Common);
    LoadSpriteSheets(sSheets_Warp);
    LoadSpritePalettes(sPalettes_Flight);
    sFlight->shipSprites[0] = AddSprite(TAG_SHIP, TAG_SHIP, &sOam_64x64, 120, 200, 2);
    UseMatrix(sFlight->shipSprites[0], MATRIX_SHIP, ST_OAM_AFFINE_NORMAL);
    for (u32 i = 0; i < 2; i++)
    {
        sFlight->fireSprites[i] = AddSprite(TAG_FIRE, TAG_SHIP, &sOam_16x32, 120, 200, 3);
        UseMatrix(sFlight->fireSprites[i], MATRIX_FIRE, ST_OAM_AFFINE_DOUBLE);
    }
    for (u32 i = 0; i < SPARK_SPRITES; i++)
    {
        sFlight->sparkSprites[i] = AddSprite(TAG_SPARK, TAG_SHIP, &sOam_8x8, 0, 0, 0);
        gSprites[sFlight->sparkSprites[i]].invisible = TRUE;
    }
    for (u32 i = 0; i < COURSE_SPRITES; i++)
        sFlight->courseSprites[i] = SPRITE_NONE;
    sFlight->x = 120 << 8;
    sFlight->y = 210 << 8;
    sFlight->vx = sFlight->vy = 0;
    sFlight->speed = 0x200;
    sFlight->view = VIEW_UP;
    sFlight->scale = 0x100;
    sFlight->barWidth = 0xFF;
    DrawPanel(WIN_LEFT);
    if (!sFlight->arcade)
    {
        DrawProgress();
        DrawOrbCount();
    }
    DrawPanel(WIN_BOTTOM);
    AddTextPrinterParameterized4(WIN_BOTTOM, FONT_NORMAL, GetStringCenterAlignXOffset(FONT_NORMAL, sText_Steer, 192), 1, 0, 0, sTextColor_White, TEXT_SKIP_DRAW, sText_Steer);
    CopyWindowToVram(WIN_BOTTOM, COPYWIN_GFX);
    PutWindowTilemap(WIN_LEFT);
    PutWindowTilemap(WIN_RIGHT);
    PutWindowTilemap(WIN_BOTTOM);
    sFlight->hintShown = TRUE;
    if (sFlight->arcade)
        InitArcade();
    if (sFlight->demo)
    {
        // Straight into the bends, at full speed
        sFlight->distance = 520 << 8;
        sFlight->y = 150 << 8;
        sFlight->speed = 0x500;
        sFlight->nextSpawn = 560;
        for (u32 i = 0; i < ARCADE_BOLTS; i++)
        {
            sFlight->boltSprites[i] = AddSprite(TAG_BOLT, TAG_SHIP, &sOam_16x16, 0, 0, 3);
            gSprites[sFlight->boltSprites[i]].invisible = TRUE;
        }
    }
}

static void FillTunnelBend(void)
{
    s32 distance = sFlight->distance >> 8;
    u16 *buffer = gScanlineEffectRegBuffers[gScanlineEffect.srcBuffer];
    s32 shake = sFlight->shake ? ((sFlight->shake & 2) ? 2 : -2) : 0;

    // One sample every four lines, straight in between
    s32 from = TunnelCentre(distance + 160);
    for (u32 y = 0; y < DISPLAY_HEIGHT; y += 4)
    {
        s32 to = TunnelCentre(distance + 156 - y);
        for (u32 i = 0; i < 4; i++)
            buffer[y + i] = 128 - (from + (to - from) * (s32)i / 4) + shake;
        from = to;
    }
}

static void HitSomething(s32 push)
{
    sFlight->invulnerable = 90;
    sFlight->shake = 10;
    sFlight->speed = 0x1C0;
    sFlight->vx = push;
    PlaySE(SE_BANG);
    SpawnSparks(sFlight->x >> 8, (sFlight->y >> 8) - 12, 6);
}

// ---- the STAR PILOT cabinet ----

static const u8 sText_ArcadeHelp[] = _("{A_BUTTON}: Fire     {B_BUTTON}: Boost");
static const u8 sText_ArcadeOver[] = _("GAME OVER   Score {STR_VAR_1}   Best {STR_VAR_2}");
static const u8 sText_ArcadeRecord[] = _("NEW RECORD!   Score {STR_VAR_1}");

static void DrawShields(void)
{
    DrawPanel(WIN_LEFT);
    for (u32 i = 0; i < ARCADE_SHIELDS; i++)
        FillWindowPixelRect(WIN_LEFT, PIXEL_FILL(i < sFlight->shields ? 2 : 5), 10 + i * 20, 5, 16, 6);
    for (u32 i = 0; i < sFlight->shields; i++)
        FillWindowPixelRect(WIN_LEFT, PIXEL_FILL(3), 11 + i * 20, 6, 14, 1);
    CopyWindowToVram(WIN_LEFT, COPYWIN_GFX);
}

static void DrawScore(void)
{
    DrawPanel(WIN_RIGHT);
    ConvertIntToDecimalStringN(gStringVar1, sFlight->score, STR_CONV_MODE_LEADING_ZEROS, 5);
    AddTextPrinterParameterized4(WIN_RIGHT, FONT_NORMAL, 13, 1, 0, 0, sTextColor_White, TEXT_SKIP_DRAW, gStringVar1);
    CopyWindowToVram(WIN_RIGHT, COPYWIN_GFX);
}

static void AddScore(u32 points)
{
    // Every 2000 points mend a shield
    if (sFlight->shields < ARCADE_SHIELDS && (sFlight->score + points) / 2000 != sFlight->score / 2000)
    {
        sFlight->shields++;
        DrawShields();
        PlaySE(SE_USE_ITEM);
    }
    sFlight->score = min(sFlight->score + points, 60000);
    sFlight->scoreDrawn = FALSE;
}

static void InitArcade(void)
{
    sFlight->shields = ARCADE_SHIELDS;
    sFlight->nextSpawn = 420;
    for (u32 i = 0; i < ARCADE_BOLTS; i++)
    {
        sFlight->boltSprites[i] = AddSprite(TAG_BOLT, TAG_SHIP, &sOam_16x16, 0, 0, 3);
        gSprites[sFlight->boltSprites[i]].invisible = TRUE;
    }
    DrawShields();
    DrawScore();
    DrawPanel(WIN_BOTTOM);
    AddTextPrinterParameterized4(WIN_BOTTOM, FONT_NORMAL, GetStringCenterAlignXOffset(FONT_NORMAL, sText_ArcadeHelp, 192), 1, 0, 0, sTextColor_White, TEXT_SKIP_DRAW, sText_ArcadeHelp);
    CopyWindowToVram(WIN_BOTTOM, COPYWIN_GFX);
}

static void ArcadeGameOver(void)
{
    const u8 *text = sText_ArcadeOver;
    u32 best = VarGet(VAR_ARCADE_BEST);

    sFlight->gameOver = 1;
    PlaySE(SE_BANG);
    SpawnSparks(sFlight->x >> 8, sFlight->y >> 8, SPARK_SPRITES);
    if (sFlight->score > best)
    {
        VarSet(VAR_ARCADE_BEST, sFlight->score);
        best = sFlight->score;
        text = sText_ArcadeRecord;
    }
    ConvertIntToDecimalStringN(gStringVar1, sFlight->score, STR_CONV_MODE_LEFT_ALIGN, 5);
    ConvertIntToDecimalStringN(gStringVar2, best, STR_CONV_MODE_LEFT_ALIGN, 5);
    StringExpandPlaceholders(gStringVar4, text);
    DrawPanel(WIN_BOTTOM);
    AddTextPrinterParameterized4(WIN_BOTTOM, FONT_NORMAL, GetStringCenterAlignXOffset(FONT_NORMAL, gStringVar4, 192), 1, 0, 0, sTextColor_White, TEXT_SKIP_DRAW, gStringVar4);
    CopyWindowToVram(WIN_BOTTOM, COPYWIN_GFX);
    PutWindowTilemap(WIN_BOTTOM);
    ScheduleBgCopyTilemapToVram(0);
}

static void RemoveArcadeObject(u32 i)
{
    struct Sprite *sprite = &gSprites[sFlight->courseSprites[i]];

    sprite->oam.affineMode = ST_OAM_AFFINE_OFF; // the matrix is shared
    DestroySprite(sprite);
    sFlight->courseSprites[i] = SPRITE_NONE;
}

static const s8 sDemoLanes[] = {-24, 18, -6, 26, -20, 8, -16, 22, 0, -22};

static void SpawnArcadeObject(s32 distance, s32 offset, u32 kind)
{
    for (u32 slot = 0; slot < COURSE_SPRITES; slot++)
    {
        if (sFlight->courseSprites[slot] != SPRITE_NONE)
            continue;
        sFlight->arcadeObjects[slot].distance = distance;
        sFlight->arcadeObjects[slot].offset = offset;
        sFlight->arcadeObjects[slot].kind = kind;
        if (kind == COURSE_ORB)
        {
            sFlight->courseSprites[slot] = AddSprite(TAG_ORB, TAG_SHIP, &sOam_16x16, 0, -32, 4);
        }
        else
        {
            sFlight->courseSprites[slot] = AddSprite(TAG_ROCK, TAG_ROCK, &sOam_32x32, 0, -32, 5);
            UseMatrix(sFlight->courseSprites[slot], kind == COURSE_ROCK_A ? MATRIX_ROCK_A : MATRIX_ROCK_B, ST_OAM_AFFINE_NORMAL);
        }
        return;
    }
}

// The next rock in front of the opening's pilot
static struct Sprite *DemoTarget(void)
{
    struct Sprite *target = NULL;

    for (u32 i = 0; i < COURSE_SPRITES; i++)
    {
        struct Sprite *sprite;

        if (sFlight->courseSprites[i] == SPRITE_NONE)
            continue;
        sprite = &gSprites[sFlight->courseSprites[i]];
        if (sprite->y < (sFlight->y >> 8) - 34 && (target == NULL || sprite->y > target->y))
            target = sprite;
    }
    return target;
}

static bool32 DemoAims(void)
{
    struct Sprite *target = DemoTarget();

    return target != NULL && target->y > 4 && abs(target->x - (sFlight->x >> 8)) < 13;
}

static s32 DemoSteering(void)
{
    struct Sprite *target = DemoTarget();
    s32 aim = target != NULL ? target->x : TunnelCentre((sFlight->distance >> 8) + DISPLAY_HEIGHT - (sFlight->y >> 8) + 40);

    aim -= (sFlight->x >> 8) + (sFlight->vx >> 6);
    return abs(aim) < 5 ? 0 : Clamp(aim * 0x40, -0x480, 0x480);
}

static void UpdateArcade(void)
{
    s32 distance = sFlight->distance >> 8;
    s32 shipX = sFlight->x >> 8;
    s32 shipY = sFlight->y >> 8;

    if (sFlight->demo)
    {
        // The opening: one rock after the other
        while (distance + 190 > sFlight->nextSpawn)
        {
            u32 i = sFlight->score++;

            SpawnArcadeObject(sFlight->nextSpawn, sDemoLanes[i % ARRAY_COUNT(sDemoLanes)], i % 2 ? COURSE_ROCK_A : COURSE_ROCK_B);
            sFlight->nextSpawn += 72;
        }
    }
    // A wave every so often, closer together the further you get
    else if (distance + 190 > sFlight->nextSpawn)
    {
        s32 at = sFlight->nextSpawn;
        s32 lane = (s32)(Random() % 101) - 50;

        if (Random() % 4 == 0)
        {
            for (u32 i = 0; i < 4; i++)
                SpawnArcadeObject(at + i * 26, lane, COURSE_ORB);
        }
        else
        {
            SpawnArcadeObject(at, lane, Random() % 2 ? COURSE_ROCK_A : COURSE_ROCK_B);
            if (distance > 4000 && (distance > 14000 || Random() % 3 == 0))
                SpawnArcadeObject(at + 20, lane > 0 ? lane - 55 : lane + 55, COURSE_ROCK_A);
        }
        sFlight->nextSpawn += max(46, 170 - distance / 110);
    }

    // Fire
    if (sFlight->fireDelay)
        sFlight->fireDelay--;
    if ((sFlight->demo ? DemoAims() : JOY_HELD(A_BUTTON)) && sFlight->fireDelay == 0 && !sFlight->gameOver)
    {
        for (u32 i = 0; i < ARCADE_BOLTS; i++)
        {
            struct Sprite *bolt = &gSprites[sFlight->boltSprites[i]];

            if (!bolt->invisible)
                continue;
            bolt->invisible = FALSE;
            bolt->x = shipX;
            bolt->y = shipY - 34;
            sFlight->fireDelay = sFlight->demo ? 6 : 14;
            if (!sFlight->demo)
                PlaySE(SE_M_LOCK_ON);
            break;
        }
    }
    for (u32 i = 0; i < ARCADE_BOLTS; i++)
    {
        struct Sprite *bolt = &gSprites[sFlight->boltSprites[i]];

        if (bolt->invisible)
            continue;
        bolt->y -= sFlight->demo ? 10 : 6;
        if (bolt->y < 8)
            bolt->invisible = TRUE;
    }

    for (u32 i = 0; i < COURSE_SPRITES; i++)
    {
        struct Sprite *sprite;
        bool32 rock = sFlight->arcadeObjects[i].kind != COURSE_ORB;
        s32 dx, dy;

        if (sFlight->courseSprites[i] == SPRITE_NONE)
            continue;
        sprite = &gSprites[sFlight->courseSprites[i]];
        sprite->x = TunnelCentre(sFlight->arcadeObjects[i].distance) + sFlight->arcadeObjects[i].offset;
        sprite->y = DISPLAY_HEIGHT - (sFlight->arcadeObjects[i].distance - distance);
        dx = abs(sprite->x - shipX);
        dy = abs(sprite->y - shipY);
        if (sprite->y > DISPLAY_HEIGHT + 20)
        {
            RemoveArcadeObject(i);
            continue;
        }
        if (sFlight->gameOver)
            continue;
        if (!rock && dx < 30 && dy < 26)
        {
            PlaySE(SE_PIN);
            SpawnSparks(sprite->x, sprite->y, 4);
            RemoveArcadeObject(i);
            AddScore(20);
            continue;
        }
        if (rock)
        {
            for (u32 j = 0; j < ARCADE_BOLTS; j++)
            {
                struct Sprite *bolt = &gSprites[sFlight->boltSprites[j]];

                if (!bolt->invisible && sprite->y > 0 && abs(bolt->x - sprite->x) < 19 && abs(bolt->y - sprite->y) < 18)
                {
                    bolt->invisible = TRUE;
                    PlaySE(SE_M_ROCK_THROW);
                    SpawnSparks(sprite->x, sprite->y, 7);
                    RemoveArcadeObject(i);
                    if (!sFlight->demo)
                        AddScore(50);
                    break;
                }
            }
            if (sFlight->courseSprites[i] != SPRITE_NONE && !sFlight->invulnerable && !sFlight->demo && dx + dy < 34 && dx < 26 && dy < 24)
            {
                HitSomething(sprite->x < shipX ? 0x180 : -0x180);
                sFlight->shields--;
                DrawShields();
                if (sFlight->shields == 0)
                    ArcadeGameOver();
            }
        }
    }
    if (sFlight->demo)
        return;
    if (!sFlight->gameOver && sFlight->timer % 30 == 0)
        AddScore(sFlight->boosting ? 4 : 2);
    if (!sFlight->scoreDrawn && sFlight->timer % 4 == 0)
    {
        DrawScore();
        sFlight->scoreDrawn = TRUE;
    }

    if (!sFlight->gameOver && JOY_NEW(START_BUTTON))
        ArcadeGameOver();
    else if (sFlight->gameOver != 0 && sFlight->gameOver < 60)
        sFlight->gameOver++;
    else if (sFlight->gameOver >= 60 && JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON))
        sFlight->leaving = TRUE;
}

static void UpdateCourse(void)
{
    s32 distance = sFlight->distance >> 8;
    s32 shipX = sFlight->x >> 8;
    s32 shipY = sFlight->y >> 8;

    while (sFlight->nextObject < ARRAY_COUNT(sCourse) && sCourse[sFlight->nextObject].distance < distance + 180)
    {
        const struct CourseObject *object = &sCourse[sFlight->nextObject];
        u32 slot;

        for (slot = 0; slot < COURSE_SPRITES; slot++)
        {
            if (sFlight->courseSprites[slot] == SPRITE_NONE)
                break;
        }
        if (slot == COURSE_SPRITES)
            break;
        if (object->kind == COURSE_ORB)
        {
            sFlight->courseSprites[slot] = AddSprite(TAG_ORB, TAG_SHIP, &sOam_16x16, 0, -32, 4);
        }
        else
        {
            sFlight->courseSprites[slot] = AddSprite(TAG_ROCK, TAG_ROCK, &sOam_32x32, 0, -32, 5);
            UseMatrix(sFlight->courseSprites[slot], object->kind == COURSE_ROCK_A ? MATRIX_ROCK_A : MATRIX_ROCK_B, ST_OAM_AFFINE_NORMAL);
        }
        sFlight->courseIds[slot] = sFlight->nextObject++;
    }

    for (u32 i = 0; i < COURSE_SPRITES; i++)
    {
        const struct CourseObject *object;
        struct Sprite *sprite;
        s32 dx, dy;

        if (sFlight->courseSprites[i] == SPRITE_NONE)
            continue;
        object = &sCourse[sFlight->courseIds[i]];
        sprite = &gSprites[sFlight->courseSprites[i]];
        sprite->x = TunnelCentre(object->distance) + (sFlight->destination == SHIP_AT_NEBULANE ? -object->offset : object->offset);
        sprite->y = DISPLAY_HEIGHT - (object->distance - distance);
        dx = abs(sprite->x - shipX);
        dy = abs(sprite->y - shipY);
        if (sprite->y > DISPLAY_HEIGHT + 20)
        {
            sprite->oam.affineMode = ST_OAM_AFFINE_OFF; // the matrix is shared
            DestroySprite(sprite);
            sFlight->courseSprites[i] = SPRITE_NONE;
        }
        else if (object->kind == COURSE_ORB && dx < 30 && dy < 26)
        {
            sFlight->orbs++;
            if (!sFlight->demo)
                PlaySE(SE_PIN);
            SpawnSparks(sprite->x, sprite->y, 5);
            DestroySprite(sprite);
            sFlight->courseSprites[i] = SPRITE_NONE;
            if (!sFlight->demo)
                DrawOrbCount();
        }
        else if (object->kind != COURSE_ORB && !sFlight->invulnerable && !sFlight->landing && !sFlight->demo && dx + dy < 40 && dx < 32 && dy < 28)
        {
            HitSomething(sprite->x < shipX ? 0x280 : -0x280);
        }
    }
}

// Hands off the D-pad, the ship follows the tunnel by itself
static s32 AutoPilot(void)
{
    s32 aim = TunnelCentre((sFlight->distance >> 8) + DISPLAY_HEIGHT - (sFlight->y >> 8) + 24) - (sFlight->x >> 8);

    return abs(aim) < 20 ? 0 : Clamp(aim * 8, -0x140, 0x140);
}

static void UpdateWarpScene(void)
{
    s32 centre, topSpeed, targetX = 0, targetY = 0;

    sFlight->boosting = FALSE;
    if (sFlight->landing)
    {
        // Out of the far end
        topSpeed = 0x900;
        sFlight->vx = Approach(sFlight->vx, 0, 0x20);
        sFlight->vy -= 0x18;
        sFlight->x += ((120 << 8) - sFlight->x) / 16;
        if ((sFlight->y >> 8) < -50)
            sFlight->leaving = TRUE;
    }
    else
    {
        topSpeed = 0x2C0;
        if (sFlight->arcade)
            topSpeed += min(0x500, (sFlight->distance >> 8) / 24); // it gets faster
        if (sFlight->gameOver)
            topSpeed = 0x100;
        else if (JOY_HELD(B_BUTTON))
        {
            topSpeed = sFlight->arcade ? topSpeed + 0x140 : 0x500;
            sFlight->boosting = TRUE;
            if (JOY_NEW(B_BUTTON))
                PlaySE(SE_M_SKY_UPPERCUT);
        }
        if (sFlight->demo)
        {
            topSpeed = 0x500;
            sFlight->boosting = TRUE;
            targetX = DemoSteering();
        }
        else if (JOY_HELD(DPAD_LEFT))
            targetX = -0x220;
        else if (JOY_HELD(DPAD_RIGHT))
            targetX = 0x220;
        if (sFlight->demo)
            ;
        else if (JOY_HELD(DPAD_UP))
            targetY = -0x1C0;
        else if (JOY_HELD(DPAD_DOWN))
            targetY = 0x1C0;
        if (sFlight->timer < (sFlight->demo ? 26 : 50))
            targetY = -0x1C0; // flies itself in from below
        if (sFlight->timer >= 50 && targetX == 0 && !sFlight->demo && !sFlight->arcade)
            targetX = AutoPilot();
        // Quick to answer, and quick to stop when the D-pad is let go
        sFlight->vx = Approach(sFlight->vx, targetX, 0x58);
        sFlight->vy = Approach(sFlight->vy, targetY, 0x48);
    }
    sFlight->speed = Approach(sFlight->speed, topSpeed, sFlight->landing ? 0x20 : 0x0C);
    sFlight->distance += sFlight->speed;
    sFlight->x += sFlight->vx;
    sFlight->y += sFlight->vy;
    if (!sFlight->landing)
    {
        if (sFlight->timer >= 50)
            sFlight->y = Clamp(sFlight->y, 44 << 8, 124 << 8);

        centre = TunnelCentre((sFlight->distance >> 8) + DISPLAY_HEIGHT - (sFlight->y >> 8));
        if (sFlight->x < (centre - TUNNEL_HALF) << 8)
        {
            sFlight->x = (centre - TUNNEL_HALF) << 8;
            if (!sFlight->invulnerable && !sFlight->demo && !sFlight->arcade)
                HitSomething(0x300);
        }
        else if (sFlight->x > (centre + TUNNEL_HALF) << 8)
        {
            sFlight->x = (centre + TUNNEL_HALF) << 8;
            if (!sFlight->invulnerable && !sFlight->demo && !sFlight->arcade)
                HitSomething(-0x300);
        }
        if (!sFlight->arcade && (sFlight->distance >> 8) >= SHIP_WARP_LENGTH - 60)
        {
            sFlight->landing = TRUE;
            PlaySE(SE_M_HYPER_BEAM);
        }
    }
    sFlight->bank = Approach(sFlight->bank, sFlight->vx * 14 / 0x2A0, 1);
    if (sFlight->invulnerable)
        sFlight->invulnerable--;
    if (sFlight->shake)
        sFlight->shake--;
    if (sFlight->hintShown && !sFlight->demo && sFlight->timer > 220 && !sFlight->gameOver)
    {
        ClearWindowTilemap(WIN_BOTTOM);
        ScheduleBgCopyTilemapToVram(0);
        sFlight->hintShown = FALSE;
    }
    if (sFlight->arcade || sFlight->demo)
        UpdateArcade();
    else
        UpdateCourse();
    UpdateSparks();
    if (!sFlight->demo && !sFlight->arcade)
        DrawProgress();
    PlaceShip(sFlight->x >> 8, sFlight->y >> 8);
    if (sFlight->gameOver)
    {
        gSprites[sFlight->shipSprites[0]].invisible = TRUE;
        gSprites[sFlight->fireSprites[0]].invisible = gSprites[sFlight->fireSprites[1]].invisible = TRUE;
    }
    FillTunnelBend();
}

// ---- scene 3: open space ----

static void InitSpaceScene(void)
{
    LoadSpriteSheets(sSheets_Common);
    LoadSpriteSheets(sSheets_Space);
    LoadSpritePalettes(sPalettes_Flight);
    sFlight->shipSprites[0] = AddSprite(TAG_SHIP, TAG_SHIP, &sOam_64x64, -40, 100, 2);
    UseMatrix(sFlight->shipSprites[0], MATRIX_SHIP, ST_OAM_AFFINE_NORMAL);
    for (u32 i = 0; i < 2; i++)
    {
        sFlight->fireSprites[i] = AddSprite(TAG_FIRE, TAG_SHIP, &sOam_16x32, -40, 100, 3);
        UseMatrix(sFlight->fireSprites[i], MATRIX_FIRE, ST_OAM_AFFINE_DOUBLE);
    }
    for (u32 i = 0; i < SPARK_SPRITES; i++)
    {
        sFlight->sparkSprites[i] = AddSprite(TAG_SPARK, TAG_SHIP, &sOam_8x8, 0, 0, 0);
        gSprites[sFlight->sparkSprites[i]].invisible = TRUE;
    }
    for (u32 i = 0; i < 4; i++)
    {
        sFlight->targetSprites[i] = AddSprite(TAG_TARGET, TAG_SHIP, &sOam_32x32, 0, 0, 5);
        gSprites[sFlight->targetSprites[i]].hFlip = i & 1;
        gSprites[sFlight->targetSprites[i]].vFlip = i >> 1;
        gSprites[sFlight->targetSprites[i]].oam.matrixNum = ((i & 1) << 3) | ((i >> 1) << 4);
    }
    sFlight->planetSprites[0] = AddSprite(sDestinations[sFlight->destination].planetTag, sDestinations[sFlight->destination].planetTag, &sOam_64x64, 0, 0, 10);
    sFlight->planetSprites[1] = AddSprite(sDestinations[sFlight->origin].planetTag, sDestinations[sFlight->origin].planetTag, &sOam_64x64, 0, 0, 10);
    for (u32 i = 0; i < ALIEN_SPRITES; i++)
        sFlight->alienSprites[i] = AddSprite(TAG_ALIEN, TAG_ALIEN, &sOam_32x16, 0, 0, 12);
    for (u32 i = 0; i < STAR_SPRITES; i++)
        sFlight->starSprites[i] = AddSprite(TAG_STAR, TAG_STAR, &sOam_8x8, 0, 0, 14);
    for (u32 i = 0; i < METEOR_SPRITES; i++)
    {
        sFlight->meteorSprites[i] = AddSprite(TAG_STAR, TAG_STAR, &sOam_8x8, 0, 0, 13);
        gSprites[sFlight->meteorSprites[i]].invisible = TRUE;
    }
    sFlight->x = 40 << 8;
    sFlight->y = 120 << 8;
    sFlight->vx = 0x380;
    sFlight->vy = 0;
    sFlight->view = sFlight->newView = VIEW_RIGHT;
    sFlight->scale = 0x100;
    sFlight->bank = 0;
    DrawPlanetPanel(FALSE);
    PutWindowTilemap(WIN_LEFT);
}

static void PutInSpace(u8 spriteId, s32 x, s32 y)
{
    struct Sprite *sprite = &gSprites[spriteId];

    sprite->x = x;
    sprite->y = y;
    sprite->invisible = (x < -40 || x > DISPLAY_WIDTH + 40 || y < -40 || y > DISPLAY_HEIGHT + 40);
}

// Eight headings. A new one has to be held for a few frames, so letting go of a diagonal never flashes by.
static void SteerShip(s32 x, s32 y)
{
    u32 view;

    if (x == 0 && y == 0)
    {
        sFlight->newView = sFlight->view;
        return;
    }
    if (y == 0)
        view = x < 0 ? VIEW_LEFT : VIEW_RIGHT;
    else if (x == 0)
        view = y < 0 ? VIEW_UP : VIEW_DOWN;
    else if (y < 0)
        view = x < 0 ? VIEW_UP_LEFT : VIEW_UP_RIGHT;
    else
        view = x < 0 ? VIEW_DOWN_LEFT : VIEW_DOWN_RIGHT;

    if (view != sFlight->newView)
    {
        sFlight->newView = view;
        sFlight->newViewTimer = 0;
    }
    else if (view != sFlight->view && ++sFlight->newViewTimer >= 4)
    {
        sFlight->view = view;
        sFlight->bank = 0;
    }
}

// A shooting star now and then: a bright head and a tail of smaller lights
static void UpdateMeteor(void)
{
    static const u8 sFrames[METEOR_SPRITES] = {2, 1, 1, 0, 0};
    u32 timer = sFlight->timer % 260;
    u32 round = sFlight->timer / 260;

    for (u32 i = 0; i < METEOR_SPRITES; i++)
    {
        s32 t = (s32)timer - 90 - i;
        struct Sprite *sprite = &gSprites[sFlight->meteorSprites[i]];

        sprite->invisible = t < 0 || t > 34;
        sprite->x = 20 + (round * 97) % 150 + t * 5;
        sprite->y = 6 + (round * 37) % 40 + t * 2;
        sprite->data[0] = sFrames[i];
    }
}

static void UpdateSpaceScene(void)
{
    s32 planetX, planetY, dx, dy, reach;
    s32 targetX = 0, targetY = 0;
    bool32 inRange;

    if (sFlight->landing)
    {
        // Dive at the planet, getting smaller
        sFlight->x += ((GOAL_X << 8) - sFlight->x) / 12;
        sFlight->y += ((GOAL_Y << 8) - sFlight->y) / 12;
        sFlight->scale += 14;
        if (sFlight->scale > 0x500)
            sFlight->leaving = TRUE;
    }
    else
    {
        if (sFlight->timer < 26)
        {
            targetX = 0x380;
        }
        else
        {
            if (JOY_HELD(DPAD_LEFT))
                targetX = -0x260;
            else if (JOY_HELD(DPAD_RIGHT))
                targetX = 0x260;
            if (JOY_HELD(DPAD_UP))
                targetY = -0x220;
            else if (JOY_HELD(DPAD_DOWN))
                targetY = 0x220;
            if (JOY_HELD(B_BUTTON))
            {
                targetX = targetX * 3 / 2;
                targetY = targetY * 3 / 2;
            }
            SteerShip(targetX, targetY);
        }
        sFlight->vx = Approach(sFlight->vx, targetX, 0x34);
        sFlight->vy = Approach(sFlight->vy, targetY, 0x34);
        sFlight->x = Clamp(sFlight->x + sFlight->vx, 34 << 8, (SPACE_WIDTH - 34) << 8);
        sFlight->y = Clamp(sFlight->y + sFlight->vy, 30 << 8, (SPACE_HEIGHT - 72) << 8);
        // A little lean while it drifts sideways; the diagonal views are drawn leaning already
        if (sFlight->view >= VIEW_UP_LEFT)
            targetX = 0;
        else if (sFlight->view >= VIEW_LEFT)
            targetX = sFlight->vy * (sFlight->view == VIEW_LEFT ? -5 : 5) / 0x220;
        else
            targetX = sFlight->vx * (sFlight->view == VIEW_DOWN ? -5 : 5) / 0x260;
        sFlight->bank = Approach(sFlight->bank, targetX, 1);
    }

    sFlight->cameraX = Clamp((sFlight->x >> 8) - 120, 0, SPACE_WIDTH - DISPLAY_WIDTH);
    sFlight->cameraY = Clamp((sFlight->y >> 8) - 80, 0, SPACE_HEIGHT - DISPLAY_HEIGHT);
    sFlight->bgX = sFlight->cameraX * 16 / (SPACE_WIDTH - DISPLAY_WIDTH);
    sFlight->bgY = sFlight->cameraY * 16 / (SPACE_HEIGHT - DISPLAY_HEIGHT);

    planetX = GOAL_X - sFlight->cameraX;
    planetY = GOAL_Y - sFlight->cameraY;
    PutInSpace(sFlight->planetSprites[0], planetX, planetY);
    PutInSpace(sFlight->planetSprites[1], START_X - sFlight->cameraX, START_Y - sFlight->cameraY);

    dx = abs((sFlight->x >> 8) - GOAL_X);
    dy = abs((sFlight->y >> 8) - GOAL_Y);
    inRange = dx < LAND_RANGE && dy < LAND_RANGE;
    if (!sFlight->landing)
    {
        if (inRange != sFlight->inRange)
        {
            DrawPlanetPanel(inRange);
            if (inRange)
                PlaySE(SE_SELECT);
        }
        if (inRange && JOY_NEW(A_BUTTON))
        {
            sFlight->landing = TRUE;
            PlaySE(SE_M_HYPER_BEAM);
        }
    }

    // The corner marks breathe, and close in once you can land
    reach = (inRange ? 26 : 31) + (gSineTable[(sFlight->timer * 4) & 0xFF] >> 7);
    for (u32 i = 0; i < 4; i++)
        PutInSpace(sFlight->targetSprites[i], planetX + ((i & 1) ? reach : -reach), planetY + ((i >> 1) ? reach : -reach));

    for (u32 i = 0; i < ALIEN_SPRITES; i++)
    {
        static const struct { s16 y; s8 speed; u8 frame; u16 start; } sAliens[ALIEN_SPRITES] =
        {
            {28, 5, 0, 120}, {66, -9, 2, 460}, {204, 14, 3, 40},
        };
        s32 span = SPACE_WIDTH + 200;
        s32 x = (sAliens[i].start + ((s32)sFlight->timer * sAliens[i].speed >> 4)) % span;

        if (x < 0)
            x += span;
        PutInSpace(sFlight->alienSprites[i], x - 100 - sFlight->cameraX * 3 / 4, sAliens[i].y - sFlight->cameraY * 3 / 4 + Sin((sFlight->timer * 2 + i * 80) & 0xFF, 4));
        gSprites[sFlight->alienSprites[i]].data[0] = sAliens[i].frame;
    }
    for (u32 i = 0; i < STAR_SPRITES; i++)
    {
        s32 depth = 1 + i % 3;
        s32 x = (i * 83 - sFlight->cameraX * depth / 2 - (sFlight->timer >> 3) * depth / 2) % 256;
        s32 y = (i * 47 - sFlight->cameraY * depth / 2) % 176;

        PutInSpace(sFlight->starSprites[i], (x < 0 ? x + 256 : x) - 8, (y < 0 ? y + 176 : y) - 8);
    }
    UpdateMeteor();
    PlaceShip((sFlight->x >> 8) - sFlight->cameraX, (sFlight->y >> 8) - sFlight->cameraY);
}

// ---- every frame, after the sprite engine has had its turn ----

static void PoseSprites(void)
{
    static const u8 sTwinkle[] = {0, 0, 1, 2, 1, 0, 0, 0};
    static const u8 sFireAngle[] = {[VIEW_UP] = 0, [VIEW_DOWN] = 128, [VIEW_LEFT] = 192, [VIEW_RIGHT] = 64, [VIEW_UP_LEFT] = 224, [VIEW_UP_RIGHT] = 32, [VIEW_DOWN_LEFT] = 160, [VIEW_DOWN_RIGHT] = 96};
    u32 flicker = (sFlight->timer / 3) % 3;

    if (sFlight->scene == SCENE_LAUNCH || sFlight->scene == SCENE_LAND)
    {
        u32 closed = PadTime() >= PAD_DOOR_SHUT; // the second drawing has the ramp in and the pilot aboard

        for (u32 i = 0; i < 4; i++)
            SetFrame(sFlight->shipSprites[i], (closed * 4 + i) * 64);
        for (u32 i = 4; i < 6; i++)
            SetFrame(sFlight->shipSprites[i], (closed * 2 + i - 4) * 32);
        for (u32 i = 0; i < 2; i++)
            SetFrame(sFlight->fireSprites[i], (PadTime() < PAD_LIFT ? 0 : flicker) * 8);
        for (u32 i = 0; i < SPARK_SPRITES; i++)
            SetFrame(sFlight->sparkSprites[i], min(gSprites[sFlight->sparkSprites[i]].data[0] / 6, 2));
        return;
    }
    if (sFlight->scene == SCENE_LEAVE || sFlight->scene == SCENE_ENTER)
    {
        for (u32 i = 0; i < (sFlight->scene == SCENE_LEAVE ? 4 : 2); i++)
            SetFrame(sFlight->shipSprites[i], i * 64);
        SetFrame(sFlight->fireSprites[0], ((sFlight->timer / 3) & 1) * 64);
        return;
    }

    SetFrame(sFlight->shipSprites[0], sFlight->view * 64);
    SetRotation(MATRIX_SHIP, sFlight->bank, sFlight->scale);
    if (sFlight->boosting || sFlight->landing)
        flicker = 1 + (flicker & 1);
    for (u32 i = 0; i < 2; i++)
        SetFrame(sFlight->fireSprites[i], flicker * 8);
    SetRotation(MATRIX_FIRE, sFireAngle[sFlight->view] + sFlight->bank, sFlight->boosting ? 0xB0 : sFlight->scale);
    for (u32 i = 0; i < SPARK_SPRITES; i++)
        SetFrame(sFlight->sparkSprites[i], min(gSprites[sFlight->sparkSprites[i]].data[0] / 6, 2));

    if (sFlight->scene == SCENE_WARP)
    {
        SetRotation(MATRIX_ROCK_A, sFlight->timer, 0x100);
        SetRotation(MATRIX_ROCK_B, -(s32)sFlight->timer * 3 / 2, 0x100);
        for (u32 i = 0; i < COURSE_SPRITES; i++)
        {
            if (sFlight->courseSprites[i] == SPRITE_NONE)
                continue;
            switch (sCourse[sFlight->courseIds[i]].kind)
            {
            case COURSE_ORB:
                SetFrame(sFlight->courseSprites[i], ((sFlight->timer / 6 + sFlight->courseIds[i]) & 3) * 4);
                break;
            case COURSE_ROCK_B:
                SetFrame(sFlight->courseSprites[i], 16);
                break;
            }
        }
    }
    else
    {
        for (u32 i = 0; i < STAR_SPRITES; i++)
            SetFrame(sFlight->starSprites[i], sTwinkle[(sFlight->timer / 8 + i * 5) & 7]);
        for (u32 i = 0; i < METEOR_SPRITES; i++)
            SetFrame(sFlight->meteorSprites[i], gSprites[sFlight->meteorSprites[i]].data[0]);
        for (u32 i = 0; i < ALIEN_SPRITES; i++)
        {
            u32 frame = gSprites[sFlight->alienSprites[i]].data[0];
            if (frame == 0)
                frame = (sFlight->timer / 16) & 1;
            SetFrame(sFlight->alienSprites[i], frame * 8);
        }
    }
}

// ---- running and loading scenes ----

static void VBlankCB_ShipFlight(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    if (sFlight == NULL)
        return;
    if (sFlight->scene == SCENE_WARP)
    {
        s32 distance = sFlight->distance >> 8;

        SetGpuReg(REG_OFFSET_BG1VOFS, -distance & 0xFF);
        SetGpuReg(REG_OFFSET_BG2VOFS, -(distance * 2) & 0xFF);
        ScanlineEffect_InitHBlankDmaTransfer();
    }
    else
    {
        SetGpuReg(REG_OFFSET_BG1HOFS, sFlight->bgX);
        SetGpuReg(REG_OFFSET_BG1VOFS, sFlight->bgY);
    }
}

static void CloseFlight(void)
{
    MainCallback exitCallback = sFlight->exitCallback;
    const struct Destination *world = &sDestinations[sFlight->destination];

    if (sFlight->lastScene == SCENE_LAND)
    {
        // Touched down: the ship is parked here now, and the map's own script walks the player out
        VarSet(VAR_SHIP_LOCATION, sFlight->destination);
        VarSet(VAR_SHIP_ARRIVING, 1);
        SetWarpDestination(MAP_GROUP(world->map), MAP_NUM(world->map), WARP_ID_NONE, world->x, world->y);
        WarpIntoMap();
        exitCallback = CB2_LoadMap;
    }

    SetVBlankCallback(NULL);
    ScanlineEffect_Stop();
    if (!sFlight->demo)
        gSpecialVar_Result = sFlight->arcade ? sFlight->score : sFlight->orbs;
    ResetSpriteData();
    FreeAllSpritePalettes();
    FreeAllWindowBuffers();
    TRY_FREE_AND_SET_NULL(sFlight);
    SetMainCallback2(exitCallback);
}

static void CB2_RunScene(void)
{
    bool32 wasLeaving = sFlight->leaving;

    if (sFlight->leaving && !gPaletteFade.active)
    {
        if (sFlight->scene == sFlight->lastScene)
        {
            CloseFlight();
            return;
        }
        SetVBlankCallback(NULL);
        ScanlineEffect_Stop();
        FreeAllWindowBuffers();
        sFlight->scene++;
        gMain.state = 0;
        SetMainCallback2(CB2_LoadScene);
        return;
    }

    sFlight->timer++;
    switch (sFlight->scene)
    {
    case SCENE_LAUNCH:
    case SCENE_LAND:
        UpdatePadScene();
        break;
    case SCENE_WARP:
        UpdateWarpScene();
        break;
    case SCENE_SPACE:
        UpdateSpaceScene();
        break;
    default:
        UpdatePictureScene();
        break;
    }
    if (sFlight->demo && sFlight->leaving && JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON | SELECT_BUTTON))
    {
        // Pressed during a cut: stop after this scene
        gSpecialVar_Result = TRUE;
        sFlight->lastScene = sFlight->scene;
    }
    if (sFlight->demo && !sFlight->leaving)
    {
        if (sFlight->demoSkip || JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON | SELECT_BUTTON))
        {
            gSpecialVar_Result = TRUE;
            sFlight->lastScene = sFlight->scene;
            sFlight->leaving = TRUE;
        }
        else if (sFlight->scene == SCENE_WARP && gMain.vblankCounter1 >= sFlight->demoEnd)
        {
            sFlight->leaving = TRUE;
        }
    }
    if (wasLeaving)
    {
        sFlight->leaving = TRUE;
    }
    else if (sFlight->leaving)
    {
        // White light between scenes, black at the very end
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, sFlight->scene == sFlight->lastScene && !sFlight->demo ? RGB_BLACK : RGB_WHITE);
        if (sFlight->scene == sFlight->lastScene && !sFlight->demo)
            FadeOutBGM(2);
    }
    RunTasks();
    AnimateSprites();
    PoseSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void LoadPicture(const u32 *tiles, u32 tilesSize, const u16 *map, const u16 *palette, u32 paletteSize, bool32 mirror)
{
    // The copy queue never runs a request over 40 KB, so these go in halves
    LoadBgTiles(1, tiles, min(tilesSize, 0x6000), 0);
    if (tilesSize > 0x6000)
        LoadBgTiles(1, tiles + 0x6000 / 4, tilesSize - 0x6000, 0x6000 / TILE_SIZE_8BPP);
    for (u32 y = 0; y < 32; y++)
    {
        // The pictures are 30 tiles wide
        for (u32 x = 0; x < 32; x++)
            sFlight->tilemaps[1][y * 32 + x] = (mirror && x < 30) ? map[y * 32 + 29 - x] ^ BG_TILE_H_FLIP(0) : map[y * 32 + x];
    }
    LoadPalette(palette, BG_PLTT_ID(1), paletteSize);
}

static void CB2_LoadScene(void)
{
    bool32 warp = sFlight->scene == SCENE_WARP;
    const struct Destination *world = &sDestinations[sFlight->scene <= SCENE_LEAVE ? sFlight->origin : sFlight->destination];

    if (JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON | SELECT_BUTTON))
        sFlight->demoSkip = TRUE; // only the opening looks at this

    switch (gMain.state)
    {
    case 0:
        SetVBlankHBlankCallbacksToNull();
        ClearScheduledBgCopiesToVram();
        ScanlineEffect_Stop();
        SetGpuReg(REG_OFFSET_DISPCNT, 0);
        DmaClearLarge16(3, (void *)VRAM, VRAM_SIZE, 0x1000);
        ResetPaletteFade();
        ResetTasks();
        ResetSpriteData();
        FreeAllSpritePalettes();
        // Hold the colour the last scene ended on while this one loads
        FillPalette(sFlight->scene == sFlight->firstScene && !sFlight->demo ? RGB_BLACK : RGB_WHITE, 0, PLTT_SIZE);
        CpuFill16(sFlight->scene == sFlight->firstScene && !sFlight->demo ? RGB_BLACK : RGB_WHITE, (void *)PLTT, PLTT_SIZE);
        gMain.state++;
        break;
    case 1:
        ResetAllBgsCoordinates();
        ResetBgsAndClearDma3BusyFlags(0);
        if (warp)
            InitBgsFromTemplates(0, sBgTemplates_Warp, ARRAY_COUNT(sBgTemplates_Warp));
        else
            InitBgsFromTemplates(0, sBgTemplates_Picture, ARRAY_COUNT(sBgTemplates_Picture));
        SetBgTilemapBuffer(1, sFlight->tilemaps[1]);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDALPHA, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
        switch (sFlight->scene)
        {
        case SCENE_LAUNCH:
        case SCENE_LAND:
            LoadPicture(world->padTiles, world->padSize, world->padMap, world->padPal, world->padPalSize, FALSE);
            break;
        case SCENE_LEAVE:
        case SCENE_ENTER:
            // The ship flies up to the right when it leaves and down to the right when it comes in
            LoadPicture(world->skyTiles, world->skySize, world->skyMap, world->skyPal, world->skyPalSize, world->horizonOnLeft != (sFlight->scene == SCENE_LEAVE));
            break;
        case SCENE_WARP:
            SetBgTilemapBuffer(2, sFlight->tilemaps[2]);
            LoadBgTiles(1, sWalls_Gfx, sizeof(sWalls_Gfx), 0);
            LoadBgTiles(2, sStreaks_Gfx, sizeof(sStreaks_Gfx), 0);
            CpuCopy16(sWalls_Map, sFlight->tilemaps[1], 0x800);
            CpuCopy16(sStreaks_Map, sFlight->tilemaps[2], 0x800);
            LoadPalette(sWalls_Pal, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
            LoadPalette(sStreaks_Pal, BG_PLTT_ID(1), PLTT_SIZE_4BPP);
            ScheduleBgCopyTilemapToVram(2);
            break;
        case SCENE_SPACE:
            LoadPicture(gShipSpace_Gfx, sizeof(gShipSpace_Gfx), gShipSpace_Map, gShipSpace_Pal, sizeof(gShipSpace_Pal), FALSE);
            break;
        }
        ScheduleBgCopyTilemapToVram(1);
        gMain.state++;
        break;
    case 2:
        sFlight->timer = sFlight->demo && sFlight->scene == SCENE_LEAVE ? 86 : 0; // the opening has no time to wait
        sFlight->leaving = FALSE;
        sFlight->landing = FALSE;
        sFlight->boosting = FALSE;
        sFlight->invulnerable = 0;
        sFlight->shake = 0;
        LoadPalette(sPanel_Pal, BG_PLTT_ID(15), PLTT_SIZE_4BPP);
        if (warp || sFlight->scene == SCENE_SPACE)
        {
            InitWindows(warp ? sWindowTemplates : sWindowTemplates_Space);
            DeactivateAllTextPrinters();
            ScheduleBgCopyTilemapToVram(0);
        }
        for (u32 i = 0; i < MATRIX_COUNT; i++)
            AllocOamMatrix(); // 0 to 3, straight after a reset
        switch (sFlight->scene)
        {
        case SCENE_LAUNCH:
        case SCENE_LAND:
            InitPadScene();
            break;
        case SCENE_WARP:
            InitWarpScene();
            break;
        case SCENE_SPACE:
            InitSpaceScene();
            break;
        default:
            InitPictureScene();
            break;
        }
        gMain.state++;
        break;
    case 3:
        DoScheduledBgTilemapCopiesToVram();
        gMain.state++;
        break;
    default:
        if (IsDma3ManagerBusyWithBgCopy())
            break;
        BlendPalettes(PALETTES_ALL, 16, sFlight->scene == sFlight->firstScene && !sFlight->demo ? RGB_BLACK : RGB_WHITE);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, sFlight->scene == sFlight->firstScene && !sFlight->demo ? RGB_BLACK : RGB_WHITE);
        if (warp)
        {
            struct ScanlineEffectParams params =
            {
                .dmaDest = &REG_BG1HOFS,
                .dmaControl = SCANLINE_EFFECT_DMACNT_16BIT,
                .initState = 1,
            };

            ScanlineEffect_Clear();
            FillTunnelBend();
            gScanlineEffect.srcBuffer ^= 1;
            FillTunnelBend();
            ScanlineEffect_SetParams(params);
            if (!sFlight->demo)
                PlayBGM(MUS_CYCLING);
        }
        if ((warp || sFlight->scene == SCENE_SPACE) && !sFlight->demo)
            ShowBg(0);
        ShowBg(1);
        if (warp)
            ShowBg(2);
        SetVBlankCallback(VBlankCB_ShipFlight);
        SetMainCallback2(CB2_RunScene);
        break;
    }
}

// The whole trip ends on the destination's map. Without the pads it is only a joyride and ends in exitCallback.
void StartShipFlight(MainCallback exitCallback, u32 origin, u32 destination, bool32 withPads)
{
    sFlight = AllocZeroed(sizeof(*sFlight));
    if (sFlight == NULL)
    {
        SetMainCallback2(exitCallback);
        return;
    }
    sFlight->exitCallback = exitCallback;
    sFlight->origin = origin < ARRAY_COUNT(sDestinations) ? origin : SHIP_AT_NEBULANE;
    sFlight->destination = destination < ARRAY_COUNT(sDestinations) ? destination : SHIP_AT_VERDANT;
    sFlight->firstScene = withPads ? SCENE_LAUNCH : SCENE_LEAVE;
    sFlight->lastScene = withPads ? SCENE_LAND : SCENE_ENTER;
    sFlight->scene = sFlight->firstScene;
    gMain.state = 0;
    SetMainCallback2(CB2_LoadScene);
}

// For the opening: take off and warp until vblankCounter1 reaches endFrame. VAR_RESULT is TRUE if a key cut it short.
void StartShipDemo(MainCallback exitCallback, u32 endFrame)
{
    gSpecialVar_Result = FALSE;
    StartShipFlight(exitCallback, SHIP_AT_NEBULANE, SHIP_AT_VERDANT, FALSE);
    if (sFlight == NULL)
        return;
    sFlight->demo = TRUE;
    sFlight->demoEnd = endFrame;
    sFlight->lastScene = SCENE_WARP;
}

static void Task_StartFromField(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        CleanupOverworldWindowsAndTilemaps();
        DestroyTask(taskId);
        StartShipFlight(CB2_ReturnToFieldContinueScriptPlayMapMusic, gSpecialVar_0x8004 ? VarGet(VAR_SHIP_LOCATION) : SHIP_AT_NEBULANE, gSpecialVar_0x8005, gSpecialVar_0x8004);
    }
}

// callnative Script_FlyShip, then waitstate. VAR_0x8005 is the destination (see SHIP_AT_). With VAR_0x8004 = 1 it is
// the real trip: it starts on the pad, and lands on the other world's map. With 0 it only shows the flight. VAR_RESULT comes back holding the orbs collected.
void Script_FlyShip(void)
{
    LockPlayerFieldControls();
    FadeOutBGM(1);
    FadeScreen(FADE_TO_BLACK, 0);
    CreateTask(Task_StartFromField, 0);
}

// ---- the arcade cabinet ----

static void Task_StartArcade(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        CleanupOverworldWindowsAndTilemaps();
        DestroyTask(taskId);
        StartShipFlight(CB2_ReturnToFieldContinueScriptPlayMapMusic, SHIP_AT_NEBULANE, SHIP_AT_NEON_CITY, FALSE);
        if (sFlight == NULL)
            return;
        sFlight->arcade = TRUE;
        sFlight->scene = sFlight->firstScene = sFlight->lastScene = SCENE_WARP;
    }
}

// callnative Script_StarPilot, then waitstate. VAR_RESULT comes back holding the score; the best is kept in VAR_ARCADE_BEST.
void Script_StarPilot(void)
{
    LockPlayerFieldControls();
    FadeOutBGM(1);
    FadeScreen(FADE_TO_BLACK, 0);
    CreateTask(Task_StartArcade, 0);
}
