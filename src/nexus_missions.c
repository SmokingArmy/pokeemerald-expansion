#include "global.h"
#include "event_data.h"
#include "constants/flags.h"
#include "constants/vars.h"
#include "nexus_missions.h"
#include "nexus_mission_registry.inc"

static bool8 MissionFlagValid(u16 id)
{
    return id > TEMP_FLAGS_END && id < DAILY_FLAGS_START;
}
static bool8 MissionVarValid(u16 id)
{
    return id > TEMP_VARS_END && id >= VARS_START && id <= VARS_END;
}
static bool8 MissionValid(const struct NexusMission *m)
{
    return m && m->id && m->category < NX_MISSION_COMPLETE
        && MissionFlagValid(m->acceptedFlag) && MissionFlagValid(m->completedFlag)
        && m->acceptedFlag != m->completedFlag && m->title && m->description && m->objective && m->reward
        && ((!m->progressVar && !m->target) || (m->target && (MissionVarValid(m->progressVar) || MissionFlagValid(m->progressFlag))));
}
u8 NexusMissionState(const struct NexusMission *m)
{
    if (!MissionValid(m)) return NX_MISSION_HIDDEN;
    if (FlagGet(m->completedFlag)) return NX_MISSION_DONE;
    if (FlagGet(m->acceptedFlag)) return NX_MISSION_ACTIVE;
    return NX_MISSION_HIDDEN;
}
u16 NexusMissionProgress(const struct NexusMission *m)
{
    u8 state = NexusMissionState(m);
    u16 v;
    if (state == NX_MISSION_HIDDEN || !m->target) return 0;
    if (state == NX_MISSION_DONE) return m->target;
    if (m->progressFlag)
    {
        u16 i;
        for (i = 0, v = 0; i < m->target; i++)
            v += FlagGet(m->progressFlag + i) != 0;
        return v;
    }
    v = VarGet(m->progressVar);
    return v > m->target ? m->target : v;
}
static bool8 MissionMatches(const struct NexusMission *m, u8 category)
{
    u8 state = NexusMissionState(m);
    if (category == NX_MISSION_COMPLETE) return state == NX_MISSION_DONE;
    return category < NX_MISSION_COMPLETE && state == NX_MISSION_ACTIVE && m->category == category;
}
u16 NexusMissionCount(u8 category)
{
    u16 i, count = 0;
    for (i = 0; i < ARRAY_COUNT(sNexusMissions); i++)
        if (MissionMatches(&sNexusMissions[i], category)) count++;
    return count;
}
const struct NexusMission *NexusMissionAt(u8 category, u16 index)
{
    u16 i;
    for (i = 0; i < ARRAY_COUNT(sNexusMissions); i++)
        if (MissionMatches(&sNexusMissions[i], category) && index-- == 0) return &sNexusMissions[i];
    return NULL;
}
bool8 NexusMissionCanTrack(void)
{
    return MissionVarValid(NX_MISSION_TRACK_VAR);
}
u16 NexusMissionTracked(void)
{
    u16 i, id;
    if (!NexusMissionCanTrack()) return 0;
    id = VarGet(NX_MISSION_TRACK_VAR);
    for (i = 0; i < ARRAY_COUNT(sNexusMissions); i++)
        if (sNexusMissions[i].id == id && NexusMissionState(&sNexusMissions[i]) == NX_MISSION_ACTIVE) return id;
    return 0;
}
bool8 NexusMissionTrack(const struct NexusMission *m)
{
    u16 i;
    if (!NexusMissionCanTrack() || NexusMissionState(m) != NX_MISSION_ACTIVE) return FALSE;
    // Accept only a registry pointer, not an arbitrary caller-provided record.
    for (i = 0; i < ARRAY_COUNT(sNexusMissions); i++)
        if (m == &sNexusMissions[i]) return VarSet(NX_MISSION_TRACK_VAR, NexusMissionTracked() == m->id ? 0 : m->id);
    return FALSE;
}
