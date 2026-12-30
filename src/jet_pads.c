#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_effect.h"
#include "field_effect_helpers.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "jet_pads.h"
#include "script.h"
#include "sky_world.h"
#include "sound.h"
#include "sprite.h"
#include "constants/event_object_movement.h"
#include "constants/field_effects.h"
#include "constants/flags.h"
#include "constants/map_groups.h"
#include "constants/songs.h"
#include "constants/vars.h"

// Steel rings in the ground of older maps. With the jet pack they carry the player over a cliff and back.
// Only optional places lie behind them.

#define TAG_JET_RING 0x5341
#define FRAMES 4

struct JetPad
{
    u16 map;
    u8 x, y;
    u8 toX, toY;
};

static const struct JetPad sJetPads[] =
{
    {MAP_MOUNTAIN_ROAD, 34, 7, 34, 2},
    {MAP_MOUNTAIN_ROAD, 34, 2, 34, 7},
    {MAP_MOUNTAIN_ROAD, 60, 2, 67, 2},
    {MAP_MOUNTAIN_ROAD, 67, 2, 60, 2},
    {MAP_EMBERLINE, 41, 15, 41, 6},
    {MAP_EMBERLINE, 41, 6, 41, 15},
};

extern const u8 JetPad_EventScript_Fly[];
extern const u8 JetPad_EventScript_NoPack[];
extern const u8 Emberline_NoodleCold[];
extern const u8 Emberline_NoodleHalf[];

EWRAM_DATA u8 gJetPadPath[48] = {0}; // movement actions, used by JetPad_EventScript_Fly
static EWRAM_DATA bool8 sJetHop = FALSE;
static EWRAM_DATA u8 sJetPad = 0;

static const u32 sJetRing_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/jet_ring.png", ".4bpp", "-mwidth 2 -mheight 2");
static const u16 sJetRing_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/jet_ring.pal", ".gbapal");
static const struct OamData sOam_JetRing = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 2};

bool32 IsJetPackOut(void)
{
    return sJetHop || InSkyMap();
}

static bool32 IsPadHere(const struct JetPad *pad)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(pad->map) && gSaveBlock1Ptr->location.mapNum == MAP_NUM(pad->map);
}

#define sPad   data[0]
#define sTimer data[1]
#define sBase  data[7]

static void SpriteCB_JetRing(struct Sprite *sprite)
{
    s32 x = sprite->x + gSpriteCoordOffsetX, y = sprite->y + gSpriteCoordOffsetY;

    if (x < -32 || x > DISPLAY_WIDTH + 32 || y < -32 || y > DISPLAY_HEIGHT + 32)
    {
        DestroySprite(sprite);
        return;
    }
    sprite->oam.tileNum = sprite->sBase + (++sprite->sTimer / 10) % FRAMES * 4;
}

void UpdateJetPads(void)
{
    for (u32 i = 0; i < ARRAY_COUNT(sJetPads); i++)
    {
        struct SpriteTemplate template = gDummySpriteTemplate;
        struct SpriteSheet sheet = {sJetRing_Gfx, sizeof(sJetRing_Gfx), TAG_JET_RING};
        struct SpritePalette palette = {sJetRing_Pal, TAG_JET_RING};
        s32 dx = sJetPads[i].x - gSaveBlock1Ptr->pos.x, dy = sJetPads[i].y - gSaveBlock1Ptr->pos.y;
        s16 x = sJetPads[i].x + MAP_OFFSET, y = sJetPads[i].y + MAP_OFFSET;
        bool32 shown = FALSE;
        u32 id;

        if (!IsPadHere(&sJetPads[i]) || dx < -8 || dx > 8 || dy < -6 || dy > 6)
            continue;
        for (u32 k = 0; k < MAX_SPRITES; k++)
            shown |= gSprites[k].inUse && gSprites[k].callback == SpriteCB_JetRing && gSprites[k].sPad == i;
        if (shown)
            continue;
        if (GetSpriteTileStartByTag(TAG_JET_RING) == TAG_NONE)
            LoadSpriteSheet(&sheet);
        if (IndexOfSpritePaletteTag(TAG_JET_RING) == 0xFF && LoadSpritePalette(&palette) == 0xFF)
            return;
        if (GetSpriteTileStartByTag(TAG_JET_RING) == TAG_NONE)
            return;
        SetSpritePosToOffsetMapCoords(&x, &y, 8, 8);
        template.tileTag = TAG_JET_RING;
        template.paletteTag = TAG_JET_RING;
        template.oam = &sOam_JetRing;
        template.callback = SpriteCB_JetRing;
        id = CreateSprite(&template, x, y, 254);
        if (id == MAX_SPRITES)
            return;
        gSprites[id].coordOffsetEnabled = TRUE;
        gSprites[id].sPad = i;
        gSprites[id].sBase = gSprites[id].oam.tileNum;
    }
}

