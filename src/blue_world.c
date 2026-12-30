#include "global.h"
#include "battle.h"
#include "bg.h"
#include "blue_world.h"
#include "silver_world.h"
#include "event_data.h"
#include "main.h"
#include "overworld.h"
#include "palette.h"
#include "constants/event_objects.h"
#include "constants/map_groups.h"
#include "constants/rgb.h"
#include "constants/vars.h"

// The world with four shades: everything there is drawn in the colours of the first handheld,
// only the player, the Pokemon of the player and the Nexus Device keep theirs.

#define BLUE_IN_COLOR 6 // VAR_BLUE_STATE: from here on the colours have come to that world

static const u16 sShades[] = {RGB(28, 31, 26), RGB(17, 24, 14), RGB(6, 13, 10), RGB(1, 3, 4)};
static const u32 sBox_Gfx[] = INCGFX_U32("graphics/text_window/blue_message.png", ".4bpp");
static const u32 sWindow_Gfx[] = INCGFX_U32("graphics/text_window/blue_window.png", ".4bpp");
static const u16 sBox_Pal[] = INCGFX_U16("graphics/text_window/blue_message.png", ".gbapal");
const u16 gBlueBloomPalette[] = INCGFX_U16("graphics/object_events/palettes/blue/flower_color.pal", ".gbapal");

// The same order as OBJ_EVENT_PAL_TAG_BLUE_BOY and so on
static const u16 sColors[][16] =
{
    INCGFX_U16("graphics/object_events/palettes/blue/boy_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/kid_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/girl_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/lady_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/old_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/gramps_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/medium_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/nurse_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/cubone_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/marowak_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/snorlax_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/gastly_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/ghost_color.pal", ".gbapal"),
    INCGFX_U16("graphics/object_events/palettes/blue/flower_color.pal", ".gbapal"),
};

bool32 InBlueWorld(void)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_BLUE_TOWN);
}

const u16 *BlueWorld_GetColorPalette(u16 tag)
{
    if (tag < OBJ_EVENT_PAL_TAG_BLUE_BOY || tag >= OBJ_EVENT_PAL_TAG_BLUE_BOY + ARRAY_COUNT(sColors) || VarGet(VAR_BLUE_STATE) < BLUE_IN_COLOR)
        return NULL;
    return sColors[tag - OBJ_EVENT_PAL_TAG_BLUE_BOY];
}

const u16 *BlueWorld_Shades(const u16 *palette, u16 *buffer, u32 count)
{
    for (u32 i = 0; i < count; i++)
    {
        u32 light = GET_R(palette[i]) * 77 + GET_G(palette[i]) * 151 + GET_B(palette[i]) * 28;

        light /= 256;
        buffer[i] = sShades[light >= 24 ? 0 : light >= 15 ? 1 : light >= 7 ? 2 : 3];
    }
    return buffer;
}

const u16 *BlueWorld_BattlePalette(const u16 *palette, u16 *buffer, const void *enemyPic)
{
    if (enemyPic != NULL && InSilverWorld())
        return SilverWorld_FourColors(palette, buffer, enemyPic);
    if (enemyPic == NULL || !InBlueWorld())
        return palette;
    return BlueWorld_Shades(palette, buffer, 16);
}

// Battles there happen on an empty screen
void BlueWorld_BlankBattleBg(void)
{
    if (InSilverWorld())
        FillPalette(RGB_WHITE, BG_PLTT_ID(2), 3 * PLTT_SIZE_4BPP);
    if (InBlueWorld())
        FillPalette(sShades[0], BG_PLTT_ID(2), 3 * PLTT_SIZE_4BPP);
}

// Paper, ink and the soft shadow of the letters, like sBox_Pal
static const u16 sSilverBox_Pal[16] =
{
    RGB(0, 31, 0), RGB(31, 31, 31), RGB(3, 2, 3), RGB(24, 23, 22), RGB(13, 12, 13), RGB(3, 2, 3), RGB(24, 23, 22), RGB(31, 31, 31), RGB(13, 12, 13),
    RGB(3, 2, 3), RGB(3, 2, 3), RGB(3, 2, 3), RGB(3, 2, 3), RGB(3, 2, 3), RGB(3, 2, 3), RGB(3, 2, 3),
};

static bool32 InTheField(void)
{
    return InOldWorld() && !gMain.inBattle && gMain.callback2 == CB2_Overworld;
}

bool32 BlueWorld_LoadMessageBox(u32 bg, u16 tile, u8 paletteOffset)
{
    if (!InTheField())
        return FALSE;
    LoadBgTiles(bg, sBox_Gfx, 0x1C0, tile);
    LoadPalette(InSilverWorld() ? sSilverBox_Pal : sBox_Pal, paletteOffset, PLTT_SIZE_4BPP);
    return TRUE;
}

bool32 BlueWorld_LoadWindow(u32 bg, u16 tile, u8 paletteOffset)
{
    if (!InTheField())
        return FALSE;
    LoadBgTiles(bg, sWindow_Gfx, 0x120, tile);
    LoadPalette(InSilverWorld() ? sSilverBox_Pal : sBox_Pal, paletteOffset, PLTT_SIZE_4BPP);
    return TRUE;
}
