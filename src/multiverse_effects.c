#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "multiverse_effects.h"
#include "palette.h"
#include "pokemon.h"
#include "random.h"
#include "script.h"
#include "sprite.h"
#include "trig.h"
#include "constants/event_objects.h"
#include "constants/rgb.h"
#include "constants/species.h"

// The Multiverse starters and Omnexion leave something behind when they walk with the player, and their colours move
// in battle. The marks use the palette of the follower itself, so they are free and match shinies.

#define TAG_TRAIL_GROUND 0x2E40
#define TAG_TRAIL_AIR    0x2E41

#define GROUND_FRAMES 6
#define GROUND_FRAME_TIME 9
#define GROUND_FRAME_TILES 4
#define AIR_FRAMES 4
#define AIR_FRAME_TIME 9

enum TrailElement
{
    TRAIL_FIRE,
    TRAIL_WATER,
    TRAIL_GRASS,
    TRAIL_STAR,
    TRAIL_COUNT,
    TRAIL_NONE = TRAIL_COUNT,
};

static const u32 sFireGround_Gfx[] = INCGFX_U32("graphics/field_effects/pics/multiverse/fire_ground.png", ".4bpp");
static const u32 sFireAir_Gfx[] = INCGFX_U32("graphics/field_effects/pics/multiverse/fire_air.png", ".4bpp");
static const u32 sWaterGround_Gfx[] = INCGFX_U32("graphics/field_effects/pics/multiverse/water_ground.png", ".4bpp");
static const u32 sWaterAir_Gfx[] = INCGFX_U32("graphics/field_effects/pics/multiverse/water_air.png", ".4bpp");
static const u32 sGrassGround_Gfx[] = INCGFX_U32("graphics/field_effects/pics/multiverse/grass_ground.png", ".4bpp");
static const u32 sGrassAir_Gfx[] = INCGFX_U32("graphics/field_effects/pics/multiverse/grass_air.png", ".4bpp");
static const u32 sStarGround_Gfx[] = INCGFX_U32("graphics/field_effects/pics/multiverse/star_ground.png", ".4bpp");
static const u32 sStarAir_Gfx[] = INCGFX_U32("graphics/field_effects/pics/multiverse/star_air.png", ".4bpp");

static const u32 *const sTrailGfx[TRAIL_COUNT][2] =
{
    [TRAIL_FIRE]  = {sFireGround_Gfx, sFireAir_Gfx},
    [TRAIL_WATER] = {sWaterGround_Gfx, sWaterAir_Gfx},
    [TRAIL_GRASS] = {sGrassGround_Gfx, sGrassAir_Gfx},
    [TRAIL_STAR]  = {sStarGround_Gfx, sStarAir_Gfx},
};

static const struct OamData sOam_TrailGround = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 2};
static const struct OamData sOam_TrailAir = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 2};

#define sTime     data[0]
#define sBaseTile data[1]
#define sElement  data[2]
#define sSeed     data[3]
#define sSpecies  data[4]

static EWRAM_DATA u8 sLoadedTrail = 0; // element + 1
static EWRAM_DATA u8 sTrailTimer = 0;
static EWRAM_DATA struct Coords16 sTrailCoords = {0};

static u32 GetTrailElement(u32 species)
{
    switch (species)
    {
    case SPECIES_CINDRITE:
    case SPECIES_CINDEROID:
    case SPECIES_OBSIDINOVA:
        return TRAIL_FIRE;
    case SPECIES_DEWLUNE:
    case SPECIES_TIDALUNE:
    case SPECIES_ABYSLUNE:
        return TRAIL_WATER;
    case SPECIES_ASTROBUD:
    case SPECIES_FLORASTRA:
    case SPECIES_VERDASTRA:
        return TRAIL_GRASS;
    case SPECIES_NEXSPARK:
    case SPECIES_LUMINEX:
    case SPECIES_OMNEXION:
        return TRAIL_STAR;
    default:
        return TRAIL_NONE;
    }
}

// The colours belong to the follower. When it is gone, so are they.
static bool32 FollowTrailOwner(struct Sprite *sprite)
{
    struct ObjectEvent *follower = GetFollowerObject();

    if (follower == NULL || follower->invisible || OW_SPECIES(follower) != (u16)sprite->sSpecies)
    {
        DestroySprite(sprite);
        return FALSE;
    }
    sprite->oam.paletteNum = gSprites[follower->spriteId].oam.paletteNum;
    return TRUE;
}

static void SpriteCB_TrailGround(struct Sprite *sprite)
{
    if (!FollowTrailOwner(sprite))
        return;
    if (++sprite->sTime >= GROUND_FRAMES * GROUND_FRAME_TIME)
        DestroySprite(sprite);
    else
        sprite->oam.tileNum = sprite->sBaseTile + sprite->sTime / GROUND_FRAME_TIME * GROUND_FRAME_TILES;
}

