#include "global.h"
#include "sky_world.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_camera.h"
#include "field_player_avatar.h"
#include "field_weather.h"
#include "fieldmap.h"
#include "scanline_effect.h"
#include "metatile_behavior.h"
#include "multiverse_ambient.h"
#include "overworld.h"
#include "palette.h"
#include "quest_signs.h"
#include "mirror_world.h"
#include "field_player_avatar.h"
#include "field_screen_effect.h"
#include "script.h"
#include "sky_gym.h"
#include "frostline.h"
#include "summit.h"
void Rift_KeepOpen(s32 mapX, s32 mapY, s32 right);
#include "windward.h"
#include "constants/event_object_movement.h"
#include "silver_world.h"
#include "jet_pads.h"
#include "luminex.h"
#include "random.h"
#include "rtc.h"
#include "script.h"
#include "sound.h"
#include "sprite.h"
#include "task.h"
#include "trig.h"
#include "constants/layouts.h"
#include "constants/songs.h"
#include "constants/map_groups.h"
#include "constants/field_weather.h"
#include "constants/metatile_behaviors.h"
#include "constants/event_objects.h"
#include "constants/region_map_sections.h"
#include "constants/rgb.h"

// Life in the background of the maps.
// Space: stars blink, now and then one falls, a saucer drops by and the trees carry little lights.
// Everywhere else outdoors: birds cross the sky, and small ones peck at the ground until someone comes too close.
// Nothing here can be touched or blocks the way, and nothing is saved.

#include "data/multiverse_tree_lights.h"
#include "data/multiverse_street_lights.h"

#define TAG_SPACE     0x2E50 // palette
#define TAG_STAR      0x2E50
#define TAG_FALLING   0x2E51
#define TAG_SAUCER    0x2E52
#define TAG_LIGHTS    0x2E53
#define TAG_BIRD      0x2E54 // tiles and palette
#define TAG_SHADOW    0x2E55
#define TAG_CAR       0x2E56 // tiles and palette
#define TAG_STREET_GLOW 0x2E57
#define TAG_STREET_POOL 0x2E58
#define TAG_STREET_CAR  0x2E59 // tiles and palette
#define TAG_LEAF        0x2E5A // tiles and palette
#define TAG_EMBER       0x2E5B // tiles; the palette keeps its glow at night
#define TAG_EMBER_PAL (TAG_EMBER | BLEND_IMMUNE_FLAG)
#define TAG_TRAM        0x2E5C // tiles and palette
#define TAG_WATER       0x2E5D // tiles of the small bubbles, and the palette
#define TAG_AIR         0x2E5E
#define TAG_GIANT       0x2E5F
#define TAG_RAY         0x2E60
#define TAG_STREET_PAL (TAG_STREET_GLOW | BLEND_IMMUNE_FLAG)

static const u32 sStar_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/star.png", ".4bpp");
static const u32 sFalling_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/shooting_star.png", ".4bpp");
static const u32 sSaucer_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/ufo.png", ".4bpp", "-mwidth 4 -mheight 2");
static const u32 sLightsGold_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/tree_lights_gold.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u32 sLightsPink_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/tree_lights_pink.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u32 sPidgey_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/pidgey.png", ".4bpp", "-mwidth 2 -mheight 2");
static const u32 sPidgeotto_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/pidgeotto.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u32 sPidgeot_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/pidgeot.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u32 sNoctowl_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/noctowl.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u32 sPidgeyShadow_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/shadow_pidgey.png", ".4bpp");
static const u32 sPidgeottoShadow_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/shadow_pidgeotto.png", ".4bpp");
static const u32 sPidgeotShadow_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/shadow_pidgeot.png", ".4bpp");
static const u32 sNoctowlShadow_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/shadow_noctowl.png", ".4bpp");
static const u32 sTram_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/tram.png", ".4bpp");
static const u16 sTram_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/tram.pal", ".gbapal");
static const u32 sBubbles_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/bubbles.png", ".4bpp");
static const u32 sAirBubble_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/air_bubble.png", ".4bpp");
static const u32 sGiant_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/giant.png", ".4bpp");
static const u32 sLightShaft_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/light_shaft.png", ".4bpp");
static const u16 sWater_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/water.pal", ".gbapal");
static const u32 sStreetCars_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/street_cars.png", ".4bpp", "-mwidth 8 -mheight 4");
static const u16 sStreetCars_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/street_cars.pal", ".gbapal");
static const u32 sLightPool_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/light_pool.png", ".4bpp");
static const u16 sStreetLight_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/street_light.pal", ".gbapal");
static const u32 sHoverCars_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/hover_cars.png", ".4bpp", "-mwidth 8 -mheight 4");
static const u16 sHoverCars_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/hover_cars.pal", ".gbapal");
static const u32 sTalonflame_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/talonflame.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u32 sFletchinder_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/fletchinder.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u32 sEmber_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/ember.png", ".4bpp");
static const u16 sTalonflame_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/talonflame.pal", ".gbapal");
static const u16 sFletchinder_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/fletchinder.pal", ".gbapal");
static const u16 sEmber_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/ember.pal", ".gbapal");
static const u32 sLeaf_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/leaf.png", ".4bpp");
#define TAG_PETAL 0x5350
static const u16 sPetal_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/petal.pal", ".gbapal");
static const u16 sLeaf_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/leaf.pal", ".gbapal");
static const u16 sSpace_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/space.pal", ".gbapal");
static const u16 sPidgey_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/pidgey.pal", ".gbapal");
static const u16 sPidgeotto_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/pidgeotto.pal", ".gbapal");
static const u16 sPidgeot_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/pidgeot.pal", ".gbapal");
static const u16 sNoctowl_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/noctowl.pal", ".gbapal");

enum Bird
{
    BIRD_PIDGEY,
    BIRD_PIDGEOTTO,
    BIRD_PIDGEOT,
    BIRD_NOCTOWL,
    BIRD_FLETCHINDER,
    BIRD_TALONFLAME,
    BIRD_COUNT,
};

struct BirdInfo
{
    const u32 *gfx;
    const u16 *pal;
    const u32 *shadow;
    u16 size;       // of the whole sheet
    u8 frameTiles;
    u8 firstBeat;   // frame where the wings go up; the next one has them down
    u8 beat;        // frames per wing beat
    u8 speed;       // sixteenths of a pixel per frame
    u8 altitude;
};

static const struct BirdInfo sBirds[BIRD_COUNT] =
{
    [BIRD_PIDGEY]    = {sPidgey_Gfx, sPidgey_Pal, sPidgeyShadow_Gfx, sizeof(sPidgey_Gfx), 4, 2, 5, 24, 30},
    [BIRD_PIDGEOTTO] = {sPidgeotto_Gfx, sPidgeotto_Pal, sPidgeottoShadow_Gfx, sizeof(sPidgeotto_Gfx), 16, 0, 8, 28, 40},
    [BIRD_PIDGEOT]   = {sPidgeot_Gfx, sPidgeot_Pal, sPidgeotShadow_Gfx, sizeof(sPidgeot_Gfx), 16, 0, 11, 34, 48},
    [BIRD_NOCTOWL]   = {sNoctowl_Gfx, sNoctowl_Pal, sNoctowlShadow_Gfx, sizeof(sNoctowl_Gfx), 16, 0, 12, 22, 42},
    [BIRD_FLETCHINDER] = {sFletchinder_Gfx, sFletchinder_Pal, sPidgeottoShadow_Gfx, sizeof(sFletchinder_Gfx), 16, 0, 7, 30, 38},
    [BIRD_TALONFLAME]  = {sTalonflame_Gfx, sTalonflame_Pal, sPidgeotShadow_Gfx, sizeof(sTalonflame_Gfx), 16, 0, 9, 38, 48},
};

static const struct OamData sOam_8x8 = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 3};
static const struct OamData sOam_16x16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 2};
static const struct OamData sOam_32x16 = {.shape = SPRITE_SHAPE(32x16), .size = SPRITE_SIZE(32x16), .priority = 3};
static const struct OamData sOam_32x32 = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};
static const struct OamData sOam_64x32 = {.shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 1};
static const struct OamData sOam_Shadow = {.objMode = ST_OAM_OBJ_BLEND, .shape = SPRITE_SHAPE(16x8), .size = SPRITE_SIZE(16x8), .priority = 2};

static EWRAM_DATA u16 sFallingTimer = 0;
static EWRAM_DATA u16 sSaucerTimer = 0;
static EWRAM_DATA u16 sSkyBirdTimer = 0;
static EWRAM_DATA u16 sGroundBirdTimer = 0;
static EWRAM_DATA u16 sTrafficTimer = 0;
static EWRAM_DATA u8 sAmbientClock = 0;
static EWRAM_DATA u16 sAmbientClockLong = 0;
static EWRAM_DATA u8 sAmbientSection = 0;

#define sBase data[7]

static u32 CountSprites(SpriteCallback callback)
{
    u32 i, count = 0;

    for (i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].callback == callback)
            count++;
    }
    return count;
}

// People and Pokemon come first: only use what they leave over
static bool32 HasRoom(u32 sprites, u32 palettes)
{
    u32 i, freeSprites = 0, freePalettes = 0;

    for (i = 0; i < MAX_SPRITES; i++)
        freeSprites += !gSprites[i].inUse;
    for (i = 0; i < 16; i++)
        freePalettes += GetSpritePaletteTagByPaletteNum(i) == TAG_NONE;
    return freeSprites >= sprites + 14 && freePalettes >= palettes;
}

static bool32 LoadGfx(const void *gfx, u32 size, u32 tag)
{
    struct SpriteSheet sheet = {gfx, size, tag};

    if (GetSpriteTileStartByTag(tag) == TAG_NONE)
        LoadSpriteSheet(&sheet);
    return GetSpriteTileStartByTag(tag) != TAG_NONE;
}

static u32 LoadPal(const u16 *pal, u32 tag)
{
    struct SpritePalette palette = {pal, tag};
    u32 slot = IndexOfSpritePaletteTag(tag);

    if (slot != 0xFF)
        return slot;
    if (!HasRoom(0, 3))
        return 0xFF;
    slot = LoadSpritePalette(&palette);
    if (slot != 0xFF)
        UpdateSpritePaletteWithWeather(slot, FALSE);
    return slot;
}

static struct Sprite *CreateAmbientSprite(const struct OamData *oam, u32 tag, u32 palette, SpriteCallback callback, s32 screenX, s32 screenY, u32 subpriority)
{
    struct SpriteTemplate template = gDummySpriteTemplate;
    struct Sprite *sprite;
    u32 id;

    template.tileTag = tag;
    template.oam = oam;
    template.callback = callback;
    id = CreateSprite(&template, screenX - gSpriteCoordOffsetX, screenY - gSpriteCoordOffsetY, subpriority);
    if (id == MAX_SPRITES)
        return NULL;
    sprite = &gSprites[id];
    sprite->coordOffsetEnabled = TRUE;
    sprite->oam.paletteNum = palette;
    sprite->sBase = sprite->oam.tileNum;
    return sprite;
}

static s32 ScreenX(struct Sprite *sprite) { return sprite->x + sprite->x2 + gSpriteCoordOffsetX; }
static s32 ScreenY(struct Sprite *sprite) { return sprite->y + sprite->y2 + gSpriteCoordOffsetY; }

// Which map cell (with border) lies under this spot of the screen?
static void ScreenToCell(s32 screenX, s32 screenY, s32 *x, s32 *y)
{
    s16 originX, originY;

    SetSpritePosToMapCoords(gSaveBlock1Ptr->pos.x, gSaveBlock1Ptr->pos.y, &originX, &originY);
    *x = gSaveBlock1Ptr->pos.x + ((screenX - gSpriteCoordOffsetX - originX) >> 4);
    *y = gSaveBlock1Ptr->pos.y + ((screenY - gSpriteCoordOffsetY - originY) >> 4);
}

static bool32 IsSky(s32 screenX, s32 screenY)
{
    s32 x, y;

    ScreenToCell(screenX, screenY, &x, &y);
    return MapGridGetMetatileBehaviorAt(x, y) == MB_SPACE_SKY;
}

// ---------------------------------------------------------------- space

static const u8 sTwinkleFrames[] = {0, 0, 1, 1, 2, 2, 3, 2, 3, 2, 1, 1, 0, 0};
#define TWINKLE_STEP 5

static void SpriteCB_Star(struct Sprite *sprite)
{
    if (++sprite->data[0] >= ARRAY_COUNT(sTwinkleFrames) * TWINKLE_STEP)
        DestroySprite(sprite);
    else
        sprite->oam.tileNum = sprite->sBase + sTwinkleFrames[sprite->data[0] / TWINKLE_STEP];
}

static void SpriteCB_FallingStar(struct Sprite *sprite)
{
    s32 x, y;

    sprite->data[0]++;
    sprite->x2 = sprite->data[1] * sprite->data[0] * 4;
    sprite->y2 = sprite->data[0] * 8 / 5;
    x = ScreenX(sprite) + sprite->data[1] * 12;
    y = ScreenY(sprite) + 4;
    if (sprite->data[0] > 70 || x < -30 || x > DISPLAY_WIDTH + 30 || y > DISPLAY_HEIGHT + 8)
    {
        DestroySprite(sprite);
        return;
    }
    // It falls behind the islands
    sprite->invisible = !IsSky(x, y) || !IsSky(x - sprite->data[1] * 22, y - 9);
}

enum { SAUCER_ARRIVE, SAUCER_LOOK, SAUCER_LEAVE };

static void SpriteCB_Saucer(struct Sprite *sprite)
{
    s32 dir = sprite->data[1];
    u32 clock = ++sprite->data[0];

    sprite->oam.tileNum = sprite->sBase + (clock / 9 % 3) * 8;
    sprite->y2 = gSineTable[(clock * 3) & 0xFF] / 64;
    switch (sprite->data[2])
    {
    case SAUCER_ARRIVE:
        sprite->x += dir * (clock & 1 ? 2 : 1);
        if (dir > 0 ? ScreenX(sprite) > sprite->data[3] : ScreenX(sprite) < sprite->data[3])
            sprite->data[2]++;
        break;
    case SAUCER_LOOK: // Hangs there for a moment, as if it had seen you
        sprite->x2 = gSineTable[(clock * 5) & 0xFF] / 50;
        if (++sprite->data[4] > 80)
        {
            sprite->data[2]++;
            sprite->data[4] = 0;
        }
        break;
    case SAUCER_LEAVE: // And gone
        sprite->data[4]++;
        sprite->x += dir * (1 + sprite->data[4] / 4);
        sprite->y -= sprite->data[4] / 7;
        break;
    }
    if (clock > 700 || ScreenX(sprite) < -48 || ScreenX(sprite) > DISPLAY_WIDTH + 48 || ScreenY(sprite) < -40)
        DestroySprite(sprite);
}

static void SpriteCB_TreeLights(struct Sprite *sprite)
{
    s32 x = ScreenX(sprite), y = ScreenY(sprite);

    if (x < -24 || x > DISPLAY_WIDTH + 24 || y < -24 || y > DISPLAY_HEIGHT + 24)
        DestroySprite(sprite);
    else
        sprite->oam.tileNum = sprite->sBase + ((++sprite->data[0] / 22) % 3) * 16;
}

static void UpdateTreeLights(u32 palette, const struct Coords16 *lights, u32 count, const void *gfx, u32 size)
{
    u32 i, j;
    s16 originX, originY;

    if (!LoadGfx(gfx, size, TAG_LIGHTS))
        return;
    SetSpritePosToMapCoords(MAP_OFFSET, MAP_OFFSET, &originX, &originY);
    for (i = 0; i < count; i++)
    {
        s32 x = originX + lights[i].x + 16 + gSpriteCoordOffsetX;
        s32 y = originY + lights[i].y + 16 + gSpriteCoordOffsetY;
        struct Sprite *sprite;

        if (x < -20 || x > DISPLAY_WIDTH + 20 || y < -20 || y > DISPLAY_HEIGHT + 20)
            continue;
        for (j = 0; j < MAX_SPRITES; j++)
        {
            if (gSprites[j].inUse && gSprites[j].callback == SpriteCB_TreeLights && gSprites[j].data[1] == i)
                break;
        }
        if (j != MAX_SPRITES || !HasRoom(4, 0))
            continue;
        sprite = CreateAmbientSprite(&sOam_32x32, TAG_LIGHTS, palette, SpriteCB_TreeLights, x, y, 200);
        if (sprite == NULL)
            return;
        sprite->data[0] = (i * 37) % 66; // Every tree at its own pace
        sprite->data[1] = i;
    }
}

