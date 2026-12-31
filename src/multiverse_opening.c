// The film that plays before the title screen: the worlds, the starters, the ship, and Luminex becoming Omnexion.
// Every shot ends on a frame of one clock that starts with the music, so the cuts stay on the beat
// however long a shot takes to load. Any key skips to the title screen.
#include "global.h"
#include "bg.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "gpu_regs.h"
#include "m4a.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "multiverse_opening.h"
#include "palette.h"
#include "util.h"
#include "scanline_effect.h"
#include "ship_flight.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "international_string_util.h"
#include "task.h"
#include "text.h"
#include "title_screen.h"
#include "trainer_pokemon_sprites.h"
#include "trig.h"
#include "window.h"
#include "constants/event_objects.h"
#include "constants/event_object_movement.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "constants/species.h"

#define BAR 119 // frames in a bar of music
#define NO_TAG 0xFFFF
#define EVOLVES 74 // frame of the finale at which the light breaks
#define WORLD(n) (BAR * 2 + (BAR * 13 / 4) * (n) / 6) // home, and then six worlds in three bars and a beat

enum
{
    SHOT_GALAXY,
    SHOT_HOME,
    SHOT_NEON,
    SHOT_THALASSA,
    SHOT_SKYBREAK,
    SHOT_NORTHVEIL,
    SHOT_CROWNREACH,
    SHOT_BLUE,
    SHOT_CORRUPTED,
    SHOT_FIRE,
    SHOT_WATER,
    SHOT_GRASS,
    SHOT_COSMIC,
    SHOT_SHIP,
    SHOT_FINALE,
    SHOT_COUNT,
};

struct Shot
{
    const u32 *tiles;
    u32 tilesSize;
    const u16 *map;
    u32 mapSize;
    const u16 *palette;
    u32 paletteSize;
    const u8 *caption;
    u16 end;        // on the film's clock
    u16 species;
    s16 x, y;       // where the camera starts
    s8 dx, dy;      // camera speed, 1/16 pixels a frame
    u8 screenSize;
    bool8 lines;    // speed lines (16 colours) instead of a painted picture
    bool8 cinema;   // black bars above and below
};

