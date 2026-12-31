#include "global.h"
#include "bg.h"
#include "event_data.h"
#include "field_weather.h"
#include "gpu_regs.h"
#include "hover_race.h"
#include "international_string_util.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "overworld.h"
#include "palette.h"
#include "player_colors.h"
#include "random.h"
#include "scanline_effect.h"
#include "script.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "trig.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// The hoverboard race: a track in perspective, bent line by line. The track picture holds two versions of every
// line, light and dark. Which one a line shows depends on how far along the track it is, and that makes it move.
//
// Distances are in track units (a stripe is 64 long), sideways positions in pixels at the player's line.

#define TAG_RIDER    0x5400 // and the three rivals after it
#define TAG_PROPS    0x5404
#define TAG_PYLON    0x5405
#define TAG_PAD      0x5406
#define TAG_BARRIER  0x5407
#define TAG_CELL     0x5408
#define TAG_BANNER   0x5409
#define TAG_COUNT    0x540A
#define TAG_SPARK    0x540B

#define HORIZON      72
#define ROAD_LINES   88
#define PLAYER_LINE  68          // lines below the horizon
#define DEPTH        (88 * 64)   // depth of a line = DEPTH / lines below the horizon
#define PLAYER_DEPTH (DEPTH / PLAYER_LINE)

#define CURVE_SHIFT  9
#define CURVE_COUNT  64
#define LAP_LENGTH   (CURVE_COUNT << CURVE_SHIFT)
#define LAPS         2
#define RACE_LENGTH  (LAP_LENGTH * LAPS)

#define EDGE         84
#define TOP_SPEED    0x1300
#define BOOST_SPEED  0x1B00
#define SLIPSTREAM   0x300
#define BOOST_TIME   70
#define MAX_CELLS    3
#define DEMO_START   16900 // two pads in a row, and then a long bend

#define RIVALS       3
#define SLOTS        9
#define PYLONS       12
#define PYLON_GAP    256
#define SPARKS       10

enum { MATRIX_PLAYER, MATRIX_RIVALS, MATRIX_SLOTS = MATRIX_RIVALS + RIVALS, MATRIX_PYLONS = MATRIX_SLOTS + SLOTS, MATRIX_COUNT = MATRIX_PYLONS + PYLONS };
enum { WIN_PLACE, WIN_CELLS, WIN_RESULT, WIN_DIGITS };
enum { STATE_COUNTDOWN, STATE_RACING, STATE_FINISHED, STATE_LEAVING };
enum { KIND_PAD, KIND_BARRIER, KIND_CELL, KIND_BANNER };

struct TrackObject
{
    u16 distance;
    s8 lane;
    u8 kind;
};

struct Rival
{
    s32 distance; // 24.8
    s32 speed;
    s16 x;        // 8.8
    s16 lane;
    u8 think;
    u8 boost;
};

struct Slot
{
    s32 distance;
    s16 lane;
    u8 kind;
    bool8 used;
    bool8 taken;
    u8 sprite;
    u8 sprite2;
};

struct HoverRace
{
    MainCallback exitCallback;
    u8 state;
    u8 raceClass;
    u8 place;
    u8 cells;
    u8 boost;
    u8 stunned;
    u8 railSound;
    u8 shake;
    u8 nextObject;
    u8 nextLap;
    bool8 newBest;
    bool8 demo;       // part of the opening: rides itself, any key ends it
    bool8 demoSkip;
    u32 demoEnd;
    u8 shownPlace;
    u16 timer;
    u16 raceTime;     // frames
    s32 distance;     // 24.8
    s32 speed;        // 24.8
    s32 x;            // 24.8
    s32 vx;           // 24.8
    s32 heading;      // 24.8, turns the city
    s16 lean;
    s16 centre[ROAD_LINES + 2];
    struct Rival rivals[RIVALS];
    struct Slot slots[SLOTS];
    u8 riderSprites[RIVALS + 1];
    u8 pylonSprites[PYLONS];
    u8 sparkSprites[SPARKS];
    u8 countSprite;
    u16 skyMap[0x400];
    u16 trackMap[0x800];
};

static EWRAM_DATA struct HoverRace *sRace = NULL;

static const u32 sSky_Gfx[] = INCBIN_U32("graphics/hover_race/sky_tiles.bin");
static const u16 sSky_Map[] = INCBIN_U16("graphics/hover_race/sky_map.bin");
static const u16 sSky_Pal[] = INCGFX_U16("graphics/hover_race/sky.pal", ".gbapal");
static const u32 sTrack_Gfx[] = INCBIN_U32("graphics/hover_race/track_tiles.bin");
static const u16 sTrack_Map[] = INCBIN_U16("graphics/hover_race/track_map.bin");
static const u16 sTrack_Pal[] = INCGFX_U16("graphics/hover_race/track.pal", ".gbapal");
static const u32 sMale_Gfx[] = INCGFX_U32("graphics/hover_race/rider_male.png", ".4bpp");
static const u16 sMale_Pal[] = INCGFX_U16("graphics/hover_race/rider_male.pal", ".gbapal");
static const u32 sFemale_Gfx[] = INCGFX_U32("graphics/hover_race/rider_female.png", ".4bpp");
static const u16 sFemale_Pal[] = INCGFX_U16("graphics/hover_race/rider_female.pal", ".gbapal");
static const u32 sNinja_Gfx[] = INCGFX_U32("graphics/hover_race/rider_ninja_boy.png", ".4bpp");
static const u16 sNinja_Pal[] = INCGFX_U16("graphics/hover_race/rider_ninja_boy.pal", ".gbapal");
static const u32 sBoy_Gfx[] = INCGFX_U32("graphics/hover_race/rider_boy_1.png", ".4bpp");
static const u16 sBoy_Pal[] = INCGFX_U16("graphics/hover_race/rider_boy_1.pal", ".gbapal");
static const u32 sGirl_Gfx[] = INCGFX_U32("graphics/hover_race/rider_girl_3.png", ".4bpp");
static const u16 sGirl_Pal[] = INCGFX_U16("graphics/hover_race/rider_girl_3.pal", ".gbapal");
static const u16 sProps_Pal[] = INCGFX_U16("graphics/hover_race/props.pal", ".gbapal");
static const u32 sPylon_Gfx[] = INCGFX_U32("graphics/hover_race/pylon.png", ".4bpp");
static const u32 sPad_Gfx[] = INCGFX_U32("graphics/hover_race/pad.png", ".4bpp");
static const u32 sBarrier_Gfx[] = INCGFX_U32("graphics/hover_race/barrier.png", ".4bpp");
static const u32 sCell_Gfx[] = INCGFX_U32("graphics/hover_race/cell.png", ".4bpp");
static const u32 sBanner_Gfx[] = INCGFX_U32("graphics/hover_race/banner.png", ".4bpp");
static const u32 sCount_Gfx[] = INCGFX_U32("graphics/hover_race/count.png", ".4bpp");
static const u32 sSpark_Gfx[] = INCGFX_U32("graphics/hover_race/spark.png", ".4bpp");

