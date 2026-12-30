#ifndef GUARD_NEXUS_MISSIONS_H
#define GUARD_NEXUS_MISSIONS_H

// Stable IDs and dedicated permanent flags/vars must be assigned during story planning.
// Strings are game-encoded, EOS-terminated; use at most 24 title, 25 giver and place and 33 chars per detail line.
enum { NX_MISSION_STORY, NX_MISSION_SIDE, NX_MISSION_EXPLORE, NX_MISSION_COMPLETE, NX_MISSION_CATEGORY_COUNT };
enum { NX_MISSION_HIDDEN, NX_MISSION_ACTIVE, NX_MISSION_DONE };
struct NexusMission
{
    u16 id, acceptedFlag, completedFlag, progressVar, target;
    u16 progressFlag; // instead of progressVar: the first of "target" flags in a row
    u8 category;
    const u8 *title, *description, *objective, *reward;
    const u8 *giver, *place; // who asked, and where to go
};
u8 NexusMissionState(const struct NexusMission *mission);
u16 NexusMissionProgress(const struct NexusMission *mission);
u16 NexusMissionCount(u8 category);
const struct NexusMission *NexusMissionAt(u8 category, u16 index);
u16 NexusMissionTracked(void);
bool8 NexusMissionCanTrack(void);
bool8 NexusMissionTrack(const struct NexusMission *mission);
#endif
