p='src/ship_flight.c';s=open(p).read()
def R(a,b,n=1):
    global s
    assert a in s,a;s=s.replace(a,b) if n==0 else s.replace(a,b,n)
R("enum { SCENE_LEAVE, SCENE_WARP, SCENE_SPACE, SCENE_ENTER, SCENE_COUNT };","enum { SCENE_LAUNCH, SCENE_LEAVE, SCENE_WARP, SCENE_SPACE, SCENE_ENTER, SCENE_LAND };")
R("enum { VIEW_UP, VIEW_DOWN, VIEW_LEFT, VIEW_RIGHT };","enum { VIEW_UP, VIEW_DOWN, VIEW_LEFT, VIEW_RIGHT, VIEW_UP_LEFT, VIEW_UP_RIGHT, VIEW_DOWN_LEFT, VIEW_DOWN_RIGHT };")
R("#define COURSE_SPRITES 14","#define TAG_SHIP_SIDE 0x530A\n#define TAG_SHADOW    0x530B\n#define TAG_FLAME_PAL 0x530C\n\n#define COURSE_SPRITES 14")
R("#define VERDANT_X      430\n#define VERDANT_Y      92\n#define HOME_X         44\n#define HOME_Y         168","#define GOAL_X         430\n#define GOAL_Y         92\n#define START_X        44\n#define START_Y        168")
R("VERDANT_X","GOAL_X",0);R("VERDANT_Y","GOAL_Y",0);R("HOME_X","START_X",0);R("HOME_Y","START_Y",0)
R("#define STAR_SPRITES   14","#define STAR_SPRITES   14\n#define METEOR_SPRITES 5")
R("    u8 scene;\n","    u8 scene;\n    u8 firstScene;\n    u8 lastScene;\n    u8 origin;\n    u8 destination;\n    u8 newView;\n    u8 newViewTimer;\n")
R("    u8 shipSprites[4];","    u8 shipSprites[6];")
R("    u8 starSprites[STAR_SPRITES];","    u8 starSprites[STAR_SPRITES];\n    u8 meteorSprites[METEOR_SPRITES];")
R("static const u32 sShip_Gfx[]","""static const u32 sPad_Gfx[] = INCBIN_U32("graphics/ship_flight/pad_tiles.bin");
static const u16 sPad_Map[] = INCBIN_U16("graphics/ship_flight/pad_map.bin");
static const u16 sPad_Pal[] = INCGFX_U16("graphics/ship_flight/pad.pal", ".gbapal");
static const u32 sPadVerdant_Gfx[] = INCBIN_U32("graphics/ship_flight/pad_verdant_tiles.bin");
static const u16 sPadVerdant_Map[] = INCBIN_U16("graphics/ship_flight/pad_verdant_map.bin");
static const u16 sPadVerdant_Pal[] = INCGFX_U16("graphics/ship_flight/pad_verdant.pal", ".gbapal");
static const u32 sPadShip_Gfx[] = INCGFX_U32("graphics/ship_flight/pad_ship.png", ".4bpp");
static const u32 sPadShipSide_Gfx[] = INCGFX_U32("graphics/ship_flight/pad_ship_side.png", ".4bpp");
static const u32 sPadShadow_Gfx[] = INCGFX_U32("graphics/ship_flight/pad_shadow.png", ".4bpp");
static const u16 sPadShip_Pal[] = INCGFX_U16("graphics/ship_flight/pad_ship.pal", ".gbapal");

static const u32 sShip_Gfx[]""")
R('static const u8 sText_Verdant[] = _("VERDANT EXPANSE");\nstatic const u8 sText_FlyRight[] = _("Fly to the green planet!");\n','')
R("static const struct BgTemplate sBgTemplates_Warp[] =","""struct Destination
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
        .hint = COMPOUND_STRING("Fly to the blue planet!"),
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
        .planetTag = TAG_HOME,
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
};

static const struct BgTemplate sBgTemplates_Warp[] =""")
R("sText_Verdant);","sDestinations[sFlight->destination].name);");R("sText_FlyRight);","sDestinations[sFlight->destination].hint);")
R("static const struct SpriteSheet sSheets_Leave[] =","""static const struct SpriteSheet sSheets_Pad[] =
{
    {sPadShip_Gfx, sizeof(sPadShip_Gfx), TAG_SHIP},
    {sPadShipSide_Gfx, sizeof(sPadShipSide_Gfx), TAG_SHIP_SIDE},
    {sPadShadow_Gfx, sizeof(sPadShadow_Gfx), TAG_SHADOW},
    {sFire_Gfx, sizeof(sFire_Gfx), TAG_FIRE},
    {sSpark_Gfx, sizeof(sSpark_Gfx), TAG_SPARK},
    {}
};

static const struct SpriteSheet sSheets_Leave[] =""")
R("static const struct SpritePalette sPalette_Leave =","""static const struct SpritePalette sPalettes_Pad[] =
{
    {sPadShip_Pal, TAG_SHIP},
    {sShip_Pal, TAG_FLAME_PAL},
    {}
};

static const struct SpritePalette sPalette_Leave =""")
R("static const struct OamData sOam_32x32 =","static const struct OamData sOam_32x64 = {.shape = SPRITE_SHAPE(32x64), .size = SPRITE_SIZE(32x64), .priority = 1};\nstatic const struct OamData sOam_64x32 = {.shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 2};\nstatic const struct OamData sOam_32x32 =")
# eight directions
R("        [VIEW_RIGHT] = {{-38, 0}, {-38, 0}},","        [VIEW_RIGHT] = {{-38, 0}, {-38, 0}},\n        [VIEW_UP_LEFT] = {{20, 25}, {35, 18}},\n        [VIEW_UP_RIGHT] = {{-20, 25}, {-35, 18}},\n        [VIEW_DOWN_LEFT] = {{13, -29}, {28, -22}},\n        [VIEW_DOWN_RIGHT] = {{-13, -29}, {-28, -22}},")
R("(i == 1 && sFlight->view >= VIEW_LEFT)","(i == 1 && (sFlight->view == VIEW_LEFT || sFlight->view == VIEW_RIGHT))")
R("[VIEW_LEFT] = 192, [VIEW_RIGHT] = 64};","[VIEW_LEFT] = 192, [VIEW_RIGHT] = 64, [VIEW_UP_LEFT] = 224, [VIEW_UP_RIGHT] = 32, [VIEW_DOWN_LEFT] = 160, [VIEW_DOWN_RIGHT] = 96};")
a=s.index("            // Turn to the key that is held; keep the old heading while it still is");b=s.index("        }\n        sFlight->vx = Approach(sFlight->vx, targetX, 0x18);")
s=s[:a]+"            SteerShip(targetX, targetY);\n"+s[b:]
a=s.index("        // Lean into the sideways part of the turn");b=s.index("        sFlight->bank = Approach(sFlight->bank, targetX, 1);")
s=s[:a]+"""        // A little lean while it drifts sideways; the diagonal views are drawn leaning already
        if (sFlight->view >= VIEW_UP_LEFT)
            targetX = 0;
        else if (sFlight->view >= VIEW_LEFT)
            targetX = sFlight->vy * (sFlight->view == VIEW_LEFT ? -5 : 5) / 0x220;
        else
            targetX = sFlight->vx * (sFlight->view == VIEW_DOWN ? -5 : 5) / 0x260;
"""+s[b:]
R("static void UpdateSpaceScene(void)\n{","""// Eight headings. A new one has to be held for a few frames, so letting go of a diagonal never flashes by.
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
{""")
R("    PlaceShip((sFlight->x >> 8) - sFlight->cameraX,","    UpdateMeteor();\n    PlaceShip((sFlight->x >> 8) - sFlight->cameraX,")
R("        for (u32 i = 0; i < ALIEN_SPRITES; i++)\n        {\n            u32 frame","        for (u32 i = 0; i < METEOR_SPRITES; i++)\n            SetFrame(sFlight->meteorSprites[i], gSprites[sFlight->meteorSprites[i]].data[0]);\n        for (u32 i = 0; i < ALIEN_SPRITES; i++)\n        {\n            u32 frame")
R("    sFlight->x = 40 << 8;\n","    for (u32 i = 0; i < METEOR_SPRITES; i++)\n    {\n        sFlight->meteorSprites[i] = AddSprite(TAG_STAR, TAG_STAR, &sOam_8x8, 0, 0, 13);\n        gSprites[sFlight->meteorSprites[i]].invisible = TRUE;\n    }\n    sFlight->x = 40 << 8;\n")
R("    sFlight->view = VIEW_RIGHT;","    sFlight->view = sFlight->newView = VIEW_RIGHT;")
R("AddSprite(TAG_VERDANT, TAG_VERDANT, &sOam_64x64, 0, 0, 10)","AddSprite(sDestinations[sFlight->destination].planetTag, sDestinations[sFlight->destination].planetTag, &sOam_64x64, 0, 0, 10)")
R("AddSprite(TAG_HOME, TAG_HOME, &sOam_64x64, 0, 0, 10)","AddSprite(sDestinations[sFlight->origin].planetTag, sDestinations[sFlight->origin].planetTag, &sOam_64x64, 0, 0, 10)")
# the way home is the same course the other way round
R("TunnelCentre(object->distance) + object->offset;","TunnelCentre(object->distance) + (sFlight->destination == SHIP_AT_NEBULANE ? -object->offset : object->offset);")
R("// ---- scene 1 and 4: painted shots ----","""// ---- first and last scene: the pad ----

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

// ---- second and second to last scene: painted shots ----""")
R("    if (sFlight->scene == SCENE_LEAVE || sFlight->scene == SCENE_ENTER)\n    {","""    if (sFlight->scene == SCENE_LAUNCH || sFlight->scene == SCENE_LAND)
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
    {""")