static const u16 sPanel_Pal[16] =
{
    RGB(0, 0, 0), RGB(3, 6, 13), RGB(8, 27, 31), RGB(31, 31, 31), RGB(5, 9, 17), RGB(6, 10, 18), RGB(31, 26, 8), RGB(9, 30, 19), RGB(31, 8, 23),
};
static const u8 sColor_White[] = {TEXT_COLOR_TRANSPARENT, 3, 4};
static const u8 sColor_Cyan[] = {TEXT_COLOR_TRANSPARENT, 2, 4};
static const u8 sColor_Gold[] = {TEXT_COLOR_TRANSPARENT, 6, 4};

static const u8 sText_1st[] = _("1st");
static const u8 sText_2nd[] = _("2nd");
static const u8 sText_3rd[] = _("3rd");
static const u8 sText_4th[] = _("4th");
static const u8 *const sText_Places[] = {sText_1st, sText_2nd, sText_3rd, sText_4th};
static const u8 sText_Lap[] = _("LAP {STR_VAR_1}/2");
static const u8 sText_Time[] = _("{STR_VAR_1}:{STR_VAR_2}.{STR_VAR_3}");
static const u8 sText_Win[] = _("You won the race!");
static const u8 sText_Podium[] = _("On the podium!");
static const u8 sText_Last[] = _("So close!");
static const u8 sText_YourTime[] = _("Time");
static const u8 sText_BestTime[] = _("Best");
static const u8 sText_NewBest[] = _("New best time!");
static const u8 sText_Controls[] = _("{A_BUTTON} Go   {B_BUTTON} Boost   {DPAD_LEFTRIGHT} Steer");

// How hard the track pulls to the right. One entry every 512 units, straight lines in between.
static const s8 sCurves[CURVE_COUNT] =
{
     0,  0,  0,  0,  0,  2,  5,  7,  7,  5,  2,  0,  0, -3, -7, -9,
    -9, -7, -3,  0,  0,  0,  4,  8, 10,  8,  2, -4, -8,-10, -8, -4,
     0,  0,  0,  0,  3,  5,  5,  5,  5,  5,  3,  0,  0, -5, -9, -5,
     0,  5,  9,  5,  0, -3, -6, -8, -8, -6, -3,  0,  0,  0,  0,  0,
};

static const struct TrackObject sObjects[] =
{
    { 1600, -56, KIND_CELL}, { 2300,  52, KIND_PAD}, { 3300, -20, KIND_PAD},
    { 4100, -50, KIND_PAD}, { 4900,  56, KIND_CELL}, { 6300,   0, KIND_PAD},
    { 7000,  40, KIND_PAD}, { 7700, -58, KIND_CELL}, { 9000,  50, KIND_PAD},
    {10000, -44, KIND_PAD}, {10700,   0, KIND_CELL}, {11600, -52, KIND_PAD},
    {12500,  20, KIND_PAD}, {13300,  56, KIND_CELL}, {14000, -30, KIND_PAD},
    {14700,  48, KIND_PAD}, {16500, -56, KIND_CELL}, {17600,   0, KIND_PAD},
    {17900,   0, KIND_PAD}, {19000,  46, KIND_PAD}, {20400, -46, KIND_PAD},
    {21200,  54, KIND_CELL}, {22000, -54, KIND_PAD}, {23700,  54, KIND_PAD},
    {24600, -54, KIND_CELL}, {26100, -50, KIND_PAD}, {27200,  30, KIND_PAD},
    {28800,  54, KIND_CELL}, {29500,   0, KIND_PAD}, {31400, -40, KIND_PAD},
    {32700,   0, KIND_BANNER},
};

static const u16 sRivalSpeeds[][RIVALS] =
{
    [RACE_CLASS_ROOKIE] = {0x1640, 0x1580, 0x14A0},
    [RACE_CLASS_STREET] = {0x1780, 0x16C0, 0x15C0},
    [RACE_CLASS_NEON]   = {0x18A0, 0x17E0, 0x16C0},
};

static const struct BgTemplate sBgTemplates[] =
{
    {.bg = 0, .charBaseIndex = 3, .mapBaseIndex = 31, .priority = 0},
    {.bg = 1, .charBaseIndex = 2, .mapBaseIndex = 28, .screenSize = 1, .priority = 2},
    {.bg = 2, .charBaseIndex = 0, .mapBaseIndex = 30, .priority = 3, .paletteMode = 1},
};

static const struct WindowTemplate sWindowTemplates[] =
{
    [WIN_PLACE] =  {.bg = 0, .tilemapLeft = 1,  .tilemapTop = 0, .width = 13, .height = 2, .paletteNum = 15, .baseBlock = 1},
    [WIN_CELLS] =  {.bg = 0, .tilemapLeft = 17, .tilemapTop = 0, .width = 12, .height = 2, .paletteNum = 15, .baseBlock = 27},
    [WIN_RESULT] = {.bg = 0, .tilemapLeft = 5,  .tilemapTop = 4, .width = 20, .height = 8, .paletteNum = 15, .baseBlock = 51},
    [WIN_DIGITS] = {.bg = 0, .tilemapLeft = 0,  .tilemapTop = 20, .width = 10, .height = 2, .paletteNum = 15, .baseBlock = 0}, // never shown, only copied from
    DUMMY_WIN_TEMPLATE,
};

static const struct SpriteSheet sSheets[] =
{
    {sNinja_Gfx, sizeof(sNinja_Gfx), TAG_RIDER + 1},
    {sBoy_Gfx, sizeof(sBoy_Gfx), TAG_RIDER + 2},
    {sGirl_Gfx, sizeof(sGirl_Gfx), TAG_RIDER + 3},
    {sPylon_Gfx, sizeof(sPylon_Gfx), TAG_PYLON},
    {sPad_Gfx, sizeof(sPad_Gfx), TAG_PAD},
    {sBarrier_Gfx, sizeof(sBarrier_Gfx), TAG_BARRIER},
    {sCell_Gfx, sizeof(sCell_Gfx), TAG_CELL},
    {sBanner_Gfx, sizeof(sBanner_Gfx), TAG_BANNER},
    {sCount_Gfx, sizeof(sCount_Gfx), TAG_COUNT},
    {sSpark_Gfx, sizeof(sSpark_Gfx), TAG_SPARK},
    {}
};

