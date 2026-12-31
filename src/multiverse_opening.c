// The film that plays before the title screen: the worlds, the starters, battles, the hover race, the ship, and something in the dark.
// Every shot ends on a frame of one clock that starts with the music, so the cuts stay on the beat
// however long a shot takes to load. Any key skips to the title screen.
#include "global.h"
#include "battle_anim.h"
#include "bg.h"
#include "decompress.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "gpu_regs.h"
#include "hover_race.h"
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
#include "constants/battle_anim.h"
#include "constants/event_objects.h"
#include "constants/event_object_movement.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "constants/species.h"

#define BAR 119 // frames in a bar of music
#define NO_TAG 0xFFFF
#define WORLD(n) (BAR * 7 / 4 + (BAR * 11 / 4) * (n) / 6) // home, and then six worlds
#define STARTER(n) (BAR * 21 / 4 + BAR * 5 * (n) / 12)
#define FIGHT(n) (BAR * 13 / 2 + BAR * 2 * (n) / 3)

// A battle, frame by frame
#define STREAM_STARTS 9
#define FLIGHT 12
#define FIRST_HIT (STREAM_STARTS + FLIGHT)
#define STREAM_ENDS 38
#define KNOCKED_OUT 46
#define HP_COLORS (BG_PLTT_ID(1) + 160) // two for every two pixels of the foe's bar: see op_battle.py
#define HP_STEPS 24

// The finale
#define HUNTED 72
#define LOCKED 104
#define ESCAPES 134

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
    SHOT_BATTLE_FIRE,
    SHOT_BATTLE_WATER,
    SHOT_BATTLE_GRASS,
    SHOT_RACE,
    SHOT_SHIP,
    SHOT_FINALE,
    SHOT_COUNT,
};