static void SpriteCB_TrailAir(struct Sprite *sprite)
{
    u32 frame;

    if (!FollowTrailOwner(sprite))
        return;
    if (++sprite->sTime >= AIR_FRAMES * AIR_FRAME_TIME)
    {
        DestroySprite(sprite);
        return;
    }
    frame = sprite->sTime / AIR_FRAME_TIME;
    sprite->x2 = gSineTable[(sprite->sSeed + sprite->sTime * 6) & 0xFF] / 80;
    switch (sprite->sElement)
    {
    case TRAIL_FIRE: // Embers rise
        sprite->y2 = -sprite->sTime / 2;
        break;
    case TRAIL_WATER: // Drops float up, slow down and pop
        sprite->y2 = -sprite->sTime / 4;
        break;
    case TRAIL_GRASS: // Leaves twirl to the ground
        sprite->y2 = sprite->sTime / 3;
        frame = (sprite->sTime / 6) % AIR_FRAMES;
        break;
    case TRAIL_STAR: // Stars hang in the air and flare
        sprite->y2 = -sprite->sTime / 6;
        break;
    }
    sprite->oam.tileNum = sprite->sBaseTile + frame;
}

static bool32 LoadTrail(u32 element)
{
    if (sLoadedTrail != element + 1)
    {
        FreeSpriteTilesByTag(TAG_TRAIL_GROUND);
        FreeSpriteTilesByTag(TAG_TRAIL_AIR);
        sLoadedTrail = element + 1;
    }
    if (GetSpriteTileStartByTag(TAG_TRAIL_GROUND) == TAG_NONE)
    {
        struct SpriteSheet sheet = {sTrailGfx[element][0], GROUND_FRAMES * GROUND_FRAME_TILES * TILE_SIZE_4BPP, TAG_TRAIL_GROUND};
        LoadSpriteSheet(&sheet);
    }
    if (GetSpriteTileStartByTag(TAG_TRAIL_AIR) == TAG_NONE)
    {
        struct SpriteSheet sheet = {sTrailGfx[element][1], AIR_FRAMES * TILE_SIZE_4BPP, TAG_TRAIL_AIR};
        LoadSpriteSheet(&sheet);
    }
    return GetSpriteTileStartByTag(TAG_TRAIL_GROUND) != TAG_NONE && GetSpriteTileStartByTag(TAG_TRAIL_AIR) != TAG_NONE;
}

static void CreateTrailSprite(struct ObjectEvent *follower, u32 element, bool32 ground, s32 x, s32 y)
{
    struct Sprite *owner = &gSprites[follower->spriteId];
    struct SpriteTemplate template = gDummySpriteTemplate;
    struct Sprite *sprite;
    u32 id;

    template.tileTag = ground ? TAG_TRAIL_GROUND : TAG_TRAIL_AIR;
    template.oam = ground ? &sOam_TrailGround : &sOam_TrailAir;
    template.callback = ground ? SpriteCB_TrailGround : SpriteCB_TrailAir;
    id = CreateSprite(&template, x, y, ground ? 254 : max(owner->subpriority, 2) + ((Random() & 1) ? 1 : -1));
    if (id == MAX_SPRITES)
        return;
    sprite = &gSprites[id];
    sprite->coordOffsetEnabled = TRUE;
    sprite->oam.paletteNum = owner->oam.paletteNum;
    sprite->oam.priority = ground ? 2 : owner->oam.priority;
    sprite->sBaseTile = sprite->oam.tileNum;
    sprite->sElement = element;
    sprite->sSeed = Random() & 0xFF;
    sprite->sSpecies = OW_SPECIES(follower);
}