static const struct SpritePalette sPalettes[] =
{
    {sNinja_Pal, TAG_RIDER + 1},
    {sBoy_Pal, TAG_RIDER + 2},
    {sGirl_Pal, TAG_RIDER + 3},
    {sProps_Pal, TAG_PROPS},
    {}
};

static const struct SpriteSheet sSheet_Player[] = {{sMale_Gfx, sizeof(sMale_Gfx), TAG_RIDER}, {sFemale_Gfx, sizeof(sFemale_Gfx), TAG_RIDER}};
static const struct SpritePalette sPalette_Player[] = {{sMale_Pal, TAG_RIDER}, {sFemale_Pal, TAG_RIDER}};

static const struct OamData sOam_32x64 = {.shape = SPRITE_SHAPE(32x64), .size = SPRITE_SIZE(32x64), .priority = 1};
static const struct OamData sOam_64x32 = {.shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 1};
static const struct OamData sOam_32x32 = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};
static const struct OamData sOam_16x32 = {.shape = SPRITE_SHAPE(16x32), .size = SPRITE_SIZE(16x32), .priority = 1};
static const struct OamData sOam_16x16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
static const struct OamData sOam_8x8 = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};

static void CB2_LoadRace(void);

static u8 AddSprite(u16 tag, u16 paletteTag, const struct OamData *oam, s16 x, s16 y)
{
    struct SpriteTemplate template =
    {
        .tileTag = tag,
        .paletteTag = paletteTag,
        .oam = oam,
        .callback = SpriteCallbackDummy,
    };
    return CreateSprite(&template, x, y, 0);
}

static void UseMatrix(struct Sprite *sprite, u32 matrix, u32 mode)
{
    sprite->affineAnims = gDummySpriteAffineAnimTable;
    if (sprite->oam.affineMode == mode && sprite->oam.matrixNum == matrix)
        return;
    sprite->oam.affineMode = mode;
    sprite->oam.matrixNum = matrix;
    CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, mode);
}

static void SetFrame(struct Sprite *sprite, u32 tile)
{
    sprite->oam.tileNum = sprite->sheetTileStart + tile;
}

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

static void Print(u32 window, u32 x, u32 y, const u8 *color, const u8 *text)
{
    AddTextPrinterParameterized4(window, FONT_NORMAL, x, y, 0, 0, color, TEXT_SKIP_DRAW, text);
}

// Tenths of a second into gStringVar4
static void WriteTime(u32 tenths)
{
    ConvertIntToDecimalStringN(gStringVar1, tenths / 600, STR_CONV_MODE_LEFT_ALIGN, 1);
    ConvertIntToDecimalStringN(gStringVar2, tenths / 10 % 60, STR_CONV_MODE_LEADING_ZEROS, 2);
    ConvertIntToDecimalStringN(gStringVar3, tenths % 10, STR_CONV_MODE_LEFT_ALIGN, 1);
    StringExpandPlaceholders(gStringVar4, sText_Time);
}

static u32 RaceTenths(void)
{
    return min(sRace->raceTime / 6, 5999);
}

// Drawing text every few frames costs too much, so the clock's digits are drawn once and copied
static void DrawDigits(void)
{
    FillWindowPixelBuffer(WIN_DIGITS, PIXEL_FILL(1));
    FillWindowPixelRect(WIN_DIGITS, PIXEL_FILL(2), 0, 0, 80, 1);
    FillWindowPixelRect(WIN_DIGITS, PIXEL_FILL(2), 0, 15, 80, 1);
    for (u32 i = 0; i < 10; i++)
    {
        ConvertIntToDecimalStringN(gStringVar1, i, STR_CONV_MODE_LEFT_ALIGN, 1);
        Print(WIN_DIGITS, i * 8 + 1, 1, sColor_White, gStringVar1);
    }
}

static void PutDigit(u32 column, u32 digit)
{
    u8 *from = (u8 *)GetWindowAttribute(WIN_DIGITS, WINDOW_TILE_DATA);
    u8 *to = (u8 *)GetWindowAttribute(WIN_PLACE, WINDOW_TILE_DATA);

    CpuFastCopy(from + digit * TILE_SIZE_4BPP, to + column * TILE_SIZE_4BPP, TILE_SIZE_4BPP);
    CpuFastCopy(from + (10 + digit) * TILE_SIZE_4BPP, to + (13 + column) * TILE_SIZE_4BPP, TILE_SIZE_4BPP);
}

static void DrawClock(void)
{
    u32 tenths = RaceTenths();

    PutDigit(5, tenths / 600);
    PutDigit(7, tenths / 100 % 6);
    PutDigit(8, tenths / 10 % 10);
    PutDigit(10, tenths % 10);
    CopyWindowToVram(WIN_PLACE, COPYWIN_GFX);
}

static void DrawPlace(void)
{
    static const u8 sText_Colon[] = _(":");
    static const u8 sText_Point[] = _(".");

    DrawPanel(WIN_PLACE);
    Print(WIN_PLACE, 8, 1, sRace->place == 1 ? sColor_Gold : sColor_Cyan, sText_Places[sRace->place - 1]);
    Print(WIN_PLACE, 50, 1, sColor_White, sText_Colon);
    Print(WIN_PLACE, 74, 1, sColor_White, sText_Point);
    sRace->shownPlace = sRace->place;
    DrawClock();
}

static void DrawCells(void)
{
    DrawPanel(WIN_CELLS);
    ConvertIntToDecimalStringN(gStringVar1, min(LAPS, (sRace->distance >> 8) / LAP_LENGTH + 1), STR_CONV_MODE_LEFT_ALIGN, 1);
    StringExpandPlaceholders(gStringVar4, sText_Lap);
    Print(WIN_CELLS, 6, 1, sColor_White, gStringVar4);
    for (u32 i = 0; i < MAX_CELLS; i++)
    {
        FillWindowPixelRect(WIN_CELLS, PIXEL_FILL(5), 54 + i * 13, 4, 10, 8);
        if (i < sRace->cells)
        {
            FillWindowPixelRect(WIN_CELLS, PIXEL_FILL(7), 55 + i * 13, 5, 8, 6);
            FillWindowPixelRect(WIN_CELLS, PIXEL_FILL(3), 56 + i * 13, 6, 4, 1);
        }
    }
    CopyWindowToVram(WIN_CELLS, COPYWIN_GFX);
}