struct Battle
{
    const u8 *text;
    u16 mon;
    u16 foe;
    u16 foeY;
    u16 tag;        // what flies
    u16 hitTag;     // and what it does
    u16 sound;
    u8 size;        // of what flies, in tiles squared
    u8 frames;
    u8 hitFrames;
    u8 sway;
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
    const struct Battle *battle;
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
static const u32 sBattleIce_Gfx[] = INCBIN_U32("graphics/multiverse_opening/battle_ice_tiles.bin");
static const u16 sBattleIce_Map[] = INCBIN_U16("graphics/multiverse_opening/battle_ice_map.bin");
static const u16 sBattleIce_Pal[] = INCGFX_U16("graphics/multiverse_opening/battle_ice.pal", ".gbapal");
static const u32 sBattleLava_Gfx[] = INCBIN_U32("graphics/multiverse_opening/battle_fire_tiles.bin");
static const u16 sBattleLava_Map[] = INCBIN_U16("graphics/multiverse_opening/battle_fire_map.bin");
static const u16 sBattleLava_Pal[] = INCGFX_U16("graphics/multiverse_opening/battle_fire.pal", ".gbapal");
static const u32 sBattleSea_Gfx[] = INCBIN_U32("graphics/multiverse_opening/battle_water_tiles.bin");
static const u16 sBattleSea_Map[] = INCBIN_U16("graphics/multiverse_opening/battle_water_map.bin");
static const u16 sBattleSea_Pal[] = INCGFX_U16("graphics/multiverse_opening/battle_water.pal", ".gbapal");
static const u32 sLines_Gfx[] = INCBIN_U32("graphics/multiverse_opening/lines_tiles.bin");
static const u16 sLines_Map[] = INCBIN_U16("graphics/multiverse_opening/lines_map.bin");
static const u16 sLinesFire_Pal[] = INCGFX_U16("graphics/multiverse_opening/lines_fire.pal", ".gbapal");
static const u16 sLinesWater_Pal[] = INCGFX_U16("graphics/multiverse_opening/lines_water.pal", ".gbapal");
static const u16 sLinesGrass_Pal[] = INCGFX_U16("graphics/multiverse_opening/lines_grass.pal", ".gbapal");
static const u32 sShadow_Gfx[] = INCGFX_U32("graphics/multiverse_opening/shadow.png", ".4bpp");
static const u32 sTarget_Gfx[] = INCGFX_U32("graphics/ship_flight/target.png", ".4bpp");

#define PICTURE(name) .tiles = name##_Gfx, .tilesSize = sizeof(name##_Gfx), .map = name##_Map, .mapSize = sizeof(name##_Map), .palette = name##_Pal, .paletteSize = sizeof(name##_Pal)
#define LINES(pal) .tiles = sLines_Gfx, .tilesSize = sizeof(sLines_Gfx), .map = sLines_Map, .mapSize = sizeof(sLines_Map), .palette = pal, .paletteSize = PLTT_SIZE_4BPP, .lines = TRUE, .dx = 127

static const struct Battle sBattleFire =
{
    .text = COMPOUND_STRING("Obsidinova used Flamethrower!"),
    .mon = SPECIES_OBSIDINOVA, .foe = SPECIES_ABOMASNOW, .foeY = 40,
    .tag = ANIM_TAG_SMALL_EMBER, .size = 4, .frames = 5, .sway = 5,
    .hitTag = ANIM_TAG_EXPLOSION, .hitFrames = 4,
    .sound = SE_M_FLAMETHROWER,
};

static const struct Battle sBattleWater =
{
    .text = COMPOUND_STRING("Abyslune used Hydro Pump!"),
    .mon = SPECIES_ABYSLUNE, .foe = SPECIES_VOLCARONA, .foeY = 38,
    .tag = ANIM_TAG_HYDRO_PUMP, .size = 2, .frames = 4, .sway = 9,
    .hitTag = ANIM_TAG_WATER_IMPACT, .hitFrames = 1,
    .sound = SE_M_HYDRO_PUMP,
};

static const struct Battle sBattleGrass =
{
    .text = COMPOUND_STRING("Verdastra used Leaf Storm!"),
    .mon = SPECIES_VERDASTRA, .foe = SPECIES_BLASTOISE, .foeY = 44,
    .tag = ANIM_TAG_LEAF, .size = 2, .frames = 9, .sway = 16,
    .hitTag = ANIM_TAG_IMPACT, .hitFrames = 1,
    .sound = SE_M_RAZOR_WIND,
};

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
        .end = BAR,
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
        .end = STARTER(0),
        .x = 128, .dx = -16,
        .screenSize = 1,
        .cinema = TRUE,
    },
    [SHOT_FIRE]  = {LINES(sLinesFire_Pal),  .species = SPECIES_CINDRITE, .end = STARTER(1)},
    [SHOT_WATER] = {LINES(sLinesWater_Pal), .species = SPECIES_DEWLUNE,  .end = STARTER(2)},
    [SHOT_GRASS] = {LINES(sLinesGrass_Pal), .species = SPECIES_ASTROBUD, .end = FIGHT(0)},
    [SHOT_BATTLE_FIRE]  = {PICTURE(sBattleIce),   .battle = &sBattleFire,  .end = FIGHT(1)},
    [SHOT_BATTLE_WATER] = {PICTURE(sBattleLava),  .battle = &sBattleWater, .end = FIGHT(2)},
    [SHOT_BATTLE_GRASS] = {PICTURE(sBattleSea), .battle = &sBattleGrass, .end = FIGHT(3)},
    [SHOT_RACE] = {.end = BAR * 39 / 4},
    [SHOT_SHIP] = {.end = BAR * 45 / 4},
    [SHOT_FINALE] =
    {
        .tiles = gShipSpace_Gfx,
        .tilesSize = SHIP_SPACE_GFX_SIZE,
        .map = gShipSpace_Map,
        .mapSize = 0x800,
        .palette = gShipSpace_Pal,
        .paletteSize = SHIP_SPACE_PAL_SIZE,
        .caption = COMPOUND_STRING("It has been hiding for a long time."),
        .species = SPECIES_OMNEXION,
        .end = BAR * 13 - 20,
        .x = 8, .y = 8,
        .dx = 1,
        .cinema = TRUE,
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
    {.bg = 0, .tilemapLeft = 2, .tilemapTop = 15, .width = 25, .height = 4, .paletteNum = 0, .baseBlock = 61},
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
    SetGpuReg(REG_OFFSET_WIN1H, 0);
    SetGpuReg(REG_OFFSET_WIN1V, 0);
    SetGpuReg(REG_OFFSET_WININ, 0);
    SetGpuReg(REG_OFFSET_WINOUT, 0);
}

