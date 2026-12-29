#ifndef GUARD_SHIP_FLIGHT_H
#define GUARD_SHIP_FLIGHT_H

// VAR_SHIP_LOCATION
enum
{
    SHIP_AT_NEBULANE,
    SHIP_AT_VERDANT,
};

void StartShipFlight(MainCallback exitCallback, u32 origin, u32 destination, bool32 withPads);
void Script_FlyShip(void);

#endif // GUARD_SHIP_FLIGHT_H