static void DrawResult(void)
{
    const u8 *title = sRace->place == 1 ? sText_Win : sRace->place < 4 ? sText_Podium : sText_Last;

    DrawPanel(WIN_RESULT);
    Print(WIN_RESULT, GetStringCenterAlignXOffset(FONT_NORMAL, title, 160), 6, sRace->place == 1 ? sColor_Gold : sColor_Cyan, title);
    Print(WIN_RESULT, 20, 26, sColor_White, sText_Places[sRace->place - 1]);
    Print(WIN_RESULT, 58, 26, sColor_Cyan, sText_YourTime);
    WriteTime(RaceTenths());
    Print(WIN_RESULT, 100, 26, sColor_White, gStringVar4);
    if (sRace->newBest)
    {
        Print(WIN_RESULT, GetStringCenterAlignXOffset(FONT_NORMAL, sText_NewBest, 160), 43, sColor_Gold, sText_NewBest);
    }
    else
    {
        Print(WIN_RESULT, 58, 43, sColor_Cyan, sText_BestTime);
        WriteTime(VarGet(VAR_HOVER_RACE_BEST));
        Print(WIN_RESULT, 100, 43, sColor_White, gStringVar4);
    }
    PutWindowTilemap(WIN_RESULT);
    CopyWindowToVram(WIN_RESULT, COPYWIN_FULL);
}

static void DrawControls(void)
{
    // Borrows the top of the result window until the start
    DrawPanel(WIN_RESULT);
    FillWindowPixelBuffer(WIN_RESULT, PIXEL_FILL(0));
    FillWindowPixelRect(WIN_RESULT, PIXEL_FILL(2), 0, 0, 160, 18);
    FillWindowPixelRect(WIN_RESULT, PIXEL_FILL(1), 1, 1, 158, 16);
    AddTextPrinterParameterized4(WIN_RESULT, FONT_SMALL, GetStringCenterAlignXOffset(FONT_SMALL, sText_Controls, 160), 2, 0, 0, sColor_White, TEXT_SKIP_DRAW, sText_Controls);
    PutWindowTilemap(WIN_RESULT);
    CopyWindowToVram(WIN_RESULT, COPYWIN_FULL);
}

// ---- the track ----

static s32 CurveAt(s32 distance)
{
    u32 i = (distance >> CURVE_SHIFT) & (CURVE_COUNT - 1);
    s32 part = distance & ((1 << CURVE_SHIFT) - 1);

    return sCurves[i] * ((1 << CURVE_SHIFT) - part) + sCurves[(i + 1) & (CURVE_COUNT - 1)] * part; // 9 bits of fraction
}

static void BendTrack(void)
{
    u32 *buffer = (u32 *)gScanlineEffectRegBuffers[gScanlineEffect.srcBuffer];
    s32 distance = sRace->distance >> 8;
    s32 camera = (sRace->x >> 8) * 3 / 4;
    s32 shake = sRace->shake ? ((sRace->shake & 2) ? 2 : -2) : 0;
    s32 bend = 0, slope = 0;
    s32 step = camera * 256 / PLAYER_LINE;

    for (s32 line = ROAD_LINES - 1; line >= 0; line--)
    {
        s32 depth = DEPTH / (line + 1);
        s32 place = distance + depth;
        s32 centre;
        u32 row;

        slope += CurveAt(place) >> 5;
        bend += slope;
        centre = 120 + (bend >> 12) - ((step * line) >> 8) + shake;
        sRace->centre[line] = centre;
        row = line + ((place & 64) ? ROAD_LINES : 0);
        buffer[HORIZON + line] = ((256 - centre) & 0x1FF) | (((row - (HORIZON + line)) & 0x1FF) << 16);
    }
    // Rows from 176 on are empty
    for (u32 y = 0; y < HORIZON; y++)
        buffer[y] = ((200 - y) & 0x1FF) << 16;
}

// Puts a sprite on the track. Returns FALSE if it is out of sight. The matrix gets the size and a lean.
static bool32 PlaceOnTrack(struct Sprite *sprite, u32 matrix, s32 distance, s32 lane, s32 feet, s32 size, s32 lean)
{
    s32 depth = distance - (sRace->distance >> 8) + PLAYER_DEPTH;
    s32 line, scale, x, y, centre, cos, sin;

    sprite->invisible = TRUE;
    if (depth < 46 || depth > DEPTH / 5)
        return FALSE;
    line = DEPTH * 16 / depth; // 28.4
    if (line >= (ROAD_LINES - 1) * 16)
        centre = sRace->centre[ROAD_LINES - 1] - ((sRace->x >> 8) * 3 / 4) * (line / 16 - ROAD_LINES + 1) / PLAYER_LINE;
    else
        centre = sRace->centre[line >> 4] + (sRace->centre[(line >> 4) + 1] - sRace->centre[line >> 4]) * (line & 15) / 16;
    x = centre + lane * line / (PLAYER_LINE * 16);
    y = HORIZON + (line >> 4) - feet * line / (PLAYER_LINE * 16) * size / 256;
    if (x < -70 || x > DISPLAY_WIDTH + 70 || y > DISPLAY_HEIGHT + 24)
        return FALSE;
    scale = 256 * 256 / size * PLAYER_LINE * 16 / line;
    cos = (gSineTable[(lean + 64) & 0xFF] * scale) >> 8;
    sin = (gSineTable[lean & 0xFF] * scale) >> 8;
    SetOamMatrix(matrix, cos, sin, -sin, cos);
    UseMatrix(sprite, matrix, (scale < 0x100 || lean != 0) ? ST_OAM_AFFINE_DOUBLE : ST_OAM_AFFINE_NORMAL);
    sprite->x = x;
    sprite->y = y;
    sprite->subpriority = 200 - (line >> 4);
    sprite->invisible = FALSE;
    return TRUE;
}

// ---- sparks ----

static void SpawnSparks(s32 x, s32 y, u32 count)
{
    for (u32 i = 0; i < SPARKS && count != 0; i++)
    {
        struct Sprite *sprite = &gSprites[sRace->sparkSprites[i]];

        if (!sprite->invisible)
            continue;
        sprite->invisible = FALSE;
        sprite->data[0] = 0;
        sprite->data[1] = x << 4;
        sprite->data[2] = y << 4;
        sprite->data[3] = Sin((count * 43 + sRace->timer * 7) & 0xFF, 40);
        sprite->data[4] = Cos((count * 43 + sRace->timer * 7) & 0xFF, 32) - 12;
        count--;
    }
}

static void UpdateSparks(void)
{
    for (u32 i = 0; i < SPARKS; i++)
    {
        struct Sprite *sprite = &gSprites[sRace->sparkSprites[i]];

        if (sprite->invisible)
            continue;
        sprite->data[1] += sprite->data[3];
        sprite->data[2] += sprite->data[4];
        sprite->data[4] += 3;
        sprite->x = sprite->data[1] >> 4;
        sprite->y = sprite->data[2] >> 4;
        SetFrame(sprite, min(sprite->data[0] / 6, 2));
        if (++sprite->data[0] >= 18)
            sprite->invisible = TRUE;
    }
}

