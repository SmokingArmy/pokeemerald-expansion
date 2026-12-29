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
#define TAG_TARGET    0x5309

#define COURSE_SPRITES 14
#define SPARK_SPRITES  12
#define STAR_SPRITES   14
#define ALIEN_SPRITES  3

#define TUNNEL_HALF    62   // how far the ship's centre may drift from the middle of the tunnel
#define SPACE_WIDTH    520
#define SPACE_HEIGHT   240
#define VERDANT_X      430
#define VERDANT_Y      92
#define HOME_X         44
#define HOME_Y         168
#define LAND_RANGE     50

enum { SCENE_LEAVE, SCENE_WARP, SCENE_SPACE, SCENE_ENTER, SCENE_COUNT };
enum { COURSE_ORB, COURSE_ROCK_A, COURSE_ROCK_B };
enum { VIEW_UP, VIEW_DOWN, VIEW_LEFT, VIEW_RIGHT };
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
    u8 shipSprites[4];
    u8 fireSprites[2];
    u8 courseSprites[COURSE_SPRITES];
    u8 courseIds[COURSE_SPRITES];
    u8 sparkSprites[SPARK_SPRITES];
    u8 starSprites[STAR_SPRITES];
    u8 alienSprites[ALIEN_SPRITES];
    u8 planetSprites[2];
    u8 targetSprites[4];
    u16 tilemaps[3][0x400];
};

static EWRAM_DATA struct ShipFlight *sFlight = NULL;

static const u32 sWalls_Gfx[] = INCBIN_U32("graphics/ship_flight/walls_tiles.bin");
static const u16 sWalls_Map[] = INCBIN_U16("graphics/ship_flight/walls_map.bin");
static const u16 sWalls_Pal[] = INCGFX_U16("graphics/ship_flight/walls.pal", ".gbapal");
static const u32 sStreaks_Gfx[] = INCBIN_U32("graphics/ship_flight/streaks_tiles.bin");
static const u16 sStreaks_Map[] = INCBIN_U16("graphics/ship_flight/streaks_map.bin");
static const u16 sStreaks_Pal[] = INCGFX_U16("graphics/ship_flight/streaks.pal", ".gbapal");
static const u32 sSpace_Gfx[] = INCBIN_U32("graphics/ship_flight/space_tiles.bin");
static const u16 sSpace_Map[] = INCBIN_U16("graphics/ship_flight/space_map.bin");
static const u16 sSpace_Pal[] = INCGFX_U16("graphics/ship_flight/space.pal", ".gbapal");
static const u32 sLeave_Gfx[] = INCBIN_U32("graphics/ship_flight/leave_tiles.bin");
static const u16 sLeave_Map[] = INCBIN_U16("graphics/ship_flight/leave_map.bin");
static const u16 sLeave_Pal[] = INCGFX_U16("graphics/ship_flight/leave.pal", ".gbapal");
static const u32 sEnter_Gfx[] = INCBIN_U32("graphics/ship_flight/enter_tiles.bin");
static const u16 sEnter_Map[] = INCBIN_U16("graphics/ship_flight/enter_map.bin");
static const u16 sEnter_Pal[] = INCGFX_U16("graphics/ship_flight/enter.pal", ".gbapal");

static const u32 sShip_Gfx[] = INCGFX_U32("graphics/ship_flight/ship.png", ".4bpp");
static const u16 sShip_Pal[] = INCGFX_U16("graphics/ship_flight/ship.pal", ".gbapal");
static const u32 sFire_Gfx[] = INCGFX_U32("graphics/ship_flight/fire.png", ".4bpp");
static const u32 sOrb_Gfx[] = INCGFX_U32("graphics/ship_flight/orb.png", ".4bpp");
static const u32 sSpark_Gfx[] = INCGFX_U32("graphics/ship_flight/spark.png", ".4bpp");
static const u32 sTarget_Gfx[] = INCGFX_U32("graphics/ship_flight/target.png", ".4bpp");
static const u32 sRock_Gfx[] = INCGFX_U32("graphics/ship_flight/asteroid.png", ".4bpp");
static const u16 sRock_Pal[] = INCGFX_U16("graphics/ship_flight/asteroid.pal", ".gbapal");
static const u32 sStar_Gfx[] = INCGFX_U32("graphics/ship_flight/star.png", ".4bpp");
static const u16 sStar_Pal[] = INCGFX_U16("graphics/ship_flight/star.pal", ".gbapal");
static const u32 sAlien_Gfx[] = INCGFX_U32("graphics/ship_flight/alien.png", ".4bpp");
static const u16 sAlien_Pal[] = INCGFX_U16("graphics/ship_flight/alien.pal", ".gbapal");
static const u32 sVerdant_Gfx[] = INCGFX_U32("graphics/ship_flight/planet_verdant.png", ".4bpp");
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
static const u8 sText_Verdant[] = _("VERDANT EXPANSE");
static const u8 sText_FlyRight[] = _("Fly to the green planet!");
static const u8 sText_Land[] = _("{A_BUTTON}: Land");
static const u8 sText_Orbs[] = _("{STR_VAR_1}");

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
    {}
};

