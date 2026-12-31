// The costumes in battle, on the trainer card and in the talking pictures, and when each one can be worn.
#include "global.h"
#include "data.h"
#include "event_data.h"
#include "outfit_menu.h"
#include "outfit_pics.h"
#include "constants/trainers.h"

#include "data/graphics/outfit_pics.h"

static EWRAM_DATA u32 sMugshotBuffer[64 * 64 / 2 / sizeof(u32)] = {0};

// Worked out from the story itself, so saves made before the costumes have them too.
bool32 IsOutfitUnlocked(u32 outfit)
{
    switch (outfit)
    {
    case OUTFIT_DEFAULT:
    case OUTFIT_EVERYDAY:
        return TRUE;
    case OUTFIT_NEXUS_CAPE: // comes with the Nexus Device
        return FlagGet(FLAG_NEXUS_DEVICE);
    case OUTFIT_RIFT_RUNNER: // back from the first jump
        return FlagGet(FLAG_MISSION_KANTO_DONE);
    case OUTFIT_FROST_NOVA: // the mother in Northveil
        return FlagGet(FLAG_OUTFIT_FROST_NOVA);
    case OUTFIT_DARK_AGENT: // third prize of the live arena
        return VarGet(VAR_LIVE_ARENA_PRIZES) >= 3;
    case OUTFIT_STAR_WALKER: // the CHAMPION
        return VarGet(VAR_LEAGUE_STATE) >= 10;
    }
    return FALSE;
}

u32 GetWornOutfit(void)
{
    u32 outfit = VarGet(VAR_PLAYER_OUTFIT);
    return outfit < OUTFIT_COUNT ? outfit : OUTFIT_DEFAULT;
}

const struct OutfitBattlePics *GetHeroOutfitBattlePics(u32 trainerPic)
{
    u32 outfit;

    // Only the hero the player is. The friend keeps their own clothes.
    if (gSaveBlock2Ptr == NULL || trainerPic != (gSaveBlock2Ptr->playerGender == MALE ? TRAINER_PIC_BRENDAN : TRAINER_PIC_MAY))
        return NULL;
    outfit = GetWornOutfit();
    return outfit == OUTFIT_DEFAULT ? NULL : &sBattlePics[outfit][gSaveBlock2Ptr->playerGender];
}

const struct OutfitMugshot *GetOutfitMugshot(void)
{
    u32 outfit = GetWornOutfit();
    return outfit == OUTFIT_DEFAULT ? NULL : &sOutfitMugshots[outfit][gSaveBlock2Ptr->playerGender];
}

// The face with its expression, the clothes laid over it
const u32 *DressMugshot(const u32 *face, const struct OutfitMugshot *mugshot)
{
    u32 first = mugshot->firstRow * 8 * TILE_SIZE_4BPP / sizeof(u32);

    if (first == 0)
        return mugshot->image;
    for (u32 i = 0; i < ARRAY_COUNT(sMugshotBuffer); i++)
    {
        u32 pixels = face[i], cloth = i >= first ? mugshot->image[i - first] : 0;
        u32 result = 0;

        for (u32 shift = 0; shift < 32; shift += 4)
        {
            u32 pixel = (cloth >> shift) & 0xF;

            if (pixel == 0)
            {
                pixel = (pixels >> shift) & 0xF;
                // The girl's fifth colour belongs to the costume; her glasses use the dark one instead
                if (pixel == 5 && gSaveBlock2Ptr->playerGender != MALE)
                    pixel = 3;
            }
            result |= pixel << shift;
        }
        sMugshotBuffer[i] = result;
    }
    return sMugshotBuffer;
}
