#ifndef GUARD_OUTFIT_PICS_H
#define GUARD_OUTFIT_PICS_H

#include "sprite.h"

struct OutfitBattlePics
{
    const u32 *front;
    const u16 *palette;
    struct SpriteFrameImage back;
};

struct OutfitMugshot
{
    const u32 *image;
    const u16 *palette;
    u8 firstRow;
};

const struct OutfitBattlePics *GetHeroOutfitBattlePics(u32 trainerPic); // NULL: the usual picture
const struct OutfitMugshot *GetOutfitMugshot(void); // NULL: the usual one
const u32 *DressMugshot(const u32 *face, const struct OutfitMugshot *mugshot);
u32 GetWornOutfit(void);
bool32 IsOutfitUnlocked(u32 outfit);

#endif // GUARD_OUTFIT_PICS_H