static const u32 sHome_Gfx[] = INCBIN_U32("graphics/multiverse_opening/home_tiles.bin");
static const u16 sHome_Map[] = INCBIN_U16("graphics/multiverse_opening/home_map.bin");
static const u16 sHome_Pal[] = INCGFX_U16("graphics/multiverse_opening/home.pal", ".gbapal");
static const u32 sNeon_Gfx[] = INCBIN_U32("graphics/multiverse_opening/neon_tiles.bin");
static const u16 sNeon_Map[] = INCBIN_U16("graphics/multiverse_opening/neon_map.bin");
static const u16 sNeon_Pal[] = INCGFX_U16("graphics/multiverse_opening/neon.pal", ".gbapal");
static const u32 sThalassa_Gfx[] = INCBIN_U32("graphics/multiverse_opening/thalassa_tiles.bin");
static const u16 sThalassa_Map[] = INCBIN_U16("graphics/multiverse_opening/thalassa_map.bin");
static const u16 sThalassa_Pal[] = INCGFX_U16("graphics/multiverse_opening/thalassa.pal", ".gbapal");
static const u32 sSkybreak_Gfx[] = INCBIN_U32("graphics/multiverse_opening/skybreak_tiles.bin");
static const u16 sSkybreak_Map[] = INCBIN_U16("graphics/multiverse_opening/skybreak_map.bin");
static const u16 sSkybreak_Pal[] = INCGFX_U16("graphics/multiverse_opening/skybreak.pal", ".gbapal");
static const u32 sNorthveil_Gfx[] = INCBIN_U32("graphics/multiverse_opening/northveil_tiles.bin");
static const u16 sNorthveil_Map[] = INCBIN_U16("graphics/multiverse_opening/northveil_map.bin");
static const u16 sNorthveil_Pal[] = INCGFX_U16("graphics/multiverse_opening/northveil.pal", ".gbapal");
static const u32 sCrownreach_Gfx[] = INCBIN_U32("graphics/multiverse_opening/crownreach_tiles.bin");
static const u16 sCrownreach_Map[] = INCBIN_U16("graphics/multiverse_opening/crownreach_map.bin");
static const u16 sCrownreach_Pal[] = INCGFX_U16("graphics/multiverse_opening/crownreach.pal", ".gbapal");
static const u32 sBlue_Gfx[] = INCBIN_U32("graphics/multiverse_opening/blue_tiles.bin");
static const u16 sBlue_Map[] = INCBIN_U16("graphics/multiverse_opening/blue_map.bin");
static const u16 sBlue_Pal[] = INCGFX_U16("graphics/multiverse_opening/blue.pal", ".gbapal");
static const u32 sCorrupted_Gfx[] = INCBIN_U32("graphics/multiverse_opening/corrupted_tiles.bin");
static const u16 sCorrupted_Map[] = INCBIN_U16("graphics/multiverse_opening/corrupted_map.bin");
static const u16 sCorrupted_Pal[] = INCGFX_U16("graphics/multiverse_opening/corrupted.pal", ".gbapal");
static const u32 sLines_Gfx[] = INCBIN_U32("graphics/multiverse_opening/lines_tiles.bin");
static const u16 sLines_Map[] = INCBIN_U16("graphics/multiverse_opening/lines_map.bin");
static const u16 sLinesFire_Pal[] = INCGFX_U16("graphics/multiverse_opening/lines_fire.pal", ".gbapal");
static const u16 sLinesWater_Pal[] = INCGFX_U16("graphics/multiverse_opening/lines_water.pal", ".gbapal");
static const u16 sLinesGrass_Pal[] = INCGFX_U16("graphics/multiverse_opening/lines_grass.pal", ".gbapal");
static const u16 sLinesCosmic_Pal[] = INCGFX_U16("graphics/multiverse_opening/lines_cosmic.pal", ".gbapal");

#define PICTURE(name) .tiles = name##_Gfx, .tilesSize = sizeof(name##_Gfx), .map = name##_Map, .mapSize = sizeof(name##_Map), .palette = name##_Pal, .paletteSize = sizeof(name##_Pal)
#define LINES(pal) .tiles = sLines_Gfx, .tilesSize = sizeof(sLines_Gfx), .map = sLines_Map, .mapSize = sizeof(sLines_Map), .palette = pal, .paletteSize = PLTT_SIZE_4BPP, .lines = TRUE, .dx = 127