// Runs every frame in the overworld
void UpdateFollowerTrail(void)
{
    struct ObjectEvent *follower = GetFollowerObject();
    struct Sprite *sprite;
    u32 element, period;
    bool32 moved;

    if (follower == NULL || follower->invisible)
        return;
    element = GetTrailElement(OW_SPECIES(follower));
    if (element == TRAIL_NONE)
        return;
    sprite = &gSprites[follower->spriteId];
    moved = (follower->currentCoords.x != sTrailCoords.x || follower->currentCoords.y != sTrailCoords.y);
    if (sprite->invisible || !LoadTrail(element))
        return;

    if (moved)
    {
        s32 dx = follower->currentCoords.x - sTrailCoords.x;
        s32 dy = follower->currentCoords.y - sTrailCoords.y;

        sTrailCoords = follower->currentCoords;
        // Leave the mark where the step began. Anything longer than a step is a new map.
        if (abs(dx) + abs(dy) == 1)
        {
            // Halfway through the step and measured from the tile, so it lies under the feet however big the sprite is
            s16 x = sTrailCoords.x - dx, y = sTrailCoords.y - dy;

            SetSpritePosToOffsetMapCoords(&x, &y, 8 + dx * 9, 13 + dy * 9);
            CreateTrailSprite(follower, element, TRUE, x, y);
        }
    }

    // Final evolutions shed more
    period = gSpeciesInfo[OW_SPECIES(follower)].evolutions == NULL ? 11 : 17;
    if (follower->singleMovementActive || follower->heldMovementActive ? !follower->heldMovementFinished : FALSE)
        period = period / 2 + 2;
    if (++sTrailTimer >= period)
    {
        s32 x = sprite->x - 9 + Random() % 19;
        s32 y = sprite->y - (element == TRAIL_GRASS ? 10 : 2) + Random() % 8;

        if (element == TRAIL_STAR) // All around him
        {
            x = sprite->x - 20 + Random() % 41;
            y = sprite->y - 20 + Random() % 30;
        }

        sTrailTimer = 0;
        CreateTrailSprite(follower, element, FALSE, x, y);
    }
}

// Lava, water and leaves shimmer in battle. Each colour of the ramp leans towards the next brighter one.
struct GlowRamp
{
    u8 first;
    u8 count;
    u8 speed;
    u8 strength;
};

static const struct GlowRamp sGlowRamps[TRAIL_COUNT] =
{
    [TRAIL_FIRE]  = {.first = 7, .count = 6, .speed = 5, .strength = 14},
    [TRAIL_WATER] = {.first = 4, .count = 6, .speed = 3, .strength = 10},
    [TRAIL_GRASS] = {.first = 7, .count = 6, .speed = 2, .strength = 9},
    [TRAIL_STAR]  = {.first = 9, .count = 3, .speed = 3, .strength = 14},
};

#define GLOW_MAX 6

static EWRAM_DATA u16 sGlowColors[MAX_BATTLERS_COUNT][GLOW_MAX] = {0};
static EWRAM_DATA u16 sGlowTimer = 0;

void UpdateBattlerGlow(void)
{
    enum BattlerId battler;
    u32 i;

    sGlowTimer++;
    if (sGlowTimer & 1)
        return;
    for (battler = 0; battler < gBattlersCount; battler++)
    {
        u32 spriteId = gBattlerSpriteIds[battler];
        u32 element = GetTrailElement(gBattleMons[battler].species);
        const struct GlowRamp *ramp = &sGlowRamps[element];
        bool32 still = gAnimScriptActive || gPaletteFade.active;

        if (element == TRAIL_NONE || spriteId >= MAX_SPRITES || !gSprites[spriteId].inUse || gSprites[spriteId].oam.paletteNum != battler
         || gBattleMons[battler].volatiles.transformed)
            continue;
        for (i = 0; i < ramp->count; i++)
        {
            u32 slot = OBJ_PLTT_ID(battler) + ramp->first + i;
            u16 base = gPlttBufferUnfaded[slot];

            // Someone else is colouring this Pokemon (a move, a status, a fade): keep out
            if (gPlttBufferFaded[slot] != base && gPlttBufferFaded[slot] != sGlowColors[battler][i])
                continue;
            if (still)
            {
                gPlttBufferFaded[slot] = base;
            }
            else
            {
                s32 wave = gSineTable[(sGlowTimer * ramp->speed / 2 - i * 40) & 0xFF];
                u32 amount = wave > 0 ? wave * ramp->strength / 256 : 0;
                u16 next = gPlttBufferUnfaded[slot + 1];

                gPlttBufferFaded[slot] = RGB(GET_R(base) + (GET_R(next) - GET_R(base)) * (s32)amount / 16,
                                             GET_G(base) + (GET_G(next) - GET_G(base)) * (s32)amount / 16,
                                             GET_B(base) + (GET_B(next) - GET_B(base)) * (s32)amount / 16);
            }
            sGlowColors[battler][i] = gPlttBufferFaded[slot];
        }
    }
}

// Points the story evolution at the first Luminex in the party.
void Script_PickLuminexForAwakening(struct ScriptContext *ctx)
{
    gSpecialVar_Result = FALSE;
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES_OR_EGG) != SPECIES_LUMINEX)
            continue;
        gSpecialVar_0x8000 = FALSE; // can't be cancelled
        gSpecialVar_0x8004 = i;
        gSpecialVar_0x8005 = EVO_TRIGGER_OMNEXION_AWAKENING;
        gSpecialVar_Result = TRUE;
        return;
    }
}