static void UpdateSpace(void)
{
    u32 palette = LoadPal(sSpace_Pal, TAG_SPACE);
    struct Sprite *sprite;

    if (palette == 0xFF)
        return;

    if (sAmbientClock % 7 == 0 && LoadGfx(sStar_Gfx, sizeof(sStar_Gfx), TAG_STAR) && HasRoom(2, 0) && CountSprites(SpriteCB_Star) < 9)
    {
        s32 x = Random() % DISPLAY_WIDTH, y = Random() % DISPLAY_HEIGHT;

        if (IsSky(x, y))
            CreateAmbientSprite(&sOam_8x8, TAG_STAR, palette, SpriteCB_Star, x, y, 250);
    }

    if (sAmbientClock % 8 == 3)
    {
        switch (gMapHeader.regionMapSectionId)
        {
        case MAPSEC_CORRUPTED_WORLD:
            UpdateTreeLights(palette, sTreeLights_Corrupted, ARRAY_COUNT(sTreeLights_Corrupted), sLightsPink_Gfx, sizeof(sLightsPink_Gfx));
            break;
        case MAPSEC_GALAXY_ROUTE:
            UpdateTreeLights(palette, sTreeLights_Galaxy, ARRAY_COUNT(sTreeLights_Galaxy), sLightsGold_Gfx, sizeof(sLightsGold_Gfx));
            break;
        case MAPSEC_NEBULANE_BASE:
            UpdateTreeLights(palette, sTreeLights_Nebulane, ARRAY_COUNT(sTreeLights_Nebulane), sLightsGold_Gfx, sizeof(sLightsGold_Gfx));
            break;
        }
    }

    if (--sFallingTimer == 0)
    {
        s32 dir = Random() & 1 ? 1 : -1;
        s32 x = 40 + Random() % (DISPLAY_WIDTH - 80), y = 8 + Random() % 60;

        sFallingTimer = 20; // No sky here? Look again soon
        if (IsSky(x, y) && LoadGfx(sFalling_Gfx, sizeof(sFalling_Gfx), TAG_FALLING) && HasRoom(2, 0))
        {
            sprite = CreateAmbientSprite(&sOam_32x16, TAG_FALLING, palette, SpriteCB_FallingStar, x - dir * 40, y - 16, 249);
            if (sprite != NULL)
            {
                sprite->data[1] = dir;
                sprite->hFlip = dir > 0;
                sprite->oam.matrixNum = dir > 0 ? ST_OAM_HFLIP : 0;
                sprite->invisible = TRUE;
                sFallingTimer = 300 + Random() % 420;
            }
        }
    }

    if (--sSaucerTimer == 0)
    {
        s32 dir = Random() & 1 ? 1 : -1;

        sSaucerTimer = 1500 + Random() % 1500;
        if (LoadGfx(sSaucer_Gfx, sizeof(sSaucer_Gfx), TAG_SAUCER) && HasRoom(2, 0))
        {
            sprite = CreateAmbientSprite(&sOam_32x16, TAG_SAUCER, palette, SpriteCB_Saucer, dir > 0 ? -24 : DISPLAY_WIDTH + 24, 22 + Random() % 34, 1);
            if (sprite != NULL)
            {
                sprite->oam.priority = 1;
                sprite->data[1] = dir;
                sprite->data[3] = 70 + Random() % 100;
            }
        }
    }
}

// ---------------------------------------------------------------- traffic over the city

#define HOVER_CARS     3 // kinds
#define TRAFFIC_LANES  4

static void SpriteCB_HoverCar(struct Sprite *sprite)
{
    s32 x;

    sprite->data[0]++;
    sprite->x += sprite->data[1];
    sprite->y2 = gSineTable[(sprite->data[0] * 4) & 0xFF] / 160;
    x = ScreenX(sprite);
    sprite->invisible = ArePlayerFieldControlsLocked() && ScreenY(sprite) > 100; // stay out from behind the text box
    if (sprite->data[1] > 0 ? x > DISPLAY_WIDTH + 40 : x < -40)
        DestroySprite(sprite);
}

// Cars keep to lanes high above the streets. Every lane has its own direction, so they never meet head on.
static void UpdateTraffic(void)
{
    static const u8 sLaneY[TRAFFIC_LANES] = {12, 38, 122, 148};
    u32 palette, lane, i, count = 0;
    s32 dir;
    struct Sprite *sprite;

    if (sTrafficTimer != 0)
    {
        sTrafficTimer--;
        return;
    }
    sTrafficTimer = 40 + Random() % 80;
    lane = Random() % TRAFFIC_LANES;
    for (i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_HoverCar)
        {
            count++;
            if (gSprites[i].data[2] == lane)
                return;
        }
    }
    palette = LoadPal(sHoverCars_Pal, TAG_CAR);
    if (count >= 3 || palette == 0xFF || !HasRoom(1, 0) || !LoadGfx(sHoverCars_Gfx, sizeof(sHoverCars_Gfx), TAG_CAR))
        return;
    dir = lane % 2 ? -1 : 1;
    sprite = CreateAmbientSprite(&sOam_64x32, TAG_CAR, palette, SpriteCB_HoverCar, dir > 0 ? -34 : DISPLAY_WIDTH + 34, sLaneY[lane], 1);
    if (sprite == NULL)
        return;
    sprite->oam.priority = 1;
    sprite->oam.tileNum = sprite->sBase + Random() % HOVER_CARS * 32;
    sprite->data[1] = dir * (2 + Random() % 2);
    sprite->data[2] = lane;
    sprite->hFlip = dir < 0;
    sprite->oam.matrixNum = dir < 0 ? ST_OAM_HFLIP : 0;
}

// ---------------------------------------------------------------- cars on Dresco's streets

#define STREET_CARS   4 // kinds: green, black, taxi, van
#define STREET_WEST   130 // the closed ends of the streets, in map pixels
#define STREET_EAST   893

#define sCarDir   data[1]
#define sCarLane  data[2]
#define sCarWait  data[3]

// Where the wheels of each lane touch the road. Even lanes go west, odd lanes go east: they keep to the right.
static const s16 sStreetLanes[] = {302, 318, 477, 493, 654, 670, 829, 845, 1006, 1022};

static bool32 IsInTheWay(struct Sprite *car, s32 x, s32 feet)
{
    s32 ahead = (x - ScreenX(car)) * car->sCarDir;

    return ahead > 0 && ahead < 42 && abs(feet - (ScreenY(car) + 15)) < 13;
}

static void SpriteCB_StreetCar(struct Sprite *sprite)
{
    s16 originX, originY;
    s32 x = ScreenX(sprite), mapX;
    bool32 stop = FALSE;

    if (x < -44 || x > DISPLAY_WIDTH + 44 || ScreenY(sprite) < -24 || ScreenY(sprite) > DISPLAY_HEIGHT + 24)
    {
        DestroySprite(sprite);
        return;
    }
    // Wait for people, Pokemon and other cars, and at the end of the open street
    for (u32 i = 0; i < OBJECT_EVENTS_COUNT && !stop; i++)
    {
        if (gObjectEvents[i].active)
        {
            struct Sprite *other = &gSprites[gObjectEvents[i].spriteId];

            stop = IsInTheWay(sprite, ScreenX(other), ScreenY(other) - other->centerToCornerVecY);
        }
    }
    for (u32 i = 0; i < MAX_SPRITES && !stop; i++)
    {
        struct Sprite *other = &gSprites[i];

        if (other != sprite && other->inUse && other->callback == SpriteCB_StreetCar && other->sCarLane == sprite->sCarLane)
        {
            s32 ahead = (ScreenX(other) - x) * sprite->sCarDir;

            stop = ahead > 0 && ahead < 58;
        }
    }
    SetSpritePosToMapCoords(MAP_OFFSET, MAP_OFFSET, &originX, &originY);
    mapX = sprite->x - originX;
    if (sprite->sCarDir > 0 ? mapX > STREET_EAST - 28 : mapX < STREET_WEST + 28)
        stop = TRUE;

    if (stop)
    {
        if (++sprite->sCarWait == 100 && !ArePlayerFieldControlsLocked() && IsInTheWay(sprite, ScreenX(&gSprites[gPlayerAvatar.spriteId]), ScreenY(&gSprites[gPlayerAvatar.spriteId]) + 16))
            PlaySE(SE_BIKE_BELL);
    }
    else
    {
        sprite->sCarWait = 0;
        sprite->x += sprite->sCarDir * (1 + (++sprite->data[0] & 1));
        sprite->y2 = (sprite->data[0] % 24) == 0 ? -1 : 0; // a little bump now and then
    }
    SetObjectSubpriorityByElevation(3, sprite, 1);
}

static bool32 IsInsideCar(struct Sprite *car, s32 x, s32 feet)
{
    return abs(x - ScreenX(car)) < 36 && abs(feet - (ScreenY(car) + 15)) < 13;
}

static void SpriteCB_Tram(struct Sprite *sprite);
static bool32 IsInsideTram(struct Sprite *tram, s32 x, s32 feet);

// Cars are solid. Anyone who already stands in one (it can't happen on purpose) may still walk out.
bool32 IsStreetCarAt(s16 x, s16 y)
{
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    struct Sprite *sprite = &gSprites[gPlayerAvatar.spriteId];
    s32 screenX, feet;

    if (gMapHeader.regionMapSectionId != MAPSEC_DRESCO_CITY && gMapHeader.regionMapSectionId != MAPSEC_MERIDIAN)
        return FALSE;
    screenX = ScreenX(sprite);
    feet = ScreenY(sprite) - sprite->centerToCornerVecY;
    for (u32 i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_StreetCar && !IsInsideCar(&gSprites[i], screenX, feet)
         && IsInsideCar(&gSprites[i], screenX + (x - player->currentCoords.x) * 16, feet + (y - player->currentCoords.y) * 16))
            return TRUE;
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Tram && !IsInsideTram(&gSprites[i], screenX, feet)
         && IsInsideTram(&gSprites[i], screenX + (x - player->currentCoords.x) * 16, feet + (y - player->currentCoords.y) * 16))
            return TRUE;
    }
    return FALSE;
}

static void UpdateStreetTraffic(void)
{
    s16 originX, originY;
    s32 lane, dir, x, y, mapX;
    u32 palette, count = 0;
    struct Sprite *sprite;

    if (sTrafficTimer != 0)
    {
        sTrafficTimer--;
        return;
    }
    sTrafficTimer = 30 + Random() % 70;
    lane = Random() % ARRAY_COUNT(sStreetLanes);
    SetSpritePosToMapCoords(MAP_OFFSET, MAP_OFFSET, &originX, &originY);
    y = originY + sStreetLanes[lane] - 15 + gSpriteCoordOffsetY;
    if (y < -14 || y > DISPLAY_HEIGHT + 14)
    {
        sTrafficTimer = 2; // that street is not in sight, try another
        return;
    }
    dir = lane % 2 ? 1 : -1;
    x = dir > 0 ? -38 : DISPLAY_WIDTH + 38;
    mapX = x - gSpriteCoordOffsetX - originX;
    if (mapX < STREET_WEST + 24 || mapX > STREET_EAST - 24)
        return;
    for (u32 i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_StreetCar)
        {
            count++;
            if (gSprites[i].sCarLane == lane && abs(ScreenX(&gSprites[i]) - x) < 90)
                return;
        }
    }
    if (count >= 3 || !HasRoom(1, 0))
        return;
    palette = LoadPal(sStreetCars_Pal, TAG_STREET_CAR);
    if (palette == 0xFF || !LoadGfx(sStreetCars_Gfx, sizeof(sStreetCars_Gfx), TAG_STREET_CAR))
        return;
    sprite = CreateAmbientSprite(&sOam_64x32, TAG_STREET_CAR, palette, SpriteCB_StreetCar, x, y, 100);
    if (sprite == NULL)
        return;
    sprite->oam.priority = 2;
    sprite->oam.tileNum = sprite->sBase + Random() % STREET_CARS * 32;
    sprite->sCarDir = dir;
    sprite->sCarLane = lane;
    sprite->hFlip = dir < 0;
    sprite->oam.matrixNum = dir < 0 ? ST_OAM_HFLIP : 0;
}

// ---------------------------------------------------------------- birds

#define sKind   data[0]
#define sClock  data[1]
#define sSpeedX data[2] // sixteenths of a pixel
#define sSpeedY data[3]
#define sFracX  data[4]
#define sFracY  data[5]
#define sShadow data[6]

static void SetBirdFrame(struct Sprite *sprite, u32 frame)
{
    sprite->oam.tileNum = sprite->sBase + frame * sBirds[sprite->sKind].frameTiles;
}

static void FaceBird(struct Sprite *sprite, bool32 right) // They are drawn looking left
{
    sprite->hFlip = right;
    sprite->oam.matrixNum = right ? ST_OAM_HFLIP : 0;
}

static void DestroyBird(struct Sprite *sprite)
{
    if (sprite->sShadow != MAX_SPRITES)
        DestroySprite(&gSprites[sprite->sShadow]);
    DestroySprite(sprite);
}

static void SpriteCB_BirdShadow(struct Sprite *sprite)
{
}

static void SpriteCB_FlyingBird(struct Sprite *sprite)
{
    const struct BirdInfo *info = &sBirds[sprite->sKind];
    u32 clock = ++sprite->sClock;

    sprite->sFracX += sprite->sSpeedX;
    sprite->x += sprite->sFracX >> 4;
    sprite->sFracX &= 0xF;
    sprite->sFracY += sprite->sSpeedY;
    sprite->y += sprite->sFracY >> 4;
    sprite->sFracY &= 0xF;

    // A few beats, then a short glide. The body dips as the wings go up.
    if (sprite->sKind != BIRD_PIDGEY && (clock / 64) % 3 == 2)
    {
        SetBirdFrame(sprite, info->firstBeat);
        sprite->y2 = 1;
    }
    else
    {
        u32 beat = (clock / info->beat) & 1;

        SetBirdFrame(sprite, info->firstBeat + beat);
        sprite->y2 = beat ? -1 : 1;
    }

    if (sprite->sShadow != MAX_SPRITES)
    {
        struct Sprite *shadow = &gSprites[sprite->sShadow];

        shadow->x = sprite->x;
        shadow->y = sprite->y + info->altitude;
    }
    if (ScreenX(sprite) < -56 || ScreenX(sprite) > DISPLAY_WIDTH + 56 || ScreenY(sprite) < -72 || ScreenY(sprite) > DISPLAY_HEIGHT + 56)
        DestroyBird(sprite);
}

static bool32 LoadBird(u32 kind)
{
    return LoadPal(sBirds[kind].pal, TAG_BIRD) != 0xFF && LoadGfx(sBirds[kind].gfx, sBirds[kind].size, TAG_BIRD);
}

