// Written by docs/build_scripts/still: the searchlights (in pixels of the map) and the crystals round the machine
static const struct { u16 x, y, width, period; u8 phase, bob; } sSearchlights[] =
{
    {528, 702, 176, 512, 0, 18},
    {504, 598, 200, 560, 90, 8},
    {496, 510, 200, 600, 200, 14},
};

static const u16 sCrystals[][2] = {{280, 128}, {696, 144}, {232, 230}, {664, 240}, {168, 262}, {280, 262}, {216, 294}, {776, 304}, {120, 326}, {712, 320}, {664, 422}, {296, 416}};
