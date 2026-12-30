#ifndef GUARD_SHIP_FLIGHT_H
#define GUARD_SHIP_FLIGHT_H

// VAR_SHIP_LOCATION
enum
{
    SHIP_AT_NEBULANE,
    SHIP_AT_VERDANT,
    SHIP_AT_NEON_CITY,
    SHIP_AT_DRESCO,
    SHIP_AT_THALASSA,
};

// The galaxy backdrop, also used by the opening
#define SHIP_SPACE_GFX_SIZE 45120
#define SHIP_SPACE_PAL_SIZE (160 * 2)
extern const u32 gShipSpace_Gfx[];
extern const u16 gShipSpace_Map[];
extern const u16 gShipSpace_Pal[];

void StartShipFlight(MainCallback exitCallback, u32 origin, u32 destination, bool32 withPads);
void StartShipDemo(MainCallback exitCallback, u32 endFrame);
void Script_FlyShip(void);
void Script_StarPilot(void);


#endif // GUARD_SHIP_FLIGHT_H