static void StartFlock(u32 kind)
{
    static const s8 sFormation[][2] = {{0, 0}, {-20, -13}, {-24, 12}, {-44, -3}};
    s32 dir = Random() & 1 ? 1 : -1;
    s32 y = 18 + Random() % 70;
    s32 climb = Random() % 5 - 2;
    u32 count = kind == BIRD_PIDGEY ? 2 + Random() % 3 : kind == BIRD_PIDGEOTTO ? 1 + (Random() % 3 == 0) : kind == BIRD_FLETCHINDER ? 2 + Random() % 2 : 1;
    u32 i, palette = IndexOfSpritePaletteTag(TAG_BIRD);

    LoadGfx(sBirds[kind].shadow, sizeof(sPidgeyShadow_Gfx), TAG_SHADOW);
    for (i = 0; i < count; i++)
    {
        s32 x = (dir > 0 ? -20 : DISPLAY_WIDTH + 20) + dir * sFormation[i][0] * (kind == BIRD_PIDGEY ? 4 : 6) / 4;
        struct Sprite *sprite, *shadow;

        x = max(-52, min(DISPLAY_WIDTH + 52, x));
        sprite = CreateAmbientSprite(kind == BIRD_PIDGEY ? &sOam_16x16 : &sOam_32x32, TAG_BIRD, palette, SpriteCB_FlyingBird, x, y + sFormation[i][1], 2);
        if (sprite == NULL)
            return;
        sprite->oam.priority = 1;
        sprite->sKind = kind;
        sprite->sClock = Random() % 32;
        sprite->sSpeedX = dir * (sBirds[kind].speed + Random() % 3);
        sprite->sSpeedY = climb;
        FaceBird(sprite, dir > 0);
        shadow = CreateAmbientSprite(&sOam_Shadow, TAG_SHADOW, palette, SpriteCB_BirdShadow, x, y + sFormation[i][1] + sBirds[kind].altitude, 253);
        sprite->sShadow = shadow == NULL ? MAX_SPRITES : shadow - gSprites;
    }
}

// Pecks, hops and looks around. Flies off when someone comes close.
static void SpriteCB_GroundBird(struct Sprite *sprite)
{
    struct Sprite *player = &gSprites[gPlayerAvatar.spriteId];
    s32 dx = sprite->x - player->x, dy = sprite->y - (player->y + 6);
    u32 step = ++sprite->sClock % 96;

    if (abs(dx) > 200 || abs(dy) > 150)
    {
        DestroyBird(sprite);
        return;
    }
    if (abs(dx) + abs(dy) * 5 / 4 < 40)
    {
        s32 dir = dx >= 0 ? 1 : -1;

        sprite->sSpeedX = dir * (22 + Random() % 9);
        sprite->sSpeedY = -(18 + Random() % 9);
        sprite->oam.priority = 1;
        sprite->subpriority = 2;
        sprite->y2 = 0;
        FaceBird(sprite, dir > 0);
        sprite->callback = SpriteCB_FlyingBird;
        return;
    }
    if (step == 0)
    {
        sprite->sSpeedY = Random() % 4; // what to do next
        if (sprite->sSpeedY == 0)
            FaceBird(sprite, Random() & 1);
    }
    sprite->y2 = 0;
    SetBirdFrame(sprite, 0);
    switch (sprite->sSpeedY)
    {
    case 1:
    case 2: // peck, peck
        SetBirdFrame(sprite, step < 60 && (step / 9) % 2 ? 1 : 0);
        break;
    case 3: // two little hops on the spot
        if (step < 28)
            sprite->y2 = -(s32)(gSineTable[(step % 14) * 9] / 90);
        break;
    }
    SetObjectSubpriorityByElevation(3, sprite, 1);
}

static bool32 CanLandAt(s32 x, s32 y)
{
    u32 behavior = MapGridGetMetatileBehaviorAt(x, y);

    return !MapGridGetCollisionAt(x, y) && MapGridGetElevationAt(x, y) == 3
        && (behavior == MB_NORMAL || behavior == MB_SHORT_GRASS)
        && GetObjectEventIdByXY(x, y) == OBJECT_EVENTS_COUNT;
}

static bool32 LandGroundBirds(void)
{
    static const s8 sSpots[][4] = {{0, 0, 2, 0}, {1, 0, -1, 4}, {0, 1, 3, 2}, {1, 1, -3, -2}};
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    s32 x, y;
    u32 i, count = 2 + Random() % 3;

    // Just out of sight, so nobody sees them appear
    if (Random() & 1)
    {
        x = player->currentCoords.x + (Random() & 1 ? 9 : -10);
        y = player->currentCoords.y - 5 + Random() % 10;
    }
    else
    {
        x = player->currentCoords.x - 7 + Random() % 14;
        y = player->currentCoords.y + (Random() & 1 ? 7 : -8);
    }
    for (i = 0; i < 4; i++)
    {
        if (!CanLandAt(x + sSpots[i][0], y + sSpots[i][1]))
            return FALSE;
    }
    // Not on bridges and other narrow places
    if (!CanLandAt(x - 1, y) || !CanLandAt(x + 2, y + 1))
        return FALSE;
    if (!LoadBird(BIRD_PIDGEY))
        return FALSE;
    for (i = 0; i < count; i++)
    {
        s16 px = x + sSpots[i][0], py = y + sSpots[i][1];
        struct Sprite *sprite;

        SetSpritePosToOffsetMapCoords(&px, &py, 8 + sSpots[i][2], 6 + sSpots[i][3]);
        sprite = CreateAmbientSprite(&sOam_16x16, TAG_BIRD, IndexOfSpritePaletteTag(TAG_BIRD), SpriteCB_GroundBird, px + gSpriteCoordOffsetX, py + gSpriteCoordOffsetY, 100);
        if (sprite == NULL)
            break;
        sprite->sKind = BIRD_PIDGEY;
        sprite->sClock = Random() % 96;
        sprite->sSpeedY = Random() % 4;
        sprite->sShadow = MAX_SPRITES;
        FaceBird(sprite, Random() & 1);
    }
    return TRUE;
}

static bool32 IsNight(void)
{
    return GetTimeOfDay() == TIME_NIGHT;
}

static void UpdateBirds(void)
{
    u32 flying = CountSprites(SpriteCB_FlyingBird), ground = CountSprites(SpriteCB_GroundBird);

    if (flying + ground == 0)
    {
        // The next flock may be another kind
        FreeSpriteTilesByTag(TAG_BIRD);
        FreeSpriteTilesByTag(TAG_SHADOW);
        FreeSpritePaletteByTag(TAG_BIRD);
    }

    if (sGroundBirdTimer != 0)
        sGroundBirdTimer--;
    if (sSkyBirdTimer != 0)
        sSkyBirdTimer--;
    if (flying != 0 || !HasRoom(9, ground ? 0 : 3))
        return;

    if (sSkyBirdTimer == 0)
    {
        u32 roll = Random() % 10;
        u32 kind = ground ? BIRD_PIDGEY : IsNight() ? (gMapHeader.regionMapSectionId == MAPSEC_SAFFRON_CITY ? BIRD_PIDGEOTTO : BIRD_NOCTOWL) : roll < 5 ? BIRD_PIDGEY : roll < 9 ? BIRD_PIDGEOTTO : BIRD_PIDGEOT;

        if (gMapHeader.regionMapSectionId == MAPSEC_EMBERLINE) // over the foundry only fire can fly, day and night
            kind = roll < 5 ? BIRD_FLETCHINDER : BIRD_TALONFLAME;
        if (LoadBird(kind))
            StartFlock(kind);
        sSkyBirdTimer = 420 + Random() % 540;
        if (gMapHeader.regionMapSectionId == MAPSEC_EMBERLINE)
            sSkyBirdTimer /= 2;
        else if (IsNight())
            sSkyBirdTimer *= 2;
    }
    else if (ground == 0 && sGroundBirdTimer == 0 && !IsNight() && gMapHeader.regionMapSectionId != MAPSEC_EMBERLINE && sAmbientClock % 16 == 0)
    {
        if (LandGroundBirds())
            sGroundBirdTimer = 240 + Random() % 300;
    }
}

// Autumn in Bellin: leaves come off the trees and sway down
static void SpriteCB_Leaf(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];

    sprite->x2 = (gSineTable[(t * 3 + sprite->data[2]) & 0xFF] * 10) / 256 - t / 3;
    sprite->y2 = t * sprite->data[1] / 16;
    if (t % 10 == 0)
        sprite->data[3] = (sprite->data[3] + 1) & 3;
    sprite->oam.tileNum = sprite->sBase + sprite->data[4] * 4 + sprite->data[3];
    sprite->invisible = ArePlayerFieldControlsLocked() && ScreenY(sprite) > 100; // not over the text
    if (t > 260 || (gSaveBlock1Ptr->location.mapNum != MAP_NUM(MAP_OLDALE_TOWN) && gMapHeader.mapLayoutId != LAYOUT_CROWNREACH && gMapHeader.mapLayoutId != LAYOUT_LEAGUE_SQUARE) || ScreenY(sprite) > DISPLAY_HEIGHT + 8 || ScreenY(sprite) < -40 || ScreenX(sprite) < -16 || ScreenX(sprite) > DISPLAY_WIDTH + 40)
        DestroySprite(sprite);
}

static void UpdateLeaves(void)
{
    static const struct OamData sOamLeaf = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};
    struct Sprite *sprite;
    u32 palette;

    if (sAmbientClock % 24 != 0 || CountSprites(SpriteCB_Leaf) >= 7 || !HasRoom(2, 0))
        return;
    if (gMapHeader.mapLayoutId == LAYOUT_CROWNREACH) // cherry petals
        palette = LoadPal(sPetal_Pal, TAG_PETAL);
    else
        palette = LoadPal(sLeaf_Pal, TAG_LEAF);
    if (palette == 0xFF || !LoadGfx(sLeaf_Gfx, sizeof(sLeaf_Gfx), TAG_LEAF))
        return;
    sprite = CreateAmbientSprite(&sOamLeaf, TAG_LEAF, palette, SpriteCB_Leaf, 10 + Random() % (DISPLAY_WIDTH + 30), Random() % 90 - 10, 1);
    if (sprite != NULL)
    {
        sprite->data[1] = 6 + Random() % 6;
        sprite->data[2] = Random() & 0xFF;
        sprite->data[4] = Random() % 3;
        sprite->oam.tileNum = sprite->sBase + sprite->data[4] * 4;
    }
}

// Emberline: sparks rise from the lava and drift over the roofs
static void SpriteCB_Ember(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];

    sprite->x2 = (gSineTable[(t * 4 + sprite->data[2]) & 0xFF] * 6) / 256 + t * sprite->data[3] / 32;
    sprite->y2 = -(t * sprite->data[1] / 16);
    sprite->oam.tileNum = sprite->sBase + (t > sprite->data[4] || (t / 6) % 3 == 2);
    if (t > sprite->data[4] + 40)
        sprite->invisible = t & 2;
    if (t > sprite->data[4] + 70 || gMapHeader.regionMapSectionId != MAPSEC_EMBERLINE || gMapHeader.mapType == MAP_TYPE_INDOOR || ScreenY(sprite) < -16)
        DestroySprite(sprite);
}

static void UpdateEmbers(void)
{
    static const struct OamData sOamEmber = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};
    struct Sprite *sprite;
    u32 palette;

    if (sAmbientClock % 10 != 0 || CountSprites(SpriteCB_Ember) >= 12 || !HasRoom(2, 0))
        return;
    palette = LoadPal(sEmber_Pal, TAG_EMBER_PAL);
    if (palette == 0xFF || !LoadGfx(sEmber_Gfx, sizeof(sEmber_Gfx), TAG_EMBER))
        return;
    sprite = CreateAmbientSprite(&sOamEmber, TAG_EMBER, palette, SpriteCB_Ember, Random() % DISPLAY_WIDTH, 40 + Random() % (DISPLAY_HEIGHT - 30), 1);
    if (sprite != NULL)
    {
        sprite->data[1] = 8 + Random() % 10;
        sprite->data[2] = Random() & 0xFF;
        sprite->data[3] = Random() % 9 - 4;
        sprite->data[4] = 40 + Random() % 50;
    }
}

// ---------------------------------------------------------------- trams in Meridian City

#define TRAM_TRACKS  2
#define TRAM_FEET    31 // from the middle of the picture down to the wheels
#define sRide        data[4] // 0 ordinary tram, 1 comes to the stop, 2 carries the player, 3 leaves

static EWRAM_DATA u8 sTramTimer = 0;
// Where the wheels touch: the upper track goes west, the lower one east
static const s16 sTramRails[TRAM_TRACKS] = {559, 591};
static const struct OamData sOamTram = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 2};

static bool32 IsTramBlocked(struct Sprite *tram, s32 x, s32 feet)
{
    s32 ahead = (x - ScreenX(tram)) * tram->sCarDir;

    return ahead > 0 && ahead < 46 && abs(feet - (ScreenY(tram) + TRAM_FEET)) < 14;
}

static void SpriteCB_Tram(struct Sprite *sprite)
{
    s32 x = ScreenX(sprite), left;
    bool32 stop = FALSE;
    struct Sprite *player = &gSprites[gPlayerAvatar.spriteId];

    switch (sprite->sRide)
    {
    case 1: // rolls up to the player and brakes
        left = (ScreenX(player) - x) * sprite->sCarDir;
        if (left > 40)
            sprite->x += sprite->sCarDir * 3;
        else if (left > 0)
            sprite->x += sprite->sCarDir * (left > 16 ? 2 : 1);
        break;
    case 2: // on board: the hidden player walks, the tram is always where the player is
        sprite->x = player->x + player->centerToCornerVecX * 0;
        sprite->y2 = (++sprite->data[0] % 20) == 0 ? -1 : 0;
        break;
    default:
        if (x < -44 || x > DISPLAY_WIDTH + 44 || ScreenY(sprite) < -40 || ScreenY(sprite) > DISPLAY_HEIGHT + 40)
        {
            DestroySprite(sprite);
            return;
        }
        for (u32 i = 0; i < OBJECT_EVENTS_COUNT && !stop && sprite->sRide == 0; i++)
        {
            if (gObjectEvents[i].active && !gObjectEvents[i].invisible)
            {
                struct Sprite *other = &gSprites[gObjectEvents[i].spriteId];

                stop = IsTramBlocked(sprite, ScreenX(other), ScreenY(other) - other->centerToCornerVecY);
            }
        }
        if (stop)
        {
            if (++sprite->sCarWait == 90 && !ArePlayerFieldControlsLocked() && IsTramBlocked(sprite, ScreenX(player), ScreenY(player) + 16))
                PlaySE(SE_BIKE_BELL);
        }
        else
        {
            sprite->sCarWait = 0;
            sprite->data[0]++;
            sprite->x += sprite->sCarDir * (sprite->sRide == 3 ? 3 : 1 + (sprite->data[0] & 1));
            sprite->y2 = (sprite->data[0] % 24) == 0 ? -1 : 0;
        }
        break;
    }
    SetObjectSubpriorityByElevation(3, sprite, 1);
    if (sprite->subpriority > 2)
        sprite->subpriority -= 2; // the picture is tall: sort it by its wheels, not by its middle
}

static bool32 IsInsideTram(struct Sprite *tram, s32 x, s32 feet)
{
    return abs(x - ScreenX(tram)) < 38 && abs(feet - (ScreenY(tram) + TRAM_FEET)) < 14;
}

static struct Sprite *CreateTram(u32 track, s32 x, s32 y)
{
    u32 palette = LoadPal(sTram_Pal, TAG_TRAM);
    struct Sprite *sprite;

    if (palette == 0xFF || !LoadGfx(sTram_Gfx, sizeof(sTram_Gfx), TAG_TRAM))
        return NULL;
    sprite = CreateAmbientSprite(&sOamTram, TAG_TRAM, palette, SpriteCB_Tram, x, y, 100);
    if (sprite == NULL)
        return NULL;
    sprite->oam.priority = 2;
    sprite->sCarDir = track ? 1 : -1;
    sprite->sCarLane = track;
    sprite->hFlip = !track;
    sprite->oam.matrixNum = track ? 0 : ST_OAM_HFLIP;
    return sprite;
}

static s32 TramScreenY(u32 track)
{
    s16 originX, originY;

    SetSpritePosToMapCoords(MAP_OFFSET, MAP_OFFSET, &originX, &originY);
    return originY + sTramRails[track] - TRAM_FEET + gSpriteCoordOffsetY;
}

static struct Sprite *FindRide(void)
{
    for (u32 i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Tram && gSprites[i].sRide != 0)
            return &gSprites[i];
    return NULL;
}