static const struct SpriteSheet sSheets_Space[] =
{
    {sStar_Gfx, sizeof(sStar_Gfx), TAG_STAR},
    {sAlien_Gfx, sizeof(sAlien_Gfx), TAG_ALIEN},
    {sVerdant_Gfx, sizeof(sVerdant_Gfx), TAG_VERDANT},
    {sHome_Gfx, sizeof(sHome_Gfx), TAG_HOME},
    {sTarget_Gfx, sizeof(sTarget_Gfx), TAG_TARGET},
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
    {}
};

static const struct SpritePalette sPalette_Leave = {sLeaveShip_Pal, TAG_SHIP};
static const struct SpritePalette sPalette_Enter = {sEnterShip_Pal, TAG_SHIP};

static const struct OamData sOam_64x64 = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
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
    AddTextPrinterParameterized4(WIN_LEFT, FONT_NORMAL, 7, 1, 0, 0, sTextColor_Label, TEXT_SKIP_DRAW, sText_Verdant);
    AddTextPrinterParameterized4(WIN_LEFT, inRange ? FONT_NORMAL : FONT_SMALL, 7, 16, 0, 0, sTextColor_White, TEXT_SKIP_DRAW, inRange ? sText_Land : sText_FlyRight);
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
        fire->invisible = ship->invisible || (i == 1 && sFlight->view >= VIEW_LEFT);
    }
}

// ---- scene 1 and 4: painted shots ----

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
    if (sFlight->timer == 1)
        PlaySE(SE_SHIP);
    if (sFlight->timer == 108)
        PlaySE(SE_M_HYPER_BEAM);
    if (sFlight->timer >= 138 || JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON))
        sFlight->leaving = TRUE;
}

// ---- scene 2: the warp tunnel ----

// Where the middle of the tunnel is, in screen pixels, this far along
static s32 TunnelCentre(s32 distance)
{
    s32 amount = 256;
    s32 bend;

    if (distance < 300)
        return 120;
    if (distance < 700)
        amount = (distance - 300) * 256 / 400;
    if (distance > SHIP_WARP_LENGTH - 400)
        amount = max(0, (SHIP_WARP_LENGTH - distance) * 256 / 400);
    bend = Sin((distance >> 2) & 0xFF, 24) + Sin((distance * 3 >> 4) & 0xFF, 12);
    return 120 + bend * amount / 256;
}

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
    DrawProgress();
    DrawOrbCount();
    DrawPanel(WIN_BOTTOM);
    AddTextPrinterParameterized4(WIN_BOTTOM, FONT_NORMAL, GetStringCenterAlignXOffset(FONT_NORMAL, sText_Steer, 192), 1, 0, 0, sTextColor_White, TEXT_SKIP_DRAW, sText_Steer);
    CopyWindowToVram(WIN_BOTTOM, COPYWIN_GFX);
    PutWindowTilemap(WIN_LEFT);
    PutWindowTilemap(WIN_RIGHT);
    PutWindowTilemap(WIN_BOTTOM);
    sFlight->hintShown = TRUE;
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
    sFlight->invulnerable = 60;
    sFlight->shake = 18;
    sFlight->speed = 0x120;
    sFlight->vx = push;
    PlaySE(SE_BANG);
    SpawnSparks(sFlight->x >> 8, (sFlight->y >> 8) - 12, 6);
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
        sprite->x = TunnelCentre(object->distance) + object->offset;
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
            PlaySE(SE_PIN);
            SpawnSparks(sprite->x, sprite->y, 5);
            DestroySprite(sprite);
            sFlight->courseSprites[i] = SPRITE_NONE;
            DrawOrbCount();
        }
        else if (object->kind != COURSE_ORB && !sFlight->invulnerable && !sFlight->landing && dx + dy < 40 && dx < 32 && dy < 28)
        {
            HitSomething(sprite->x < shipX ? 0x280 : -0x280);
        }
    }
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
        if (JOY_HELD(B_BUTTON))
        {
            topSpeed = 0x500;
            sFlight->boosting = TRUE;
            if (JOY_NEW(B_BUTTON))
                PlaySE(SE_M_SKY_UPPERCUT);
        }
        if (JOY_HELD(DPAD_LEFT))
            targetX = -0x2A0;
        else if (JOY_HELD(DPAD_RIGHT))
            targetX = 0x2A0;
        if (JOY_HELD(DPAD_UP))
            targetY = -0x1C0;
        else if (JOY_HELD(DPAD_DOWN))
            targetY = 0x1C0;
        if (sFlight->timer < 50)
            targetY = -0x1C0; // flies itself in from below
        sFlight->vx = Approach(sFlight->vx, targetX, 0x38);
        sFlight->vy = Approach(sFlight->vy, targetY, 0x30);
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
            if (!sFlight->invulnerable)
                HitSomething(0x300);
        }
        else if (sFlight->x > (centre + TUNNEL_HALF) << 8)
        {
            sFlight->x = (centre + TUNNEL_HALF) << 8;
            if (!sFlight->invulnerable)
                HitSomething(-0x300);
        }
        if ((sFlight->distance >> 8) >= SHIP_WARP_LENGTH - 60)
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
    if (sFlight->hintShown && sFlight->timer > 220)
    {
        ClearWindowTilemap(WIN_BOTTOM);
        ScheduleBgCopyTilemapToVram(0);
        sFlight->hintShown = FALSE;
    }
    UpdateCourse();
    UpdateSparks();
    DrawProgress();
    PlaceShip(sFlight->x >> 8, sFlight->y >> 8);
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
    sFlight->planetSprites[0] = AddSprite(TAG_VERDANT, TAG_VERDANT, &sOam_64x64, 0, 0, 10);
    sFlight->planetSprites[1] = AddSprite(TAG_HOME, TAG_HOME, &sOam_64x64, 0, 0, 10);
    for (u32 i = 0; i < ALIEN_SPRITES; i++)
        sFlight->alienSprites[i] = AddSprite(TAG_ALIEN, TAG_ALIEN, &sOam_32x16, 0, 0, 12);
    for (u32 i = 0; i < STAR_SPRITES; i++)
        sFlight->starSprites[i] = AddSprite(TAG_STAR, TAG_STAR, &sOam_8x8, 0, 0, 14);
    sFlight->x = 40 << 8;
    sFlight->y = 120 << 8;
    sFlight->vx = 0x380;
    sFlight->vy = 0;
    sFlight->view = VIEW_RIGHT;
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