// ---- what stands on the track ----

static void SpawnObjects(void)
{
    s32 distance = sRace->distance >> 8;

    while (sRace->nextLap <= LAPS)
    {
        const struct TrackObject *object = &sObjects[sRace->nextObject];
        s32 at = sRace->nextLap * LAP_LENGTH + object->distance;
        struct Slot *slot = NULL;

        // The board is moving at the line behind the player
        if (at > distance + DEPTH / 5)
            return;
        for (u32 i = 0; i < SLOTS; i++)
        {
            if (!sRace->slots[i].used)
                slot = &sRace->slots[i];
        }
        if (slot == NULL)
            return;
        if (at < RACE_LENGTH + 100)
        {
            slot->distance = at;
            slot->lane = object->lane;
            slot->kind = object->kind;
            slot->used = TRUE;
            slot->taken = FALSE;
            slot->sprite2 = MAX_SPRITES;
            switch (object->kind)
            {
            case KIND_PAD:
                slot->sprite = AddSprite(TAG_PAD, TAG_PROPS, &sOam_64x32, 0, -64);
                break;
            case KIND_BARRIER:
                slot->sprite = AddSprite(TAG_BARRIER, TAG_PROPS, &sOam_32x32, 0, -64);
                break;
            case KIND_CELL:
                slot->sprite = AddSprite(TAG_CELL, TAG_PROPS, &sOam_16x16, 0, -64);
                break;
            case KIND_BANNER:
                slot->sprite = AddSprite(TAG_BANNER, TAG_PROPS, &sOam_64x32, 0, -64);
                slot->sprite2 = AddSprite(TAG_BANNER, TAG_PROPS, &sOam_64x32, 0, -64);
                break;
            }
        }
        if (++sRace->nextObject == ARRAY_COUNT(sObjects))
        {
            sRace->nextObject = 0;
            sRace->nextLap++;
        }
    }
}

static void RemoveSlot(struct Slot *slot)
{
    gSprites[slot->sprite].oam.affineMode = ST_OAM_AFFINE_OFF; // the matrix belongs to the slot
    DestroySprite(&gSprites[slot->sprite]);
    if (slot->sprite2 != MAX_SPRITES)
    {
        gSprites[slot->sprite2].oam.affineMode = ST_OAM_AFFINE_OFF;
        DestroySprite(&gSprites[slot->sprite2]);
    }
    slot->used = FALSE;
}

static void StartBoost(void)
{
    sRace->boost = BOOST_TIME;
    PlaySE(SE_M_SWIFT);
}

static void UpdateObjects(void)
{
    s32 distance = sRace->distance >> 8;
    s32 x = sRace->x >> 8;

    for (u32 i = 0; i < SLOTS; i++)
    {
        struct Slot *slot = &sRace->slots[i];
        struct Sprite *sprite;
        s32 ahead, side;

        if (!slot->used)
            continue;
        ahead = slot->distance - distance;
        side = abs(slot->lane - x);
        if (ahead < -40)
        {
            RemoveSlot(slot);
            continue;
        }
        sprite = &gSprites[slot->sprite];
        if (sRace->state == STATE_RACING && !slot->taken && ahead < 14 && ahead > -30)
        {
            switch (slot->kind)
            {
            case KIND_PAD:
                if (side < 32)
                {
                    slot->taken = TRUE;
                    StartBoost();
                }
                break;
            case KIND_CELL:
                if (side < 24)
                {
                    PlaySE(SE_PIN);
                    SpawnSparks(sprite->x, sprite->y, 4);
                    if (sRace->cells < MAX_CELLS)
                        sRace->cells++;
                    DrawCells();
                    RemoveSlot(slot);
                    continue;
                }
                break;
            case KIND_BARRIER:
                if (side < 25 && sRace->stunned == 0)
                {
                    slot->taken = TRUE;
                    sRace->stunned = 50;
                    sRace->shake = 16;
                    sRace->boost = 0;
                    sRace->speed = min(sRace->speed, 0x600);
                    sRace->vx = slot->lane > x ? -0x200 : 0x200;
                    PlaySE(SE_BANG);
                    SpawnSparks(sprite->x, sprite->y, 7);
                }
                break;
            }
        }
        switch (slot->kind)
        {
        case KIND_PAD:
            PlaceOnTrack(sprite, MATRIX_SLOTS + i, slot->distance, slot->lane, 13, 256, 0);
            sprite->subpriority = 240; // flat on the ground
            SetFrame(sprite, ((sRace->timer >> 3) & 1) * 32);
            break;
        case KIND_BARRIER:
            PlaceOnTrack(sprite, MATRIX_SLOTS + i, slot->distance, slot->lane, 14, 270, 0);
            break;
        case KIND_CELL:
            PlaceOnTrack(sprite, MATRIX_SLOTS + i, slot->distance, slot->lane, 14, 320, 0);
            SetFrame(sprite, ((sRace->timer >> 3) & 3) * 4);
            break;
        case KIND_BANNER:
            {
                struct Sprite *right = &gSprites[slot->sprite2];
                u32 frame = slot->distance > RACE_LENGTH - 500 ? 2 : 1;
                bool32 seen = PlaceOnTrack(sprite, MATRIX_SLOTS + i, slot->distance, 0, 62, 400, 0);

                right->invisible = !seen || ahead < -4;
                sprite->invisible = right->invisible;
                if (!right->invisible)
                {
                    s32 half = 32 * 256 / gOamMatrices[MATRIX_SLOTS + i].a;

                    UseMatrix(right, MATRIX_SLOTS + i, sprite->oam.affineMode);
                    right->x = sprite->x + half;
                    right->y = sprite->y;
                    right->subpriority = sprite->subpriority;
                    sprite->x -= half;
                }
                SetFrame(sprite, frame * 64);
                SetFrame(right, frame * 64 + 32);
            }
            break;
        }
    }
}

static void UpdatePylons(void)
{
    s32 distance = sRace->distance >> 8;
    s32 first = (distance - 20) / PYLON_GAP + 1;

    for (u32 i = 0; i < PYLONS; i++)
    {
        struct Sprite *sprite = &gSprites[sRace->pylonSprites[i]];
        s32 number = first + i / 2;

        if (PlaceOnTrack(sprite, MATRIX_PYLONS + i, number * PYLON_GAP, (i & 1) ? 108 : -108, 15, 384, 0))
            SetFrame(sprite, (number & 1) * 8);
    }
}

// ---- riders ----