static void UpdateTrams(void)
{
    s32 track, x, y;

    if (sTramTimer != 0)
    {
        sTramTimer--;
        return;
    }
    sTramTimer = 120 + Random() % 110;
    track = Random() % TRAM_TRACKS;
    y = TramScreenY(track);
    x = track ? -40 : DISPLAY_WIDTH + 40;
    if (y < -30 || y > DISPLAY_HEIGHT + 30 || FindRide() != NULL)
        return;
    for (u32 i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Tram && gSprites[i].sCarLane == track)
            return; // one on each track is enough
    if (HasRoom(1, 0))
        CreateTram(track, x, y);
}

// Script side. VAR_0x8004: 0 west, 1 east
void Tram_Call(void)
{
    u32 track = gSpecialVar_0x8004;
    struct Sprite *sprite;

    for (u32 i = 0; i < MAX_SPRITES; i++) // nobody stands in the way of this one
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Tram)
            gSprites[i].sRide = 3;
    sprite = CreateTram(track, track ? -40 : DISPLAY_WIDTH + 40, TramScreenY(track));
    if (sprite != NULL)
        sprite->sRide = 1;
}

void Tram_Board(void)
{
    struct Sprite *sprite;

    for (u32 i = 0; i < MAX_SPRITES; i++)
    {
        sprite = &gSprites[i];
        if (sprite->inUse && sprite->callback == SpriteCB_Tram && sprite->sRide == 1)
            sprite->sRide = 2;
    }
}

void Tram_Leave(void)
{
    struct Sprite *sprite = FindRide();

    if (sprite != NULL)
        sprite->sRide = 3;
    sTramTimer = 200;
}

// Runs every frame in the overworld
// Lamps illuminate only after sunset. A small, palette-immune overlay keeps
// the bulb readable while preserving the native lamp, pole and map palette.
static void SpriteCB_StreetGlow(struct Sprite *sprite)
{
    s32 x = ScreenX(sprite), y = ScreenY(sprite);
    if (gTimeOfDay != TIME_NIGHT || !MapHasNaturalLight(gMapHeader.mapType)
        || sprite->data[2] != gSaveBlock1Ptr->location.mapGroup
        || sprite->data[3] != gSaveBlock1Ptr->location.mapNum
        || x < -40 || y < -36 || x > DISPLAY_WIDTH + 40 || y > DISPLAY_HEIGHT + 36)
        DestroySprite(sprite);
}

#define EMBERLINE_LAMPS 14 // the lights after these are braziers

static void UpdateStreetLights(void)
{
    static const struct OamData sOamGlow = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
    static const struct OamData sOamPool = {.objMode = ST_OAM_OBJ_BLEND, .shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 2};
    const struct Coords16 *lights;
    u32 count, i, j, palette;
    s16 originX, originY;
    if (gTimeOfDay != TIME_NIGHT)
        return;
    switch (gSaveBlock1Ptr->location.mapNum | (gSaveBlock1Ptr->location.mapGroup << 8))
    {
    case MAP_DRESCO_CITY: lights = sStreetLights_Dresco; count = ARRAY_COUNT(sStreetLights_Dresco); break;
    case MAP_LITTLEROOT_TOWN: lights = sStreetLights_Evermere; count = ARRAY_COUNT(sStreetLights_Evermere); break;
    case MAP_OLDALE_TOWN: lights = sStreetLights_Bellin; count = ARRAY_COUNT(sStreetLights_Bellin); break;
    case MAP_ROUTE102: lights = sStreetLights_Route2; count = ARRAY_COUNT(sStreetLights_Route2); break;
    case MAP_TIDEHAVEN: lights = sStreetLights_Tidehaven; count = ARRAY_COUNT(sStreetLights_Tidehaven) - (VarGet(VAR_TIDEHAVEN_BEACON) < 3); break; // the last one is the lighthouse
    case MAP_EVERMERE_LAKESIDE: lights = sStreetLights_Lakeside; count = ARRAY_COUNT(sStreetLights_Lakeside); break;
    case MAP_MERIDIAN: lights = sStreetLights_Meridian; count = ARRAY_COUNT(sStreetLights_Meridian); break;
    case MAP_EMBERLINE: lights = sStreetLights_Emberline; count = ARRAY_COUNT(sStreetLights_Emberline); break;
    default: return;
    }
    if (!LoadGfx(sStreetGlow_Gfx, sizeof(sStreetGlow_Gfx), TAG_STREET_GLOW))
        return;
    palette = LoadPal(sStreetLight_Pal, TAG_STREET_PAL);
    if (palette == 0xFF)
        return;
    SetSpritePosToMapCoords(MAP_OFFSET, MAP_OFFSET, &originX, &originY);
    for (i = 0; i < count; i++)
    {
        s32 x = originX + lights[i].x + gSpriteCoordOffsetX;
        s32 y = originY + lights[i].y + gSpriteCoordOffsetY;
        struct Sprite *sprite;
        if (x < -34 || y < -34 || x > DISPLAY_WIDTH + 34 || y > DISPLAY_HEIGHT + 16)
            continue;
        for (j = 0; j < MAX_SPRITES; j++)
            if (gSprites[j].inUse && gSprites[j].callback == SpriteCB_StreetGlow && gSprites[j].data[1] == i)
                break;
        if (j != MAX_SPRITES || !HasRoom(1, 0))
            continue;
        if (lights == sStreetLights_Emberline && i >= EMBERLINE_LAMPS) // a brazier: the flame is drawn on the map, only its light is missing
        {
            if (!LoadGfx(sLightPool_Gfx, sizeof(sLightPool_Gfx), TAG_STREET_POOL))
                continue;
            sprite = CreateAmbientSprite(&sOamPool, TAG_STREET_POOL, palette, SpriteCB_StreetGlow, x, y + 29, 254);
            if (sprite == NULL)
                return;
            sprite->data[1] = i;
            sprite->data[2] = gSaveBlock1Ptr->location.mapGroup;
            sprite->data[3] = gSaveBlock1Ptr->location.mapNum;
            continue;
        }
        sprite = CreateAmbientSprite(&sOamGlow, TAG_STREET_GLOW, palette, SpriteCB_StreetGlow, x, y, 210);
        if (!sprite)
            return;
        sprite->data[1] = i;
        sprite->data[2] = gSaveBlock1Ptr->location.mapGroup;
        sprite->data[3] = gSaveBlock1Ptr->location.mapNum;
        // and the light it throws on the pavement; the lamps of Meridian have two bulbs and one pool
        if (!(lights == sStreetLights_Meridian && i % 2) && !(lights == sStreetLights_Tidehaven && i == ARRAY_COUNT(sStreetLights_Tidehaven) - 1) && HasRoom(1, 0) && LoadGfx(sLightPool_Gfx, sizeof(sLightPool_Gfx), TAG_STREET_POOL))
        {
            sprite = CreateAmbientSprite(&sOamPool, TAG_STREET_POOL, palette, SpriteCB_StreetGlow, x + (lights == sStreetLights_Meridian ? 14 : 0), y + (lights == sStreetLights_Dresco ? 19 : 29), 254);
            if (sprite != NULL)
            {
                sprite->data[1] = i | 0x100;
                sprite->data[2] = gSaveBlock1Ptr->location.mapGroup;
                sprite->data[3] = gSaveBlock1Ptr->location.mapNum;
            }
        }
    }
}

// ---------------------------------------------------------------- under water, on Thalassa

static EWRAM_DATA u16 sGiantTimer = 0;
#define AIR_BUBBLES 7
#define RAYS        3

// The Nexus Device keeps air around everybody who needs it
static bool32 NeedsAir(u32 i)
{
    struct ObjectEvent *object = &gObjectEvents[i];

    if (!object->active || object->invisible || gSprites[object->spriteId].invisible)
        return FALSE;
    if (IS_OW_MON_OBJ(object))
        return object->localId == OBJ_EVENT_ID_FOLLOWER;
    return !GetObjectEventGraphicsInfo(object->graphicsId)->inanimate;
}

static void SpriteCB_AirBubble(struct Sprite *sprite)
{
    struct Sprite *body = &gSprites[gObjectEvents[sprite->data[1]].spriteId];

    if (!NeedsAir(sprite->data[1]) || gObjectEvents[sprite->data[1]].localId != sprite->data[2])
    {
        DestroySprite(sprite);
        return;
    }
    sprite->x = ScreenX(body) - gSpriteCoordOffsetX;
    sprite->y = ScreenY(body) - gSpriteCoordOffsetY + 1;
    sprite->oam.priority = body->oam.priority;
    sprite->subpriority = body->subpriority > 0 ? body->subpriority - 1 : 0;
    sprite->oam.tileNum = sprite->sBase + ((++sprite->data[0] / 24) & 1) * 16;
}

static void SpriteCB_SmallBubble(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];

    sprite->y2 = -(t * (3 + sprite->data[1])) / 6;
    sprite->x2 = gSineTable[(t * 5 + sprite->data[2]) & 0xFF] / 80;
    if (t > sprite->data[3] || ScreenY(sprite) < -8)
        DestroySprite(sprite);
}

static void SpriteCB_Giant(struct Sprite *sprite)
{
    if (++sprite->data[0] % 2 == 0)
        sprite->x += sprite->data[1];
    sprite->y2 = gSineTable[(sprite->data[0] / 2) & 0xFF] / 32;
    sprite->invisible = ArePlayerFieldControlsLocked(); // the text boxes use the same blending
    if (sprite->data[0] > 1100 || abs(ScreenX(sprite) - DISPLAY_WIDTH / 2) > 420 || gMapHeader.mapLayoutId != LAYOUT_THALASSA)
    {
        FreeOamMatrix(sprite->oam.matrixNum);
        DestroySprite(sprite);
    }
}

// Rays hang between the player and the sea floor, so they slide by a little slower than the ground
static void SpriteCB_Ray(struct Sprite *sprite)
{
    s32 x = sprite->data[1] + gSpriteCoordOffsetX / 2 + sAmbientClockLong / 10;
    s32 y = sprite->data[2] + gSpriteCoordOffsetY / 2;

    x = ((x % 336) + 336) % 336 - 48;
    y = ((y % 256) + 256) % 256 - 48;
    sprite->x = x - gSpriteCoordOffsetX;
    sprite->y = y - gSpriteCoordOffsetY;
    if (gMapHeader.mapLayoutId != LAYOUT_THALASSA || ArePlayerFieldControlsLocked())
        DestroySprite(sprite);
}

static void UpdateWater(void)
{
    static const struct OamData sOamAir = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 2};
    static const struct OamData sOamBubble = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};
    static const struct OamData sOamGiant = {.objMode = ST_OAM_OBJ_BLEND, .affineMode = ST_OAM_AFFINE_DOUBLE, .shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 2}; // drawn at twice its size
    static const struct OamData sOamRay = {.objMode = ST_OAM_OBJ_BLEND, .shape = SPRITE_SHAPE(32x64), .size = SPRITE_SIZE(32x64), .priority = 1};
    u32 palette = LoadPal(sWater_Pal, TAG_WATER);
    struct Sprite *sprite;

    sAmbientClockLong++;
    if (palette == 0xFF)
        return;
    if (LoadGfx(sAirBubble_Gfx, sizeof(sAirBubble_Gfx), TAG_AIR))
    {
        for (u32 i = 0; i < OBJECT_EVENTS_COUNT; i++)
        {
            u32 j;

            if (!NeedsAir(i))
                continue;
            for (j = 0; j < MAX_SPRITES; j++)
                if (gSprites[j].inUse && gSprites[j].callback == SpriteCB_AirBubble && gSprites[j].data[1] == i)
                    break;
            if (j != MAX_SPRITES || CountSprites(SpriteCB_AirBubble) >= AIR_BUBBLES || !HasRoom(1, 0))
                continue;
            sprite = CreateAmbientSprite(&sOamAir, TAG_AIR, palette, SpriteCB_AirBubble, ScreenX(&gSprites[gObjectEvents[i].spriteId]), ScreenY(&gSprites[gObjectEvents[i].spriteId]), 0);
            if (sprite != NULL)
            {
                sprite->data[1] = i;
                sprite->data[2] = gObjectEvents[i].localId;
            }
        }
    }
    if (sAmbientClock % 11 == 0 && CountSprites(SpriteCB_SmallBubble) < 9 && HasRoom(2, 0) && LoadGfx(sBubbles_Gfx, sizeof(sBubbles_Gfx), TAG_WATER))
    {
        bool32 breath = sAmbientClock % 44 == 0; // now and then somebody breathes out
        s32 x = Random() % DISPLAY_WIDTH, y = 30 + Random() % (DISPLAY_HEIGHT - 20);

        if (breath)
        {
            x = ScreenX(&gSprites[gPlayerAvatar.spriteId]) + 6 - Random() % 12;
            y = ScreenY(&gSprites[gPlayerAvatar.spriteId]) - 14;
        }
        sprite = CreateAmbientSprite(&sOamBubble, TAG_WATER, palette, SpriteCB_SmallBubble, x, y, 0);
        if (sprite != NULL)
        {
            sprite->oam.tileNum += Random() % 3;
            sprite->data[1] = Random() % 3;
            sprite->data[2] = Random() & 0xFF;
            sprite->data[3] = 50 + Random() % 70;
        }
    }
    if (CountSprites(SpriteCB_Ray) == 0 && !ArePlayerFieldControlsLocked() && HasRoom(RAYS + 2, 0) && LoadGfx(sLightShaft_Gfx, sizeof(sLightShaft_Gfx), TAG_RAY))
    {
        for (u32 i = 0; i < RAYS; i++)
        {
            sprite = CreateAmbientSprite(&sOamRay, TAG_RAY, palette, SpriteCB_Ray, 0, 0, 1);
            if (sprite == NULL)
                break;
            sprite->data[1] = i * 112;
            sprite->data[2] = i * 100 % 256;
        }
    }
    if (sGiantTimer == 0)
    {
        sGiantTimer = 1500 + Random() % 1200;
        if (HasRoom(4, 0) && LoadGfx(sGiant_Gfx, sizeof(sGiant_Gfx), TAG_GIANT))
        {
            s32 dir = Random() & 1 ? 1 : -1, y = 30 + Random() % 90;

            u32 matrix = AllocOamMatrix();

            if (matrix == 0xFF)
                return;
            sprite = CreateAmbientSprite(&sOamGiant, TAG_GIANT, palette, SpriteCB_Giant, dir > 0 ? -90 : DISPLAY_WIDTH + 90, y, 250);
            if (sprite == NULL)
            {
                FreeOamMatrix(matrix);
                return;
            }
            sprite->data[1] = dir;
            sprite->oam.matrixNum = matrix;
            SetOamMatrix(matrix, dir * 0x80, 0, 0, 0x80);
        }
    }
    else
    {
        if (sGiantTimer > 1800)
            sGiantTimer = 260; // a first look soon after arriving
        sGiantTimer--;
    }
}

// ---------------------------------------------------------------- the storm over Skybreak

#define TAG_STORM 0x5332
#define STORM_PICTURE 64 // tiles
#define sWhich data[0]
#define sFlash data[1]

static const u32 sStorm_Gfx[] = INCGFX_U32("graphics/object_events/pics/misc/storm_cloud.png", ".4bpp", "-mwidth 8 -mheight 8");
static const u16 sStorm_Pal[] = INCGFX_U16("graphics/object_events/palettes/storm_cloud.pal", ".gbapal");
static const struct OamData sOam_Storm = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
// A ring of clouds, in pixels from the corner of the map
static const s16 sStormSpots[][2] =
{
    {554, 695},
    {486, 695},
    {524, 675},
    {618, 675},
    {422, 675},
    {451, 662},
    {596, 659},
    {370, 637},
    {670, 637},
    {392, 624},
    {653, 618},
    {703, 586},
    {337, 586},
    {359, 567},
    {683, 560},
    {715, 528},
    {325, 528},
    {357, 503},
    {681, 496},
    {337, 470},
    {703, 470},
    {387, 444},
    {648, 439},
    {370, 419},
    {670, 419},
    {444, 403},
    {589, 400},
    {516, 387},
    {422, 381},
    {618, 381},
    {486, 361},
    {554, 361},
};

static EWRAM_DATA u32 sStormsShown = 0;
static EWRAM_DATA u16 sStormBreaking = 0;

