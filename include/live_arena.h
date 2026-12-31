#ifndef GUARD_LIVE_ARENA_H
#define GUARD_LIVE_ARENA_H

#include "main.h"

// VAR_0x8005 for Script_LiveArena
enum { LIVE_ARENA_SURVIVAL, LIVE_ARENA_TIME, LIVE_ARENA_BOSSES, LIVE_ARENA_TRAINING };

// LIVE ARENA in NEON CITY: battles in real time. See Script_LiveArena.
void StartLiveArena(MainCallback exitCallback, u32 partySlot, u32 mode);
void Script_LiveArena(void);

#endif // GUARD_LIVE_ARENA_H