static void EndFilm(void)
{
    SetMainCallback2(CB2_InitTitleScreen);
}

static void StartShot(u32 shot);

// The race and the ship fly on their own; VAR_RESULT says whether a key cut them short
static void CB2_AfterDemo(void)
{
    if (gSpecialVar_Result)
    {
        FadeOutBGM(2);
        EndFilm();
        return;
    }
    StartShot(sFilm.shot + 1);
}

static void StartShot(u32 shot)
{
    sFilm.shot = shot;
    if (shot == SHOT_RACE)
    {
        StartHoverRaceDemo(CB2_AfterDemo, sFilm.start + sShots[shot].end);
    }
    else if (shot == SHOT_SHIP)
    {
        StartShipDemo(CB2_AfterDemo, sFilm.start + sShots[shot].end);
    }
    else
    {
        gMain.state = 0;
        SetMainCallback2(CB2_LoadShot);
    }
}

static void NextShot(void)
{
    FreeShot();
    if (sFilm.skipped || sFilm.shot + 1 == SHOT_COUNT)
    {
        EndFilm();
        return;
    }
    StartShot(sFilm.shot + 1);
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

static void PrintLine(u32 window, const u8 *text, u32 x)
{
    FillWindowPixelBuffer(window, PIXEL_FILL(0));
    AddTextPrinterParameterized4(window, FONT_NORMAL, x, 0, 0, 0, sTextColor, TEXT_SKIP_DRAW, text);
    PutWindowTilemap(window);
    CopyWindowToVram(window, COPYWIN_FULL);
}

static void PrintCaption(const u8 *text)
{
    PrintLine(0, text, GetStringCenterAlignXOffset(FONT_NORMAL, text, 240));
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

// ---- battles ----

static const struct OamData sOam_16x16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
static const struct OamData sOam_32x32 = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};

static u32 AddEffect(u16 tag, const struct OamData *oam, s16 x, s16 y, SpriteCallback callback)
{
    struct SpriteTemplate template =
    {
        .tileTag = tag,
        .paletteTag = tag,
        .oam = oam,
        .callback = callback,
    };

    return CreateSprite(&template, x, y, 0);
}

// Out of the starter's mouth and across the field
static void SpriteCB_Stream(struct Sprite *sprite)
{
    const struct Battle *battle = sShots[sFilm.shot].battle;
    s32 t = sprite->data[0]++;

    if (t >= FLIGHT)
    {
        DestroySprite(sprite);
        return;
    }
    sprite->x = 92 + 84 * t / FLIGHT;
    sprite->y = 78 - 34 * t / FLIGHT + Sin((sprite->data[1] + t * 14) & 0xFF, battle->sway) * min(t, 6) / 6;
    sprite->oam.tileNum = sprite->sheetTileStart + ((t + sprite->data[1] / 16) * battle->frames / FLIGHT) % battle->frames * battle->size * battle->size;
}

static void SpriteCB_Hit(struct Sprite *sprite)
{
    const struct Battle *battle = sShots[sFilm.shot].battle;
    s32 t = sprite->data[0]++;

    if (t >= 10)
    {
        DestroySprite(sprite);
        return;
    }
    sprite->oam.tileNum = sprite->sheetTileStart + t * battle->hitFrames / 10 * 16;
    sprite->invisible = battle->hitFrames == 1 && t > 5 && (t & 1);
}

static void InitBattle(const struct Battle *battle)
{
    LoadCompressedSpriteSheetUsingHeap(&gBattleAnimTable[battle->tag - ANIM_SPRITES_START].pic);
    LoadSpritePalette(&gBattleAnimTable[battle->tag - ANIM_SPRITES_START].palette);
    LoadCompressedSpriteSheetUsingHeap(&gBattleAnimTable[battle->hitTag - ANIM_SPRITES_START].pic);
    LoadSpritePalette(&gBattleAnimTable[battle->hitTag - ANIM_SPRITES_START].palette);
    sFilm.monSprite = CreateMonPicSprite(battle->mon, FALSE, 0, FALSE, 72, 80, 15, NO_TAG);
    sFilm.monSprite2 = CreateMonPicSprite(battle->foe, FALSE, 0, TRUE, 176, battle->foeY, 14, NO_TAG);
    gSprites[sFilm.monSprite].callback = gSprites[sFilm.monSprite2].callback = SpriteCallbackDummy;
    gSprites[sFilm.monSprite].oam.priority = gSprites[sFilm.monSprite2].oam.priority = 1;
    gSprites[sFilm.monSprite].subpriority = 5;
    gSprites[sFilm.monSprite2].subpriority = 6;
}

static void DrawFoeHP(s32 left)
{
    u16 colors[HP_STEPS * 2];
    u16 dark = RGB(11, 26, 16), light = RGB(14, 31, 21);

    if (left <= HP_STEPS / 5)
        dark = RGB(26, 8, 8), light = RGB(31, 13, 11);
    else if (left <= HP_STEPS / 2)
        dark = RGB(25, 20, 5), light = RGB(31, 28, 9);
    for (s32 i = 0; i < HP_STEPS; i++)
    {
        colors[i * 2] = i < left ? dark : RGB(1, 4, 7);
        colors[i * 2 + 1] = i < left ? light : RGB(1, 4, 7);
    }
    LoadPalette(colors, HP_COLORS, sizeof(colors));
}

static void UpdateBattle(const struct Battle *battle, s32 timer)
{
    struct Sprite *mon = &gSprites[sFilm.monSprite];
    struct Sprite *foe = &gSprites[sFilm.monSprite2];

    if (timer == 2)
        PlayCry_Normal(battle->mon, 0);
    // Leans into it
    mon->x2 = timer < 4 ? 0 : timer < 10 ? (timer - 4) * 2 : timer < STREAM_ENDS ? 12 - (timer & 2) / 2 : max(0, 12 - (timer - STREAM_ENDS));
    mon->y2 = -mon->x2 / 3;
    if (timer >= STREAM_STARTS && timer < STREAM_ENDS && timer % 2 == 0)
    {
        u32 spriteId = AddEffect(battle->tag, battle->size == 4 ? &sOam_32x32 : &sOam_16x16, 92, 78, SpriteCB_Stream);

        if (spriteId != MAX_SPRITES)
            gSprites[spriteId].data[1] = (timer * 37) & 0xFF;
        if (timer == STREAM_STARTS)
            PlaySE(battle->sound);
    }
    if (timer < FIRST_HIT || sFilm.leaving)
        return;
    if (timer < KNOCKED_OUT && (timer - FIRST_HIT) % 6 == 0)
    {
        static const s8 sPlaces[][2] = {{0, 4}, {-16, -10}, {14, 8}, {-10, 14}, {12, -14}};
        u32 i = (timer - FIRST_HIT) / 6 % ARRAY_COUNT(sPlaces);
        u32 spriteId = AddEffect(battle->hitTag, &sOam_32x32, 176 + sPlaces[i][0], battle->foeY + 6 + sPlaces[i][1], SpriteCB_Hit);

        if (spriteId != MAX_SPRITES)
            gSprites[spriteId].subpriority = 0;
    }
    if (timer == FIRST_HIT)
        PlaySE(SE_SUPER_EFFECTIVE);
    if (timer == FIRST_HIT + 11)
        PrintLine(1, COMPOUND_STRING("It's super effective!"), 0);
    if (timer <= KNOCKED_OUT)
        DrawFoeHP(HP_STEPS - HP_STEPS * (timer - FIRST_HIT) / (KNOCKED_OUT - FIRST_HIT));
    foe->x2 = timer < KNOCKED_OUT ? (timer & 2 ? 3 : -3) : 0;
    if (timer < KNOCKED_OUT)
    {
        BlendPalette(OBJ_PLTT_ID(14), 16, timer & 4 ? 9 : 0, RGB_WHITE);
    }
    else
    {
        // Down it goes
        foe->y2 = (timer - KNOCKED_OUT) * (timer - KNOCKED_OUT) / 5;
        BlendPalette(OBJ_PLTT_ID(14), 16, min(16, timer - KNOCKED_OUT), RGB_WHITE);
    }
}

// ---- the last shot: a shape in the dark ----

static const struct SpriteSheet sShadowSheet = {sShadow_Gfx, sizeof(sShadow_Gfx), 0x5A2};
static const struct OamData sOam_Shadow = {.affineMode = ST_OAM_AFFINE_DOUBLE, .shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
static const struct SpriteSheet sTargetSheet = {sTarget_Gfx, sizeof(sTarget_Gfx), 0x5A1};
static const u16 sTarget_Pal[16] = {[3] = RGB(31, 6, 8), [8] = RGB(17, 2, 7)};
static const struct SpritePalette sTargetPalette = {sTarget_Pal, 0x5A1};

// Nobody is to see what it is yet: black, a rim of light, an eye, and the stones it wears
static void PaintShadow(s32 rim, s32 eye, s32 stones)
{
    u16 colors[5] =
    {
        [1] = RGB(0, 0, 2),
        [2] = RGB(1 + rim * 11 / 16, rim * 6 / 16, 2 + rim * 19 / 16),
        [3] = RGB(eye * 31 / 16, eye * 27 / 16, 2 + eye * 29 / 16),
        [4] = RGB(stones * 25 / 16, stones * 8 / 16, 2 + stones * 24 / 16),
    };

    LoadPalette(colors, OBJ_PLTT_ID(gSprites[sFilm.monSprite].oam.paletteNum), sizeof(colors));
}

static void InitFinale(void)
{
    static const struct SpritePalette sShadowPalette = {sTarget_Pal, 0x5A2};
    struct Sprite *shadow;

    LoadSpriteSheet(&sShadowSheet);
    LoadSpritePalette(&sShadowPalette);
    sFilm.monSprite = AddEffect(0x5A2, &sOam_Shadow, 120, 76, SpriteCallbackDummy);
    shadow = &gSprites[sFilm.monSprite];
    shadow->oam.matrixNum = AllocOamMatrix();
    CalcCenterToCornerVec(shadow, shadow->oam.shape, shadow->oam.size, ST_OAM_AFFINE_DOUBLE);
    PaintShadow(0, 0, 0);
    LoadSpriteSheet(&sTargetSheet);
    LoadSpritePalette(&sTargetPalette);
    for (u32 i = 0; i < 4; i++)
    {
        sFilm.sprites[i] = AddEffect(0x5A1, &sOam_32x32, 0, 0, SpriteCallbackDummy);
        gSprites[sFilm.sprites[i]].oam.matrixNum = ((i & 1) << 3) | ((i >> 1) << 4);
        gSprites[sFilm.sprites[i]].hFlip = i & 1;
        gSprites[sFilm.sprites[i]].vFlip = i >> 1;
        gSprites[sFilm.sprites[i]].invisible = TRUE;
    }
}

static s32 Clamp16(s32 value)
{
    return max(0, min(16, value));
}

static void UpdateFinale(s32 timer)
{
    struct Sprite *mon = &gSprites[sFilm.monSprite];

    if (timer < ESCAPES)
    {
        // First the eye opens, then the stones begin to beat
        s32 eye = Clamp16(timer - 24);
        s32 stones = Clamp16((timer - 40) / 2) * (11 + Sin((timer * 6) & 0xFF, 5)) / 16;

        SetZoom(sFilm.monSprite, 156 + timer / 5);
        mon->y2 = Sin((timer * 2) & 0xFF, 3);
        if (!sFilm.leaving && timer % 2 == 0)
            PaintShadow(Clamp16(timer / 2), eye, stones);
    }
    else if (timer < ESCAPES + 12)
    {
        // Too late: it is light, and it is gone
        s32 thin = timer - ESCAPES;

        BlendPalette(OBJ_PLTT_ID(mon->oam.paletteNum), 16, min(16, thin * 3), RGB_WHITE);
        SetOamMatrix(mon->oam.matrixNum, 25600 / max(4, 190 - thin * 17), 0, 0, 25600 / (190 + thin * 12));
    }
    else
    {
        mon->invisible = TRUE;
    }
    if (timer == 26)
        PlayCry_Normal(sShots[SHOT_FINALE].species, 0);
    if (timer == HUNTED)
        PrintCaption(COMPOUND_STRING("And now it is being hunted."));
    if (timer == ESCAPES)
        PlaySE(SE_M_LEER);
    if (timer >= HUNTED + 6)
    {
        s32 reach = timer < LOCKED ? 52 + (LOCKED - timer) * (LOCKED - timer) / 8 : 52;

        if (timer == LOCKED)
            PlaySE(SE_M_LOCK_ON);
        for (u32 i = 0; i < 4; i++)
        {
            struct Sprite *corner = &gSprites[sFilm.sprites[i]];

            corner->x = 120 + (i & 1 ? reach : -reach);
            corner->y = 78 + (i >> 1 ? reach - 4 : 4 - reach);
            corner->invisible = corner->x < -16 || corner->x > 256 || corner->y < -16 || corner->y > 176 || (timer >= LOCKED && timer < LOCKED + 24 && timer & 4);
        }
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
        InitFinale();
        break;
    default:
        if (shot->battle != NULL)
            InitBattle(shot->battle);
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
    {
        // In fast from the side, hang, and drift on
        s32 x = timer < 8 ? 120 - (8 - timer) * (8 - timer) * 3 : 120 + (timer - 8) / 4;
        bool32 mirrored = sFilm.shot == SHOT_WATER;

        gSprites[sFilm.monSprite].x = mirrored ? 240 - x : x;
        SetZoom(sFilm.monSprite, 170 + min(timer, 30));
        if (timer == 2)
            PlayCry_Normal(sShots[sFilm.shot].species, 0);
        break;
    }
    case SHOT_BATTLE_FIRE:
    case SHOT_BATTLE_WATER:
    case SHOT_BATTLE_GRASS:
        UpdateBattle(sShots[sFilm.shot].battle, timer);
        break;
    case SHOT_FINALE:
        UpdateFinale(timer);
        break;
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
            PrintCaption(shot->caption);
        else if (shot->battle != NULL)
            PrintLine(1, shot->battle->text, 0);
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
        if (shot->battle != NULL)
        {
            // Nobody stands in front of the starter's own box, or of the message
            SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(134, 232));
            SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(74, 112));
            SetGpuReg(REG_OFFSET_WIN1H, WIN_RANGE(0, DISPLAY_WIDTH));
            SetGpuReg(REG_OFFSET_WIN1V, WIN_RANGE(0, 112));
            SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG0 | WININ_WIN0_BG1 | WININ_WIN0_CLR | WININ_WIN1_BG0 | WININ_WIN1_BG1 | WININ_WIN1_OBJ | WININ_WIN1_CLR);
            SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG0 | WINOUT_WIN01_BG1 | WINOUT_WIN01_CLR);
            SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON | DISPCNT_WIN1_ON);
        }
        ShowBg(1);
        if (shot->caption != NULL || shot->battle != NULL)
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