static void UpdateRivals(void)
{
    s32 player = sRace->distance >> 8;

    for (u32 i = 0; i < RIVALS; i++)
    {
        struct Rival *rival = &sRace->rivals[i];
        s32 at = rival->distance >> 8;
        s32 ahead = at - player;
        s32 top = sRivalSpeeds[sRace->raceClass][i];
        s32 old = rival->x;
        s32 lean;

        if (sRace->state != STATE_COUNTDOWN)
        {
            // Nobody gets away for good, and nobody is left behind for good
            if (ahead > 500)
                top -= top / 7;
            else if (ahead < -300)
                top += top / 14;
            if (rival->boost != 0)
            {
                rival->boost--;
                top += 0x500;
            }
            rival->speed = Approach(rival->speed, top, 0x20);
            rival->distance += rival->speed;
            if (rival->think-- == 0)
            {
                rival->think = 50 + Random() % 90;
                rival->lane = (s32)(Random() % 121) - 60;
                if (Random() % 5 == 0)
                    rival->boost = 40;
            }
            // Around the barriers
            for (u32 j = 0; j < SLOTS; j++)
            {
                const struct Slot *slot = &sRace->slots[j];

                if (slot->used && slot->kind == KIND_BARRIER && slot->distance > at && slot->distance < at + 700 && abs(slot->lane - rival->lane) < 34)
                    rival->lane = slot->lane > 0 ? slot->lane - 44 : slot->lane + 44;
            }
            rival->x = Approach(rival->x, rival->lane << 8, 0x150);
        }

        // Shoulder to shoulder
        if (sRace->state == STATE_RACING && abs(ahead) < 26 && abs((rival->x >> 8) - (sRace->x >> 8)) < 24)
        {
            s32 push = rival->x > sRace->x ? 1 : -1;

            sRace->vx = -push * 0x1A0;
            rival->x = Clamp(rival->x + push * 0x300, -EDGE * 256, EDGE * 256);
            rival->lane = Clamp((rival->x >> 8) + push * 20, -70, 70);
            if (ahead > 0 && sRace->speed > rival->speed)
                sRace->speed = rival->speed - 0x100;
            else if (ahead <= 0)
                rival->speed -= 0x180;
            if (sRace->railSound == 0)
            {
                PlaySE(SE_WALL_HIT);
                sRace->railSound = 20;
            }
        }
        lean = Clamp((old - rival->x) / 48, -8, 8);
        PlaceOnTrack(&gSprites[sRace->riderSprites[i + 1]], MATRIX_RIVALS + i, at, rival->x >> 8, 19 + ((Sin((sRace->timer * 5 + i * 80) & 0xFF, 2))), 256, lean);
    }
}

static bool32 InSlipstream(void)
{
    for (u32 i = 0; i < RIVALS; i++)
    {
        s32 ahead = (sRace->rivals[i].distance - sRace->distance) >> 8;

        if (ahead > 26 && ahead < 420 && abs((sRace->rivals[i].x - sRace->x) >> 8) < 22)
            return TRUE;
    }
    return FALSE;
}

// The opening's rider: onto the pads and the cells, around the barriers and the others
static s32 DemoSteering(void)
{
    s32 x = sRace->x >> 8;
    s32 aim = 0, nearest = 420;

    for (u32 i = 0; i < SLOTS; i++)
    {
        const struct Slot *slot = &sRace->slots[i];
        s32 ahead = slot->distance - (sRace->distance >> 8);

        if (!slot->used || slot->taken || ahead < 10 || ahead >= nearest || slot->kind == KIND_BANNER)
            continue;
        if (slot->kind != KIND_BARRIER)
            aim = slot->lane, nearest = ahead;
        else if (abs(slot->lane - x) < 40)
            aim = slot->lane > 0 ? slot->lane - 50 : slot->lane + 50, nearest = ahead;
    }
    for (u32 i = 0; i < RIVALS; i++)
    {
        s32 ahead = (sRace->rivals[i].distance - sRace->distance) >> 8;
        s32 lane = sRace->rivals[i].x >> 8;

        if (ahead > 0 && ahead < 150 && ahead < nearest && abs(lane - x) < 34)
            aim = lane > 0 ? lane - 46 : lane + 46, nearest = ahead;
    }
    return Clamp((aim - x) * 0x30 - sRace->vx, -0x340, 0x340);
}

static void UpdatePlayer(void)
{
    struct Sprite *sprite = &gSprites[sRace->riderSprites[0]];
    s32 curve = CurveAt((sRace->distance >> 8) + PLAYER_DEPTH);
    s32 speed = sRace->speed >> 8;
    s32 steer = 0;
    s32 top = 0;

    if (sRace->state == STATE_RACING)
    {
        if (JOY_HELD(A_BUTTON) || sRace->demo)
            top = TOP_SPEED;
        if (top != 0 && InSlipstream())
        {
            // Tucked in behind a rival: free speed, until you have to pull out and pass
            top += SLIPSTREAM;
            if (sRace->timer % 8 == 0)
                SpawnSparks(sprite->x, sprite->y + 20, 1);
        }
        if ((JOY_NEW(B_BUTTON | R_BUTTON) || (sRace->demo && sRace->timer == 256 + 58)) && sRace->cells != 0 && sRace->boost == 0)
        {
            sRace->cells--;
            DrawCells();
            StartBoost();
        }
        if (sRace->demo)
            steer = DemoSteering();
        else if (JOY_HELD(DPAD_LEFT))
            steer = -0x340;
        else if (JOY_HELD(DPAD_RIGHT))
            steer = 0x340;
    }
    else if (sRace->state >= STATE_FINISHED)
    {
        top = 0xC00;
        steer = Clamp(-sRace->x / 32, -0x200, 0x200);
    }
    if (sRace->boost != 0)
    {
        sRace->boost--;
        top = BOOST_SPEED;
        if (sRace->boost % 6 == 0)
            SpawnSparks(sprite->x, sprite->y + 20, 1);
    }
    sRace->speed = Approach(sRace->speed, top, sRace->boost ? 0x90 : top > sRace->speed ? 0x1C : 0x2A);
    if (sRace->stunned != 0)
        sRace->stunned--;
    if (sRace->shake != 0)
        sRace->shake--;
    if (sRace->railSound != 0)
        sRace->railSound--;

    sRace->distance += sRace->speed;
    sRace->vx = Approach(sRace->vx, steer * min(speed + 4, 19) / 19, 0x5C);
    sRace->x += sRace->vx;
    if (sRace->state == STATE_RACING)
        sRace->x -= (curve * speed * 5 / 4) >> CURVE_SHIFT; // a gentle pull to the outside
    if (abs(sRace->x) > EDGE * 256)
    {
        // Grinding along the rail
        sRace->x = sRace->x > 0 ? EDGE * 256 : -EDGE * 256;
        if (sRace->speed > 0xB00)
            sRace->speed -= 0x50;
        if (sRace->railSound == 0 && sRace->state == STATE_RACING)
        {
            PlaySE(SE_WALL_HIT);
            sRace->railSound = 24;
            sRace->shake = 6;
        }
        if (sRace->timer % 4 == 0 && speed > 4)
            SpawnSparks(sprite->x + (sRace->x > 0 ? 14 : -14), sprite->y + 16, 1);
    }
    sRace->heading += (curve * speed * 8 / 5) >> CURVE_SHIFT;
    sRace->lean = Approach(sRace->lean, Clamp(-sRace->vx / 80, -8, 8), 1);
}

