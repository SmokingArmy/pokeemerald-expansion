#include "global.h"
#include "global.fieldmap.h"
#include "item.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "sprite.h"
#include "data.h"
#include "constants/egg_ids.h"
#include "region_map.h"
#include "rtc.h"
#include "multiverse_hud.h"
void MultiverseHud_Read(struct MultiverseHudData *out)
{
    u32 slot;
    *out = (struct MultiverseHudData){0};
    out->mapUnlocked = TRUE; // the device has the map built in
    RtcCalcLocalTime();
    out->hours = gLocalTime.hours;
    out->minutes = gLocalTime.minutes;
    GetMapNameGeneric(out->location, gMapHeader.regionMapSectionId);
    for (slot = 0; slot < PARTY_SIZE; slot++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][slot];
        out->party[slot].species = GetMonData(mon, MON_DATA_SPECIES);
        out->party[slot].hp = GetMonData(mon, MON_DATA_HP);
        out->party[slot].maxHp = GetMonData(mon, MON_DATA_MAX_HP);
        out->party[slot].level = GetMonData(mon, MON_DATA_LEVEL);
        out->party[slot].personality = GetMonData(mon, MON_DATA_PERSONALITY);
        out->party[slot].isEgg = GetMonData(mon, MON_DATA_IS_EGG);
    }
    // Ball count is the total across the Ball pocket; potion count is the
    // exact Potion item (not all healing items). Read decoded native stacks.
    if(gBagPockets[POCKET_POKE_BALLS].itemSlots != NULL)
        for(slot=0;slot<gBagPockets[POCKET_POKE_BALLS].capacity;slot++)
        {
            struct ItemSlot item=GetBagItemIdAndQuantity(POCKET_POKE_BALLS,slot);
            if(item.itemId!=ITEM_NONE)out->ballCount+=item.quantity;
        }
    if(gBagPockets[POCKET_ITEMS].itemSlots != NULL)
        for(slot=0;slot<gBagPockets[POCKET_ITEMS].capacity;slot++)
        {
            struct ItemSlot item=GetBagItemIdAndQuantity(POCKET_ITEMS,slot);
            if(item.itemId==ITEM_POTION)out->potionCount+=item.quantity;
        }
}

// Return authentic party art and its native palette; no hologram conversion.
const u8 *MultiverseHud_GetPartyPortrait(const struct MultiversePartySlot *slot, const u16 **palette)
{
    enum Species species;
    u8 pal;
    if (!slot->species) return NULL;
    species = GetIconSpecies(slot->species, slot->personality);
    pal = GetMonIconPaletteIndexFromSpecies(species);
    if (slot->isEgg)
        pal = gSpeciesInfo[species].eggId != EGG_ID_NONE
            ? gEggDatas[gSpeciesInfo[species].eggId].eggIconPalIndex
            : GetMonIconPaletteIndexFromSpecies(SPECIES_EGG);
#if P_GENDER_DIFFERENCES
    else if (gSpeciesInfo[species].iconSpriteFemale != NULL && IsPersonalityFemale(species, slot->personality))
        pal = gSpeciesInfo[species].iconPalIndexFemale;
#endif
    *palette = gMonIconPaletteTable[pal].data;
    return GetMonIconPtrIsEgg(slot->species, slot->personality, slot->isEgg);
}
