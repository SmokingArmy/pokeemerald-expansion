#include "global.h"
#include "blue_world.h"
#include "silver_world.h"
#include "event_data.h"
#include "field_player_avatar.h"
#include "nexus_calls.h"
#include "overworld.h"
#include "script.h"
#include "constants/flags.h"
#include "constants/region_map_sections.h"
#include "constants/vars.h"

// People who call the player on the Nexus Device. Every call comes once, outdoors, on foot,
// and never right after another one. The scripts are in data/scripts/nexus_calls.inc.
#define STEPS_AFTER_LOADING 40
#define STEPS_BETWEEN_CALLS 250

struct NexusCall
{
    u16 flag;
    bool32 (*ready)(void);
    const u8 *script;
};

extern const u8 NexusCall_Harbor[];
extern const u8 NexusCall_MomRoad[];
extern const u8 NexusCall_ProfNeon[];
extern const u8 NexusCall_Cosmic[];
extern const u8 NexusCall_Friend[];
extern const u8 NexusCall_MomBadge[];
extern const u8 NexusCall_Thalassa[];
extern const u8 NexusCall_Kanto[];
extern const u8 NexusCall_Blue[];
extern const u8 NexusCall_Sky[];
extern const u8 NexusCall_Silver[];
extern const u8 NexusCall_Ring[];
extern const u8 NexusCall_Crown[];
extern const u8 NexusCall_Frost[];
extern const u8 NexusCall_Wind[];

static EWRAM_DATA u16 sSteps = 0;
static EWRAM_DATA bool8 sCalled = FALSE;

static bool32 Ready_Harbor(void)
{
    return FlagGet(FLAG_BADGE03_GET) && VarGet(VAR_SIGNAL_STATE) == 0 && VarGet(VAR_FRIEND_STATE) != 2;
}

static bool32 Ready_MomRoad(void)
{
    return FlagGet(FLAG_CHAPTER1_COMPLETE) && gMapHeader.regionMapSectionId == MAPSEC_ROUTE_103;
}

static bool32 Ready_ProfNeon(void)
{
    return gMapHeader.regionMapSectionId == MAPSEC_NEON_CITY && VarGet(VAR_NEON_DELIVERY) == 0;
}

static bool32 Ready_Cosmic(void)
{
    return FlagGet(FLAG_MISSION_COSMIC_ACTIVE) && !FlagGet(FLAG_MISSION_COSMIC_DONE) && VarGet(VAR_COSMIC_RESEARCH) >= 6;
}

static bool32 Ready_Friend(void)
{
    return VarGet(VAR_SIGNAL_STATE) >= 6 && gMapHeader.regionMapSectionId != MAPSEC_NEBULANE_BASE;
}

static bool32 Ready_MomBadge(void)
{
    return FlagGet(FLAG_BADGE02_GET) && gMapHeader.regionMapSectionId != MAPSEC_LITTLEROOT_TOWN;
}

static bool32 Ready_Thalassa(void)
{
    return FlagGet(FLAG_MISSION_SPOT_DONE) && VarGet(VAR_THALASSA_STATE) == 0;
}

static bool32 Ready_Kanto(void)
{
    return VarGet(VAR_THALASSA_STATE) >= 4 && VarGet(VAR_KANTO_STATE) == 0 && gMapHeader.regionMapSectionId != MAPSEC_THALASSA;
}

#define STEPS_BEFORE_BLUE 1500 // until a chapter lies between the two jumps

static bool32 Ready_Blue(void)
{
    return VarGet(VAR_KANTO_STATE) == 6 && VarGet(VAR_BLUE_STATE) == 0 && VarGet(VAR_SKY_STATE) >= 4
        && gMapHeader.regionMapSectionId != MAPSEC_SKYBREAK && gMapHeader.regionMapSectionId != MAPSEC_VERDANT_EXPANSE;
}

static bool32 Ready_Wind(void)
{
    return VarGet(VAR_RING_STATE) == 12 && VarGet(VAR_WIND_STATE) == 0 && gMapHeader.regionMapSectionId != MAPSEC_LITTLEROOT_TOWN;
}

