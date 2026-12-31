// The way back to towns the player has seen: MAP page of the Nexus, START on a town.
#include "global.h"
#include "event_data.h"
#include "field_control_avatar.h"
#include "field_player_avatar.h"
#include "field_screen_effect.h"
#include "follower_npc.h"
#include "nexus_travel.h"
#include "overworld.h"
#include "script.h"
#include "constants/maps.h"
#include "constants/region_map_sections.h"

struct TravelTown
{
    u16 map;
    u16 section;
    u16 flag;
    u8 x, y; // in front of the Pokemon Center
};

// The flags are old Hoenn "visited" flags nothing else in the story uses
static const struct TravelTown sTowns[] =
{
    {MAP_LITTLEROOT_TOWN, MAPSEC_LITTLEROOT_TOWN, FLAG_VISITED_LITTLEROOT_TOWN,  19, 33},
    {MAP_OLDALE_TOWN,     MAPSEC_OLDALE_TOWN,     FLAG_VISITED_OLDALE_TOWN,      31, 29},
    {MAP_DRESCO_CITY,     MAPSEC_DRESCO_CITY,     FLAG_VISITED_MAUVILLE_CITY,    10, 16},
    {MAP_TIDEHAVEN,       MAPSEC_TIDEHAVEN,       FLAG_VISITED_SLATEPORT_CITY,   27, 17},
    {MAP_WILLOWMERE,      MAPSEC_WILLOWMERE,      FLAG_VISITED_DEWFORD_TOWN,     22, 26},
    {MAP_EMBERLINE,       MAPSEC_EMBERLINE,       FLAG_VISITED_LAVARIDGE_TOWN,    7, 15},
    {MAP_MERIDIAN,        MAPSEC_MERIDIAN,        FLAG_VISITED_VERDANTURF_TOWN,  23, 26},
    {MAP_AERIE,           MAPSEC_AERIE_TOWN,      FLAG_VISITED_FORTREE_CITY,     45, 16},
    {MAP_NORTHVEIL,       MAPSEC_NORTHVEIL,       FLAG_VISITED_PACIFIDLOG_TOWN,  24, 19},
    {MAP_CROWNREACH,      MAPSEC_CROWNREACH,      FLAG_VISITED_SOOTOPOLIS_CITY,  24, 37},
    {MAP_LEAGUE_SQUARE,   MAPSEC_LEAGUE,          FLAG_VISITED_EVER_GRANDE_CITY, 24, 31},
};

// Open country between the towns. Caves, houses, space and other worlds have their own way out.
static const u16 sCountry[] =
{
    MAP_ROUTE101, MAP_EVERMERE_LAKESIDE, MAP_ROUTE103_COAST, MAP_ROUTE102, MAP_RIVER_ROAD, MAP_SIGNAL_PLATFORM,
    MAP_MOUNTAIN_ROAD, MAP_WINDWARD, MAP_AERIE_PEAK, MAP_FROSTLINE_PASS, MAP_SUMMIT_ROAD,
};

EWRAM_DATA static u8 sTarget = 0;

static u32 CurrentMap(void)
{
    return (gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum;
}

void NexusTravel_EnterMap(void)
{
    u32 i, map = CurrentMap();

    for (i = 0; i < ARRAY_COUNT(sTowns); i++)
        if (sTowns[i].map == map)
            FlagSet(sTowns[i].flag);
}

// Saves from before this existed: whoever holds a town's badge has been there
void NexusTravel_CatchUpOldSave(void)
{
    static const u16 sProof[][2] =
    {
        {FLAG_BADGE01_GET, FLAG_VISITED_MAUVILLE_CITY},
        {FLAG_BADGE03_GET, FLAG_VISITED_SLATEPORT_CITY},
        {FLAG_BADGE04_GET, FLAG_VISITED_DEWFORD_TOWN},
        {FLAG_BADGE05_GET, FLAG_VISITED_LAVARIDGE_TOWN},
        {FLAG_BADGE06_GET, FLAG_VISITED_VERDANTURF_TOWN},
        {FLAG_BADGE07_GET, FLAG_VISITED_FORTREE_CITY},
        {FLAG_BADGE08_GET, FLAG_VISITED_PACIFIDLOG_TOWN},
        {FLAG_BADGE08_GET, FLAG_VISITED_SOOTOPOLIS_CITY},
    };
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sProof); i++)
        if (FlagGet(sProof[i][0]))
            FlagSet(sProof[i][1]);
    NexusTravel_EnterMap();
}

bool32 NexusTravel_CanLeave(void)
{
    u32 i, map = CurrentMap();

    if (PlayerHasFollowerNPC() || !TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_ON_FOOT))
        return FALSE;
    for (i = 0; i < ARRAY_COUNT(sTowns); i++)
        if (sTowns[i].map == map)
            return TRUE;
    for (i = 0; i < ARRAY_COUNT(sCountry); i++)
        if (sCountry[i] == map)
            return TRUE;
    return FALSE;
}

bool32 NexusTravel_CanGoTo(u32 mapSec)
{
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sTowns); i++)
        if (sTowns[i].section == mapSec)
            return FlagGet(sTowns[i].flag) && sTowns[i].map != CurrentMap();
    return FALSE;
}

void NexusTravel_Choose(u32 mapSec)
{
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sTowns); i++)
        if (sTowns[i].section == mapSec)
            sTarget = i;
}

// callnative, then waitstate
void NexusTravel_Go(struct ScriptContext *ctx)
{
    const struct TravelTown *town = &sTowns[sTarget];

    Overworld_ResetStateAfterFly();
    SetWarpDestination(town->map >> 8, town->map & 0xFF, WARP_ID_NONE, town->x, town->y);
    DoTeleportTileWarp();
}