static const struct Shot sShots[SHOT_COUNT] =
{
    [SHOT_GALAXY] =
    {
        .tiles = gShipSpace_Gfx,
        .tilesSize = SHIP_SPACE_GFX_SIZE,
        .map = gShipSpace_Map,
        .mapSize = 0x800,
        .palette = gShipSpace_Pal,
        .paletteSize = SHIP_SPACE_PAL_SIZE,
        .caption = COMPOUND_STRING("Countless worlds, side by side."),
        .end = BAR * 5 / 4,
        .dx = 2, .dy = 1,
        .cinema = TRUE,
    },
    [SHOT_HOME] =
    {
        PICTURE(sHome),
        .caption = COMPOUND_STRING("One of them is home."),
        .end = WORLD(0),
        .y = 150, .dy = -16,
        .screenSize = 2,
        .cinema = TRUE,
    },
    [SHOT_NEON] =
    {
        PICTURE(sNeon),
        .caption = COMPOUND_STRING("NEON CITY"),
        .end = WORLD(1),
        .y = 150, .dy = -24,
        .screenSize = 2,
        .cinema = TRUE,
    },
    [SHOT_THALASSA] =
    {
        PICTURE(sThalassa),
        .caption = COMPOUND_STRING("THALASSA"),
        .end = WORLD(2),
        .x = 8, .dx = 24,
        .screenSize = 1,
        .cinema = TRUE,
    },
    [SHOT_SKYBREAK] =
    {
        PICTURE(sSkybreak),
        .caption = COMPOUND_STRING("SKYBREAK ISLES"),
        .end = WORLD(3),
        .y = 156, .dy = -30,
        .screenSize = 2,
        .cinema = TRUE,
    },
    [SHOT_NORTHVEIL] =
    {
        PICTURE(sNorthveil),
        .caption = COMPOUND_STRING("NORTHVEIL"),
        .end = WORLD(4),
        .x = 136, .dx = -24,
        .screenSize = 1,
        .cinema = TRUE,
    },
    [SHOT_CROWNREACH] =
    {
        PICTURE(sCrownreach),
        .caption = COMPOUND_STRING("CROWNREACH"),
        .end = WORLD(5),
        .y = 150, .dy = -24,
        .screenSize = 2,
        .cinema = TRUE,
    },
    [SHOT_BLUE] =
    {
        PICTURE(sBlue),
        .caption = COMPOUND_STRING("And one you may remember."),
        .end = WORLD(6),
        .y = 60, .dy = -12,
        .screenSize = 2,
        .cinema = TRUE,
    },
    [SHOT_CORRUPTED] =
    {
        PICTURE(sCorrupted),
        .caption = COMPOUND_STRING("Now something is tearing through."),
        .end = BAR * 6,
        .x = 128, .dx = -16,
        .screenSize = 1,
        .cinema = TRUE,
    },
    [SHOT_FIRE]   = {LINES(sLinesFire_Pal),   .species = SPECIES_CINDRITE, .end = BAR * 6 + 54},
    [SHOT_WATER]  = {LINES(sLinesWater_Pal),  .species = SPECIES_DEWLUNE,  .end = BAR * 6 + 108},
    [SHOT_GRASS]  = {LINES(sLinesGrass_Pal),  .species = SPECIES_ASTROBUD, .end = BAR * 6 + 162},
    [SHOT_COSMIC] = {LINES(sLinesCosmic_Pal), .species = SPECIES_NEXSPARK, .end = BAR * 8},
    [SHOT_SHIP]   = {.end = BAR * 11 - 12},
    [SHOT_FINALE] =
    {
        .tiles = gShipSpace_Gfx,
        .tilesSize = SHIP_SPACE_GFX_SIZE,
        .map = gShipSpace_Map,
        .mapSize = 0x800,
        .palette = gShipSpace_Pal,
        .paletteSize = SHIP_SPACE_PAL_SIZE,
        .species = SPECIES_OMNEXION,
        .end = BAR * 13 - 20,
        .x = 8, .y = 8,
    },
};

static EWRAM_DATA struct
{
    u32 start;
    u16 timer;
    u8 shot;
    bool8 leaving;
    bool8 skipped;
    u8 sprites[4];
    u16 monSprite;
    u16 monSprite2;
    u16 *tilemaps[2];
} sFilm = {0};

static const struct BgTemplate sBgTemplates[] =
{
    {.bg = 0, .charBaseIndex = 3, .mapBaseIndex = 29, .priority = 0},
    {.bg = 1, .charBaseIndex = 0, .mapBaseIndex = 30, .priority = 3},
};

static const struct WindowTemplate sWindowTemplates[] =
{
    {.bg = 0, .tilemapLeft = 0, .tilemapTop = 18, .width = 30, .height = 2, .paletteNum = 0, .baseBlock = 1},
    DUMMY_WIN_TEMPLATE,
};

static const u16 sText_Pal[] = {RGB_BLACK, RGB(4, 5, 10), RGB(29, 31, 31), RGB(8, 12, 18)};
static const u8 sTextColor[] = {TEXT_COLOR_TRANSPARENT, 2, 3};

static void CB2_LoadShot(void);

static u32 FilmClock(void)
{
    return gMain.vblankCounter1 - sFilm.start;
}

static void VBlankCB_Opening(void)
{
    const struct Shot *shot = &sShots[sFilm.shot];

    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    SetGpuReg(REG_OFFSET_BG1HOFS, shot->x + (sFilm.timer * shot->dx >> 4));
    SetGpuReg(REG_OFFSET_BG1VOFS, shot->y + (sFilm.timer * shot->dy >> 4));
}

