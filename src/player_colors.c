// The player's own colours: trim, jacket, hair and skin tone. Nothing is redrawn; whenever one of the player's palettes
// is loaded, each colour is recognised by its hue and moved to the chosen one with its light and shade kept.
#include "global.h"
#include "event_data.h"
#include "graphics.h"
#include "player_colors.h"
#include "palette.h"
#include "constants/rgb.h"

extern const u16 gTrainerPalette_Brendan[];
extern const u16 gTrainerPalette_May[];

struct ColorChoice
{
    const u8 *name;
    u8 r, g, b;
    u8 lift; // for pale colours, so the shaded parts don't turn muddy
};

static const struct ColorChoice sTrims[] =
{
    {COMPOUND_STRING("Original")},
    {COMPOUND_STRING("Cyan"),     5, 26, 28},
    {COMPOUND_STRING("Magenta"), 31, 11, 25},
    {COMPOUND_STRING("Crimson"), 31,  7,  9},
    {COMPOUND_STRING("Orange"),  31, 17,  4},
    {COMPOUND_STRING("Gold"),    31, 25,  6},
    {COMPOUND_STRING("Emerald"),  7, 28, 13},
    {COMPOUND_STRING("Violet"),  21, 11, 31},
    {COMPOUND_STRING("Silver"),  26, 28, 31},
};

static const struct ColorChoice sJackets[] =
{
    {COMPOUND_STRING("Original")},
    {COMPOUND_STRING("Black"),    8,  8, 10},
    {COMPOUND_STRING("White"),   28, 29, 31, 9},
    {COMPOUND_STRING("Crimson"), 21,  5,  7, 2},
    {COMPOUND_STRING("Royal"),    6, 11, 25, 2},
    {COMPOUND_STRING("Forest"),   5, 16,  9, 2},
    {COMPOUND_STRING("Violet"),  14,  7, 22, 2},
    {COMPOUND_STRING("Sand"),    25, 20, 13, 4},
};

static const struct ColorChoice sHairs[] =
{
    {COMPOUND_STRING("Original")},
    {COMPOUND_STRING("Black"),    8,  8, 11},
    {COMPOUND_STRING("Brown"),   16, 10,  6},
    {COMPOUND_STRING("Blond"),   29, 23, 12, 2},
    {COMPOUND_STRING("Red"),     23,  8,  6},
    {COMPOUND_STRING("Blue"),     8, 13, 25},
    {COMPOUND_STRING("White"),   27, 27, 30, 6},
};

static const struct ColorChoice sSkins[] =
{
    {COMPOUND_STRING("Original")},
    {COMPOUND_STRING("Light"),   31, 26, 23},
    {COMPOUND_STRING("Tan"),     29, 22, 16},
    {COMPOUND_STRING("Brown"),   23, 15, 10},
    {COMPOUND_STRING("Deep"),    17, 11,  8},
};

static const struct
{
    const u8 *name;
    const struct ColorChoice *choices;
    u8 count;
    u8 shift;
    u8 full; // brightest channel of the original colour that maps to the full chosen colour
} sParts[PLAYER_COLOR_COUNT] =
{
    [PLAYER_COLOR_TRIM]   = {COMPOUND_STRING("Trim"),   sTrims,   ARRAY_COUNT(sTrims),   0,  28},
    [PLAYER_COLOR_JACKET] = {COMPOUND_STRING("Jacket"), sJackets, ARRAY_COUNT(sJackets), 4,  12},
    [PLAYER_COLOR_HAIR]   = {COMPOUND_STRING("Hair"),   sHairs,   ARRAY_COUNT(sHairs),   8,  14},
    [PLAYER_COLOR_SKIN]   = {COMPOUND_STRING("Skin"),   sSkins,   ARRAY_COUNT(sSkins),   12, 30},
};

static EWRAM_DATA u16 sPalette[16] = {0};

u32 GetPlayerColor(u32 part)
{
    u32 choice = (VarGet(VAR_PLAYER_COLORS) >> sParts[part].shift) & 0xF;

    return choice < sParts[part].count ? choice : 0;
}

void ChangePlayerColor(u32 part, s32 delta)
{
    u32 choice = (GetPlayerColor(part) + sParts[part].count + delta) % sParts[part].count;
    u32 value = VarGet(VAR_PLAYER_COLORS) & ~(0xF << sParts[part].shift);

    VarSet(VAR_PLAYER_COLORS, value | (choice << sParts[part].shift));
}

const u8 *GetPlayerColorPartName(u32 part)
{
    return sParts[part].name;
}

const u8 *GetPlayerColorName(u32 part)
{
    return sParts[part].choices[GetPlayerColor(part)].name;
}

static u32 PartOfColor(s32 r, s32 g, s32 b, u32 gender)
{
    s32 top = max(r, max(g, b));

    if (gender == MALE ? (g >= r + 6 && b >= r + 6) : (r >= g + 8 && b >= g + 6))
        return PLAYER_COLOR_TRIM;
    if (r >= 14 && r > g && g >= b + 2 && r >= b + 6)
        return PLAYER_COLOR_SKIN;
    if (r >= 3 && b > r && g >= r && b >= g && b <= r + 5 && top <= 17)
        return PLAYER_COLOR_JACKET;
    if (g < r && g < b && abs(r - b) <= 2 && r <= g + 6 && top >= 5 && top <= 19)
        return PLAYER_COLOR_HAIR;
    return PLAYER_COLOR_COUNT;
}

// Battle pictures have their colours in fixed places: hoodie and hair share one gray there
static u32 PartOfTrainerPicColor(u32 i)
{
    if (i >= 2 && i <= 4)
        return PLAYER_COLOR_HAIR;
    if (i >= 6 && i <= 8)
        return PLAYER_COLOR_JACKET;
    if (i >= 9 && i <= 11)
        return PLAYER_COLOR_TRIM;
    if (i >= 12 && i <= 14)
        return PLAYER_COLOR_SKIN;
    return PLAYER_COLOR_COUNT;
}

// The palette in the player's colours. Use it right away: the next call overwrites it.
const u16 *RecolorPlayerPalette(const u16 *palette, u32 gender)
{
    if (VarGet(VAR_PLAYER_COLORS) == 0)
        return palette;
    sPalette[0] = palette[0];
    for (u32 i = 1; i < 16; i++)
    {
        s32 r = GET_R(palette[i]), g = GET_G(palette[i]), b = GET_B(palette[i]);
        bool32 isTrainerPic = (palette == gTrainerPalette_Brendan || palette == gTrainerPalette_May);
        u32 part = isTrainerPic ? PartOfTrainerPicColor(i) : PartOfColor(r, g, b, gender);
        u32 choice = part < PLAYER_COLOR_COUNT ? GetPlayerColor(part) : 0;

        sPalette[i] = palette[i];
        if (choice != 0)
        {
            const struct ColorChoice *color = &sParts[part].choices[choice];
            s32 light = max(r, max(g, b)) + color->lift;
            s32 full = sParts[part].full + color->lift;

            sPalette[i] = RGB(min(31, color->r * light / full), min(31, color->g * light / full), min(31, color->b * light / full));
        }
    }
    return sPalette;
}

// Battle pictures: only the hero the player is, never the other one
const u16 *RecolorTrainerPicPalette(const u16 *palette)
{
    if (gSaveBlock2Ptr != NULL && palette == (gSaveBlock2Ptr->playerGender == MALE ? gTrainerPalette_Brendan : gTrainerPalette_May))
        return RecolorPlayerPalette(palette, gSaveBlock2Ptr->playerGender);
    return palette;
}