bool32 TryStartJetPadScript(void)
{
    if (!TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_ON_FOOT))
        return FALSE;
    for (u32 i = 0; i < ARRAY_COUNT(sJetPads); i++)
    {
        if (IsPadHere(&sJetPads[i]) && sJetPads[i].x == gSaveBlock1Ptr->pos.x && sJetPads[i].y == gSaveBlock1Ptr->pos.y)
        {
            sJetPad = i;
            ScriptContext_SetupScript(FlagGet(FLAG_JET_PACK) ? JetPad_EventScript_Fly : JetPad_EventScript_NoPack);
            return TRUE;
        }
    }
    return FALSE;
}

// Special: engines on, and the way to the other ring
void JetPadTakeOff(void)
{
    const struct JetPad *pad = &sJetPads[sJetPad];
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    s32 dx = pad->toX - pad->x, dy = pad->toY - pad->y;
    u32 n = 0;

    for (; dy != 0 && n < ARRAY_COUNT(gJetPadPath) - 1; dy += dy < 0 ? 1 : -1)
        gJetPadPath[n++] = dy < 0 ? MOVEMENT_ACTION_WALK_FAST_UP : MOVEMENT_ACTION_WALK_FAST_DOWN;
    for (; dx != 0 && n < ARRAY_COUNT(gJetPadPath) - 1; dx += dx < 0 ? 1 : -1)
        gJetPadPath[n++] = dx < 0 ? MOVEMENT_ACTION_WALK_FAST_LEFT : MOVEMENT_ACTION_WALK_FAST_RIGHT;
    gJetPadPath[n] = MOVEMENT_ACTION_STEP_END;

    sJetHop = TRUE;
    PlaySE(SE_M_FLAMETHROWER);
    ObjectEventSetGraphicsId(player, GetJetPackGraphicsId());
    ObjectEventTurn(player, pad->toY < pad->y ? DIR_NORTH : pad->toY > pad->y ? DIR_SOUTH : pad->toX < pad->x ? DIR_WEST : DIR_EAST);
    player->fixedPriority = TRUE;
    gSprites[player->spriteId].oam.priority = 1;
    gFieldEffectArguments[0] = player->currentCoords.x;
    gFieldEffectArguments[1] = player->currentCoords.y;
    gFieldEffectArguments[2] = gPlayerAvatar.objectEventId;
    player->fieldEffectSpriteId = FieldEffectStart(FLDEFF_SURF_BLOB);
    SetSurfBlob_BobState(player->fieldEffectSpriteId, 1); // the flame and the player bob together
}

// Special: down again
void JetPadLand(void)
{
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];

    DestroySprite(&gSprites[player->fieldEffectSpriteId]);
    player->fixedPriority = FALSE;
    ObjectEventSetGraphicsId(player, GetPlayerAvatarGraphicsIdByStateId(PLAYER_AVATAR_STATE_NORMAL));
    ObjectEventTurn(player, player->facingDirection);
    gSprites[player->spriteId].y2 = 0;
    player->triggerGroundEffectsOnMove = TRUE;
    sJetHop = FALSE;
}

// Hot noodles for the other end of Emberline: VAR_TEMP_E steps, then they are cold
#define NOODLES_LUKEWARM 45

bool32 TryCoolNoodles(void)
{
    u32 steps = VarGet(VAR_TEMP_E);

    if (steps == 0 || gSaveBlock1Ptr->location.mapNum != MAP_NUM(MAP_EMBERLINE) || gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_EMBERLINE))
        return FALSE;
    VarSet(VAR_TEMP_E, --steps);
    if (steps == 0)
        ScriptContext_SetupScript(Emberline_NoodleCold);
    else if (steps == NOODLES_LUKEWARM)
        ScriptContext_SetupScript(Emberline_NoodleHalf);
    else
        return FALSE;
    return TRUE;
}