static void UpdateSpaceScene(void)
{
    s32 planetX, planetY, dx, dy, reach;
    s32 targetX = 0, targetY = 0;
    bool32 inRange;

    if (sFlight->landing)
    {
        // Dive at the planet, getting smaller
        sFlight->x += ((VERDANT_X << 8) - sFlight->x) / 12;
        sFlight->y += ((VERDANT_Y << 8) - sFlight->y) / 12;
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
            // Turn to the key that is held; keep the old heading while it still is
            if (targetX == 0 && targetY != 0)
                sFlight->view = targetY < 0 ? VIEW_UP : VIEW_DOWN;
            else if (targetY == 0 && targetX != 0)
                sFlight->view = targetX < 0 ? VIEW_LEFT : VIEW_RIGHT;
            else if (targetX != 0 && sFlight->view >= VIEW_LEFT)
                sFlight->view = targetX < 0 ? VIEW_LEFT : VIEW_RIGHT;
            else if (targetY != 0)
                sFlight->view = targetY < 0 ? VIEW_UP : VIEW_DOWN;
        }
        sFlight->vx = Approach(sFlight->vx, targetX, 0x18);
        sFlight->vy = Approach(sFlight->vy, targetY, 0x18);
        sFlight->x = Clamp(sFlight->x + sFlight->vx, 34 << 8, (SPACE_WIDTH - 34) << 8);
        sFlight->y = Clamp(sFlight->y + sFlight->vy, 30 << 8, (SPACE_HEIGHT - 34) << 8);
        // Lean into the sideways part of the turn
        if (sFlight->view >= VIEW_LEFT)
            targetX = sFlight->vy * (sFlight->view == VIEW_LEFT ? -12 : 12) / 0x220;
        else
            targetX = sFlight->vx * (sFlight->view == VIEW_DOWN ? -12 : 12) / 0x260;
        sFlight->bank = Approach(sFlight->bank, targetX, 1);
    }

    sFlight->cameraX = Clamp((sFlight->x >> 8) - 120, 0, SPACE_WIDTH - DISPLAY_WIDTH);
    sFlight->cameraY = Clamp((sFlight->y >> 8) - 80, 0, SPACE_HEIGHT - DISPLAY_HEIGHT);
    sFlight->bgX = sFlight->cameraX * 16 / (SPACE_WIDTH - DISPLAY_WIDTH);
    sFlight->bgY = sFlight->cameraY * 16 / (SPACE_HEIGHT - DISPLAY_HEIGHT);

    planetX = VERDANT_X - sFlight->cameraX;
    planetY = VERDANT_Y - sFlight->cameraY;
    PutInSpace(sFlight->planetSprites[0], planetX, planetY);
    PutInSpace(sFlight->planetSprites[1], HOME_X - sFlight->cameraX, HOME_Y - sFlight->cameraY);

    dx = abs((sFlight->x >> 8) - VERDANT_X);
    dy = abs((sFlight->y >> 8) - VERDANT_Y);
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
    PlaceShip((sFlight->x >> 8) - sFlight->cameraX, (sFlight->y >> 8) - sFlight->cameraY);
}

