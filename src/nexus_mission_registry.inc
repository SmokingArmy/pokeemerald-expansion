// Intentionally empty: do not invent story content or reserve event IDs yet.
// Future story integration: add rows with unique nonzero stable mission IDs,
// permanent accepted/completed flags, and optionally a permanent progress variable.
// Set flags/vars through existing event script commands (setflag, setvar, addvar).
// The story scripts, not this UI, own quest acceptance, completion and rewards.
// Once a dedicated permanent variable has been audited and reserved, replace 0
// below with its constant. Tracking then persists via normal SaveBlock1 saves.
#define NX_MISSION_TRACK_VAR 0
static const struct NexusMission sNexusMissions[] = {
    {0}, // sentinel, not a mission
};