static void FreeShot(void)
{
    SetVBlankCallback(NULL);
    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetAllPicSprites();
    FreeAllWindowBuffers();
    TRY_FREE_AND_SET_NULL(sFilm.tilemaps[1]);
    SetGpuReg(REG_OFFSET_WIN0H, 0);
    SetGpuReg(REG_OFFSET_WIN0V, 0);
    SetGpuReg(REG_OFFSET_WININ, 0);
    SetGpuReg(REG_OFFSET_WINOUT, 0);
}

static void EndFilm(void)
{
    SetMainCallback2(CB2_InitTitleScreen);
}

static void CB2_AfterShip(void)
{
    if (gSpecialVar_Result)
    {
        FadeOutBGM(2);
        EndFilm();
        return;
    }
    sFilm.shot = SHOT_FINALE;
    gMain.state = 0;
    SetMainCallback2(CB2_LoadShot);
}

static void NextShot(void)
{
    FreeShot();
    if (sFilm.skipped || sFilm.shot + 1 == SHOT_COUNT)
    {
        EndFilm();
        return;
    }
    sFilm.shot++;
    if (sFilm.shot == SHOT_SHIP)
    {
        StartShipDemo(CB2_AfterShip, sFilm.start + sShots[SHOT_SHIP].end);
        return;
    }
    gMain.state = 0;
    SetMainCallback2(CB2_LoadShot);
}

// ---- the actors ----

static u8 AddWalker(u16 graphicsId, s16 x, s16 y, u32 anim)
{
    u8 spriteId = CreateObjectGraphicsSprite(graphicsId, SpriteCallbackDummy, x, y, 1);

    gSprites[spriteId].oam.priority = 2;
    StartSpriteAnim(&gSprites[spriteId], anim);
    return spriteId;
}

// Somebody who walks through a world of four greens has four greens as well
static void PaintFourGreens(u32 paletteNum)
{
    static const u16 sGreens[] = {RGB(3, 6, 8), RGB(6, 13, 10), RGB(17, 24, 14), RGB(28, 31, 26)};
    u16 colors[16];

    for (u32 i = 0; i < ARRAY_COUNT(colors); i++)
    {
        u16 color = gPlttBufferUnfaded[OBJ_PLTT_ID(paletteNum) + i];
        u32 light = GET_R(color) * 3 + GET_G(color) * 5 + GET_B(color) * 2; // of 310

        colors[i] = sGreens[light < 80 ? 0 : light < 135 ? 1 : light < 210 ? 2 : 3];
    }
    LoadPalette(colors, OBJ_PLTT_ID(paletteNum), sizeof(colors));
}

static u16 AddMon(u32 species, s16 x, s16 y, u32 palette)
{
    u16 spriteId = CreateMonPicSprite(species, FALSE, 0, TRUE, x, y, palette, NO_TAG);
    struct Sprite *sprite = &gSprites[spriteId];

    sprite->callback = SpriteCallbackDummy;
    sprite->affineAnims = gDummySpriteAffineAnimTable;
    sprite->oam.priority = 1;
    sprite->oam.affineMode = ST_OAM_AFFINE_DOUBLE;
    sprite->oam.matrixNum = AllocOamMatrix();
    CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, ST_OAM_AFFINE_DOUBLE);
    return spriteId;
}

static void SetZoom(u16 spriteId, s32 percent)
{
    s32 scale = 25600 / percent;

    SetOamMatrix(gSprites[spriteId].oam.matrixNum, scale, 0, 0, scale);
}

static const u32 sFlake_Gfx[] = {0x00000000, 0x00000000, 0x00011000, 0x00111100, 0x00111100, 0x00011000, 0x00000000, 0x00000000};
static const u16 sFlake_Pal[] = {RGB_BLACK, RGB_WHITE};
static const struct SpriteSheet sFlakeSheet = {sFlake_Gfx, sizeof(sFlake_Gfx), 0x5A0};
static const struct SpritePalette sFlakePalette = {sFlake_Pal, 0x5A0};
static const struct OamData sFlakeOam = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};