static void SpriteCB_Storm(struct Sprite *sprite)
{
    u32 which = sprite->sWhich;
    s32 x, y, dx = sStormSpots[which][0] - 520, dy = sStormSpots[which][1] - 528;

    sprite->x2 = Sin((sAmbientClockLong / 2 + which * 40) & 0xFF, 3);
    sprite->y2 = Cos((sAmbientClockLong / 2 + which * 56) & 0xFF, 2);
    if (sStormBreaking != 0) // blown away from the island, faster and faster
    {
        s32 way = sStormBreaking * sStormBreaking / 24;

        sprite->x2 += dx * way / 200;
        sprite->y2 += dy * way / 200;
    }
    if (sprite->sFlash != 0)
        sprite->sFlash--;
    sprite->oam.tileNum = sprite->sBase + (sprite->sFlash % 12 > 5 ? STORM_PICTURE : 0);
    x = ScreenX(sprite);
    y = ScreenY(sprite);
    if (x < -48 || x > DISPLAY_WIDTH + 48 || y < -48 || y > DISPLAY_HEIGHT + 48)
    {
        sStormsShown &= ~(1u << which);
        DestroySprite(sprite);
    }
}

static void UpdateStorm(void)
{
    s16 originX, originY;
    u32 palette;

    if (sStormBreaking != 0 && sStormBreaking < 200)
        sStormBreaking++;
    if (CountSprites(SpriteCB_Storm) == 0)
        sStormsShown = 0;
    if (!IsSkyStormUp() || sStormBreaking != 0)
        return;
    palette = LoadPal(sStorm_Pal, TAG_STORM);
    if (palette == 0xFF || !LoadGfx(sStorm_Gfx, sizeof(sStorm_Gfx), TAG_STORM))
        return;
    SetSpritePosToMapCoords(gSaveBlock1Ptr->pos.x, gSaveBlock1Ptr->pos.y, &originX, &originY);
    for (u32 i = 0; i < ARRAY_COUNT(sStormSpots); i++)
    {
        s32 x = originX + sStormSpots[i][0] - (gSaveBlock1Ptr->pos.x - MAP_OFFSET) * 16 + gSpriteCoordOffsetX;
        s32 y = originY + sStormSpots[i][1] - (gSaveBlock1Ptr->pos.y - MAP_OFFSET) * 16 + gSpriteCoordOffsetY;

        if ((sStormsShown & (1u << i)) || x < -44 || x > DISPLAY_WIDTH + 44 || y < -44 || y > DISPLAY_HEIGHT + 44)
            continue;
        struct Sprite *sprite = CreateAmbientSprite(&sOam_Storm, TAG_STORM, palette, SpriteCB_Storm, x, y, 20 + i);
        if (sprite == NULL)
            return;
        sprite->sWhich = i;
        sStormsShown |= 1u << i;
    }
    if (Random() % 90 == 0)
    {
        u32 which = Random() % ARRAY_COUNT(sStormSpots);

        for (u32 i = 0; i < MAX_SPRITES; i++)
        {
            if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Storm && gSprites[i].sWhich == which)
                gSprites[i].sFlash = 23;
        }
    }
}

// Special: the lamps burn, the wind turns
void SkyStormBreak(void)
{
    sStormBreaking = 1;
}

#undef sWhich
#undef sFlash

// ---------------------------------------------------------------- the lake village

#define TAG_OLD_RAIN  0x5342
#define TAG_OLD_RADIO 0x5343
#define OLD_DROPS 30

static const u32 sOldRain_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/old_rain.png", ".4bpp");
static const u32 sOldRadio_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/old_radio.png", ".4bpp", "-mwidth 2 -mheight 2");
static const u16 sOldRain_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/old_rain.pal", ".gbapal");
static const struct OamData sOam_OldDrop = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};
static const struct OamData sOam_OldRadio = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 0};

// data[0]: frames until it lands, below 0 a splash
static void SpriteCB_OldDrop(struct Sprite *sprite)
{
    if (--sprite->data[0] > 0)
    {
        sprite->y += 7;
        sprite->x -= 3;
        return;
    }
    sprite->oam.tileNum = sprite->sBase + 1;
    if (sprite->data[0] < -5)
        DestroySprite(sprite);
}

// data[0]: signal shown, data[1]: beep clock
static void SpriteCB_OldRadio(struct Sprite *sprite)
{
    static const u8 sBeeps[] = {100, 70, 44, 26, 13};
    struct Sprite *player = &gSprites[gPlayerAvatar.spriteId];
    u32 signal = GetSilverSignal();

    if (signal > 4)
    {
        DestroySprite(sprite);
        return;
    }
    sprite->invisible = ArePlayerFieldControlsLocked();
    sprite->x = player->x + player->x2 + 14;
    sprite->y = player->y + player->y2 - 18;
    sprite->oam.tileNum = sprite->sBase + signal * 4;
    if (!sprite->invisible && ++sprite->data[1] >= sBeeps[signal])
    {
        sprite->data[1] = 0;
        if (signal != 0)
            PlaySE(SE_CLICK);
    }
}

static void UpdateLakeVillage(void)
{
    u32 palette;

    if (!IsSilverRain())
        return;
    palette = LoadPal(sOldRain_Pal, TAG_OLD_RAIN);
    if (palette == 0xFF)
        return;
    if (LoadGfx(sOldRain_Gfx, sizeof(sOldRain_Gfx), TAG_OLD_RAIN) && HasRoom(1, 0) && CountSprites(SpriteCB_OldDrop) < OLD_DROPS)
    {
        struct Sprite *drop = CreateAmbientSprite(&sOam_OldDrop, TAG_OLD_RAIN, palette, SpriteCB_OldDrop, Random() % (DISPLAY_WIDTH + 40), Random() % 100 - 20, 0);

        if (drop != NULL)
            drop->data[0] = 5 + Random() % 9;
    }
    if (GetSilverSignal() <= 4 && LoadGfx(sOldRadio_Gfx, sizeof(sOldRadio_Gfx), TAG_OLD_RADIO) && CountSprites(SpriteCB_OldRadio) == 0)
        CreateAmbientSprite(&sOam_OldRadio, TAG_OLD_RADIO, palette, SpriteCB_OldRadio, 120, 60, 0);
}

// ---------------------------------------------------------------- the mirror world

#define TAG_MIRROR_SKY  0x5344
#define TAG_MIRROR_STAR 0x5345

static const u32 sMirrorSky_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/mirror_sky.png", ".4bpp", "-mwidth 8 -mheight 8");
static const u16 sMirrorSky_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/mirror_sky.pal", ".gbapal");
static const u32 sMirrorStar_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/mirror_star.png", ".4bpp", "-mwidth 4 -mheight 4");
// Under the salt and under everybody's reflection, but on top of the water
static const struct OamData sOam_MirrorSky = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 3};
static const struct OamData sOam_MirrorStar = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 3};

// It hangs in the sky, so its picture stays where it is on the screen
static void SpriteCB_MirrorSky(struct Sprite *sprite)
{
}

static void SpriteCB_MirrorStar(struct Sprite *sprite)
{
    sprite->data[0]++;
    sprite->x += 4;
    sprite->y -= 2 + (sprite->data[0] & 1);
    if (sprite->data[0] > 26)
        DestroySprite(sprite);
}

static void UpdateMirror(void)
{
    bool32 station = gMapHeader.mapLayoutId == LAYOUT_MIRROR_STATION;
    u32 palette = LoadPal(sMirrorSky_Pal, TAG_MIRROR_SKY);
    struct Sprite *sprite;

    if (palette == 0xFF)
        return;
    if (CountSprites(SpriteCB_MirrorSky) == 0 && LoadGfx(sMirrorSky_Gfx, sizeof(sMirrorSky_Gfx), TAG_MIRROR_SKY))
    {
        sprite = CreateAmbientSprite(&sOam_MirrorSky, TAG_MIRROR_SKY, palette, SpriteCB_MirrorSky, station ? 200 : 188, station ? 130 : 122, 0xFF);
        if (sprite != NULL)
        {
            sprite->coordOffsetEnabled = FALSE;
            sprite->x = station ? 200 : 188;
            sprite->y = station ? 130 : 122;
            if (station)
                sprite->oam.tileNum += 64;
        }
    }
    if (sAmbientClock % 128 == 77 && Random() % 2 == 0 && CountSprites(SpriteCB_MirrorStar) == 0 && LoadGfx(sMirrorStar_Gfx, sizeof(sMirrorStar_Gfx), TAG_MIRROR_STAR))
    {
        s32 x = Random() % 160, y = 90 + Random() % 60;

        sprite = CreateAmbientSprite(&sOam_MirrorStar, TAG_MIRROR_STAR, palette, SpriteCB_MirrorStar, x, y, 0xFE);
        if (sprite != NULL)
        {
            sprite->coordOffsetEnabled = FALSE;
            sprite->x = x;
            sprite->y = y;
        }
    }
}

// ---------------------------------------------------------------- the highlands

#define TAG_BLADE  0x5346
#define TAG_HUB    0x5347
#define TAG_STREAK 0x5348
#define TAG_KITE   0x5349

#define CALM_TIME 380
#define GUST_TIME 170
#define SHOVE_TIME 34 // frames between two steps you did not want to take
#define BLADE_REACH 30 // from the hub to the middle of a blade

static const u32 sBlade_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/turbine_blade.png", ".4bpp", "-mwidth 8 -mheight 8");
static const u32 sHub_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/turbine_hub.png", ".4bpp", "-mwidth 2 -mheight 2");
static const u32 sStreak_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/wind_streak.png", ".4bpp", "-mwidth 4 -mheight 1");
static const u32 sKite_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/kites.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sTurbine_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/turbine.pal", ".gbapal");
static const struct OamData sOam_Blade = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
static const struct OamData sOam_Hub = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
static const struct OamData sOam_Streak = {.shape = SPRITE_SHAPE(32x8), .size = SPRITE_SIZE(32x8), .priority = 1};
static const struct OamData sOam_Kite = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};

// Middle of the rotor, in pixels from the corner of the map. A flag: it stands still until somebody releases the brake
static const struct {s16 x, y; u16 flag;} sTurbines[] =
{
    {270, 397, FLAG_TURBINE_1},
    {606, 405, FLAG_TURBINE_2},
    {894, 325, FLAG_TURBINE_3},
    {686, 85, 0},
    {1126, 309, 0},
};

// Where nothing breaks the wind, in map cells
static const struct {u8 left, top, right, bottom;} sLanes[] =
{
    {42, 34, 58, 41},
    {31, 14, 56, 19},
    {67, 7, 75, 11},
};

static const struct {s16 x, y; u8 look;} sKites[] = {{1012, 268, 0}, {1120, 330, 1}, {464, 330, 2}, {830, 190, 0}};

extern const u8 Windward_EventScript_Shove[];

static EWRAM_DATA u16 sWindClock = 0;
static EWRAM_DATA u16 sShoveClock = 0;
static EWRAM_DATA u16 sRotorAngle = 0; // of 256 * 16
static EWRAM_DATA u8 sRotorMatrix[6] = {0}; // three blades that turn, three that stand

#define IsGusting() (sWindClock >= CALM_TIME)

// callnative: VAR_RESULT
void ScriptIsGusting(void)
{
    gSpecialVar_Result = IsGusting();
}

static bool32 GetMapSpot(s32 x, s32 y, s32 *screenX, s32 *screenY, s32 margin)
{
    s16 originX, originY;

    SetSpritePosToMapCoords(gSaveBlock1Ptr->pos.x, gSaveBlock1Ptr->pos.y, &originX, &originY);
    *screenX = originX + x - (gSaveBlock1Ptr->pos.x - MAP_OFFSET) * 16 + gSpriteCoordOffsetX;
    *screenY = originY + y - (gSaveBlock1Ptr->pos.y - MAP_OFFSET) * 16 + gSpriteCoordOffsetY;
    return *screenX > -margin && *screenX < DISPLAY_WIDTH + margin && *screenY > -margin && *screenY < DISPLAY_HEIGHT + margin;
}

static u32 GetBladeAngle(u32 blade, bool32 turning)
{
    return ((turning ? sRotorAngle / 16 : 20) + blade * 85) & 0xFF;
}

// data[0]: turbine, data[1]: blade, data[2], data[3]: hub
static void SpriteCB_Blade(struct Sprite *sprite)
{
    bool32 turning = sTurbines[sprite->data[0]].flag == 0 || FlagGet(sTurbines[sprite->data[0]].flag);
    u32 angle = GetBladeAngle(sprite->data[1], turning);
    s32 x = ScreenX(sprite), y = ScreenY(sprite);

    sprite->oam.matrixNum = sRotorMatrix[sprite->data[1] + (turning ? 0 : 3)];
    sprite->x2 = gSineTable[angle + 64] * BLADE_REACH / 256;
    sprite->y2 = gSineTable[angle] * BLADE_REACH / 256;
    sprite->invisible = ScreenY(sprite) < -32 || ScreenY(sprite) > DISPLAY_HEIGHT + 32 || ScreenX(sprite) < -32 || ScreenX(sprite) > DISPLAY_WIDTH + 32;
    if (x < -90 || x > DISPLAY_WIDTH + 90 || y < -90 || y > DISPLAY_HEIGHT + 90)
        DestroySprite(sprite);
}

static void SpriteCB_Hub(struct Sprite *sprite)
{
    s32 x = ScreenX(sprite), y = ScreenY(sprite);

    sprite->invisible = y < -8 || y > DISPLAY_HEIGHT + 8;
    if (x < -90 || x > DISPLAY_WIDTH + 90 || y < -90 || y > DISPLAY_HEIGHT + 90)
        DestroySprite(sprite);
}

static bool32 HasRotorMatrices(void)
{
    if (CountSprites(SpriteCB_Hub) != 0)
        return TRUE;
    for (u32 i = 0; i < ARRAY_COUNT(sRotorMatrix); i++)
    {
        u32 matrix = AllocOamMatrix();

        if (matrix == 0xFF)
        {
            while (i-- != 0)
                FreeOamMatrix(sRotorMatrix[i]);
            return FALSE;
        }
        sRotorMatrix[i] = matrix;
    }
    return TRUE;
}

static void UpdateRotors(u32 palette)
{
    bool32 any = CountSprites(SpriteCB_Hub) != 0;

    sRotorAngle = (sRotorAngle + (IsGusting() ? 44 : 15)) % (256 * 16);
    if (sAmbientClock % 4 == 1)
    {
        for (u32 i = 0; i < ARRAY_COUNT(sTurbines); i++)
        {
            s32 x, y;
            struct Sprite *hub;
            bool32 shown = FALSE;

            if (!GetMapSpot(sTurbines[i].x, sTurbines[i].y, &x, &y, 80))
                continue;
            for (u32 k = 0; k < MAX_SPRITES; k++)
                shown |= gSprites[k].inUse && gSprites[k].callback == SpriteCB_Hub && gSprites[k].data[0] == i;
            if (shown || !HasRoom(5, 0) || !LoadGfx(sBlade_Gfx, sizeof(sBlade_Gfx), TAG_BLADE) || !LoadGfx(sHub_Gfx, sizeof(sHub_Gfx), TAG_HUB) || !HasRotorMatrices())
                continue;
            hub = CreateAmbientSprite(&sOam_Hub, TAG_HUB, palette, SpriteCB_Hub, x, y, 2);
            if (hub == NULL)
                continue;
            hub->data[0] = i;
            any = TRUE;
            for (u32 blade = 0; blade < 3; blade++)
            {
                struct Sprite *sprite = CreateAmbientSprite(&sOam_Blade, TAG_BLADE, palette, SpriteCB_Blade, x, y, 3);

                if (sprite == NULL)
                    break;
                sprite->data[0] = i;
                sprite->data[1] = blade;
                sprite->oam.affineMode = ST_OAM_AFFINE_NORMAL;
                SpriteCB_Blade(sprite);
            }
        }
    }
    if (!any)
        return;
    for (u32 i = 0; i < ARRAY_COUNT(sRotorMatrix); i++)
    {
        u32 angle = GetBladeAngle(i % 3, i < 3);
        s32 sin = gSineTable[angle], cos = gSineTable[angle + 64];

        SetOamMatrix(sRotorMatrix[i], cos, sin, -sin, cos);
    }
}

