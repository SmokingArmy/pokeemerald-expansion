#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "money.h"
#include "neon_delivery.h"
#include "overworld.h"
#include "palette.h"
#include "random.h"
#include "script.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "trig.h"
#include "constants/region_map_sections.h"
#include "constants/songs.h"
#include "constants/vars.h"

// SKY DELIVERY: three parcels, three people in Neon City, one clock.
// VAR_NEON_DELIVERY holds who is waiting (1..8), 100 + seconds left once all three
// are delivered, 99 when the clock ran out, 0 with no job. The clock itself is never saved.

#define PARCELS 3
#define TAG_PANEL 0x5D10
#define TAG_ARROW 0x5D11
#define DELIVERY_LATE 99
#define DELIVERY_PAID_BASE 100

struct Customer
{
    u8 x, y;
    const u8 *name;
};

// In the order the scripts of the map number them
static const struct Customer sCustomers[] =
{
    {21, 15, COMPOUND_STRING("the boy at the HOTEL")},
    {7,  14, COMPOUND_STRING("the girl in the GARDEN")},
    {10, 30, COMPOUND_STRING("the boy by the KARAOKE bar")},
    {48, 46, COMPOUND_STRING("the girl at the RECORD STORE")},
    {60, 35, COMPOUND_STRING("the engineer by BOLT")},
    {38, 16, COMPOUND_STRING("the girl near the GYM")},
    {35, 37, COMPOUND_STRING("the scientist at the PLANET")},
    {9,  46, COMPOUND_STRING("the man at the NOODLE bar")},
};

static const u32 sPanel_Gfx[] = INCGFX_U32("graphics/neon_delivery/panel.png", ".4bpp");
static const u32 sCells_Gfx[] = INCGFX_U32("graphics/neon_delivery/cells.png", ".4bpp");
static const u32 sArrow_Gfx[] = INCGFX_U32("graphics/neon_delivery/arrow.png", ".4bpp");
static const u16 sDelivery_Pal[] = INCGFX_U16("graphics/neon_delivery/panel.png", ".gbapal");

static const struct SpriteSheet sSheet_Panel = {sPanel_Gfx, sizeof(sPanel_Gfx), TAG_PANEL};
static const struct SpriteSheet sSheet_Arrow = {sArrow_Gfx, sizeof(sArrow_Gfx), TAG_ARROW};
static const struct SpritePalette sPalette = {sDelivery_Pal, TAG_PANEL};
static const struct OamData sOam_Panel = {.shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 0};
static const struct OamData sOam_Arrow = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 0};

static EWRAM_DATA u16 sFrames = 0; // left on the clock; 0 = not running
static EWRAM_DATA u8 sRoute[PARCELS] = {0};
static EWRAM_DATA u8 sDone = 0;
static EWRAM_DATA u8 sShown = 0;

static void SpriteCB_Panel(struct Sprite *sprite)
{
    if (sFrames == 0)
        DestroySpriteAndFreeResources(sprite);
}

static void SpriteCB_Arrow(struct Sprite *sprite)
{
    const struct Customer *customer = &sCustomers[sRoute[sDone] - 1];
    s16 x, y;
    s32 left, top, frame = 0;

    if (sFrames == 0 || sDone >= PARCELS)
    {
        DestroySpriteAndFreeResources(sprite);
        return;
    }
    sprite->invisible = ArePlayerFieldControlsLocked(); // never over a text box
    // Over the head when in sight, else at the edge of the screen on that side
    SetSpritePosToMapCoords(customer->x + MAP_OFFSET, customer->y + MAP_OFFSET, &x, &y);
    left = x + 8 + gSpriteCoordOffsetX;
    top = y - 22 + gSpriteCoordOffsetY;
    if (top < 14)
        frame = 1, top = 14;
    else if (top > 148)
        frame = 0, top = 148;
    if (left < 12)
        frame = 2, left = 12;
    else if (left > 228)
        frame = 3, left = 228;
    if (left > 170 && top < 44) // clear of the clock
        top = 44;
    sprite->x = left;
    sprite->y = top;
    sprite->data[0]++;
    sprite->x2 = sprite->y2 = 0;
    if (frame < 2)
        sprite->y2 = Sin((sprite->data[0] * 6) & 0xFF, 3);
    else
        sprite->x2 = Sin((sprite->data[0] * 6) & 0xFF, 3);
    sprite->oam.tileNum = GetSpriteTileStartByTag(TAG_ARROW) + frame * 4;
}

static void PutCell(u32 column, u32 cell)
{
    u32 tile = GetSpriteTileStartByTag(TAG_PANEL);
    CpuCopy32((const u8 *)sCells_Gfx + cell * 64, (void *)(OBJ_VRAM0 + (tile + 8 + column) * 32), 32);
    CpuCopy32((const u8 *)sCells_Gfx + cell * 64 + 32, (void *)(OBJ_VRAM0 + (tile + 16 + column) * 32), 32);
}

