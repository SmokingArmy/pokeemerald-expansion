#ifndef GUARD_PORTAL_STORM_H
#define GUARD_PORTAL_STORM_H

// How dark the sky is around the first portal: 0 (normal) to 16 (full violet storm).
// It is a temp var, so every map load starts clear unless the map's transition script sets it.
#define VAR_PORTAL_STORM VAR_TEMP_8
#define PORTAL_STORM_MAX 16
#define PORTAL_BG_PALETTE 4 // the portal's own palette is never darkened, so it glows

u32 PortalStorm_Level(void);
void PortalStorm_ApplyToTimeBlend(void);
const u16 *PortalStorm_FogPalette(void);
void StartPortalStorm(void);
void EndPortalStorm(void);
void PortalFlash(void);
void PortalStorm_OnMapConnection(void);
void PortalStorm_PulseGlow(u32 timer);

#endif // GUARD_PORTAL_STORM_H
