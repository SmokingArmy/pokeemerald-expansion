#ifndef GUARD_NEXUS_TRAVEL_H
#define GUARD_NEXUS_TRAVEL_H

struct ScriptContext;

void NexusTravel_EnterMap(void);
void NexusTravel_CatchUpOldSave(void);
bool32 NexusTravel_CanLeave(void);
bool32 NexusTravel_CanGoTo(u32 mapSec);
void NexusTravel_Choose(u32 mapSec);
void NexusTravel_Go(struct ScriptContext *ctx);

#endif