R("    case SCENE_WARP:\n        UpdateWarpScene();","    case SCENE_LAUNCH:\n    case SCENE_LAND:\n        UpdatePadScene();\n        break;\n    case SCENE_WARP:\n        UpdateWarpScene();")
R("        case SCENE_WARP:\n            InitWarpScene();","        case SCENE_LAUNCH:\n        case SCENE_LAND:\n            InitPadScene();\n            break;\n        case SCENE_WARP:\n            InitWarpScene();")
R("sFlight->scene + 1 == SCENE_COUNT","sFlight->scene == sFlight->lastScene")
R("sFlight->scene == SCENE_ENTER ? RGB_BLACK : RGB_WHITE","sFlight->scene == sFlight->lastScene ? RGB_BLACK : RGB_WHITE")
R("        if (sFlight->scene == SCENE_ENTER)\n            FadeOutBGM(2);","        if (sFlight->scene == sFlight->lastScene)\n            FadeOutBGM(2);")
R("sFlight->scene == SCENE_LEAVE ? RGB_BLACK : RGB_WHITE","sFlight->scene == sFlight->firstScene ? RGB_BLACK : RGB_WHITE",0)
# loading
R("    LoadBgTiles(1, tiles, 0x6000, 0);\n    LoadBgTiles(1, tiles + 0x6000 / 4, tilesSize - 0x6000, 0x6000 / TILE_SIZE_8BPP);\n    CpuCopy16(map, sFlight->tilemaps[1], 0x800);","""    LoadBgTiles(1, tiles, min(tilesSize, 0x6000), 0);
    if (tilesSize > 0x6000)
        LoadBgTiles(1, tiles + 0x6000 / 4, tilesSize - 0x6000, 0x6000 / TILE_SIZE_8BPP);
    for (u32 y = 0; y < 32; y++)
    {
        // The pictures are 30 tiles wide
        for (u32 x = 0; x < 32; x++)
            sFlight->tilemaps[1][y * 32 + x] = (mirror && x < 30) ? map[y * 32 + 29 - x] ^ BG_TILE_H_FLIP(0) : map[y * 32 + x];
    }""")
