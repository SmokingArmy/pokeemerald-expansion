#include "global.h"
#include "event_data.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "main.h"
#include "mirror_world.h"
#include "palette.h"
#include "scanline_effect.h"
#include "script.h"
#include "constants/layouts.h"
#include "constants/rgb.h"
#include "constants/vars.h"
#include "data/mirror_border.h"

// The mirror world: a plain without end under ankle-deep water. The water shows the sky.
// Whoever loses the trail comes back to where he started.

extern const u8 Mirror_EventScript_Right[];
extern const u8 Mirror_EventScript_Lost[];
extern const u8 Mirror_EventScript_Around[];

#define LIGHT_COLORS 2 // the clear sky and the thin clouds, entries 2 and 3 of the palette

static EWRAM_DATA bool8 sLightOn = FALSE;
static EWRAM_DATA u32 sLightFade = 0;

// Water near you shows what is high above, water far away shows the horizon
static const u16 sLight[][LIGHT_COLORS] =
{
    {RGB(31, 24, 19), RGB(31, 28, 24)},
    {RGB(31, 20, 20), RGB(31, 25, 24)},
    {RGB(27, 16, 22), RGB(30, 21, 25)},
    {RGB(20, 13, 23), RGB(24, 17, 26)},
    {RGB(13, 11, 23), RGB(17, 14, 26)},
    {RGB(8, 9, 21), RGB(12, 12, 24)},
};

bool32 InMirrorWorld(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_MIRROR_PLAIN || gMapHeader.mapLayoutId == LAYOUT_MIRROR_STATION;
}

u16 GetMirrorBorderBlock(s32 x, s32 y)
{
    const u16 *border = gMapHeader.mapLayoutId == LAYOUT_MIRROR_PLAIN ? sMirrorBorder_Plain : sMirrorBorder_Station;

    return border[((x - MAP_OFFSET) & 7) + ((y - MAP_OFFSET) & 3) * 8] | MAPGRID_IMPASSABLE | (3 << MAPGRID_ELEVATION_SHIFT);
}

static u32 Mix(u32 a, u32 b, u32 part, u32 whole)
{
    return (a * (whole - part) + b * part + whole / 2) / whole;
}

static u16 MixColor(u16 a, u16 b, u32 part, u32 whole)
{
    return RGB(Mix(GET_R(a), GET_R(b), part, whole), Mix(GET_G(a), GET_G(b), part, whole), Mix(GET_B(a), GET_B(b), part, whole));
}

// One pair of colours for every line of the screen, faded along with everything else
static void PaintLight(void)
{
    const u32 span = DISPLAY_HEIGHT / (ARRAY_COUNT(sLight) - 1);

    for (u32 line = 0; line < DISPLAY_HEIGHT; line++)
    {
        for (u32 i = 0; i < LIGHT_COLORS; i++)
        {
            u16 color = MixColor(sLight[line / span][i], sLight[line / span + 1][i], line % span, span);

            if (gPaletteFade.y != 0)
                color = MixColor(color, gPaletteFade.blendColor, gPaletteFade.y, 16);
            gScanlineEffectRegBuffers[0][line * 2 + i] = color;
            gScanlineEffectRegBuffers[1][line * 2 + i] = color;
        }
    }
}

// Every frame on the map
void UpdateMirrorLight(void)
{
    u32 palette = gMapHeader.mapLayoutId == LAYOUT_MIRROR_PLAIN ? MIRROR_PALETTE_PLAIN : MIRROR_PALETTE_STATION;
    u32 fade = 1 + gPaletteFade.y + (gPaletteFade.blendColor << 8);
    struct ScanlineEffectParams params =
    {
        .dmaDest = (volatile u16 *)(BG_PLTT + PLTT_SIZEOF(BG_PLTT_ID(palette) + 2)),
        .dmaControl = SCANLINE_EFFECT_DMACNT_32BIT,
        .initState = 1,
    };

    if (gMain.inBattle || gScanlineEffect.state == 3 || (!sLightOn && gScanlineEffect.state != 0))
        return;
    if (fade != sLightFade || !sLightOn || gScanlineEffect.state == 0)
    {
        sLightFade = fade;
        PaintLight();
    }
    if (gScanlineEffect.state == 0)
    {
        gScanlineEffect.srcBuffer = 0;
        ScanlineEffect_SetParams(params);
    }
    sLightOn = TRUE;
}

// A battle needs the lines of the screen for itself
void StopMirrorLight(void)
{
    if (!InMirrorWorld() || !sLightOn)
        return;
    sLightOn = FALSE;
    gScanlineEffect.state = 0;
    DmaStop(0);
}

static const struct {u8 left, top, right, bottom, way;} sPlains[] = // way: the one direction that leads on
{
    {7, 8, 33, 26, DIR_WEST},
    {7, 40, 33, 58, DIR_NORTH},
    {7, 72, 33, 90, DIR_EAST},
};

bool32 TryCrossMirrorEdge(void)
{
    s32 x = gSaveBlock1Ptr->pos.x, y = gSaveBlock1Ptr->pos.y;

    if (gMapHeader.mapLayoutId == LAYOUT_MIRROR_STATION)
    {
        // A small world: leave it on one side and you come in on the other
        if (x >= 2 && x < 44 && y >= 5 && y < 35)
            return FALSE;
        gSpecialVar_0x8004 = x < 2 ? 43 : x >= 44 ? 2 : x;
        gSpecialVar_0x8005 = y < 5 ? 34 : y >= 35 ? 5 : y;
        ScriptContext_SetupScript(Mirror_EventScript_Around);
        return TRUE;
    }
    if (gMapHeader.mapLayoutId != LAYOUT_MIRROR_PLAIN)
        return FALSE;
    for (u32 i = 0; i < ARRAY_COUNT(sPlains); i++)
    {
        u32 way;

        if (y < sPlains[i].top - 6 || y >= sPlains[i].bottom + 6)
            continue;
        way = x < sPlains[i].left ? DIR_WEST : x >= sPlains[i].right ? DIR_EAST : y < sPlains[i].top ? DIR_NORTH : y >= sPlains[i].bottom ? DIR_SOUTH : DIR_NONE;
        if (way == DIR_NONE)
            return FALSE;
        gSpecialVar_0x8004 = i;
        gSpecialVar_0x8005 = sPlains[i].top + 16; // where you start on this one
        ScriptContext_SetupScript(way == sPlains[i].way ? Mirror_EventScript_Right : Mirror_EventScript_Lost);
        return TRUE;
    }
    return FALSE;
}