static void SpriteCB_Flake(struct Sprite *sprite)
{
    sprite->data[0]++;
    sprite->x2 = Sin((sprite->data[0] * 3 + sprite->data[1]) & 0xFF, 5) + sprite->data[0] / 2;
    sprite->y2 = (sprite->data[2] + sprite->data[0] * sprite->data[3] / 8) % 144;
}

static const struct SpriteTemplate sFlakeTemplate =
{
    .tileTag = 0x5A0,
    .paletteTag = 0x5A0,
    .oam = &sFlakeOam,
    .callback = SpriteCB_Flake,
};

static void StartSnow(void)
{
    LoadSpriteSheet(&sFlakeSheet);
    LoadSpritePalette(&sFlakePalette);
    for (u32 i = 0; i < 28; i++)
    {
        u32 spriteId = CreateSprite(&sFlakeTemplate, (i * 53) % 250 - 20, 12, 0);

        if (spriteId == MAX_SPRITES)
            return;
        gSprites[spriteId].data[1] = i * 37;
        gSprites[spriteId].data[2] = (i * 61) % 144;
        gSprites[spriteId].data[3] = 6 + i % 5;
    }
}

static void InitActors(void)
{
    const struct Shot *shot = &sShots[sFilm.shot];

    sFilm.monSprite = sFilm.monSprite2 = SPRITE_NONE;
    switch (sFilm.shot)
    {
    case SHOT_HOME:
        AddWalker(OBJ_EVENT_GFX_BRENDAN_NORMAL, 120, 92, ANIM_STD_GO_NORTH);
        break;
    case SHOT_NEON:
        sFilm.sprites[0] = AddWalker(OBJ_EVENT_GFX_MAY_ACRO_BIKE, 120, 150, ANIM_STD_GO_NORTH);
        break;
    case SHOT_THALASSA:
        sFilm.sprites[0] = AddWalker(OBJ_EVENT_GFX_SPECIES(MANTINE), 260, 52, ANIM_STD_GO_WEST);
        break;
    case SHOT_SKYBREAK:
        sFilm.sprites[0] = AddWalker(OBJ_EVENT_GFX_JET_PACK_MALE, 62, 150, ANIM_STD_GO_NORTH);
        break;
    case SHOT_NORTHVEIL:
        sFilm.sprites[0] = AddWalker(OBJ_EVENT_GFX_MAY_NORMAL, 190, 118, ANIM_STD_GO_FAST_WEST);
        StartSnow();
        break;
    case SHOT_CROWNREACH:
        sFilm.sprites[0] = AddWalker(OBJ_EVENT_GFX_BRENDAN_NORMAL, 120, 100, ANIM_STD_GO_FAST_NORTH);
        break;
    case SHOT_BLUE:
        sFilm.sprites[0] = AddWalker(OBJ_EVENT_GFX_BRENDAN_NORMAL, 136, 128, ANIM_STD_GO_NORTH);
        PaintFourGreens(gSprites[sFilm.sprites[0]].oam.paletteNum);
        break;
    case SHOT_CORRUPTED:
        sFilm.sprites[0] = AddWalker(OBJ_EVENT_GFX_BRENDAN_NORMAL, 0, 74, ANIM_STD_GO_FAST_WEST);
        break;
    case SHOT_FINALE:
        sFilm.monSprite2 = AddMon(SPECIES_LUMINEX, 120, 76, 14);
        sFilm.monSprite = AddMon(shot->species, 120, 76, 15);
        gSprites[sFilm.monSprite].invisible = TRUE;
        break;
    default:
        if (shot->lines)
            sFilm.monSprite = AddMon(shot->species, -60, 80, 15);
        break;
    }
}