static void SpriteCB_Streak(struct Sprite *sprite)
{
    sprite->x += sprite->data[0];
    sprite->invisible = ScreenY(sprite) > 104 && ArePlayerFieldControlsLocked(); // not across a text box
    sprite->y2 = Sin((sprite->x * 2) & 0xFF, 3);
    if (ScreenX(sprite) > DISPLAY_WIDTH + 24)
        DestroySprite(sprite);
}

static bool32 IsInTheOpen(void)
{
    s32 x = gSaveBlock1Ptr->pos.x, y = gSaveBlock1Ptr->pos.y;

    if (gMapHeader.mapLayoutId != LAYOUT_WINDWARD)
        return FALSE;
    for (u32 i = 0; i < ARRAY_COUNT(sLanes); i++)
    {
        if (x >= sLanes[i].left && x < sLanes[i].right && y >= sLanes[i].top && y < sLanes[i].bottom)
            return TRUE;
    }
    return FALSE;
}

// A gust pushes you one step to the east, unless a rock or a tree stands right behind you
static void TryShovePlayer(void)
{
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    s32 x = player->currentCoords.x, y = player->currentCoords.y;

    if (sShoveClock != 0)
        sShoveClock--;
    if (!IsGusting() || sShoveClock != 0 || ArePlayerFieldControlsLocked() || !IsInTheOpen()
     || !IsPlayerStandingStill() || MapGridGetCollisionAt(x - 1, y) != 0 || GetCollisionAtCoords(player, x + 1, y, DIR_EAST) != COLLISION_NONE)
        return;
    sShoveClock = SHOVE_TIME;
    ScriptContext_SetupScript(Windward_EventScript_Shove);
}

// data[0]: which
static void SpriteCB_Kite(struct Sprite *sprite)
{
    u32 t = sAmbientClockLong + sprite->data[0] * 77;
    s32 x = ScreenX(sprite), y = ScreenY(sprite);

    sprite->x2 = Sin((t / 2) & 0xFF, 14) + (IsGusting() ? 4 : 0);
    sprite->y2 = Cos((t / 3 * 2) & 0xFF, 8);
    sprite->invisible = y < -16 || y > DISPLAY_HEIGHT + 16 || (y > 90 && ArePlayerFieldControlsLocked());
    if (x < -70 || x > DISPLAY_WIDTH + 70 || y < -70 || y > DISPLAY_HEIGHT + 70)
        DestroySprite(sprite);
}

static void UpdateKites(u32 palette)
{
    for (u32 i = 0; i < ARRAY_COUNT(sKites); i++)
    {
        s32 x, y;
        bool32 shown = FALSE;
        struct Sprite *sprite;

        if (!GetMapSpot(sKites[i].x, sKites[i].y, &x, &y, 40))
            continue;
        for (u32 k = 0; k < MAX_SPRITES; k++)
            shown |= gSprites[k].inUse && gSprites[k].callback == SpriteCB_Kite && gSprites[k].data[0] == i;
        if (shown || !HasRoom(2, 0) || !LoadGfx(sKite_Gfx, sizeof(sKite_Gfx), TAG_KITE))
            continue;
        sprite = CreateAmbientSprite(&sOam_Kite, TAG_KITE, palette, SpriteCB_Kite, x, y, 1);
        if (sprite != NULL)
        {
            sprite->data[0] = i;
            sprite->oam.tileNum += sKites[i].look * 16;
        }
    }
}

// ---- the Flying Gym

#define TAG_STREAK_V 0x534A

static const u32 sStreakV_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/wind_streak_v.png", ".4bpp", "-mwidth 1 -mheight 4");
static const struct OamData sOam_StreakV = {.shape = SPRITE_SHAPE(8x32), .size = SPRITE_SIZE(8x32), .priority = 1};

// data[0], data[1]: speed
static void SpriteCB_GymStreak(struct Sprite *sprite)
{
    s32 x, y;

    sprite->x += sprite->data[0];
    sprite->y += sprite->data[1];
    x = ScreenX(sprite);
    y = ScreenY(sprite);
    sprite->invisible = y > 104 && ArePlayerFieldControlsLocked() && !gSkyGymFlying;
    if (x < -40 || x > DISPLAY_WIDTH + 40 || y < -40 || y > DISPLAY_HEIGHT + 40)
        DestroySprite(sprite);
}

// Hangs over the player as long as the flight takes
static void SpriteCB_GymKite(struct Sprite *sprite)
{
    struct Sprite *player = &gSprites[gPlayerAvatar.spriteId];

    if (!gSkyGymFlying)
    {
        DestroySprite(sprite);
        return;
    }
    if (sprite->data[0] < 8)
        sprite->data[0]++;
    player->y2 = -sprite->data[0];
    sprite->x = player->x + player->x2;
    sprite->y = player->y + player->y2 - 24;
    sprite->x2 = Sin((sAmbientClockLong * 6) & 0xFF, 2);
}

static void UpdateSkyGym(u32 palette)
{
    static const s8 sBlow[4][2] = {{0, -5}, {5, 0}, {0, 5}, {-5, 0}};
    u32 wind = GetSkyGymWind();
    bool32 across = wind % 2;
    struct Sprite *sprite;

    if (gSkyGymFlying && CountSprites(SpriteCB_GymKite) == 0 && LoadGfx(sKite_Gfx, sizeof(sKite_Gfx), TAG_KITE))
    {
        sprite = CreateAmbientSprite(&sOam_Kite, TAG_KITE, palette, SpriteCB_GymKite, DISPLAY_WIDTH / 2, 50, 0);
        if (sprite != NULL)
            SpriteCB_GymKite(sprite);
    }
    if (sAmbientClock % 11 != 3 || CountSprites(SpriteCB_GymStreak) >= 8 || !HasRoom(3, 0))
        return;
    if (across ? !LoadGfx(sStreak_Gfx, sizeof(sStreak_Gfx), TAG_STREAK) : !LoadGfx(sStreakV_Gfx, sizeof(sStreakV_Gfx), TAG_STREAK_V))
        return;
    if (across)
        sprite = CreateAmbientSprite(&sOam_Streak, TAG_STREAK, palette, SpriteCB_GymStreak, wind == 1 ? -20 : DISPLAY_WIDTH + 20, Random() % DISPLAY_HEIGHT, 1);
    else
        sprite = CreateAmbientSprite(&sOam_StreakV, TAG_STREAK_V, palette, SpriteCB_GymStreak, Random() % DISPLAY_WIDTH, wind == 2 ? -20 : DISPLAY_HEIGHT + 20, 1);
    if (sprite == NULL)
        return;
    sprite->data[0] = sBlow[wind][0];
    sprite->data[1] = sBlow[wind][1];
}

// ---- the light under the ice

#define TAG_ICE_LIGHT 0x534B
#define TAG_ICE_RING  0x534C

static const u32 sIceLight_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/ice_light.png", ".4bpp", "-mwidth 8 -mheight 8");
static const u32 sIceRing_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/ice_ring.png", ".4bpp", "-mwidth 8 -mheight 8");
static const u16 sIceLight_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/ice_light.pal", ".gbapal");
static const struct OamData sOam_UnderIce = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 3};

static EWRAM_DATA s16 sLightX = 0; // in pixels of the map
static EWRAM_DATA s16 sLightY = 0;

static void PlaceUnderIce(struct Sprite *sprite, s32 mapX, s32 mapY)
{
    s32 x, y;

    GetMapSpot(mapX, mapY, &x, &y, 40);
    sprite->x = x - gSpriteCoordOffsetX;
    sprite->y = y - gSpriteCoordOffsetY;
    if (x < -48 || x > DISPLAY_WIDTH + 48 || y < -48 || y > DISPLAY_HEIGHT + 48)
        DestroySprite(sprite);
}

// It glides to where it wants to be, slower and slower, like something that swims
static void SpriteCB_IceLight(struct Sprite *sprite)
{
    s32 x, y;

    if (GetLightSpot(&x, &y) == 0)
    {
        DestroySprite(sprite);
        return;
    }
    if (sAmbientClock % 2 == 0)
    {
        sLightX += (x - sLightX) / 24 + (x > sLightX) - (x < sLightX);
        sLightY += (y - sLightY) / 24 + (y > sLightY) - (y < sLightY);
    }
    sprite->x2 = Sin((sAmbientClockLong / 2) & 0xFF, 5);
    sprite->y2 = Cos((sAmbientClockLong / 3) & 0xFF, 3);
    sprite->invisible = (sAmbientClockLong / 4) % 24 == 0; // it blinks
    PlaceUnderIce(sprite, sLightX, sLightY);
}

static void SpriteCB_IceRing(struct Sprite *sprite)
{
    s32 x, y;

    if (GetLightSpot(&x, &y) == 0)
        DestroySprite(sprite);
    else
        PlaceUnderIce(sprite, x, y);
}

static void UpdateFrostland(void)
{
    s32 x, y, screenX, screenY;
    u32 spot = GetLightSpot(&x, &y), palette;

    sAmbientClockLong++;
    if (spot == 0 || sAmbientClock % 4 != 1)
        return;
    palette = LoadPal(sIceLight_Pal, TAG_ICE_LIGHT);
    if (palette == 0xFF)
        return;
    if (CountSprites(SpriteCB_IceLight) == 0 && CountSprites(SpriteCB_IceRing) == 0 && !ArePlayerFieldControlsLocked())
    {
        sLightX = x;
        sLightY = y;
    }
    if (CountSprites(SpriteCB_IceLight) == 0 && HasRoom(2, 0) && GetMapSpot(sLightX, sLightY, &screenX, &screenY, 40) && LoadGfx(sIceLight_Gfx, sizeof(sIceLight_Gfx), TAG_ICE_LIGHT))
        CreateAmbientSprite(&sOam_UnderIce, TAG_ICE_LIGHT, palette, SpriteCB_IceLight, screenX, screenY, 200);
    if (VarGet(VAR_FROST_STATE) >= 5 && CountSprites(SpriteCB_IceRing) == 0 && HasRoom(2, 0) && GetMapSpot(x, y, &screenX, &screenY, 40) && LoadGfx(sIceRing_Gfx, sizeof(sIceRing_Gfx), TAG_ICE_RING))
        CreateAmbientSprite(&sOam_UnderIce, TAG_ICE_RING, palette, SpriteCB_IceRing, screenX, screenY, 201);
}

// ---- Summit Road: stones that roll down the stairs

#define TAG_GOLEM_BALL 0x534D
#define TAG_BELL       0x534E

static const u32 sGolemBall_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/golem_ball.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sGolemBall_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/golem_ball.pal", ".gbapal");
static const u32 sBell_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/bell.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sBell_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/bell.pal", ".gbapal");
static const struct OamData sOam_Rolling = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 2};

extern const u8 Summit_EventScript_Hit[];

static EWRAM_DATA u16 sRollTimer = 0;
static EWRAM_DATA u8 sBellSwing = 0;    // how far the bell swings, in pixels
static EWRAM_DATA u16 sBellPhase = 0;

// data[0]: flight, data[1]: how far it has rolled
static void SpriteCB_GolemBall(struct Sprite *sprite)
{
    struct Sprite *player = &gSprites[gPlayerAvatar.spriteId];
    s32 dx, dy;

    sprite->y += 2 + (sAmbientClock & 1);
    sprite->data[1] += 5;
    sprite->oam.tileNum = sprite->sBase + (sprite->data[1] / 24) % 4 * 16;
    sprite->y2 = -((sprite->data[1] / 10) % 3 == 0); // it rattles over the steps
    dx = sprite->x - player->x;
    dy = sprite->y - player->y;
    sprite->subpriority = dy > 0 ? 1 : 160;
    if (!ArePlayerFieldControlsLocked() && GetStairs(gSaveBlock1Ptr->pos.y) == sprite->data[0]
     && gSaveBlock1Ptr->pos.x >= 21 && gSaveBlock1Ptr->pos.x <= 26 && abs(dx) < 17 && abs(dy) < 14)
    {
        ScriptContext_SetupScript(Summit_EventScript_Hit);
        DestroySprite(sprite);
        return;
    }
    GetMapSpot(0, GetStairsEnd(sprite->data[0]) * 16 - 10, &dx, &dy, 0);
    if (ScreenY(sprite) > dy) // it stays on the steps
        DestroySprite(sprite);
}

static void UpdateRollingStones(void)
{
    s32 stairs = GetStairs(gSaveBlock1Ptr->pos.y - 1), x, y;
    u32 palette;
    struct Sprite *sprite;

    if (stairs < 0)
        stairs = GetStairs(gSaveBlock1Ptr->pos.y + 1);
    if (stairs < 0 || ArePlayerFieldControlsLocked())
        return;
    if (sRollTimer != 0)
    {
        sRollTimer--;
        return;
    }
    sRollTimer = 46 + Random() % 34;
    palette = LoadPal(sGolemBall_Pal, TAG_GOLEM_BALL);
    if (palette == 0xFF || CountSprites(SpriteCB_GolemBall) >= 5 || !HasRoom(2, 0) || !LoadGfx(sGolemBall_Gfx, sizeof(sGolemBall_Gfx), TAG_GOLEM_BALL))
        return;
    GetMapSpot((22 + Random() % 3 * 2) * 16, GetStairsStart(stairs) * 16 + 4, &x, &y, 0);
    sprite = CreateAmbientSprite(&sOam_Rolling, TAG_GOLEM_BALL, palette, SpriteCB_GolemBall, x, y, 160);
    if (sprite != NULL)
        sprite->data[0] = stairs;
}

// ---- the bell of Crownreach

static s32 GetBellOffset(void)
{
    return Sin(sBellPhase & 0xFF, sBellSwing);
}

static void SpriteCB_Bell(struct Sprite *sprite)
{
    s32 x, y, off = GetBellOffset();

    GetMapSpot(256, 547, &x, &y, 0);
    sprite->x = x - gSpriteCoordOffsetX;
    sprite->y = y - gSpriteCoordOffsetY + 14;
    off = off * 11 / 20;
    sprite->x2 = off;
    sprite->y2 = -(off * off) / 24;
    sprite->invisible = y < -30 || y > DISPLAY_HEIGHT + 20;
    if (x < -60 || x > DISPLAY_WIDTH + 60 || y < -60 || y > DISPLAY_HEIGHT + 60)
        DestroySprite(sprite);
}

static void UpdateBell(void)
{
    s32 x, y;
    u32 palette;

    sBellPhase += 4;
    if (sBellSwing > 3 && sAmbientClock % 40 == 0 && !ArePlayerFieldControlsLocked())
        sBellSwing--;
    if (sBellSwing < 2)
        sBellSwing = 2;
    if (sAmbientClock % 8 != 3 || CountSprites(SpriteCB_Bell) != 0 || !GetMapSpot(256, 547, &x, &y, 40) || !HasRoom(2, 0))
        return;
    palette = LoadPal(sBell_Pal, TAG_BELL);
    if (palette != 0xFF && LoadGfx(sBell_Gfx, sizeof(sBell_Gfx), TAG_BELL))
        CreateAmbientSprite(&sOam_Rolling, TAG_BELL, palette, SpriteCB_Bell, x, y, 140);
}

#define tGood data[0]
#define tWait data[1]

// Pull the rope each time the bell is far out on the left. Five good pulls and the whole valley hears it.
static void Task_BellGame(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    if (tWait != 0)
        tWait--;
    if (JOY_NEW(B_BUTTON))
    {
        gSpecialVar_Result = FALSE;
    }
    else if (JOY_NEW(A_BUTTON) && tWait == 0)
    {
        tWait = 20;
        if (GetBellOffset() * 3 <= -(s32)sBellSwing * 2)
        {
            tGood++;
            sBellSwing += 2;
            PlaySE(SE_M_HEAL_BELL);
        }
        else
        {
            PlaySE(SE_FAILURE);
            if (tGood > 0)
                tGood--;
            sBellSwing = max(10, sBellSwing - 2);
        }
        if (tGood < 5)
            return;
        gSpecialVar_Result = TRUE;
    }
    else
    {
        return;
    }
    DestroyTask(taskId);
    ScriptContext_Enable();
}

