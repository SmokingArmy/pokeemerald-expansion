#ifndef GUARD_REGION_GRASS_H
#define GUARD_REGION_GRASS_H

void RegionGrass_ColorTileset(const u16 *source, u32 offset, u32 count, bool32 fadedToo);
void RegionGrass_Update(void);
bool32 RegionGrass_Tint(const u16 *source, u16 *dest, u32 count);

#endif // GUARD_REGION_GRASS_H