// ---- every frame, after the sprite engine has had its turn ----

static void PoseSprites(void)
{
    static const u8 sTwinkle[] = {0, 0, 1, 2, 1, 0, 0, 0};
    static const u8 sFireAngle[] = {[VIEW_UP] = 0, [VIEW_DOWN] = 128, [VIEW_LEFT] = 192, [VIEW_RIGHT] = 64};
    u32 flicker = (sFlight->timer / 3) % 3;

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

    SetVBlankCallback(NULL);
    ScanlineEffect_Stop();
    gSpecialVar_Result = sFlight->orbs;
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
        if (sFlight->scene + 1 == SCENE_COUNT)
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
    if (wasLeaving)
    {
        sFlight->leaving = TRUE;
    }
    else if (sFlight->leaving)
    {
        // White light between scenes, black at the very end
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, sFlight->scene == SCENE_ENTER ? RGB_BLACK : RGB_WHITE);
        if (sFlight->scene == SCENE_ENTER)
            FadeOutBGM(2);
    }
    RunTasks();
    AnimateSprites();
    PoseSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void LoadPicture(const u32 *tiles, u32 tilesSize, const u16 *map, const u16 *palette, u32 paletteSize)
{
    // The copy queue never runs a request over 40 KB, so these go in halves
    LoadBgTiles(1, tiles, 0x6000, 0);
    LoadBgTiles(1, tiles + 0x6000 / 4, tilesSize - 0x6000, 0x6000 / TILE_SIZE_8BPP);
    CpuCopy16(map, sFlight->tilemaps[1], 0x800);
    LoadPalette(palette, BG_PLTT_ID(1), paletteSize);
}

static void CB2_LoadScene(void)
{
    bool32 warp = sFlight->scene == SCENE_WARP;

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
        FillPalette(sFlight->scene == SCENE_LEAVE ? RGB_BLACK : RGB_WHITE, 0, PLTT_SIZE);
        CpuFill16(sFlight->scene == SCENE_LEAVE ? RGB_BLACK : RGB_WHITE, (void *)PLTT, PLTT_SIZE);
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
        case SCENE_LEAVE:
            LoadPicture(sLeave_Gfx, sizeof(sLeave_Gfx), sLeave_Map, sLeave_Pal, sizeof(sLeave_Pal));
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
            LoadPicture(sSpace_Gfx, sizeof(sSpace_Gfx), sSpace_Map, sSpace_Pal, sizeof(sSpace_Pal));
            break;
        case SCENE_ENTER:
            LoadPicture(sEnter_Gfx, sizeof(sEnter_Gfx), sEnter_Map, sEnter_Pal, sizeof(sEnter_Pal));
            break;
        }
        ScheduleBgCopyTilemapToVram(1);
        gMain.state++;
        break;
    case 2:
        sFlight->timer = 0;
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
        BlendPalettes(PALETTES_ALL, 16, sFlight->scene == SCENE_LEAVE ? RGB_BLACK : RGB_WHITE);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, sFlight->scene == SCENE_LEAVE ? RGB_BLACK : RGB_WHITE);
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
            PlayBGM(MUS_CYCLING);
        }
        if (warp || sFlight->scene == SCENE_SPACE)
            ShowBg(0);
        ShowBg(1);
        if (warp)
            ShowBg(2);
        SetVBlankCallback(VBlankCB_ShipFlight);
        SetMainCallback2(CB2_RunScene);
        break;
    }
}

void StartShipFlight(MainCallback exitCallback)
{
    sFlight = AllocZeroed(sizeof(*sFlight));
    if (sFlight == NULL)
    {
        SetMainCallback2(exitCallback);
        return;
    }
    sFlight->exitCallback = exitCallback;
    gMain.state = 0;
    SetMainCallback2(CB2_LoadScene);
}

static void Task_StartFromField(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        CleanupOverworldWindowsAndTilemaps();
        DestroyTask(taskId);
        StartShipFlight(CB2_ReturnToFieldContinueScriptPlayMapMusic);
    }
}

// callnative Script_FlyShip, then waitstate. VAR_RESULT comes back holding the orbs collected.
void Script_FlyShip(void)
{
    LockPlayerFieldControls();
    FadeOutBGM(1);
    FadeScreen(FADE_TO_BLACK, 0);
    CreateTask(Task_StartFromField, 0);
}