static void DrawPlayer(void)
{
    struct Sprite *sprite = &gSprites[sRace->riderSprites[0]];

    PlaceOnTrack(sprite, MATRIX_PLAYER, sRace->distance >> 8, sRace->x >> 8, 19 + Sin((sRace->timer * 5) & 0xFF, 2), 256, sRace->lean);
    sprite->subpriority = 200 - PLAYER_LINE;
    if (sRace->stunned & 4)
        sprite->invisible = TRUE;
}

static void UpdatePlace(void)
{
    u32 place = 1;

    for (u32 i = 0; i < RIVALS; i++)
    {
        if (sRace->rivals[i].distance > sRace->distance)
            place++;
    }
    sRace->place = place;
}

// ---- running it ----

static void UpdateCountdown(void)
{
    struct Sprite *sprite = &gSprites[sRace->countSprite];
    s32 beat = (s32)sRace->timer - 50;
    s32 step = beat / 50;

    sprite->invisible = beat < 0 || step > 3 || (step == 3 && beat % 50 > 40);
    if (beat < 0)
        return;
    if (step <= 3)
    {
        SetFrame(sprite, step * 32);
        sprite->y = 58 - max(0, 10 - beat % 50) * 3 / 2;
        if (beat % 50 == 0)
            PlaySE(step == 3 ? SE_SUCCESS : SE_PIN);
    }
    if (beat == 150)
    {
        sRace->state = STATE_RACING;
        FillWindowPixelBuffer(WIN_RESULT, PIXEL_FILL(0));
        ClearWindowTilemap(WIN_RESULT);
        CopyWindowToVram(WIN_RESULT, COPYWIN_FULL);
    }
}

static void VBlankCB_Race(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    if (sRace == NULL)
        return;
    SetGpuReg(REG_OFFSET_BG2HOFS, (sRace->heading >> 8) & 0xFF);
    ScanlineEffect_InitHBlankDmaTransfer();
}

static void CloseRace(void)
{
    MainCallback exitCallback = sRace->exitCallback;

    SetVBlankCallback(NULL);
    ScanlineEffect_Stop();
    ResetSpriteData();
    FreeAllSpritePalettes();
    FreeAllWindowBuffers();
    TRY_FREE_AND_SET_NULL(sRace);
    SetMainCallback2(exitCallback);
}

static void CB2_RunRace(void)
{
    if (sRace->state == STATE_LEAVING && !gPaletteFade.active)
    {
        CloseRace();
        return;
    }
    sRace->timer++;
    if (sRace->timer < 256 && sRace->state <= STATE_RACING)
        UpdateCountdown();
    if (sRace->state == STATE_RACING)
    {
        u32 lap = (sRace->distance >> 8) / LAP_LENGTH;

        if (sRace->raceTime < 0xFFF0)
            sRace->raceTime++;
        UpdatePlayer();
        if ((sRace->distance >> 8) / LAP_LENGTH != lap && lap + 1 < LAPS)
        {
            PlaySE(SE_SUCCESS);
            DrawCells();
        }
        UpdatePlace();
        if (sRace->place != sRace->shownPlace)
            DrawPlace();
        else if (sRace->raceTime % 6 == 0)
            DrawClock();
        if ((sRace->distance >> 8) >= RACE_LENGTH)
        {
            u32 best = VarGet(VAR_HOVER_RACE_BEST);

            sRace->state = STATE_FINISHED;
            sRace->timer = 256;
            gSpecialVar_Result = sRace->place;
            gSpecialVar_0x8006 = RaceTenths();
            if (best == 0 || RaceTenths() < best)
            {
                sRace->newBest = best != 0;
                VarSet(VAR_HOVER_RACE_BEST, RaceTenths());
            }
            DrawPlace();
            FadeOutBGM(3);
        }
        else if (sRace->demo)
        {
            if (sRace->demoSkip || JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON | SELECT_BUTTON))
                gSpecialVar_Result = TRUE;
            if (gSpecialVar_Result || gMain.vblankCounter1 >= sRace->demoEnd)
            {
                sRace->state = STATE_LEAVING;
                BeginNormalPaletteFade(PALETTES_ALL, -8, 0, 16, RGB_WHITE);
            }
        }
        else if (JOY_NEW(START_BUTTON))
        {
            gSpecialVar_Result = 0; // gave up
            sRace->state = STATE_LEAVING;
            FadeOutBGM(1);
            BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        }
    }
    else if (sRace->state != STATE_COUNTDOWN)
    {
        if (sRace->demo && JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON | SELECT_BUTTON))
            gSpecialVar_Result = TRUE;
        UpdatePlayer();
        if (sRace->state == STATE_FINISHED && sRace->timer == 256 + 50)
        {
            PlayFanfare(sRace->place == 1 ? MUS_OBTAIN_ITEM : MUS_LEVEL_UP);
            DrawResult();
        }
        if (sRace->state == STATE_FINISHED && sRace->timer > 256 + 90 && JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON))
        {
            sRace->state = STATE_LEAVING;
            BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        }
    }
    BendTrack();
    SpawnObjects();
    UpdateObjects();
    UpdatePylons();
    UpdateRivals();
    DrawPlayer();
    UpdateSparks();
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

// In the middle of a race, just behind the others
static void InitDemo(void)
{
    static const s16 sAhead[RIVALS] = {250, 170, 80};

    sRace->state = STATE_RACING;
    sRace->timer = 256;
    sRace->raceTime = 2280;
    sRace->distance = DEMO_START << 8;
    sRace->speed = TOP_SPEED;
    while (sObjects[sRace->nextObject].distance < DEMO_START + 40)
        sRace->nextObject++;
    for (u32 i = 0; i < RIVALS; i++)
    {
        sRace->rivals[i].distance += (DEMO_START + sAhead[i]) * 256 - sRace->rivals[i].distance;
        sRace->rivals[i].speed = TOP_SPEED;
        sRace->rivals[i].think = 200;
    }
}