// special, then waitstate
void StartBellGame(void)
{
    sBellSwing = 10;
    CreateTask(Task_BellGame, 80);
}

#undef tGood
#undef tWait

// ---- the window of HQ turns into somebody else's screen

#define TAG_WALL_SCREEN 0x534F

static const u32 sWallScreen_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/wall_screen.png", ".4bpp");
static const u16 sWallScreen_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/wall_screen.pal", ".gbapal");
static const struct OamData sOam_WallBig = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 2};
static const struct OamData sOam_WallSmall = {.shape = SPRITE_SHAPE(32x64), .size = SPRITE_SIZE(32x64), .priority = 2};

static void SpriteCB_WallScreen(struct Sprite *sprite)
{
}

// data[0]: 0 only static, 1 he appears, 2 he goes; data[1]: frames
static void Task_WallScreen(u8 taskId)
{
    static const u8 sNoise[] = {1, 2, 3, 4, 10, 2};
    s16 *data = gTasks[taskId].data;
    u32 slot = IndexOfSpritePaletteTag(TAG_WALL_SCREEN), t = ++data[1];
    u16 *pal, *pal2;

    if (slot == 0xFF)
    {
        DestroyTask(taskId);
        return;
    }
    if (t % 3 != 0)
        return;
    pal = &gPlttBufferFaded[OBJ_PLTT_ID(slot)];
    pal2 = &gPlttBufferUnfaded[OBJ_PLTT_ID(slot)];
    for (u32 i = 0; i < ARRAY_COUNT(sNoise); i++)
        pal[sNoise[i]] = pal2[sNoise[i]] = sWallScreen_Pal[sNoise[(i + t / 3) % 5]];
    for (u32 i = 5; i < 10; i++)
    {
        bool32 there = data[0] == 1 ? (t >= 60 || Random() % 60 < t) && Random() % 90 != 0 : data[0] == 2 && Random() % 50 > t;

        pal[i] = pal2[i] = there ? sWallScreen_Pal[i] : sWallScreen_Pal[sNoise[(t / 3 + i) % 5]];
    }
}

// special: VAR_0x8004 = 0 static on the window, 1 the man appears, 2 he goes, 3 the window is a window again
void SetWallScreen(void)
{
    u32 mode = gSpecialVar_0x8004, palette, i;
    s32 x, y;

    if (mode == 0)
    {
        if (!LoadGfx(sWallScreen_Gfx, sizeof(sWallScreen_Gfx), TAG_WALL_SCREEN) || (palette = LoadPal(sWallScreen_Pal, TAG_WALL_SCREEN)) == 0xFF)
            return;
        if (gMapHeader.mapLayoutId == LAYOUT_STILL_CONTROL)
            GetMapSpot(56, 16, &x, &y, 0);
        else
            GetMapSpot(136, 10, &x, &y, 0);
        for (i = 0; i < 3; i++)
        {
            struct Sprite *sprite = CreateAmbientSprite(i == 2 ? &sOam_WallSmall : &sOam_WallBig, TAG_WALL_SCREEN, palette, SpriteCB_WallScreen, x + (i == 2 ? 144 : 32 + i * 64), y + 32, 220);

            if (sprite != NULL)
                sprite->oam.tileNum += i * 64;
        }
        i = CreateTask(Task_WallScreen, 82);
        return;
    }
    i = FindTaskIdByFunc(Task_WallScreen);
    if (mode < 3)
    {
        if (i != TASK_NONE)
        {
            gTasks[i].data[0] = mode;
            gTasks[i].data[1] = 0;
        }
        return;
    }
    if (i != TASK_NONE)
        DestroyTask(i);
    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_WallScreen)
            DestroySprite(&gSprites[i]);
    FreeSpriteTilesByTag(TAG_WALL_SCREEN);
    FreeSpritePaletteByTag(TAG_WALL_SCREEN);
}

// ---- paper lanterns in the Dragon Gym

#define TAG_LANTERN 0x5351

static const u32 sPaperLantern_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/paper_lantern.png", ".4bpp");
static const u16 sPaperLantern_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/paper_lantern.pal", ".gbapal");
static const struct OamData sOam_Lantern = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};

// data[0]: frames, data[1]: phase, data[2]: frames per pixel
static void SpriteCB_PaperLantern(struct Sprite *sprite)
{
    if (++sprite->data[0] % sprite->data[2] == 0)
        sprite->y--;
    sprite->x2 = Sin((sprite->data[0] + sprite->data[1]) & 0xFF, 5);
    sprite->invisible = ArePlayerFieldControlsLocked() && ScreenY(sprite) > 100;
    if (ScreenY(sprite) < -12 || ScreenY(sprite) > DISPLAY_HEIGHT + 60 || ScreenX(sprite) < -40 || ScreenX(sprite) > DISPLAY_WIDTH + 40)
        DestroySprite(sprite);
}

static void UpdatePaperLanterns(void)
{
    u32 palette;
    struct Sprite *sprite;

    if (sAmbientClock % 80 != 7 || CountSprites(SpriteCB_PaperLantern) >= 4 || !HasRoom(2, 0) || !LoadGfx(sPaperLantern_Gfx, sizeof(sPaperLantern_Gfx), TAG_LANTERN))
        return;
    palette = LoadPal(sPaperLantern_Pal, TAG_LANTERN);
    if (palette == 0xFF)
        return;
    sprite = CreateAmbientSprite(&sOam_Lantern, TAG_LANTERN, palette, SpriteCB_PaperLantern, Random() % DISPLAY_WIDTH, DISPLAY_HEIGHT + 12, 1);
    if (sprite != NULL)
    {
        sprite->data[1] = Random() & 0xFF;
        sprite->data[2] = 2 + Random() % 2;
    }
}

static void UpdateSummitland(void)
{
    sAmbientClockLong++;
    if (gMapHeader.mapLayoutId == LAYOUT_SUMMIT_ROAD)
        UpdateRollingStones();
    else if (gMapHeader.mapLayoutId == LAYOUT_CROWN_GYM)
        UpdatePaperLanterns();
    else
    {
        UpdateBell();
        UpdateLeaves();
    }
}

// ---- Stillworld: searchlights over the yard, and a machine that drinks the light

#define TAG_SEARCHLIGHT 0x5354
#define TAG_DRONE       0x5355
#define TAG_CORE        0x5356 // tiles and the palette of everything that glows here
#define TAG_MOTE        0x5357
#define TAG_LIGHT_PAL   (TAG_SEARCHLIGHT | BLEND_IMMUNE_FLAG)

static const u32 sSearchlight_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/searchlight.png", ".4bpp");
static const u16 sSearchlight_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/searchlight.pal", ".gbapal");
static const u32 sDrone_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/drone.png", ".4bpp");
static const u16 sDrone_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/drone.pal", ".gbapal");
static const u32 sCore_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/collector_core.png", ".4bpp");
static const u16 sCore_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/collector_core.pal", ".gbapal");
static const u32 sMote_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/light_mote.png", ".4bpp", "-mwidth 1 -mheight 1");

#include "data/stillworld.h"

#define COLLECTOR_X 488
#define COLLECTOR_Y 312

extern const u8 Still_EventScript_Seen[];
static EWRAM_DATA u32 sStillClock = 0;

// Where on the map is searchlight i now?
static void GetSearchlight(u32 i, s32 *x, s32 *y)
{
    u32 t = VarGet(VAR_STILL_SEEN) >= 3 ? sStillClock / 2 : sStillClock; // half of the power is gone
    u32 angle = (t * 256 / sSearchlights[i].period + sSearchlights[i].phase) & 0xFF;

    *x = sSearchlights[i].x + Sin(angle, sSearchlights[i].width);
    *y = sSearchlights[i].y + Sin((angle * 3) & 0xFF, sSearchlights[i].bob);
}

static void SpriteCB_Searchlight(struct Sprite *sprite)
{
    s32 x, y;

    GetSearchlight(sprite->data[0], &x, &y);
    if (FlagGet(FLAG_STILL_POWER) || !GetMapSpot(x, y, &x, &y, 60))
    {
        DestroySprite(sprite);
        return;
    }
    sprite->x = x - gSpriteCoordOffsetX;
    sprite->y = y - gSpriteCoordOffsetY - (sprite->data[1] ? 46 + ((sStillClock / 16) & 1) : 0);
}

static void SpriteCB_Core(struct Sprite *sprite)
{
    sprite->oam.tileNum = sprite->sBase + (sAmbientClock / 6) % 4 * 16;
    if (ScreenX(sprite) < -60 || ScreenX(sprite) > DISPLAY_WIDTH + 60 || ScreenY(sprite) < -60 || ScreenY(sprite) > DISPLAY_HEIGHT + 60)
        DestroySprite(sprite);
}

// Runs round the ring. data[0]: angle
static void SpriteCB_RingLight(struct Sprite *sprite)
{
    sprite->data[0] += 1 + (sAmbientClock & 1);
    sprite->x2 = Cos(sprite->data[0] & 0xFF, 41);
    sprite->y2 = Sin(sprite->data[0] & 0xFF, 41);
    if (ScreenX(sprite) < -100 || ScreenX(sprite) > DISPLAY_WIDTH + 100 || ScreenY(sprite) < -100 || ScreenY(sprite) > DISPLAY_HEIGHT + 100)
        DestroySprite(sprite);
}

// From a crystal into the machine, slowly at first. data[0]: frames, data[1], data[2]: where it began, seen from the machine
static void SpriteCB_Mote(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0], left = 256 * 256 - t * t * 2;

    if (left <= 0)
    {
        DestroySprite(sprite);
        return;
    }
    left /= 256;
    sprite->x2 = sprite->data[1] * left / 256;
    sprite->y2 = sprite->data[2] * left / 256 + Sin((t * 3) & 0xFF, 4) * left / 256;
    sprite->oam.tileNum = sprite->sBase + ((t / 5) & 1);
    sprite->invisible = ArePlayerFieldControlsLocked() && ScreenY(sprite) > 104;
}

static void UpdateStillworld(void)
{
    static const struct OamData sOamLight = {.objMode = ST_OAM_OBJ_BLEND, .shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 2};
    static const struct OamData sOam16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
    static const struct OamData sOam32 = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};
    static const struct OamData sOam8 = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};
    struct Sprite *player = &gSprites[gPlayerAvatar.spriteId], *sprite;
    bool32 locked = ArePlayerFieldControlsLocked();
    u32 i, k, palette, palette2;
    s32 x, y;

    if (!locked)
        sStillClock++;
    if (!FlagGet(FLAG_STILL_POWER))
    {
        for (i = 0; i < ARRAY_COUNT(sSearchlights); i++)
        {
            bool32 shown = FALSE;

            GetSearchlight(i, &x, &y);
            if (!GetMapSpot(x, y, &x, &y, 40))
                continue;
            if (!locked)
            {
                s32 dx = x - (player->x + player->x2 + gSpriteCoordOffsetX), dy = y - (player->y + player->y2 + gSpriteCoordOffsetY + 2);

                if (dx * dx + dy * dy < 22 * 22)
                {
                    ScriptContext_SetupScript(Still_EventScript_Seen);
                    return;
                }
            }
            for (k = 0; k < MAX_SPRITES; k++)
                shown |= gSprites[k].inUse && gSprites[k].callback == SpriteCB_Searchlight && gSprites[k].data[0] == i;
            if (shown || !HasRoom(3, 0) || !LoadGfx(sSearchlight_Gfx, sizeof(sSearchlight_Gfx), TAG_SEARCHLIGHT) || !LoadGfx(sDrone_Gfx, sizeof(sDrone_Gfx), TAG_DRONE))
                continue;
            palette = LoadPal(sSearchlight_Pal, TAG_LIGHT_PAL);
            palette2 = LoadPal(sDrone_Pal, TAG_DRONE);
            if (palette == 0xFF || palette2 == 0xFF)
                continue;
            sprite = CreateAmbientSprite(&sOamLight, TAG_SEARCHLIGHT, palette, SpriteCB_Searchlight, x, y, 200);
            if (sprite != NULL)
                sprite->data[0] = i;
            sprite = CreateAmbientSprite(&sOam16, TAG_DRONE, palette2, SpriteCB_Searchlight, x, y - 46, 1);
            if (sprite != NULL)
            {
                sprite->data[0] = i;
                sprite->data[1] = TRUE;
            }
        }
    }
    if (VarGet(VAR_CROWN_STATE) >= 15) // the machine has given it back
        return;
    if (sAmbientClock % 8 != 5 || !GetMapSpot(COLLECTOR_X, COLLECTOR_Y, &x, &y, 50) || !LoadGfx(sCore_Gfx, sizeof(sCore_Gfx), TAG_CORE) || !LoadGfx(sMote_Gfx, sizeof(sMote_Gfx), TAG_MOTE))
        return;
    palette = LoadPal(sCore_Pal, TAG_CORE);
    if (palette == 0xFF || !HasRoom(8, 0))
        return;
    if (CountSprites(SpriteCB_Core) == 0)
        CreateAmbientSprite(&sOam32, TAG_CORE, palette, SpriteCB_Core, x, y, 3);
    if (CountSprites(SpriteCB_RingLight) == 0)
    {
        for (i = 0; i < 6; i++)
        {
            sprite = CreateAmbientSprite(&sOam8, TAG_MOTE, palette, SpriteCB_RingLight, x, y, 2);
            if (sprite != NULL)
                sprite->data[0] = i * 43;
        }
    }
    if (sAmbientClock % 16 == 5 && CountSprites(SpriteCB_Mote) < 9)
    {
        i = Random() % ARRAY_COUNT(sCrystals);
        sprite = CreateAmbientSprite(&sOam8, TAG_MOTE, palette, SpriteCB_Mote, x, y, 4);
        if (sprite != NULL)
        {
            sprite->data[1] = sCrystals[i][0] - COLLECTOR_X;
            sprite->data[2] = sCrystals[i][1] - COLLECTOR_Y;
            sprite->x2 = sprite->data[1];
            sprite->y2 = sprite->data[2];
        }
    }
}

// ---- Victory Road: it is dark, and the torch burns down with every step. The square of the LEAGUE: the great flame

#define TAG_TORCH_FLAME 0x5358
#define TAG_GREAT_FLAME 0x5359
#define TAG_FIREWORK    0x535A
#define TORCH_FULL      44

static const u32 sTorchFlame_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/torch_flame.png", ".4bpp");
static const u32 sGreatFlame_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/great_flame.png", ".4bpp");
static const u16 sTorchFlame_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/torch_flame.pal", ".gbapal");
static const u32 sFirework_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/firework.png", ".4bpp", "-mwidth 1 -mheight 1");
static const u16 sFirework_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/firework.pal", ".gbapal");

#include "data/torch.h"

static EWRAM_DATA u16 sTorchSpot = 0; // the last square the player stood on

static u32 GetTorchLight(void)
{
    u32 left = VarGet(VAR_TORCH);

    return left == 0 ? 7 : left <= 6 ? 6 : left <= 12 ? 5 : left <= 20 ? 4 : left <= 28 ? 3 : left <= 36 ? 2 : 1;
}

// callnative, when the map is entered
void Torch_Enter(void)
{
    sTorchSpot = 0xFFFF;
    SetFlashLevel(GetTorchLight());
}

// callnative
void Torch_Fill(void)
{
    VarSet(VAR_TORCH, TORCH_FULL);
}

// callnative. VAR_RESULT: how many bowls burn
void Torch_CountBowls(void)
{
    gSpecialVar_Result = 0;
    for (u32 i = 0; i < ARRAY_COUNT(sBowls); i++)
        gSpecialVar_Result += FlagGet(FLAG_VICTORY_BOWL_1 + i) != 0;
}