static bool32 Ready_Frost(void)
{
    return VarGet(VAR_WIND_STATE) >= 6 && VarGet(VAR_FROST_STATE) == 0 && gMapHeader.mapType != MAP_TYPE_INDOOR;
}

static bool32 Ready_Crown(void)
{
    return VarGet(VAR_CROWN_STATE) == 2 && gMapHeader.mapType != MAP_TYPE_INDOOR;
}

static bool32 Ready_Ring(void)
{
    return VarGet(VAR_SILVER_STATE) == 8 && VarGet(VAR_RING_STATE) == 0 && gMapHeader.regionMapSectionId != MAPSEC_NEBULANE_BASE;
}

static bool32 Ready_Silver(void)
{
    return VarGet(VAR_BLUE_STATE) == 8 && VarGet(VAR_SILVER_STATE) == 0 && gMapHeader.regionMapSectionId != MAPSEC_NEBULANE_BASE;
}

// Between the first jump and the second
static bool32 Ready_Sky(void)
{
    return VarGet(VAR_KANTO_STATE) == 6 && VarGet(VAR_SKY_STATE) == 0 && gMapHeader.regionMapSectionId != MAPSEC_VERDANT_EXPANSE;
}

static const struct NexusCall sNexusCalls[] =
{
    {FLAG_CALL_CROWN,          Ready_Crown,    NexusCall_Crown},
    {FLAG_CALL_FROST,          Ready_Frost,    NexusCall_Frost},
    {FLAG_CALL_WIND,           Ready_Wind,     NexusCall_Wind},
    {FLAG_CALL_RING,           Ready_Ring,     NexusCall_Ring},
    {FLAG_CALL_SILVER,         Ready_Silver,   NexusCall_Silver},
    {FLAG_CALL_SKY,            Ready_Sky,      NexusCall_Sky},
    {FLAG_CALL_BLUE,           Ready_Blue,     NexusCall_Blue},
    {FLAG_CALL_KANTO,          Ready_Kanto,    NexusCall_Kanto},
    {FLAG_CALL_THALASSA,       Ready_Thalassa, NexusCall_Thalassa},
    {FLAG_CALL_HARBOR,         Ready_Harbor,   NexusCall_Harbor},
    {FLAG_CALL_FRIEND,         Ready_Friend,   NexusCall_Friend},
    {FLAG_CALL_COSMIC,         Ready_Cosmic,   NexusCall_Cosmic},
    {FLAG_CALL_PROFESSOR_NEON, Ready_ProfNeon, NexusCall_ProfNeon},
    {FLAG_CALL_MOM_ROAD,       Ready_MomRoad,  NexusCall_MomRoad},
    {FLAG_CALL_MOM_BADGE,      Ready_MomBadge, NexusCall_MomBadge},
};

// Once per step, after everything else that a step can start
bool32 TryStartNexusCall(void)
{
    u32 i;

    if (VarGet(VAR_KANTO_STATE) == 6 && VarGet(VAR_BLUE_WAIT) < STEPS_BEFORE_BLUE)
        VarSet(VAR_BLUE_WAIT, VarGet(VAR_BLUE_WAIT) + 1);
    if (InOldWorld() || gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_KANTO_SAFFRON)) // no signal in another universe
        return FALSE;
    if (!FlagGet(FLAG_NEXUS_DEVICE) || !TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_ON_FOOT)
     || !IsMapTypeOutdoors(gMapHeader.mapType) || VarGet(VAR_NEON_DELIVERY) != 0)
        return FALSE;
    if (sSteps < STEPS_BETWEEN_CALLS)
        sSteps++;
    if (sSteps < (sCalled ? STEPS_BETWEEN_CALLS : STEPS_AFTER_LOADING))
        return FALSE;

    for (i = 0; i < ARRAY_COUNT(sNexusCalls); i++)
    {
        if (!FlagGet(sNexusCalls[i].flag) && sNexusCalls[i].ready())
        {
            sSteps = 0;
            sCalled = TRUE;
            ScriptContext_SetupScript(sNexusCalls[i].script);
            return TRUE;
        }
    }
    return FALSE;
}