static void InitRace(void)
{
    static const s8 sGridLanes[RIVALS] = {-52, 52, -8};
    u32 gender = sRace->demo ? FEMALE : gSaveBlock2Ptr->playerGender;

    LoadSpriteSheet(&sSheet_Player[gender]);
    if (sRace->demo)
        LoadSpritePalette(&(struct SpritePalette){sPalette_Player[gender].data, TAG_RIDER});
    else
        LoadSpritePalette(&(struct SpritePalette){RecolorPlayerPalette(sPalette_Player[gender].data, gender), TAG_RIDER});
    LoadSpriteSheets(sSheets);
    LoadSpritePalettes(sPalettes);
    for (u32 i = 0; i < MATRIX_COUNT; i++)
        AllocOamMatrix(); // in order, straight after a reset
    for (u32 i = 0; i <= RIVALS; i++)
        sRace->riderSprites[i] = AddSprite(TAG_RIDER + i, TAG_RIDER + i, &sOam_32x64, 0, -64);
    for (u32 i = 0; i < PYLONS; i++)
        sRace->pylonSprites[i] = AddSprite(TAG_PYLON, TAG_PROPS, &sOam_16x32, 0, -64);
    for (u32 i = 0; i < SPARKS; i++)
    {
        sRace->sparkSprites[i] = AddSprite(TAG_SPARK, TAG_PROPS, &sOam_8x8, 0, 0);
        gSprites[sRace->sparkSprites[i]].invisible = TRUE;
    }
    sRace->countSprite = AddSprite(TAG_COUNT, TAG_PROPS, &sOam_64x32, 120, 58);
    gSprites[sRace->countSprite].invisible = TRUE;
    gSprites[sRace->countSprite].oam.priority = 0;

    sRace->x = 24 << 8;
    for (u32 i = 0; i < RIVALS; i++)
    {
        sRace->rivals[i].distance = (180 - (s32)i * 60) << 8;
        sRace->rivals[i].x = sGridLanes[i] << 8;
        sRace->rivals[i].lane = sGridLanes[i];
        sRace->rivals[i].think = 60 + i * 30;
    }
    sRace->place = 4;
    sRace->cells = 1;
    if (sRace->demo)
        InitDemo();
    DrawDigits();
    DrawPlace();
    DrawCells();
    PutWindowTilemap(WIN_PLACE);
    PutWindowTilemap(WIN_CELLS);
    if (!sRace->demo)
        DrawControls();
}

static void CB2_LoadRace(void)
{
    u16 cover = sRace->demo ? RGB_WHITE : RGB_BLACK;

    if (JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON | SELECT_BUTTON))
        sRace->demoSkip = TRUE; // only the opening looks at this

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
        FillPalette(cover, 0, PLTT_SIZE);
        CpuFill16(cover, (void *)PLTT, PLTT_SIZE);
        gMain.state++;
        break;
    case 1:
        ResetAllBgsCoordinates();
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
        SetBgTilemapBuffer(1, sRace->trackMap);
        SetBgTilemapBuffer(2, sRace->skyMap);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDALPHA, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
        LoadBgTiles(2, sSky_Gfx, sizeof(sSky_Gfx), 0);
        LoadBgTiles(1, sTrack_Gfx, sizeof(sTrack_Gfx), 0);
        CpuCopy16(sSky_Map, sRace->skyMap, sizeof(sRace->skyMap));
        CpuCopy16(sTrack_Map, sRace->trackMap, sizeof(sRace->trackMap));
        LoadPalette(sTrack_Pal, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
        LoadPalette(sSky_Pal, BG_PLTT_ID(1), sizeof(sSky_Pal));
        LoadPalette(sPanel_Pal, BG_PLTT_ID(15), PLTT_SIZE_4BPP);
        ScheduleBgCopyTilemapToVram(1);
        ScheduleBgCopyTilemapToVram(2);
        gMain.state++;
        break;
    case 2:
        InitWindows(sWindowTemplates);
        DeactivateAllTextPrinters();
        ScheduleBgCopyTilemapToVram(0);
        InitRace();
        gMain.state++;
        break;
    case 3:
        DoScheduledBgTilemapCopiesToVram();
        gMain.state++;
        break;
    default:
        {
            struct ScanlineEffectParams params =
            {
                .dmaDest = &REG_BG1HOFS,
                .dmaControl = SCANLINE_EFFECT_DMACNT_32BIT,
                .initState = 1,
            };

            if (IsDma3ManagerBusyWithBgCopy())
                break;
            BlendPalettes(PALETTES_ALL, 16, cover);
            BeginNormalPaletteFade(PALETTES_ALL, sRace->demo ? -4 : 0, 16, 0, cover);
            ScanlineEffect_Clear();
            BendTrack();
            gScanlineEffect.srcBuffer ^= 1;
            BendTrack();
            ScanlineEffect_SetParams(params);
            if (!sRace->demo)
                PlayBGM(MUS_CYCLING);
            ShowBg(0);
            ShowBg(1);
            ShowBg(2);
            SetVBlankCallback(VBlankCB_Race);
            SetMainCallback2(CB2_RunRace);
        }
        break;
    }
}

void StartHoverRace(MainCallback exitCallback, u32 raceClass)
{
    sRace = AllocZeroed(sizeof(*sRace));
    if (sRace == NULL)
    {
        gSpecialVar_Result = 0;
        SetMainCallback2(exitCallback);
        return;
    }
    sRace->exitCallback = exitCallback;
    sRace->raceClass = min(raceClass, RACE_CLASS_NEON);
    gMain.state = 0;
    SetMainCallback2(CB2_LoadRace);
}

// For the opening: some seconds out of a race, until vblankCounter1 reaches endFrame. VAR_RESULT is TRUE if a key cut it short.
void StartHoverRaceDemo(MainCallback exitCallback, u32 endFrame)
{
    gSpecialVar_Result = FALSE;
    StartHoverRace(exitCallback, RACE_CLASS_ROOKIE);
    if (sRace == NULL)
        return;
    sRace->demo = TRUE;
    sRace->demoEnd = endFrame;
}

static void Task_StartFromField(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        CleanupOverworldWindowsAndTilemaps();
        DestroyTask(taskId);
        StartHoverRace(CB2_ReturnToFieldContinueScriptPlayMapMusic, gSpecialVar_0x8004);
    }
}

// callnative Script_HoverRace, then waitstate. VAR_0x8004 is the class (RACE_CLASS_).
// VAR_RESULT comes back as the place, 1 to 4, or 0 if the player gave up. VAR_0x8006 is the time in tenths of a second.
void Script_HoverRace(void)
{
    LockPlayerFieldControls();
    FadeOutBGM(1);
    FadeScreen(FADE_TO_BLACK, 0);
    CreateTask(Task_StartFromField, 0);
}