R("const u16 *palette, u32 paletteSize)\n","const u16 *palette, u32 paletteSize, bool32 mirror)\n")
a=s.index("        case SCENE_LEAVE:\n            LoadPicture(sLeave");b=s.index("        case SCENE_WARP:\n            SetBgTilemapBuffer(2")
s=s[:a]+"""        case SCENE_LAUNCH:
        case SCENE_LAND:
            LoadPicture(world->padTiles, world->padSize, world->padMap, world->padPal, world->padPalSize, FALSE);
            break;
        case SCENE_LEAVE:
        case SCENE_ENTER:
            // The ship flies up to the right when it leaves and down to the right when it comes in
            LoadPicture(world->skyTiles, world->skySize, world->skyMap, world->skyPal, world->skyPalSize, world->horizonOnLeft != (sFlight->scene == SCENE_LEAVE));
            break;
"""+s[b:]
R("LoadPicture(sSpace_Gfx, sizeof(sSpace_Gfx), sSpace_Map, sSpace_Pal, sizeof(sSpace_Pal));","LoadPicture(sSpace_Gfx, sizeof(sSpace_Gfx), sSpace_Map, sSpace_Pal, sizeof(sSpace_Pal), FALSE);")
a=s.index("        case SCENE_ENTER:\n            LoadPicture(sEnter");b=s.index("        }\n        ScheduleBgCopyTilemapToVram(1);")
s=s[:a]+s[b:]
R("static void CB2_LoadScene(void)\n{\n    bool32 warp = sFlight->scene == SCENE_WARP;","static void CB2_LoadScene(void)\n{\n    bool32 warp = sFlight->scene == SCENE_WARP;\n    const struct Destination *world = &sDestinations[sFlight->scene <= SCENE_LEAVE ? sFlight->origin : sFlight->destination];")
# where it ends
R("static void CloseFlight(void)\n{\n    MainCallback exitCallback = sFlight->exitCallback;\n","""static void CloseFlight(void)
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
""")
a=s.index("void StartShipFlight(MainCallback exitCallback)");b=s.index("static void Task_StartFromField")
s=s[:a]+"""// The whole trip ends on the destination's map. Without the pads it is only a joyride and ends in exitCallback.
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

"""+s[b:]
R("StartShipFlight(CB2_ReturnToFieldContinueScriptPlayMapMusic);","StartShipFlight(CB2_ReturnToFieldContinueScriptPlayMapMusic, gSpecialVar_0x8004 ? VarGet(VAR_SHIP_LOCATION) : SHIP_AT_NEBULANE, gSpecialVar_0x8005, gSpecialVar_0x8004);")
R("// callnative Script_FlyShip, then waitstate. VAR_RESULT","// callnative Script_FlyShip, then waitstate. VAR_0x8005 is the destination (see SHIP_AT_). With VAR_0x8004 = 1 it is\n// the real trip: it starts on the pad, and lands on the other world's map. With 0 it only shows the flight. VAR_RESULT")
R('#include "constants/rgb.h"','#include "constants/map_groups.h"\n#include "constants/rgb.h"')
open(p,'w').write(s)
open('include/ship_flight.h','w').write('''#ifndef GUARD_SHIP_FLIGHT_H
#define GUARD_SHIP_FLIGHT_H

// VAR_SHIP_LOCATION
enum
{
    SHIP_AT_NEBULANE,
    SHIP_AT_VERDANT,
};

void StartShipFlight(MainCallback exitCallback, u32 origin, u32 destination, bool32 withPads);
void Script_FlyShip(void);

#endif // GUARD_SHIP_FLIGHT_H
''')
