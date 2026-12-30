#include "global.h"
#include "field_weather.h"
#include "fieldmap.h"
#include "palette.h"
#include "region_grass.h"
#include "constants/layouts.h"
#include "constants/rgb.h"

// Every part of the home world has grass and trees of its own colour. The maps share one set of tiles;
// only the greens change, step by step while you walk, so there is never a line between two regions.
// To give a map a colour: add a line to sPatches. To add a colour: add a line to sStyles.
// (The valley of Willowmere has its colours in its own tilesets. docs/build_scripts/grass/prev.py shows pictures.)

enum
{
    STYLE_HOME, // Evermere: the colours as they are drawn
    STYLE_AUTUMN,
    STYLE_COAST,
    STYLE_FOREST,
};

// new red = (red * rr + green * rg) / 16, new green = green * gg / 16, new blue = (blue * bb + green * bg) / 16
struct Style { u8 rr, rg, gg, bb, bg; };

static const struct Style sStyles[] =
{
    [STYLE_HOME]   = {16, 0, 16, 16, 0},
    [STYLE_AUTUMN] = {5, 12, 15, 11, 0},
    [STYLE_COAST]  = {14, 1, 16, 16, 3},
    [STYLE_FOREST] = {11, 0, 15, 11, 0},
};

// Between the rows "from" and "to" the colour grows from "weightFrom" to "weightTo" (0 to 16)
struct Patch { u16 layout; u8 style; s8 from, to; u8 weightFrom, weightTo; };

static const struct Patch sPatches[] =
{
    {LAYOUT_ROUTE101,        STYLE_AUTUMN, 8, 42, 14, 0},
    {LAYOUT_OLDALE_TOWN,     STYLE_AUTUMN, 0, 1, 14, 14},
    {LAYOUT_ROUTE102,        STYLE_FOREST, 15, 27, 16, 0},
    {LAYOUT_ROUTE102,        STYLE_AUTUMN, 28, 42, 0, 14},
    {LAYOUT_ROUTE103_COAST,  STYLE_COAST, 20, 46, 0, 16},
    {LAYOUT_TIDEHAVEN,       STYLE_COAST, 0, 1, 16, 16},
    {LAYOUT_SIGNAL_PLATFORM, STYLE_COAST, 0, 1, 16, 16},
};

// The greens of the shared tiles
static const u16 sGreens[] =
{
    RGB(16, 29, 22), RGB(20, 28, 17), RGB(18, 26, 16), RGB(18, 24, 16), RGB(11, 25, 16), RGB(9, 22, 15),
    RGB(8, 20, 12), RGB(4, 21, 12), RGB(6, 18, 11), RGB(5, 15, 11), RGB(5, 13, 10), RGB(5, 10, 9),
};

static EWRAM_DATA u8 sStyle = STYLE_HOME;
static EWRAM_DATA u8 sWeight = 0;

static void FindStyle(u32 *style, u32 *weight)
{
    u32 i;
    s32 y = gSaveBlock1Ptr->pos.y;

    *style = STYLE_HOME;
    *weight = 0;
    for (i = 0; i < ARRAY_COUNT(sPatches); i++)
    {
        const struct Patch *patch = &sPatches[i];
        s32 w;

        if (patch->layout != gMapHeader.mapLayoutId)
            continue;
        if (y <= patch->from)
            w = patch->weightFrom;
        else if (y >= patch->to)
            w = patch->weightTo;
        else
            w = patch->weightFrom + (patch->weightTo - patch->weightFrom) * (y - patch->from) / (patch->to - patch->from);
        if (w > *weight)
        {
            *style = patch->style;
            *weight = w;
        }
    }
}

static u16 TintColor(u16 color, const struct Style *style, u32 weight)
{
    s32 r = GET_R(color), g = GET_G(color), b = GET_B(color);
    s32 nr = min(31, (r * style->rr + g * style->rg) / 16);
    s32 ng = min(31, g * style->gg / 16);
    s32 nb = min(31, (b * style->bb + g * style->bg) / 16);

    r += (nr - r) * (s32)weight / 16;
    g += (ng - g) * (s32)weight / 16;
    b += (nb - b) * (s32)weight / 16;
    return RGB(r, g, b);
}

static bool32 IsSharedGreen(u16 color)
{
    u32 i;

    if (GET_G(color) <= GET_R(color) || GET_G(color) < GET_B(color))
        return FALSE;
    for (i = 0; i < ARRAY_COUNT(sGreens); i++)
    {
        if (sGreens[i] == (color & 0x7FFF))
            return TRUE;
    }
    return FALSE;
}

// Called whenever colours of a tileset are loaded, with the style of the place the player stands on
void RegionGrass_ColorTileset(const u16 *source, u32 offset, u32 count, bool32 fadedToo)
{
    u32 i, style, weight;

    FindStyle(&style, &weight);
    sStyle = style;
    sWeight = weight;
    if (weight == 0)
        return;
    for (i = 0; i < count; i++)
    {
        if (!IsSharedGreen(source[i]))
            continue;
        gPlttBufferUnfaded[offset + i] = TintColor(source[i], &sStyles[style], weight);
        if (fadedToo)
            gPlttBufferFaded[offset + i] = gPlttBufferUnfaded[offset + i];
    }
}

// Every frame; does something only when the player has walked into another shade
void RegionGrass_Update(void)
{
    u32 pal, i, style, weight;
    u32 numPrimary;

    FindStyle(&style, &weight);
    if (style == sStyle && weight == sWeight)
        return;
    if (gPaletteFade.active)
        return;
    sStyle = style;
    sWeight = weight;
    numPrimary = GetNumPalsInPrimary(gMapHeader.mapLayout);
    for (pal = 0; pal < NUM_PALS_TOTAL; pal++)
    {
        const struct Tileset *tileset = pal < numPrimary ? gMapHeader.mapLayout->primaryTileset : gMapHeader.mapLayout->secondaryTileset;
        const u16 *source = tileset->palettes[pal];
        bool32 changed = FALSE;

        for (i = 1; i < 16; i++)
        {
            if (IsSharedGreen(source[i]))
            {
                gPlttBufferUnfaded[BG_PLTT_ID(pal) + i] = TintColor(source[i], &sStyles[style], weight);
                changed = TRUE;
            }
        }
        if (changed)
            ApplyWeatherColorMapToPals(pal, 1);
    }
}

// For battle backgrounds and the blades around your feet: all their greens, not only the shared ones
bool32 RegionGrass_Tint(const u16 *source, u16 *dest, u32 count)
{
    u32 i, style, weight;

    FindStyle(&style, &weight);
    if (weight == 0)
        return FALSE;
    for (i = 0; i < count; i++)
    {
        s32 r = GET_R(source[i]), g = GET_G(source[i]), b = GET_B(source[i]);

        dest[i] = source[i];
        if (g > r + 1 && g > b + 1 && b * 5 < g * 4)
            dest[i] = TintColor(source[i], &sStyles[style], weight);
    }
    return TRUE;
}