static void UpdateActors(void)
{
    s32 timer = sFilm.timer;

    switch (sFilm.shot)
    {
    case SHOT_NEON:
    case SHOT_SKYBREAK:
        // Overtakes the camera
        gSprites[sFilm.sprites[0]].y = 150 - timer * 3 / 2;
        break;
    case SHOT_THALASSA:
        gSprites[sFilm.sprites[0]].x = 250 - timer * 5 / 2;
        gSprites[sFilm.sprites[0]].y2 = Sin((timer * 6) & 0xFF, 4);
        break;
    case SHOT_NORTHVEIL:
        gSprites[sFilm.sprites[0]].x = 186 - timer / 2;
        break;
    case SHOT_BLUE:
        gSprites[sFilm.sprites[0]].y = 128 - timer / 4;
        break;
    case SHOT_CORRUPTED:
        gSprites[sFilm.sprites[0]].x = 206 - timer / 2;
        // The world flickers as the tear opens
        if (timer == 60 || timer == 72 || timer == 92)
            BeginNormalPaletteFade(PALETTES_ALL, -2, 8, 0, RGB(31, 12, 28));
        break;
    case SHOT_FIRE:
    case SHOT_WATER:
    case SHOT_GRASS:
    case SHOT_COSMIC:
    {
        // In fast from the side, hang, and drift on
        s32 x = timer < 8 ? 120 - (8 - timer) * (8 - timer) * 3 : 120 + (timer - 8) / 4;
        bool32 mirrored = sFilm.shot == SHOT_WATER || sFilm.shot == SHOT_COSMIC;

        gSprites[sFilm.monSprite].x = mirrored ? 240 - x : x;
        SetZoom(sFilm.monSprite, 170 + min(timer, 30));
        if (timer == 2)
            PlayCry_Normal(sShots[sFilm.shot].species, 0);
        break;
    }
    case SHOT_FINALE:
    {
        // Luminex glows white, and when the light goes Omnexion stands there
        s32 glow = 0;

        if (timer < EVOLVES)
        {
            glow = max(0, timer - 26) * 16 / (EVOLVES - 28);
            glow = min(glow, 16);
            SetZoom(sFilm.monSprite2, 110 + timer / 3);
            // The light beats faster and faster
            if (timer > 34)
                gSprites[sFilm.monSprite2].x2 = timer & 2 ? 1 : -1;
        }
        else
        {
            s32 since = timer - EVOLVES;

            glow = max(0, 16 - since / 2);
            // Bursts out, and settles
            SetZoom(sFilm.monSprite, since < 6 ? 150 + since * 8 : max(180, 198 - (since - 6) * 2));
            if (since > 24)
                gSprites[sFilm.monSprite].y2 = Sin(((since - 24) * 2) & 0xFF, 3);
        }
        gSprites[sFilm.monSprite2].invisible = timer >= EVOLVES;
        gSprites[sFilm.monSprite].invisible = timer < EVOLVES;
        if (timer == EVOLVES)
            BeginNormalPaletteFade(0x0000FFFF, 0, 16, 0, RGB_WHITE); // the whole sky flashes
        if (!gPaletteFade.active || (timer >= EVOLVES && glow != 0))
        {
            BlendPalette(OBJ_PLTT_ID(15), 16, glow, RGB_WHITE);
            BlendPalette(OBJ_PLTT_ID(14), 16, glow, RGB_WHITE);
        }
        if (timer == EVOLVES + 4)
            PlayCry_Normal(SPECIES_OMNEXION, 0);
        break;
    }
    }
}

// ---- running a shot ----

