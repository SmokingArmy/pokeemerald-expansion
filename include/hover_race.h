#ifndef GUARD_HOVER_RACE_H
#define GUARD_HOVER_RACE_H

#include "main.h"

// The hoverboard race in NEON CITY. See Script_HoverRace.
#define RACE_CLASS_ROOKIE 0
#define RACE_CLASS_STREET 1
#define RACE_CLASS_NEON   2

void StartHoverRace(MainCallback exitCallback, u32 raceClass);
void StartHoverRaceDemo(MainCallback exitCallback, u32 endFrame);
void Script_HoverRace(void);

#endif // GUARD_HOVER_RACE_H
