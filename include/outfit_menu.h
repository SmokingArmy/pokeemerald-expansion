#ifndef GUARD_OUTFIT_MENU_H
#define GUARD_OUTFIT_MENU_H

#include "main.h"
#include "constants/vars.h"

// The worn outfit lives in a previously unused var, so the save layout is unchanged.
#define VAR_PLAYER_OUTFIT VAR_UNUSED_0x40F8

enum PlayerOutfit
{
    OUTFIT_DEFAULT, // must stay 0: this is what existing saves hold
    OUTFIT_NEXUS_CAPE,
    OUTFIT_RIFT_RUNNER,
    OUTFIT_COUNT,
};

void OpenOutfitMenu(MainCallback exitCallback);
void GiveOutfitBoxIfMissing(void);
u16 ApplyPlayerOutfit(u16 graphicsId);
u16 RemovePlayerOutfit(u16 graphicsId);

#endif // GUARD_OUTFIT_MENU_H