static void CB2_RunShot(void)
{
    if (sFilm.leaving)
    {
        if (JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON | SELECT_BUTTON))
            sFilm.skipped = TRUE;
        if (!gPaletteFade.active)
        {
            NextShot();
            return;
        }
    }
    else if (sFilm.skipped || JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON | SELECT_BUTTON))
    {
        sFilm.skipped = sFilm.leaving = TRUE;
        FadeOutBGM(2);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    }
    else if (FilmClock() >= sShots[sFilm.shot].end)
    {
        sFilm.leaving = TRUE;
        // Quick white cuts; the last one opens slowly onto the title screen
        BeginNormalPaletteFade(PALETTES_ALL, sFilm.shot == SHOT_FINALE ? 1 : -8, 0, 16, RGB_WHITE);
    }
    sFilm.timer++;
    UpdateActors();
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static void CB2_LoadShot(void)
{
    const struct Shot *shot = &sShots[sFilm.shot];
    u16 cover = sFilm.shot == SHOT_GALAXY ? RGB_BLACK : RGB_WHITE;

    if (JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON | SELECT_BUTTON))
        sFilm.skipped = TRUE; // acted on as soon as the shot is up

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
        ResetAllPicSprites();
        FillPalette(cover, 0, PLTT_SIZE);
        CpuFill16(cover, (void *)PLTT, PLTT_SIZE);
        gMain.state++;
        break;
    case 1:
        sFilm.tilemaps[1] = AllocZeroed(0x1000);
        if (sFilm.tilemaps[1] == NULL)
        {
            EndFilm();
            return;
        }
        ResetAllBgsCoordinates();
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
        SetBgTilemapBuffer(1, sFilm.tilemaps[1]);
        SetBgAttribute(1, BG_ATTR_SCREENSIZE, shot->screenSize);
        SetBgAttribute(1, BG_ATTR_PALETTEMODE, !shot->lines);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
        // The screen is off, so everything can go in at once: the cuts stay short
        DmaCopyLarge32(3, shot->tiles, (void *)VRAM, shot->tilesSize, 0x1000);
        CpuCopy16(shot->map, sFilm.tilemaps[1], shot->mapSize);
        CopyBgTilemapBufferToVram(1);
        LoadPalette(shot->palette, BG_PLTT_ID(shot->lines ? 0 : 1), shot->paletteSize);
        gMain.state++;
        break;
    case 2:
        InitWindows(sWindowTemplates);
        DeactivateAllTextPrinters();
        if (!shot->lines)
            LoadPalette(sText_Pal, BG_PLTT_ID(0), sizeof(sText_Pal));
        if (shot->caption != NULL)
        {
            FillWindowPixelBuffer(0, PIXEL_FILL(0));
            AddTextPrinterParameterized4(0, FONT_NORMAL, GetStringCenterAlignXOffset(FONT_NORMAL, shot->caption, 240), 0, 0, 0, sTextColor, TEXT_SKIP_DRAW, shot->caption);
            PutWindowTilemap(0);
            CopyWindowToVram(0, COPYWIN_FULL);
        }
        sFilm.timer = 0;
        sFilm.leaving = FALSE;
        InitActors();
        UpdateActors();
        gMain.state++;
        break;
    default:
        if (IsDma3ManagerBusyWithBgCopy())
            break;
        if (sFilm.shot == SHOT_GALAXY)
        {
            m4aSongNumStart(MUS_MULTIVERSE_OPENING);
            sFilm.start = gMain.vblankCounter1;
        }
        BlendPalettes(PALETTES_ALL, 16, cover);
        BeginNormalPaletteFade(PALETTES_ALL, sFilm.shot == SHOT_GALAXY ? 2 : -4, 16, 0, cover);
        if (shot->cinema)
        {
            SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(0, DISPLAY_WIDTH));
            SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(16, DISPLAY_HEIGHT - 16));
            SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG1 | WININ_WIN0_OBJ | WININ_WIN0_CLR);
            SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG0 | WINOUT_WIN01_CLR);
            SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
        }
        ShowBg(1);
        if (shot->caption != NULL)
            ShowBg(0);
        AnimateSprites();
        BuildOamBuffer();
        SetVBlankCallback(VBlankCB_Opening);
        SetMainCallback2(CB2_RunShot);
        break;
    }
}

void CB2_StartMultiverseOpening(void)
{
    sFilm.shot = SHOT_GALAXY;
    sFilm.skipped = FALSE;
    sFilm.tilemaps[1] = NULL;
    gMain.state = 0;
    SetMainCallback2(CB2_LoadShot);
}