static void DrawPanel(u32 seconds)
{
    u32 i, red = seconds <= 10 ? 10 : 0;

    PutCell(3, red + seconds / 10);
    PutCell(4, red + seconds % 10);
    for (i = 0; i < PARCELS; i++)
        PutCell(5 + i, (i == PARCELS - 1 ? 22 : 20) + (i < sDone));
}

static bool32 Exists(SpriteCallback callback)
{
    u32 i;
    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == callback)
            return TRUE;
    return FALSE;
}

static void AddHudSprite(const struct SpriteSheet *sheet, const struct OamData *oam, SpriteCallback callback, s32 x, s32 y)
{
    struct SpriteTemplate template = gDummySpriteTemplate;

    if (GetSpriteTileStartByTag(sheet->tag) == TAG_NONE)
        LoadSpriteSheet(sheet);
    if (IndexOfSpritePaletteTag(TAG_PANEL) == 0xFF)
        LoadSpritePalette(&sPalette);
    if (GetSpriteTileStartByTag(sheet->tag) == TAG_NONE || IndexOfSpritePaletteTag(TAG_PANEL) == 0xFF)
        return;
    template.tileTag = sheet->tag;
    template.paletteTag = TAG_PANEL;
    template.oam = oam;
    template.callback = callback;
    CreateSprite(&template, x, y, 0);
}

static bool32 InNeonCity(void)
{
    return gMapHeader.regionMapSectionId == MAPSEC_NEON_CITY;
}

void NeonDelivery_Update(void)
{
    u32 state = VarGet(VAR_NEON_DELIVERY);
    u32 seconds;

    if (state == 0 || state >= DELIVERY_LATE)
    {
        sFrames = 0;
        return;
    }
    if (sFrames == 0 || !InNeonCity()) // loaded from a save, or left the city: the job is off
    {
        sFrames = 0;
        VarSet(VAR_NEON_DELIVERY, 0);
        return;
    }
    if (gPaletteFade.active)
        return;
    if (!Exists(SpriteCB_Panel))
    {
        AddHudSprite(&sSheet_Panel, &sOam_Panel, SpriteCB_Panel, 204, 18);
        sShown = 0xFF;
    }
    if (gMapHeader.mapType != MAP_TYPE_INDOOR && !Exists(SpriteCB_Arrow))
        AddHudSprite(&sSheet_Arrow, &sOam_Arrow, SpriteCB_Arrow, 120, 80);
    if (!ArePlayerFieldControlsLocked())
        sFrames--;
    seconds = (sFrames + 59) / 60;
    if (seconds != sShown && GetSpriteTileStartByTag(TAG_PANEL) != TAG_NONE)
    {
        if (seconds <= 10 && sShown != 0xFF)
            PlaySE(SE_BALL);
        sShown = seconds;
        DrawPanel(seconds);
    }
    if (sFrames == 0)
    {
        VarSet(VAR_NEON_DELIVERY, DELIVERY_LATE);
        PlaySE(SE_FAILURE);
        ScriptContext_SetupScript(NeonDelivery_EventScript_Late);
    }
}

// Picks the round and starts the clock. STR_VAR_1: the first customer
void NeonDelivery_Start(void)
{
    u32 i, j, id, distance = 0;
    s32 x = 48, y = 39;

    for (i = 0; i < PARCELS; i++)
    {
        do
        {
            id = 1 + Random() % ARRAY_COUNT(sCustomers);
            for (j = 0; j < i && sRoute[j] != id; j++)
                ;
        } while (j < i);
        sRoute[i] = id;
        distance += abs(sCustomers[id - 1].x - x) + abs(sCustomers[id - 1].y - y);
        x = sCustomers[id - 1].x;
        y = sCustomers[id - 1].y;
    }
    sDone = 0;
    sShown = 0xFF;
    sFrames = min(99, 15 + distance / 3) * 60;
    VarSet(VAR_NEON_DELIVERY, sRoute[0]);
    StringCopy(gStringVar1, sCustomers[sRoute[0] - 1].name);
}

// VAR_RESULT: parcels left. STR_VAR_1: the next customer
void NeonDelivery_HandOver(void)
{
    sDone++;
    gSpecialVar_Result = PARCELS - sDone;
    sShown = 0xFF;
    if (sDone < PARCELS)
    {
        VarSet(VAR_NEON_DELIVERY, sRoute[sDone]);
        StringCopy(gStringVar1, sCustomers[sRoute[sDone] - 1].name);
    }
    else
    {
        VarSet(VAR_NEON_DELIVERY, DELIVERY_PAID_BASE + (sFrames + 59) / 60);
    }
}

// VAR_RESULT: the pay for a finished round. STR_VAR_1: the same in digits
void NeonDelivery_Pay(void)
{
    gSpecialVar_Result = 600 + (VarGet(VAR_NEON_DELIVERY) - DELIVERY_PAID_BASE) * 20;
    ConvertIntToDecimalStringN(gStringVar1, gSpecialVar_Result, STR_CONV_MODE_LEFT_ALIGN, 5);
    AddMoney(&gSaveBlock1Ptr->money, gSpecialVar_Result);
    VarSet(VAR_NEON_DELIVERY, 0);
}