// callnative: the bowls that burn get their fire on the map
void Torch_DrawBowls(void)
{
    for (u32 i = 0; i < ARRAY_COUNT(sBowls); i++)
    {
        u16 *block = &gBackupMapLayout.map[(sBowls[i][1] + MAP_OFFSET) * gBackupMapLayout.width + sBowls[i][0] + MAP_OFFSET];

        if (!FlagGet(FLAG_VICTORY_BOWL_1 + i))
            continue;
        block[0] = BOWL_BURNS;
        block[-gBackupMapLayout.width] = BOWL_BURNS_TOP;
    }
}

// data[0]: 0 on a bowl, 1 in the player's hand
static void SpriteCB_TorchFlame(struct Sprite *sprite)
{
    sprite->oam.tileNum = sprite->sBase + ((sAmbientClock / 7 + sprite->data[1]) & 3) * 4;
    if (sprite->data[0])
    {
        struct Sprite *player = &gSprites[gPlayerAvatar.spriteId];
        u32 facing = GetPlayerFacingDirection();

        sprite->x = player->x + player->x2 + (facing == DIR_WEST ? -7 : facing == DIR_NORTH ? 9 : facing == DIR_EAST ? 7 : -9);
        sprite->y = player->y + player->y2 - 7;
        sprite->subpriority = facing == DIR_NORTH ? player->subpriority + 1 : 0;
        sprite->invisible = VarGet(VAR_TORCH) == 0 || (VarGet(VAR_TORCH) <= 6 && sAmbientClock % 16 < 5) || player->invisible;
    }
    else if (ScreenX(sprite) < -24 || ScreenX(sprite) > DISPLAY_WIDTH + 24 || ScreenY(sprite) < -24 || ScreenY(sprite) > DISPLAY_HEIGHT + 24)
    {
        DestroySprite(sprite);
    }
}

static void UpdateTorch(void)
{
    static const struct OamData sOam16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 2};
    u32 i, k, palette, spot = gSaveBlock1Ptr->pos.x | gSaveBlock1Ptr->pos.y << 8, left = VarGet(VAR_TORCH);
    struct Sprite *sprite;
    s32 x, y;

    if (spot != sTorchSpot)
    {
        if (sTorchSpot != 0xFFFF && left != 0)
        {
            VarSet(VAR_TORCH, left - 1);
            if (left == 7)
                PlaySE(SE_M_EMBER);
            if (left == 1)
                PlaySE(SE_M_SAND_ATTACK);
        }
        sTorchSpot = spot;
    }
    if (GetFlashLevel() != GetTorchLight())
    {
        SetFlashLevel(GetTorchLight());
        CpuFill32(0, gScanlineEffectRegBuffers, sizeof(gScanlineEffectRegBuffers)); // the edge of the bigger circle
        WriteFlashScanlineEffectBuffer(GetTorchLight());
    }
    if (sAmbientClock % 8 != 3 || !LoadGfx(sTorchFlame_Gfx, sizeof(sTorchFlame_Gfx), TAG_TORCH_FLAME) || !HasRoom(3, 0))
        return;
    palette = LoadPal(sTorchFlame_Pal, TAG_TORCH_FLAME);
    if (palette == 0xFF)
        return;
    for (i = 0; i <= ARRAY_COUNT(sBowls) + 1; i++) // the bowls, the eternal flame, the torch
    {
        bool32 shown = FALSE, hand = i == ARRAY_COUNT(sBowls) + 1;

        if (i < ARRAY_COUNT(sBowls) && !FlagGet(FLAG_VICTORY_BOWL_1 + i))
            continue;
        for (k = 0; k < MAX_SPRITES; k++)
            shown |= gSprites[k].inUse && gSprites[k].callback == SpriteCB_TorchFlame && gSprites[k].data[2] == i;
        if (shown)
            continue;
        if (hand)
            GetMapSpot(0, 0, &x, &y, 0);
        else if (!GetMapSpot((i < ARRAY_COUNT(sBowls) ? sBowls[i][0] : ETERNAL_FLAME_X) * 16 + 8, (i < ARRAY_COUNT(sBowls) ? sBowls[i][1] : ETERNAL_FLAME_Y) * 16 - 19, &x, &y, 20))
            continue;
        sprite = CreateAmbientSprite(&sOam16, TAG_TORCH_FLAME, palette, SpriteCB_TorchFlame, x, y, 1);
        if (sprite == NULL)
            return;
        sprite->data[0] = hand;
        sprite->data[1] = i;
        sprite->data[2] = i;
        if (hand)
            sprite->coordOffsetEnabled = gSprites[gPlayerAvatar.spriteId].coordOffsetEnabled;
    }
}

#define GREAT_BOWL_X 392
#define GREAT_BOWL_Y 390

static void SpriteCB_GreatFlame(struct Sprite *sprite)
{
    sprite->oam.tileNum = sprite->sBase + (sAmbientClock / 6 & 3) * 64;
    if (ScreenX(sprite) < -60 || ScreenX(sprite) > DISPLAY_WIDTH + 60 || ScreenY(sprite) < -60 || ScreenY(sprite) > DISPLAY_HEIGHT + 60)
        DestroySprite(sprite);
}

// data[0]: frames, data[1]: which way, data[2]: how fast
static void SpriteCB_Firework(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0], far = sprite->data[2] * (64 - (64 - min(t, 64)) * (64 - min(t, 64)) / 64) / 32;

    sprite->x2 = Cos(sprite->data[1], far);
    sprite->y2 = Sin(sprite->data[1], far) + t * t / 160;
    sprite->invisible = (t > 34 && t % 4 < 2) || (ArePlayerFieldControlsLocked() && ScreenY(sprite) > 100);
    if (t > 54)
        DestroySprite(sprite);
}

static void UpdateLeagueSquare(void)
{
    static const struct OamData sOam64 = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
    static const struct OamData sOam8 = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 0};
    struct Sprite *sprite;
    u32 palette, i, colour;
    s32 x, y;

    LoadPal(sTorchFlame_Pal, TAG_TORCH_FLAME); // before the crowd takes all the colours
    LoadPal(sFirework_Pal, TAG_FIREWORK);
    UpdateLeaves();
    if (VarGet(VAR_LEAGUE_STATE) < 2)
        return;
    if (sAmbientClock % 8 == 3 && CountSprites(SpriteCB_GreatFlame) == 0 && GetMapSpot(GREAT_BOWL_X, GREAT_BOWL_Y, &x, &y, 40) && LoadGfx(sGreatFlame_Gfx, sizeof(sGreatFlame_Gfx), TAG_GREAT_FLAME))
    {
        palette = LoadPal(sTorchFlame_Pal, TAG_TORCH_FLAME);
        if (palette != 0xFF)
            CreateAmbientSprite(&sOam64, TAG_GREAT_FLAME, palette, SpriteCB_GreatFlame, x, y, 2);
    }
    if (sAmbientClock % 96 == 40 && HasRoom(12, 0) && LoadGfx(sFirework_Gfx, sizeof(sFirework_Gfx), TAG_FIREWORK))
    {
        palette = LoadPal(sFirework_Pal, TAG_FIREWORK);
        if (palette == 0xFF)
            return;
        x = 30 + Random() % (DISPLAY_WIDTH - 60);
        y = 16 + Random() % 30;
        colour = Random() % 3;
        for (i = 0; i < 12; i++)
        {
            sprite = CreateAmbientSprite(&sOam8, TAG_FIREWORK, palette, SpriteCB_Firework, x, y, 0);
            if (sprite == NULL)
                return;
            sprite->oam.tileNum += (colour + i % 2) % 3;
            sprite->data[1] = i * 256 / 12;
            sprite->data[2] = i % 2 ? 15 : 9;
        }
    }
}

// ---- the palace of the LEAGUE: candles in the library, two lights that wander over the stage

static void SpriteCB_StageLight(struct Sprite *sprite)
{
    u32 t = sAmbientClock + sprite->data[0] * 160;

    sprite->x2 = Sin((t * 2 / 3) & 0xFF, 74);
    sprite->y2 = Sin((t + 40) & 0xFF, 26);
}

static void UpdatePalace(void)
{
    static const u8 sCandles[][2] = {{5, 5}, {11, 5}, {5, 14}, {11, 14}};
    static const struct OamData sOam16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
    static const struct OamData sOamLight = {.objMode = ST_OAM_OBJ_BLEND, .shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 2};
    struct Sprite *sprite;
    u32 i, k, palette;
    s32 x, y;

    if (sAmbientClock % 8 != 3)
        return;
    if (gMapHeader.mapLayoutId == LAYOUT_PALACE_STAGE)
    {
        if (CountSprites(SpriteCB_StageLight) != 0 || !HasRoom(2, 0) || !LoadGfx(sSearchlight_Gfx, sizeof(sSearchlight_Gfx), TAG_SEARCHLIGHT))
            return;
        palette = LoadPal(sSearchlight_Pal, TAG_LIGHT_PAL);
        GetMapSpot(136, 160, &x, &y, 0);
        for (i = 0; i < 2 && palette != 0xFF; i++)
        {
            sprite = CreateAmbientSprite(&sOamLight, TAG_SEARCHLIGHT, palette, SpriteCB_StageLight, x, y, 200);
            if (sprite != NULL)
                sprite->data[0] = i;
        }
        return;
    }
    if (!LoadGfx(sTorchFlame_Gfx, sizeof(sTorchFlame_Gfx), TAG_TORCH_FLAME) || (palette = LoadPal(sTorchFlame_Pal, TAG_TORCH_FLAME)) == 0xFF)
        return;
    for (i = 0; i < ARRAY_COUNT(sCandles); i++)
    {
        bool32 shown = FALSE;

        for (k = 0; k < MAX_SPRITES; k++)
            shown |= gSprites[k].inUse && gSprites[k].callback == SpriteCB_TorchFlame && gSprites[k].data[2] == i;
        if (shown || !HasRoom(1, 0) || !GetMapSpot(sCandles[i][0] * 16 + 8, sCandles[i][1] * 16 - 16, &x, &y, 16))
            continue;
        sprite = CreateAmbientSprite(&sOam16, TAG_TORCH_FLAME, palette, SpriteCB_TorchFlame, x, y, 1);
        if (sprite != NULL)
        {
            sprite->data[1] = i;
            sprite->data[2] = i;
        }
    }
}

static void UpdateHighlands(void)
{
    u32 palette = LoadPal(sTurbine_Pal, TAG_BLADE);

    sAmbientClockLong++;
    if (++sWindClock >= CALM_TIME + GUST_TIME)
        sWindClock = 0;
    if (sWindClock == CALM_TIME && !ArePlayerFieldControlsLocked() && gMapHeader.mapLayoutId == LAYOUT_WINDWARD)
        PlaySE(SE_M_GUST);
    if (palette == 0xFF)
        return;
    if (gMapHeader.mapLayoutId == LAYOUT_AERIE_GYM)
    {
        UpdateSkyGym(palette);
        return;
    }
    if (gMapHeader.mapLayoutId == LAYOUT_WINDWARD)
        UpdateRotors(palette);
    else if (sAmbientClock % 8 == 3 && gMapHeader.mapLayoutId == LAYOUT_AERIE)
        UpdateKites(palette);
    if (sAmbientClock % (IsGusting() ? 7 : 71) == 3 && CountSprites(SpriteCB_Streak) < 7 && HasRoom(3, 0) && LoadGfx(sStreak_Gfx, sizeof(sStreak_Gfx), TAG_STREAK))
    {
        struct Sprite *sprite = CreateAmbientSprite(&sOam_Streak, TAG_STREAK, palette, SpriteCB_Streak, -20, Random() % DISPLAY_HEIGHT, 1);

        if (sprite != NULL)
            sprite->data[0] = IsGusting() ? 7 + Random() % 3 : 3;
    }
    TryShovePlayer();
}

void UpdateMapAmbience(void)
{
    u32 section = gMapHeader.regionMapSectionId;

    if (gPaletteFade.active || !gSprites[gPlayerAvatar.spriteId].inUse)
        return;
    if (section != sAmbientSection || sFallingTimer == 0 || sSaucerTimer == 0)
    {
        // Something to see soon after arriving
        sAmbientSection = section;
        sFallingTimer = 150 + Random() % 120;
        sSaucerTimer = 480 + Random() % 300;
        sSkyBirdTimer = 120 + Random() % 120;
        sGroundBirdTimer = 0;
    }
    sAmbientClock++;
    if (sAmbientClock % 16 == 5)
        UpdateQuestSigns();
    if (sAmbientClock % 8 == 3 && gMapHeader.mapLayoutId == LAYOUT_CORRUPTED_WORLD)
        Rift_KeepOpen(11, 60, 0);
    if (sAmbientClock % 8 == 3 && gMapHeader.mapLayoutId == LAYOUT_NEBULANE_BASE_HQ && VarGet(VAR_CROWN_STATE) >= 5)
        Rift_KeepOpen(21, 4, 8);
    if (gMapHeader.mapLayoutId == LAYOUT_SILVER_LAKE)
        UpdateLakeVillage();
    if (sAmbientClock % 16 == 1 && gMapHeader.mapLayoutId == LAYOUT_STILL_HOUSE && VarGet(VAR_CROWN_STATE) < 12)
        Luminex_KeepField(1);
    if (InMirrorWorld())
        UpdateMirror();
    if (InFrostland())
        UpdateFrostland();
    else if (gMapHeader.mapLayoutId == LAYOUT_PALACE_BOOKS || gMapHeader.mapLayoutId == LAYOUT_PALACE_STAGE)
        UpdatePalace();
    else if (gMapHeader.mapLayoutId == LAYOUT_CHAMPION_HALLS)
        UpdateTorch();
    else if (gMapHeader.mapLayoutId == LAYOUT_LEAGUE_SQUARE)
        UpdateLeagueSquare();
    else if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)
        UpdateStillworld();
    else if (InSummitland())
        UpdateSummitland();
    else if (InHighlands())
        UpdateHighlands();
    if (sAmbientClock % 16 == 9)
        UpdateJetPads();
    if (gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_ISLES)
    {
        sAmbientClockLong++;
        UpdateStorm();
    }
    else
    {
        sStormBreaking = 0;
    }
    if (sAmbientClock % 16 == 5)
        UpdateQuestSigns();
    if (gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_ISLES)
    {
        sAmbientClockLong++;
        UpdateStorm();
    }
    else
    {
        sStormBreaking = 0;
    }

    if (gMapHeader.mapType == MAP_TYPE_INDOOR)
        return;
    switch (section)
    {
    case MAPSEC_GALAXY_ROUTE:
    case MAPSEC_NEBULANE_BASE:
    case MAPSEC_CORRUPTED_WORLD:
        UpdateSpace();
        return;
    case MAPSEC_VICTORY_ROAD:
        return;
    case MAPSEC_STILLWORLD: // nothing flies here until the planet turns again
        if (VarGet(VAR_CROWN_STATE) < 15)
            return;
        break;
    case MAPSEC_THALASSA:
        if (gMapHeader.mapLayoutId == LAYOUT_THALASSA)
            UpdateWater();
        return;
    case MAPSEC_NEON_CITY:
        UpdateSpace();
        if (gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_NEON_CITY) && gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_NEON_CITY))
            UpdateTraffic(); // never across the landing platform
        return;
    }
    if (gMapHeader.mapLayoutId == LAYOUT_EVERMERE_RIFT_POCKET)
        UpdateSpace();
    if (!MapHasNaturalLight(gMapHeader.mapType))
        return;
    if (sAmbientClock % 8 == 0)
        UpdateStreetLights();
    if (section == MAPSEC_OLDALE_TOWN)
        UpdateLeaves();
    if (section == MAPSEC_EMBERLINE)
        UpdateEmbers();
    if (gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_DRESCO_CITY) && gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_DRESCO_CITY))
        UpdateStreetTraffic();
    if (gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_MERIDIAN) && gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_MERIDIAN))
        UpdateTrams();
    switch (GetCurrentWeather())
    {
    case WEATHER_FOG_HORIZONTAL:
    case WEATHER_RAIN:
    case WEATHER_RAIN_THUNDERSTORM:
    case WEATHER_DOWNPOUR:
    case WEATHER_SANDSTORM:
    case WEATHER_VOLCANIC_ASH:
        return; // Birds sit this out
    }
    UpdateBirds();
}
