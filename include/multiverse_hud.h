#ifndef GUARD_MULTIVERSE_HUD_H
#define GUARD_MULTIVERSE_HUD_H
#include "global.h"
#include "item.h"
struct MultiversePartySlot { u16 species, hp, maxHp; u8 level; bool8 isEgg; u32 personality; };
// Native art today; future menu-only hologram lookup can replace this provider.
const u8 *MultiverseHud_GetPartyPortrait(const struct MultiversePartySlot *slot, const u16 **palette);
struct MultiverseHudData {
    u32 ballCount, potionCount;
    bool8 mapUnlocked;
    u8 hours, minutes;
    u8 location[64];
    struct MultiversePartySlot party[PARTY_SIZE];
};
void MultiverseHud_Read(struct MultiverseHudData *out);
bool8 MultiverseHud_GetMapPosition(u8 *region, u8 *x, u8 *y);
mapsec_u16_t MultiverseHud_GetMapSection(u8 region, u8 x, u8 y);
bool8 MultiverseHud_CanBrowseRegion(u8 region);
bool8 MultiverseHud_MapSectionVisible(mapsec_u16_t section);
#endif
