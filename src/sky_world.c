#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "metatile_behavior.h"
#include "script.h"
#include "sky_world.h"
#include "outfit_menu.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/layouts.h"
#include "constants/vars.h"

// Skybreak, where the jungle of the Verdant Expanse ends: islands over a sea of clouds.
// The jet pack uses the engine's surfing state. On these maps the sky takes the place of the water,
// so the hoverboard, fishing and Surf leave it alone.

#include "data/sky_border.h"

#define SKY_EDGE_SOUTH_ROW  29 // flying past this row leads out to the islands
#define SKY_ISLES_NORTH_ROW 1  // and back

extern const u8 Skybreak_EventScript_TakeOff[];
extern const u8 Skybreak_EventScript_CloudsBelow[];
extern const u8 Skybreak_EventScript_Storm[];
extern const u8 Skybreak_EventScript_ToIsles[];
extern const u8 Skybreak_EventScript_ToEdge[];

bool32 InSkyMap(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_EDGE || gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_ISLES;
}

// A ring of storm clouds closes off the island in the middle until its four lamps burn
bool32 IsSkyStormUp(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_ISLES && VarGet(VAR_SKY_STATE) < 3;
}

bool32 IsSkyBlockedAt(s32 x, s32 y)
{
    s32 dx = 2 * (x - MAP_OFFSET) - 65, dy = 2 * (y - MAP_OFFSET) - 66;

    return IsSkyStormUp() && dx * dx * 625 + dy * dy * 784 < 625 * 784;
}

// The clouds go on past the end of the map, and they have to fit
u16 GetSkyBorderBlock(s32 x, s32 y)
{
    const u16 *border = gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_EDGE ? sSkyBorder_Edge : sSkyBorder_Isles;

    return border[((x - MAP_OFFSET) & 7) + ((y - MAP_OFFSET) & 3) * 8] | MAPGRID_IMPASSABLE | (1 << MAPGRID_ELEVATION_SHIFT);
}

bool32 IsPlayerFacingOpenSky(void)
{
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    s16 x = player->currentCoords.x, y = player->currentCoords.y;

    MoveCoords(player->facingDirection, &x, &y);
    return InSkyMap() && MetatileBehavior_IsSurfableWaterOrUnderwater(MapGridGetMetatileBehaviorAt(x, y))
        && GetCollisionAtCoords(player, x, y, player->facingDirection) == COLLISION_ELEVATION_MISMATCH;
}

u16 GetJetPackGraphicsId(void)
{
    return ApplyPlayerOutfit(gPlayerAvatar.gender == FEMALE ? OBJ_EVENT_GFX_JET_PACK_FEMALE : OBJ_EVENT_GFX_JET_PACK_MALE);
}

const u8 *GetSkyInteractionScript(void)
{
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    s16 x = player->currentCoords.x, y = player->currentCoords.y;

    if (TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING))
    {
        MoveCoords(player->facingDirection, &x, &y);
        return IsSkyBlockedAt(x, y) ? Skybreak_EventScript_Storm : NULL;
    }
    if (!IsPlayerFacingOpenSky())
        return NULL;
    return FlagGet(FLAG_JET_PACK) ? Skybreak_EventScript_TakeOff : Skybreak_EventScript_CloudsBelow;
}

bool32 TryCrossSkyEdge(void)
{
    if (!TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING))
        return FALSE;
    if (gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_EDGE && gSaveBlock1Ptr->pos.y >= SKY_EDGE_SOUTH_ROW)
        ScriptContext_SetupScript(Skybreak_EventScript_ToIsles);
    else if (gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_ISLES && gSaveBlock1Ptr->pos.y <= SKY_ISLES_NORTH_ROW)
        ScriptContext_SetupScript(Skybreak_EventScript_ToEdge);
    else
        return FALSE;
    return TRUE;
}
