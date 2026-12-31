// Written by docs/build_scripts/flygym: pads (where the wind carries you, in steps to the north, east, south, west; what they look like still and awake) and wind dials
static const struct SkyPad sSkyPads[] =
{
    {14, 33, {5, 0, 0, 0}, 0x53, 0xAB},
    {2, 26, {4, 0, 0, 0}, 0x53, 0xAB},
    {12, 28, {0, 0, 0, 6}, 0x67, 0xAD},
    {16, 28, {0, 8, 5, 0}, 0x56, 0xAE},
    {2, 22, {0, 0, 4, 0}, 0x67, 0xAD},
    {6, 18, {6, 0, 0, 0}, 0x72, 0xAC},
    {8, 12, {0, 6, 0, 0}, 0x56, 0xAE},
    {14, 11, {4, 0, 0, 6}, 0x53, 0xAB},
    {14, 15, {0, 0, 10, 0}, 0x67, 0xAD},
    {24, 28, {0, 0, 0, 8}, 0x67, 0xAD},
};

static const u8 sWindDials[][2] = {{17, 35}, {4, 28}, {14, 27}, {5, 11}, {16, 13}, {26, 27}};
static const u16 sDialLooks[4] = {0x51, 0xAF, 0xB0, 0xB1};
