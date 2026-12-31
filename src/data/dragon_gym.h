// Written by docs/build_scripts/dragym: the beds of the old dragon (tail first, in squares of 2x2) and what it looks like
#define DRAGON_FIRST_BED 2

static const u8 sBeds[][15][2] =
{
    {{9, 13}, {8, 13}, {7, 13}, {7, 12}, {7, 11}, {7, 10}, {7, 9}, {6, 9}, {5, 9}, {4, 9}, {3, 9}, {2, 9}, {1, 9}, {1, 8}},
    {{7, 15}, {6, 15}, {5, 15}, {5, 14}, {4, 14}, {3, 14}, {2, 14}, {1, 14}, {1, 13}, {1, 12}, {1, 11}, {1, 10}, {1, 9}, {1, 8}},
    {{7, 4}, {7, 5}, {7, 6}, {7, 7}, {7, 8}, {8, 8}, {8, 9}, {8, 10}, {9, 10}, {10, 10}, {11, 10}, {11, 11}, {11, 12}, {11, 13}},
    {{1, 3}, {2, 3}, {3, 3}, {4, 3}, {5, 3}, {6, 3}, {7, 3}, {8, 3}, {9, 3}, {10, 3}, {10, 4}, {11, 4}, {11, 5}},
};

static const u8 sBedLength[] = {14, 14, 14, 13};

static const u16 sDragonPieces[][4] =
{
    {0x81, 0x82, 0x81, 0x82}, // NS
    {0x83, 0x83, 0x96, 0x96}, // EW
    {0x84, 0x85, 0x97, 0x98}, // NE
    {0x86, 0x87, 0x99, 0x9A}, // ES
    {0x88, 0x89, 0x9B, 0x9C}, // SW
    {0x8A, 0x8B, 0x9D, 0x9E}, // NW
    {0x8C, 0x8D, 0x9F, 0xA0}, // HN
    {0x8E, 0x8F, 0xA1, 0xA2}, // HE
    {0x90, 0x91, 0xA3, 0xA4}, // HS
    {0x92, 0x93, 0xA5, 0xA6}, // HW
    {0x94, 0x95, 0xA7, 0xA8}, // TN
    {0xA9, 0xAA, 0xAF, 0xB0}, // TE
    {0xAB, 0xAC, 0xB1, 0xB2}, // TS
    {0xAD, 0xAE, 0xB3, 0xB4}, // TW
};
