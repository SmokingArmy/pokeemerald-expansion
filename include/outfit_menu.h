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
    OUTFIT_EVERYDAY,
    OUTFIT_RIFT_RUNNER,
    OUTFIT_STAR_WALKER,
    OUTFIT_FROST_NOVA,
    OUTFIT_DARK_AGENT,
    OUTFIT_COUNT, // the pictures in data/object_events/outfits.h have the same order
};

// The seven pictures every costume has, for the boy and then for the girl
enum OutfitState
{
    OUTFIT_STATE_NORMAL,
    OUTFIT_STATE_MACH_BIKE,
    OUTFIT_STATE_SURFING,
    OUTFIT_STATE_FIELD_MOVE,
    OUTFIT_STATE_FISHING,
    OUTFIT_STATE_JET_PACK,
    OUTFIT_STATE_HOVERBOARD,
};

void OpenOutfitMenu(MainCallback exitCallback);
void GiveOutfitBoxIfMissing(void);
u16 ApplyPlayerOutfit(u16 graphicsId);
u16 RemovePlayerOutfit(u16 graphicsId);

#endif // GUARD_OUTFIT_MENU_H
