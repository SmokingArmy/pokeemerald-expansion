// LIVE ARENA: battles without turns. Inspired by Alimation's real-time FireRed battles; the code and rules are our own.
// The D-pad moves your POKéMON around the ring, its four moves are on A, B, L and R.
// What a move does here follows from what it is: a physical move is a lunge that nothing can hurt you in, a special move
// is a shot, a move that hits everybody bursts in all directions, and a status move puts up a shield.
#include "global.h"
#include "battle_anim.h"
#include "battle_util.h"
#include "bg.h"
#include "decompress.h"
#include "difficulty.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_screen_effect.h"
#include "field_weather.h"
#include "gpu_regs.h"
#include "international_string_util.h"
#include "live_arena.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "move.h"
#include "overworld.h"
#include "palette.h"
#include "pokemon.h"
#include "random.h"
#include "scanline_effect.h"
#include "script.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "trig.h"
#include "util.h"
#include "window.h"
#include "constants/battle_anim.h"
#include "constants/event_object_movement.h"
#include "constants/event_objects.h"
#include "constants/rgb.h"
#include "constants/songs.h"

#define TAG_PROPS    0x5600
#define TAG_WARNING  0x5601
#define TAG_SHADOW   0x5602
#define TAG_SHIELD   0x5603

#define MAX_FOES     4
#define FIGHTERS     (MAX_FOES + 1) // the player's POKéMON is number 0
#define SHOTS        14
#define FLASHES      6
#define FOE_FX       2
#define FX_SLOTS     (MAX_MON_MOVES + FOE_FX)

// Where the feet may be
#define RING_LEFT    20
#define RING_RIGHT   219
#define RING_TOP     52
#define RING_BOTTOM  125
#define RING_CORNER  20

#define SHIELD_TIME  130
#define BOSS_EVERY   5

enum { WIN_TOP, WIN_MOVES, WIN_BIG };
enum { STATE_ANNOUNCE, STATE_FIGHT, STATE_CLEARED, STATE_OVER, STATE_LEAVING };
enum { FOE_APPEARS, FOE_MOVES, FOE_WINDS_UP, FOE_DASHES, FOE_FALLS };
enum { KIND_CHASER, KIND_SHOOTER, KIND_DASHER };
enum { ACT_NONE, ACT_STRIKE, ACT_SHOT, ACT_BURST, ACT_SHIELD };

struct Fx
{
    u16 tag;
    u8 size;    // in tiles, both ways
    u8 frames;
};

struct Foe
{
    u16 species;
    u8 kind;
};

struct Fighter
{
    bool8 used;
    u8 kind;
    u8 state;
    u8 timer;
    u8 facing;
    u8 hurt;        // frames in which nothing else can hurt it
    u8 fx;
    bool8 boss;
    bool8 moving;
    u8 slowness;    // how long until it attacks again, a little different for everybody
    u8 sprite;
    u8 bar;
    u8 shadow;
    u8 warning;
    u16 species;
    s16 hp;
    s16 maxHp;
    s16 wait;
    s32 x, y;       // 24.8, the feet
    s32 vx, vy;     // 24.8, only while it is thrown or dashes
};

struct Shot
{
    bool8 used;
    bool8 ours;
    bool8 pierces;
    u8 fx;
    u8 life;
    u8 type;
    u8 sprite;
    u8 struck;      // bits of the fighters it has gone through
    s16 power;
    s32 x, y, vx, vy;
};

struct Slot
{
    u16 move;
    u8 action;
    u8 type;
    u8 fx;
    u8 shownBar;
    s16 power;      // what it takes off, before types
    u16 wait;
    u16 fullWait;
};

struct LiveArena
{
    MainCallback exitCallback;
    u8 state;
    u8 partySlot;
    u8 wave;
    u8 toCome;      // foes of this wave that are still outside
    u8 alive;
    u8 strike;      // frames left of a lunge
    u8 strikeSlot;
    u8 struck;
    u8 shield;
    u8 shieldSprite;
    u8 combo;
    u8 comboTimer;
    u8 foeCount;    // kinds of foes in this wave
    u8 shownHp;
    bool8 newBest;
    bool8 scoreShown;
    u16 timer;
    u16 nextFoe;
    u16 score;
    struct Foe foes[2];
    struct Fx fx[FX_SLOTS];
    struct Slot slots[MAX_MON_MOVES];
    struct Fighter fighters[FIGHTERS];
    struct Shot shots[SHOTS];
    u8 flashSprites[FLASHES];
    u8 flashTimers[FLASHES];
    u16 tilemaps[2][0x400];
    s16 usualHit;   // what a good hit of this POKéMON takes off: sets how much the others can take
    s16 walkSpeed;
};

static EWRAM_DATA struct LiveArena *sArena = NULL;

static const u32 sRing_Gfx[] = INCBIN_U32("graphics/live_arena/ring_tiles.bin");
static const u16 sRing_Map[] = INCBIN_U16("graphics/live_arena/ring_map.bin");
static const u16 sRing_Pal[] = INCGFX_U16("graphics/live_arena/ring.pal", ".gbapal");
static const u32 sBar_Gfx[] = INCGFX_U32("graphics/live_arena/hp_bar.png", ".4bpp", "-mwidth 4 -mheight 1");
static const u32 sWarning_Gfx[] = INCGFX_U32("graphics/live_arena/warning.png", ".4bpp");
static const u32 sShadow_Gfx[] = INCGFX_U32("graphics/live_arena/shadow.png", ".4bpp");
static const u32 sShield_Gfx[] = INCGFX_U32("graphics/live_arena/shield.png", ".4bpp");
static const u16 sProps_Pal[] = INCGFX_U16("graphics/live_arena/props.pal", ".gbapal");

// 1 panel, 2 bright edge, 3 white, 4 text shadow, 5 empty bar, 6 green, 7 yellow, 8 red, 9 ready, 10 charging, 11 grey
static const u16 sPanel_Pal[16] =
{
    RGB(0, 0, 0), RGB(1, 2, 5), RGB(9, 30, 18), RGB(31, 31, 31), RGB(4, 9, 16), RGB(5, 7, 13), RGB(11, 28, 17), RGB(31, 26, 7), RGB(30, 9, 9), RGB(3, 13, 12), RGB(5, 9, 17), RGB(17, 20, 24),
};
static const u8 sTextColor_White[] = {TEXT_COLOR_TRANSPARENT, 3, 4};
static const u8 sTextColor_Dim[] = {TEXT_COLOR_TRANSPARENT, 11, 4};
static const u8 sTextColor_Bright[] = {TEXT_COLOR_TRANSPARENT, 2, 4};
static const u8 sTextColor_Gold[] = {TEXT_COLOR_TRANSPARENT, 7, 4};

STATIC_ASSERT(sizeof(sRing_Map) == 0x400 * sizeof(u16), LiveArenaRingMapIsOneScreen);

static const struct BgTemplate sBgTemplates[] =
{
    {.bg = 0, .charBaseIndex = 3, .mapBaseIndex = 31, .priority = 0},
    {.bg = 1, .charBaseIndex = 0, .mapBaseIndex = 30, .priority = 3, .paletteMode = 1},
};

static const struct WindowTemplate sWindowTemplates[] =
{
    [WIN_TOP] =   {.bg = 0, .tilemapLeft = 0, .tilemapTop = 0,  .width = 30, .height = 2, .paletteNum = 15, .baseBlock = 1},
    [WIN_MOVES] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 17, .width = 30, .height = 3, .paletteNum = 15, .baseBlock = 61},
    [WIN_BIG] =   {.bg = 0, .tilemapLeft = 5, .tilemapTop = 7,  .width = 20, .height = 7, .paletteNum = 15, .baseBlock = 151},
    DUMMY_WIN_TEMPLATE,
};

static const struct SpriteSheet sSheets[] =
{
    {sBar_Gfx, sizeof(sBar_Gfx), TAG_PROPS},
    {sWarning_Gfx, sizeof(sWarning_Gfx), TAG_WARNING},
    {sShadow_Gfx, sizeof(sShadow_Gfx), TAG_SHADOW},
    {sShield_Gfx, sizeof(sShield_Gfx), TAG_SHIELD},
    {}
};
static const struct SpritePalette sPropsPalette = {sProps_Pal, TAG_PROPS};

static const struct OamData sOam_32x32 = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};
static const struct OamData sOam_16x16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
static const struct OamData sOam_32x8 = {.shape = SPRITE_SHAPE(32x8), .size = SPRITE_SIZE(32x8), .priority = 1};
static const struct OamData sOam_16x8 = {.shape = SPRITE_SHAPE(16x8), .size = SPRITE_SIZE(16x8), .priority = 1};

// What a move of this type looks like in the air: the same pictures as in every other battle
static const struct Fx sTypeFx[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NONE]     = {ANIM_TAG_ORB, 2, 1},
    [TYPE_NORMAL]   = {ANIM_TAG_ORB, 2, 1},
    [TYPE_FIGHTING] = {ANIM_TAG_AURA_SPHERE, 4, 1},
    [TYPE_FLYING]   = {ANIM_TAG_GUST, 4, 2},
    [TYPE_POISON]   = {ANIM_TAG_POISON_BUBBLE, 2, 2},
    [TYPE_GROUND]   = {ANIM_TAG_ROCKS, 4, 4},
    [TYPE_ROCK]     = {ANIM_TAG_ROCKS, 4, 4},
    [TYPE_BUG]      = {ANIM_TAG_GREEN_STAR, 2, 4},
    [TYPE_GHOST]    = {ANIM_TAG_SHADOW_BALL, 4, 1},
    [TYPE_STEEL]    = {ANIM_TAG_ORB, 2, 1},
    [TYPE_MYSTERY]  = {ANIM_TAG_ORB, 2, 1},
    [TYPE_FIRE]     = {ANIM_TAG_SMALL_EMBER, 4, 5},
    [TYPE_WATER]    = {ANIM_TAG_WATER_ORB, 2, 4},
    [TYPE_GRASS]    = {ANIM_TAG_LEAF, 2, 9},
    [TYPE_ELECTRIC] = {ANIM_TAG_ELECTRICITY, 4, 4},
    [TYPE_PSYCHIC]  = {ANIM_TAG_PSYCHO_CUT, 4, 1},
    [TYPE_ICE]      = {ANIM_TAG_ICE_CHUNK, 4, 5},
    [TYPE_DRAGON]   = {ANIM_TAG_AURA_SPHERE, 4, 1},
    [TYPE_DARK]     = {ANIM_TAG_SHADOW_BALL, 4, 1},
    [TYPE_FAIRY]    = {ANIM_TAG_PINK_HEART_2, 4, 5},
    [TYPE_STELLAR]  = {ANIM_TAG_BLUE_STAR, 4, 7},
    [TYPE_COSMIC]   = {ANIM_TAG_BLUE_STAR, 4, 7},
};

// From the first wave to the last ones
static const struct Foe sFoes[] =
{
    {SPECIES_RATTATA, KIND_CHASER},   {SPECIES_ODDISH, KIND_SHOOTER},   {SPECIES_SHINX, KIND_DASHER},
    {SPECIES_VULPIX, KIND_SHOOTER},   {SPECIES_MACHOP, KIND_CHASER},    {SPECIES_GASTLY, KIND_SHOOTER},
    {SPECIES_SNEASEL, KIND_DASHER},   {SPECIES_MAGNETON, KIND_SHOOTER}, {SPECIES_SCYTHER, KIND_DASHER},
    {SPECIES_LUDICOLO, KIND_SHOOTER}, {SPECIES_LAIRON, KIND_CHASER},    {SPECIES_HOUNDOOM, KIND_SHOOTER},
    {SPECIES_ABSOL, KIND_DASHER},     {SPECIES_GENGAR, KIND_SHOOTER},   {SPECIES_HERACROSS, KIND_CHASER},
    {SPECIES_ALAKAZAM, KIND_SHOOTER}, {SPECIES_ZANGOOSE, KIND_DASHER},  {SPECIES_ELECTIVIRE, KIND_CHASER},
};
static const u16 sBosses[] = {SPECIES_ARCANINE, SPECIES_TYRANITAR, SPECIES_METAGROSS, SPECIES_SALAMENCE, SPECIES_GARCHOMP};

// Eight ways, 1/64
static const s8 sEightWays[8][2] = {{0, 64}, {45, 45}, {64, 0}, {45, -45}, {0, -64}, {-45, -45}, {-64, 0}, {-45, 45}};
static const s8 sFourWays[][2] = {[DIR_NONE] = {0, 1}, [DIR_SOUTH] = {0, 1}, [DIR_NORTH] = {0, -1}, [DIR_WEST] = {-1, 0}, [DIR_EAST] = {1, 0}};

static void CB2_LoadArena(void);

// ---- small helpers ----

static s32 Clamp(s32 value, s32 low, s32 high)
{
    return value < low ? low : value > high ? high : value;
}

static u32 Distance(s32 dx, s32 dy)
{
    return Sqrt(dx * dx + dy * dy);
}

static u32 FacingFrom(s32 dx, s32 dy)
{
    if (abs(dx) > abs(dy))
        return dx < 0 ? DIR_WEST : DIR_EAST;
    return dy < 0 ? DIR_NORTH : DIR_SOUTH;
}

// Nobody leaves the ring, and its corners are cut
static void KeepInside(s32 *x, s32 *y)
{
    s32 px = Clamp(*x, RING_LEFT << 8, RING_RIGHT << 8);
    s32 py = Clamp(*y, RING_TOP << 8, RING_BOTTOM << 8);
    s32 side = min(px - (RING_LEFT << 8), (RING_RIGHT << 8) - px);
    s32 end = min(py - (RING_TOP << 8), (RING_BOTTOM << 8) - py);
    s32 over = (RING_CORNER << 8) - side - end;

    if (over > 0)
    {
        px += px < (120 << 8) ? over / 2 : -over / 2;
        py += py < ((RING_TOP + RING_BOTTOM) << 7) ? over / 2 : -over / 2;
    }
    *x = px;
    *y = py;
}

static u8 AddSprite(u16 tag, u16 paletteTag, const struct OamData *oam)
{
    struct SpriteTemplate template =
    {
        .tileTag = tag,
        .paletteTag = paletteTag,
        .oam = oam,
        .callback = SpriteCallbackDummy,
    };
    u8 spriteId = CreateSprite(&template, 0, -64, 0);

    if (spriteId != MAX_SPRITES)
        gSprites[spriteId].invisible = TRUE;
    return spriteId;
}

// ---- pictures of moves ----

static void LoadFx(u32 slot, u32 type)
{
    const struct Fx *fx = &sTypeFx[type < NUMBER_OF_MON_TYPES ? type : TYPE_NORMAL];
    const struct BattleAnimation *art = &gBattleAnimTable[fx->tag - ANIM_SPRITES_START];

    if (GetSpriteTileStartByTag(fx->tag) == TAG_NONE)
        LoadCompressedSpriteSheetUsingHeap(&art->pic);
    if (GetSpriteTileStartByTag(fx->tag) == TAG_NONE || LoadSpritePalette(&art->palette) == 0xFF)
    {
        // No room: it flies as a star, which is always there
        sArena->fx[slot] = (struct Fx){ANIM_TAG_IMPACT, 4, 1};
        return;
    }
    sArena->fx[slot] = *fx;
}

static void FreeFx(u32 slot)
{
    u16 tag = sArena->fx[slot].tag;

    sArena->fx[slot].tag = 0;
    if (tag == 0 || tag == ANIM_TAG_IMPACT)
        return;
    for (u32 i = 0; i < FX_SLOTS; i++)
    {
        if (sArena->fx[i].tag == tag)
            return;
    }
    FreeSpriteTilesByTag(tag);
    FreeSpritePaletteByTag(tag);
}

static void Flash(s32 x, s32 y)
{
    for (u32 i = 0; i < FLASHES; i++)
    {
        struct Sprite *sprite = &gSprites[sArena->flashSprites[i]];

        if (sArena->flashTimers[i] != 0)
            continue;
        sArena->flashTimers[i] = 9;
        sprite->x = x;
        sprite->y = y;
        sprite->subpriority = 0;
        sprite->invisible = FALSE;
        return;
    }
}

static void UpdateFlashes(void)
{
    for (u32 i = 0; i < FLASHES; i++)
    {
        if (sArena->flashTimers[i] == 0)
            continue;
        sArena->flashTimers[i]--;
        gSprites[sArena->flashSprites[i]].invisible = sArena->flashTimers[i] == 0 || (sArena->flashTimers[i] < 4 && (sArena->flashTimers[i] & 1));
    }
}

// ---- panels ----

static void DrawPanel(u32 window)
{
    u32 width = GetWindowAttribute(window, WINDOW_WIDTH) * 8;
    u32 height = GetWindowAttribute(window, WINDOW_HEIGHT) * 8;

    FillWindowPixelBuffer(window, PIXEL_FILL(0));
    FillWindowPixelRect(window, PIXEL_FILL(2), 2, 0, width - 4, height);
    FillWindowPixelRect(window, PIXEL_FILL(2), 0, 2, width, height - 4);
    FillWindowPixelRect(window, PIXEL_FILL(2), 1, 1, width - 2, height - 2);
    FillWindowPixelRect(window, PIXEL_FILL(1), 2, 1, width - 4, height - 2);
    FillWindowPixelRect(window, PIXEL_FILL(1), 1, 2, width - 2, height - 4);
}

static void Print(u32 window, u32 font, u32 x, u32 y, const u8 *color, const u8 *text)
{
    AddTextPrinterParameterized4(window, font, x, y, 0, 0, color, TEXT_SKIP_DRAW, text);
}

#define HP_WIDTH 60

static void DrawTop(void)
{
    struct Fighter *us = &sArena->fighters[0];
    u32 width = us->hp <= 0 ? 0 : max(1, us->hp * HP_WIDTH / us->maxHp);

    FillWindowPixelBuffer(WIN_TOP, PIXEL_FILL(1));
    GetMonData(&gParties[B_TRAINER_PLAYER][sArena->partySlot], MON_DATA_NICKNAME, gStringVar1);
    StringGet_Nickname(gStringVar1);
    Print(WIN_TOP, FONT_NARROW, 4, 1, sTextColor_White, gStringVar1);
    FillWindowPixelRect(WIN_TOP, PIXEL_FILL(3), 63, 5, HP_WIDTH + 2, 6);
    FillWindowPixelRect(WIN_TOP, PIXEL_FILL(5), 64, 6, HP_WIDTH, 4);
    FillWindowPixelRect(WIN_TOP, PIXEL_FILL(width > HP_WIDTH / 2 ? 6 : width > HP_WIDTH / 5 ? 7 : 8), 64, 6, width, 4);
    sArena->shownHp = width;
    ConvertIntToDecimalStringN(gStringVar1, sArena->wave, STR_CONV_MODE_LEFT_ALIGN, 2);
    StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("WAVE {STR_VAR_1}"));
    Print(WIN_TOP, FONT_NARROW, 134, 1, sTextColor_Bright, gStringVar4);
    ConvertIntToDecimalStringN(gStringVar1, sArena->score, STR_CONV_MODE_LEADING_ZEROS, 5);
    Print(WIN_TOP, FONT_NARROW, 236 - GetStringWidth(FONT_NARROW, gStringVar1, 0), 1, sTextColor_White, gStringVar1);
    if (sArena->combo > 1)
    {
        ConvertIntToDecimalStringN(gStringVar1, sArena->combo, STR_CONV_MODE_LEFT_ALIGN, 2);
        StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("x{STR_VAR_1}"));
        Print(WIN_TOP, FONT_NARROW, 184, 1, sTextColor_Gold, gStringVar4);
    }
    CopyWindowToVram(WIN_TOP, COPYWIN_GFX);
    sArena->scoreShown = TRUE;
}

static const u8 *const sButtonNames[MAX_MON_MOVES] = {COMPOUND_STRING("A"), COMPOUND_STRING("B"), COMPOUND_STRING("L"), COMPOUND_STRING("R")};

#define BAR_WIDTH 103

// The field behind the name fills up; when it is full the button lights up
static void DrawBar(u32 i)
{
    struct Slot *slot = &sArena->slots[i];
    u32 width = slot->wait == 0 ? BAR_WIDTH : BAR_WIDTH - slot->wait * BAR_WIDTH / slot->fullWait;
    u32 x = 2 + (i & 1) * 119, y = 2 + (i >> 1) * 11;
    bool32 ready = slot->wait == 0;

    slot->shownBar = width;
    FillWindowPixelRect(WIN_MOVES, PIXEL_FILL(ready ? 2 : 4), x, y, 12, 10);
    FillWindowPixelRect(WIN_MOVES, PIXEL_FILL(5), x + 13, y, BAR_WIDTH, 10);
    FillWindowPixelRect(WIN_MOVES, PIXEL_FILL(ready ? 9 : 10), x + 13, y, width, 10);
    AddTextPrinterParameterized4(WIN_MOVES, FONT_SMALL, x + 3, y - 2, 0, 0, (const u8[]){TEXT_COLOR_TRANSPARENT, 1, TEXT_COLOR_TRANSPARENT}, TEXT_SKIP_DRAW, sButtonNames[i]);
    Print(WIN_MOVES, FONT_SMALL, x + 17, y - 2, ready ? sTextColor_White : sTextColor_Dim, GetMoveName(slot->move));
}

static void DrawMoves(void)
{
    FillWindowPixelBuffer(WIN_MOVES, PIXEL_FILL(1));
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        if (sArena->slots[i].action != ACT_NONE)
            DrawBar(i);
    }
    CopyWindowToVram(WIN_MOVES, COPYWIN_GFX);
}

// Only the empty pixels of a strip: the name on it stays, and it costs next to nothing
static void GrowBar(u32 i, u32 width)
{
    struct Slot *slot = &sArena->slots[i];
    u8 *tiles = (u8 *)GetWindowAttribute(WIN_MOVES, WINDOW_TILE_DATA);
    u32 left = 15 + (i & 1) * 119, top = 2 + (i >> 1) * 11;

    for (u32 x = left + slot->shownBar; x < left + width; x++)
    {
        for (u32 y = top; y < top + 10; y++)
        {
            u8 *pixels = &tiles[(y / 8 * 30 + x / 8) * TILE_SIZE_4BPP + y % 8 * 4 + x % 8 / 2];

            if (x & 1)
            {
                if ((*pixels >> 4) == 5)
                    *pixels = (*pixels & 0xF) | (10 << 4);
            }
            else if ((*pixels & 0xF) == 5)
            {
                *pixels = (*pixels & 0xF0) | 10;
            }
        }
    }
    slot->shownBar = width;
}

static void UpdateBars(void)
{
    bool32 changed = FALSE;

    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        struct Slot *slot = &sArena->slots[i];
        u32 width;

        if (slot->action == ACT_NONE)
            continue;
        if (slot->wait != 0)
            slot->wait--;
        width = slot->wait == 0 ? BAR_WIDTH : BAR_WIDTH - slot->wait * BAR_WIDTH / slot->fullWait;
        if (width < slot->shownBar || (width == BAR_WIDTH && slot->shownBar != BAR_WIDTH))
        {
            DrawBar(i); // just used, or ready again
            changed = TRUE;
        }
        else if (width != slot->shownBar && (sArena->timer + i) % 4 == 0)
        {
            GrowBar(i, width);
            changed = TRUE;
        }
    }
    if (changed)
        CopyWindowToVram(WIN_MOVES, COPYWIN_GFX);
}

static void PrintCentered(u32 y, const u8 *color, const u8 *text)
{
    Print(WIN_BIG, FONT_NORMAL, GetStringCenterAlignXOffset(FONT_NORMAL, text, 160), y, color, text);
}

static void ShowBig(void)
{
    PutWindowTilemap(WIN_BIG);
    CopyWindowToVram(WIN_BIG, COPYWIN_FULL);
}

static void HideBig(void)
{
    ClearWindowTilemap(WIN_BIG);
    CopyWindowToVram(WIN_BIG, COPYWIN_MAP);
}

static void DrawAnnouncement(void)
{
    DrawPanel(WIN_BIG);
    ConvertIntToDecimalStringN(gStringVar1, sArena->wave, STR_CONV_MODE_LEFT_ALIGN, 2);
    StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("WAVE {STR_VAR_1}"));
    PrintCentered(8, sTextColor_Bright, gStringVar4);
    if (sArena->wave % BOSS_EVERY == 0)
    {
        StringCopy(gStringVar1, GetSpeciesName(sArena->foes[0].species));
        StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("{STR_VAR_1} enters the ring!"));
        PrintCentered(28, sTextColor_Gold, gStringVar4);
    }
    else if (sArena->wave == 1)
    {
        PrintCentered(26, sTextColor_White, COMPOUND_STRING("Move with the D-pad."));
        PrintCentered(38, sTextColor_White, COMPOUND_STRING("Attack with A, B, L and R."));
    }
    else
    {
        PrintCentered(28, sTextColor_White, COMPOUND_STRING("Get ready!"));
    }
    ShowBig();
}

static void DrawResult(void)
{
    DrawPanel(WIN_BIG);
    PrintCentered(4, sTextColor_Bright, sArena->newBest ? COMPOUND_STRING("NEW RECORD!") : COMPOUND_STRING("What a fight!"));
    ConvertIntToDecimalStringN(gStringVar1, sArena->wave, STR_CONV_MODE_LEFT_ALIGN, 2);
    StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("Wave {STR_VAR_1}"));
    PrintCentered(20, sTextColor_White, gStringVar4);
    ConvertIntToDecimalStringN(gStringVar1, sArena->score, STR_CONV_MODE_LEFT_ALIGN, 5);
    ConvertIntToDecimalStringN(gStringVar2, VarGet(VAR_LIVE_ARENA_BEST), STR_CONV_MODE_LEFT_ALIGN, 5);
    StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("Score {STR_VAR_1}   Best {STR_VAR_2}"));
    PrintCentered(36, sTextColor_Gold, gStringVar4);
    ShowBig();
}

// ---- fighters ----

static void AddFighterSprites(struct Fighter *fighter, u32 graphicsId)
{
    struct Sprite *sprite;

    fighter->sprite = CreateObjectGraphicsSprite(graphicsId, SpriteCallbackDummy, 0, -64, 0);
    sprite = &gSprites[fighter->sprite];
    sprite->oam.priority = 1;
    sprite->invisible = TRUE;
    if (fighter->boss)
    {
        sprite->subspriteTables = NULL;
        sprite->subspriteMode = SUBSPRITES_OFF;
        sprite->affineAnims = gDummySpriteAffineAnimTable;
        sprite->oam.affineMode = ST_OAM_AFFINE_DOUBLE;
        sprite->oam.matrixNum = AllocOamMatrix();
        CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, ST_OAM_AFFINE_DOUBLE);
    }
    fighter->shadow = AddSprite(TAG_SHADOW, TAG_PROPS, &sOam_16x8);
    fighter->bar = fighter->warning = MAX_SPRITES;
    if (fighter != &sArena->fighters[0])
    {
        fighter->bar = AddSprite(TAG_PROPS, TAG_PROPS, &sOam_32x8);
        fighter->warning = AddSprite(TAG_WARNING, TAG_PROPS, &sOam_16x16);
    }
}

static void RemoveFighter(struct Fighter *fighter)
{
    struct Sprite *sprite = &gSprites[fighter->sprite];

    if (fighter->boss)
    {
        FreeOamMatrix(sprite->oam.matrixNum);
        sprite->oam.affineMode = ST_OAM_AFFINE_OFF;
    }
    DestroySprite(sprite);
    DestroySprite(&gSprites[fighter->shadow]);
    if (fighter->bar != MAX_SPRITES)
        DestroySprite(&gSprites[fighter->bar]);
    if (fighter->warning != MAX_SPRITES)
        DestroySprite(&gSprites[fighter->warning]);
    fighter->used = FALSE;
}

static void PoseFighter(struct Fighter *fighter)
{
    struct Sprite *sprite = &gSprites[fighter->sprite];
    struct Sprite *shadow = &gSprites[fighter->shadow];
    s32 x = fighter->x >> 8, y = fighter->y >> 8;
    s32 height = gOamDimensions[sprite->oam.shape][sprite->oam.size].height;
    bool32 blink = fighter->hurt != 0 && (fighter->hurt & 2);
    u32 anim = fighter->facing - DIR_SOUTH + (fighter->moving ? ANIM_STD_GO_SOUTH : ANIM_STD_FACE_SOUTH);

    if (sprite->animNum != anim)
        StartSpriteAnim(sprite, anim);
    sprite->x = x;
    sprite->y = y + 2 - height / 2;
    if (fighter->boss)
    {
        s32 scale = 160; // bigger than life

        sprite->y = y + 4 - height * 4 / 5;
        SetOamMatrix(sprite->oam.matrixNum, fighter->facing == DIR_EAST ? -scale : scale, 0, 0, scale);
    }
    sprite->subpriority = 200 - y;
    if (fighter->state == FOE_APPEARS && fighter != &sArena->fighters[0])
        blink = fighter->timer & 2;
    if (fighter->state == FOE_FALLS)
        blink = fighter->timer & 1;
    sprite->invisible = blink;
    shadow->x = x;
    shadow->y = y;
    shadow->subpriority = 210;
    shadow->invisible = FALSE;
    if (fighter->bar != MAX_SPRITES)
    {
        struct Sprite *bar = &gSprites[fighter->bar];
        struct Sprite *warning = &gSprites[fighter->warning];
        s32 top = fighter->boss ? y - height * 8 / 5 + 8 : y - height + 2;

        bar->x = x;
        bar->y = max(top, 24);
        bar->subpriority = 1;
        bar->oam.tileNum = bar->sheetTileStart + (fighter->hp <= 0 ? 0 : max(1, fighter->hp * 12 / fighter->maxHp)) * 4;
        bar->invisible = fighter->state == FOE_APPEARS;
        warning->x = x;
        warning->y = max(top - 11, 24);
        warning->subpriority = 0;
        warning->invisible = fighter->state != FOE_WINDS_UP;
    }
}

static u32 TypeModifier(u32 moveType, u32 species) // 16 is normal
{
    u32 first = gSpeciesInfo[species].types[0], second = gSpeciesInfo[species].types[1];
    u32 modifier = GetTypeModifier(moveType, first);

    if (second != first)
        modifier = uq4_12_multiply(modifier, GetTypeModifier(moveType, second));
    // Types make a difference, but no matchup is over in one hit
    modifier >>= 8;
    return modifier >= 64 ? 28 : modifier > 16 ? 24 : modifier == 16 ? 16 : modifier >= 8 ? 11 : 7;
}

// ---- who can do what: from the stats a species really has, 16 is average ----

static s32 Toughness(u32 species)
{
    const struct SpeciesInfo *info = &gSpeciesInfo[species];

    return Clamp((info->baseHP + info->baseDefense + info->baseSpDefense) * 16 / 225, 10, 24);
}

static s32 Strength(u32 species)
{
    return Clamp(max(gSpeciesInfo[species].baseAttack, gSpeciesInfo[species].baseSpAttack) * 16 / 90, 10, 22);
}

static s32 Quickness(u32 species)
{
    return Clamp(gSpeciesInfo[species].baseSpeed * 16 / 80, 9, 24);
}

static s32 ForDifficulty(s32 value)
{
    return PlayDifficulty() == PLAY_EASY ? value * 3 / 4 : PlayDifficulty() == PLAY_HARD ? value * 5 / 4 : value;
}

static void AddScore(u32 points)
{
    sArena->score = min(sArena->score + points, 60000);
    sArena->scoreShown = FALSE;
}

static void HurtFoe(u32 i, s32 power, u32 moveType, s32 fromX, s32 fromY)
{
    struct Fighter *foe = &sArena->fighters[i];
    u32 modifier = TypeModifier(moveType, foe->species);
    s32 dx = (foe->x - fromX) >> 8, dy = (foe->y - fromY) >> 8;
    s32 distance = max(1, Distance(dx, dy));
    s32 push = foe->boss ? 0x100 : 0x300;

    foe->hp -= max(1, power * (s32)modifier / 16);
    foe->hurt = 12;
    foe->vx = dx * push / distance;
    foe->vy = dy * push / distance;
    Flash(foe->x >> 8, (foe->y >> 8) - 12);
    PlaySE(modifier > 16 ? SE_SUPER_EFFECTIVE : modifier < 16 ? SE_NOT_EFFECTIVE : SE_EFFECTIVE);
    // Only a heavy hit breaks what it was about to do, and never what the big one does
    if (!foe->boss && power * (s32)modifier / 16 * 5 >= foe->maxHp * 2 && (foe->state == FOE_WINDS_UP || foe->state == FOE_DASHES))
    {
        foe->state = FOE_MOVES;
        foe->wait = foe->slowness;
    }
    if (foe->hp <= 0)
    {
        foe->hp = 0;
        foe->state = FOE_FALLS;
        foe->timer = 0;
        foe->moving = FALSE;
        PlayCry_Normal(foe->species, 0);
        sArena->combo = min(sArena->combo + 1, 9);
        sArena->comboTimer = 150;
        AddScore((foe->boss ? 500 : 50 + sArena->wave * 5) * sArena->combo);
    }
}

static void HurtUs(const struct Fighter *foe, s32 power, u32 moveType, s32 fromX, s32 fromY)
{
    struct Fighter *us = &sArena->fighters[0];
    s32 dx = (us->x - fromX) >> 8, dy = (us->y - fromY) >> 8;
    s32 distance = max(1, Distance(dx, dy));

    if (us->hurt != 0 || sArena->strike != 0 || us->hp <= 0 || sArena->state != STATE_FIGHT)
        return;
    us->vx = dx * 0x280 / distance;
    us->vy = dy * 0x280 / distance;
    if (sArena->shield != 0)
    {
        us->hurt = 16;
        PlaySE(SE_M_REFLECT);
        return;
    }
    us->hp = max(0, us->hp - power * (s32)TypeModifier(moveType, us->species) / 16);
    us->hurt = 50;
    sArena->combo = 0;
    sArena->scoreShown = FALSE;
    Flash(us->x >> 8, (us->y >> 8) - 12);
    PlaySE(SE_EFFECTIVE);
    if (us->hp == 0)
    {
        u32 best = VarGet(VAR_LIVE_ARENA_BEST);

        sArena->newBest = sArena->score > best;
        if (sArena->newBest)
            VarSet(VAR_LIVE_ARENA_BEST, sArena->score);
        sArena->state = STATE_OVER;
        sArena->timer = 0;
        us->state = FOE_FALLS;
        us->moving = FALSE;
        FadeOutBGM(3);
        PlayCry_Normal(us->species, 0);
    }
}

// ---- shots ----

static void Shoot(bool32 ours, u32 fx, u32 type, s32 power, bool32 pierces, s32 x, s32 y, s32 vx, s32 vy)
{
    for (u32 i = 0; i < SHOTS; i++)
    {
        struct Shot *shot = &sArena->shots[i];
        const struct Fx *look = &sArena->fx[fx];

        if (shot->used)
            continue;
        shot->sprite = AddSprite(look->tag, look->tag, look->size == 4 ? &sOam_32x32 : &sOam_16x16);
        if (shot->sprite == MAX_SPRITES)
            return;
        shot->used = TRUE;
        shot->ours = ours;
        shot->pierces = pierces;
        shot->fx = fx;
        shot->type = type;
        shot->power = power;
        shot->life = 0;
        shot->struck = 0;
        shot->x = x;
        shot->y = y;
        shot->vx = vx;
        shot->vy = vy;
        return;
    }
}

static void RemoveShot(struct Shot *shot)
{
    DestroySprite(&gSprites[shot->sprite]);
    shot->used = FALSE;
}

static void UpdateShots(void)
{
    for (u32 i = 0; i < SHOTS; i++)
    {
        struct Shot *shot = &sArena->shots[i];
        const struct Fx *look;
        struct Sprite *sprite;
        s32 x, y;

        if (!shot->used)
            continue;
        shot->x += shot->vx;
        shot->y += shot->vy;
        shot->life++;
        x = shot->x >> 8;
        y = shot->y >> 8;
        if (x < 6 || x > 234 || y < RING_TOP - 10 || y > RING_BOTTOM + 8 || shot->life > 120)
        {
            RemoveShot(shot);
            continue;
        }
        look = &sArena->fx[shot->fx];
        sprite = &gSprites[shot->sprite];
        sprite->x = x;
        sprite->y = y - 10;
        sprite->subpriority = 199 - y;
        sprite->oam.tileNum = sprite->sheetTileStart + shot->life / 4 % look->frames * look->size * look->size;
        sprite->invisible = FALSE;
        if (shot->ours)
        {
            for (u32 j = 1; j < FIGHTERS; j++)
            {
                struct Fighter *foe = &sArena->fighters[j];
                s32 reach = foe->boss ? 24 : 15;

                if (!foe->used || foe->state == FOE_APPEARS || foe->state == FOE_FALLS || (shot->struck & (1 << j)))
                    continue;
                if (abs((foe->x >> 8) - x) >= reach || abs((foe->y >> 8) - y) >= reach)
                    continue;
                shot->struck |= 1 << j;
                HurtFoe(j, shot->power, shot->type, shot->x - shot->vx * 4, shot->y - shot->vy * 4);
                if (!shot->pierces)
                {
                    RemoveShot(shot);
                    break;
                }
            }
        }
        else if (abs((sArena->fighters[0].x >> 8) - x) < 10 && abs((sArena->fighters[0].y >> 8) - y) < 10)
        {
            HurtUs(NULL, shot->power, shot->type, shot->x - shot->vx * 4, shot->y - shot->vy * 4);
            RemoveShot(shot);
        }
    }
}

// ---- the player ----

// Straight ahead, or at somebody who stands roughly there
static void Aim(s32 *dx, s32 *dy)
{
    struct Fighter *us = &sArena->fighters[0];
    s32 fx = sFourWays[us->facing][0], fy = sFourWays[us->facing][1];
    s32 best = 200;

    *dx = fx * 256;
    *dy = fy * 256;
    for (u32 i = 1; i < FIGHTERS; i++)
    {
        struct Fighter *foe = &sArena->fighters[i];
        s32 x = (foe->x - us->x) >> 8, y = (foe->y - us->y) >> 8;
        s32 ahead = x * fx + y * fy, aside = abs(x * fy) + abs(y * fx), distance;

        if (!foe->used || foe->state == FOE_FALLS || foe->state == FOE_APPEARS || ahead <= 0 || aside > ahead + 6)
            continue;
        distance = max(1, Distance(x, y));
        if (distance < best)
        {
            best = distance;
            *dx = x * 256 / distance;
            *dy = y * 256 / distance;
        }
    }
}

static void UseSlot(u32 i)
{
    struct Slot *slot = &sArena->slots[i];
    struct Fighter *us = &sArena->fighters[0];
    s32 dx, dy;

    Aim(&dx, &dy);
    slot->wait = slot->fullWait;
    switch (slot->action)
    {
    case ACT_STRIKE:
        sArena->strike = 11;
        sArena->strikeSlot = i;
        sArena->struck = 0;
        us->vx = dx * 9 / 2;
        us->vy = dy * 9 / 2;
        PlaySE(SE_M_JUMP_KICK);
        break;
    case ACT_SHOT:
        Shoot(TRUE, slot->fx, slot->type, slot->power, GetMovePower(slot->move) >= 100, us->x, us->y, dx * 4, dy * 4);
        PlaySE(SE_M_SWIFT);
        break;
    case ACT_BURST:
        for (u32 j = 0; j < 8; j++)
            Shoot(TRUE, slot->fx, slot->type, slot->power, TRUE, us->x, us->y, sEightWays[j][0] * 13, sEightWays[j][1] * 13);
        PlaySE(SE_M_HYPER_BEAM2);
        break;
    case ACT_SHIELD:
        sArena->shield = SHIELD_TIME;
        us->hp = min(us->maxHp, us->hp + us->maxHp / 8);
        PlaySE(SE_M_REFLECT);
        break;
    }
}

static void UpdateUs(void)
{
    static const u16 sButtons[MAX_MON_MOVES] = {A_BUTTON, B_BUTTON, L_BUTTON, R_BUTTON};
    struct Fighter *us = &sArena->fighters[0];
    struct Sprite *shield = &gSprites[sArena->shieldSprite];

    if (us->hurt != 0)
        us->hurt--;
    if (sArena->shield != 0)
        sArena->shield--;
    if (sArena->strike != 0)
    {
        struct Slot *slot = &sArena->slots[sArena->strikeSlot];

        sArena->strike--;
        for (u32 i = 1; i < FIGHTERS; i++)
        {
            struct Fighter *foe = &sArena->fighters[i];
            s32 reach = foe->boss ? 30 : 21;

            if (!foe->used || foe->state == FOE_APPEARS || foe->state == FOE_FALLS || (sArena->struck & (1 << i)))
                continue;
            if (abs(foe->x - us->x) >> 8 < reach && abs(foe->y - us->y) >> 8 < reach)
            {
                sArena->struck |= 1 << i;
                HurtFoe(i, slot->power, slot->type, us->x, us->y);
                // Bounces off, out of its reach
                us->vx = -us->vx / 3;
                us->vy = -us->vy / 3;
                sArena->strike = min(sArena->strike, 5);
                us->hurt = max(us->hurt, 14);
            }
        }
        if (sArena->strike == 0)
            us->vx = us->vy = 0;
        us->moving = TRUE;
    }
    else if (sArena->state <= STATE_CLEARED)
    {
        s32 dx = JOY_HELD(DPAD_LEFT) ? -1 : JOY_HELD(DPAD_RIGHT) ? 1 : 0;
        s32 dy = JOY_HELD(DPAD_UP) ? -1 : JOY_HELD(DPAD_DOWN) ? 1 : 0;
        s32 speed = dx != 0 && dy != 0 ? sArena->walkSpeed * 3 / 4 : sArena->walkSpeed;

        us->x += dx * speed;
        us->y += dy * speed;
        us->moving = dx != 0 || dy != 0;
        // Going diagonally it keeps looking where it looked, if that is still one of the two ways
        if (us->moving && !(dx != 0 && dx == sFourWays[us->facing][0]) && !(dy != 0 && dy == sFourWays[us->facing][1]))
            us->facing = dx < 0 ? DIR_WEST : dx > 0 ? DIR_EAST : dy < 0 ? DIR_NORTH : DIR_SOUTH;
        us->vx = us->vx * 7 / 8;
        us->vy = us->vy * 7 / 8;
        if (sArena->state == STATE_FIGHT)
        {
            for (u32 i = 0; i < MAX_MON_MOVES; i++)
            {
                if (JOY_HELD(sButtons[i]) && sArena->slots[i].action != ACT_NONE && sArena->slots[i].wait == 0)
                {
                    UseSlot(i);
                    break;
                }
            }
        }
    }
    us->x += us->vx;
    us->y += us->vy;
    KeepInside(&us->x, &us->y);
    shield->x = us->x >> 8;
    shield->y = (us->y >> 8) - (gSprites[us->sprite].oam.size == SPRITE_SIZE(64x64) ? 20 : 11); // around the middle of the big ones
    shield->subpriority = 0;
    shield->invisible = sArena->shield == 0 || (sArena->shield < 30 && (sArena->shield & 4));
}

// ---- the others ----

static void FoeAttacks(struct Fighter *foe, s32 dx, s32 dy, s32 distance)
{
    struct Fighter *us = &sArena->fighters[0];
    u32 type = gSpeciesInfo[foe->species].types[0];
    s32 power = ForDifficulty((9 + sArena->wave) * Strength(foe->species) / 16);

    foe->state = FOE_MOVES;
    foe->wait = foe->slowness;
    if (foe->boss && (Random() & 1))
    {
        for (u32 i = 0; i < 8; i++)
            Shoot(FALSE, foe->fx, type, power, FALSE, foe->x, foe->y, sEightWays[i][0] * 7, sEightWays[i][1] * 7);
        PlaySE(SE_M_HYPER_BEAM2);
    }
    else if (foe->kind == KIND_SHOOTER)
    {
        Shoot(FALSE, foe->fx, type, power, FALSE, foe->x, foe->y, dx * 0x1E0 / distance, dy * 0x1E0 / distance);
        PlaySE(SE_M_SWIFT);
    }
    else
    {
        foe->state = FOE_DASHES;
        foe->timer = foe->boss ? 26 : 20;
        foe->vx = dx * 0x380 / distance;
        foe->vy = dy * 0x380 / distance;
        PlaySE(SE_M_JUMP_KICK);
    }
    foe->facing = FacingFrom(us->x - foe->x, us->y - foe->y);
}

static void UpdateFoe(u32 i)
{
    struct Fighter *foe = &sArena->fighters[i];
    struct Fighter *us = &sArena->fighters[0];
    s32 dx = (us->x - foe->x) >> 8, dy = (us->y - foe->y) >> 8;
    s32 distance = max(1, Distance(dx, dy));
    s32 speed = min(0x90 + sArena->wave * 8, 0x118) * (32 + Quickness(foe->species)) / 48;

    if (foe->hurt != 0)
        foe->hurt--;
    switch (foe->state)
    {
    case FOE_APPEARS:
        if (++foe->timer >= 40)
            foe->state = FOE_MOVES;
        break;
    case FOE_MOVES:
    {
        s32 mx = dx, my = dy;

        if (foe->kind == KIND_CHASER && !foe->boss)
        {
            speed += 0x18;
        }
        else if (foe->kind == KIND_SHOOTER && distance < 62)
        {
            mx = -dx; // keeps away
            my = -dy;
        }
        else if (foe->kind == KIND_SHOOTER && distance < 96)
        {
            mx = i & 1 ? dy : -dy; // and goes round
            my = i & 1 ? -dx : dx;
        }
        // Not all in one spot
        for (u32 j = 1; j < FIGHTERS; j++)
        {
            struct Fighter *other = &sArena->fighters[j];

            if (j != i && other->used && abs(other->x - foe->x) < (20 << 8) && abs(other->y - foe->y) < (16 << 8))
            {
                mx -= (other->x - foe->x) >> 7;
                my -= (other->y - foe->y) >> 7;
            }
        }
        distance = max(1, Distance(mx, my));
        foe->moving = foe->hurt == 0;
        if (foe->moving)
        {
            foe->x += mx * speed / distance;
            foe->y += my * speed / distance;
            foe->facing = FacingFrom(mx, my);
        }
        if (foe->wait > 0)
            foe->wait--;
        distance = max(1, Distance(dx, dy));
        if (foe->wait == 0 && (foe->kind != KIND_CHASER || foe->boss) && (foe->kind == KIND_SHOOTER || foe->boss || distance < 100) && us->hp > 0)
        {
            foe->state = FOE_WINDS_UP;
            foe->timer = foe->boss ? 34 : 38 - Quickness(foe->species) * 2 / 3; // the fast ones give less warning
            foe->moving = FALSE;
            foe->facing = FacingFrom(dx, dy);
        }
        break;
    }
    case FOE_WINDS_UP:
        if (--foe->timer == 0)
            FoeAttacks(foe, dx, dy, distance);
        break;
    case FOE_DASHES:
        foe->moving = TRUE;
        if (--foe->timer == 0)
        {
            foe->state = FOE_MOVES;
            foe->vx = foe->vy = 0;
        }
        break;
    case FOE_FALLS:
        if (++foe->timer >= 30)
        {
            RemoveFighter(foe);
            sArena->alive--;
            return;
        }
        break;
    }
    foe->x += foe->vx;
    foe->y += foe->vy;
    if (foe->state != FOE_DASHES)
    {
        foe->vx = foe->vx * 7 / 8;
        foe->vy = foe->vy * 7 / 8;
    }
    KeepInside(&foe->x, &foe->y);
    if (foe->state == FOE_MOVES || foe->state == FOE_DASHES)
    {
        s32 reach = foe->boss ? 20 : 13;

        if (foe->hurt == 0 && abs(dx) < reach && abs(dy) < reach)
            HurtUs(foe, ForDifficulty(((foe->state == FOE_DASHES ? 12 : 7) + sArena->wave) * Strength(foe->species) / 16), gSpeciesInfo[foe->species].types[0], foe->x, foe->y);
    }
}

static void AddFoe(void)
{
    struct Fighter *us = &sArena->fighters[0];
    bool32 boss = sArena->wave % BOSS_EVERY == 0;
    u32 kind = boss ? 0 : sArena->toCome % sArena->foeCount;

    for (u32 i = 1; i < FIGHTERS; i++)
    {
        struct Fighter *foe = &sArena->fighters[i];

        if (foe->used)
            continue;
        CpuFill16(0, foe, sizeof(*foe));
        foe->used = TRUE;
        foe->boss = boss;
        foe->species = sArena->foes[kind].species;
        foe->kind = sArena->foes[kind].kind;
        foe->fx = MAX_MON_MOVES + kind;
        // An average one takes three good hits in the first waves and five much later, whoever
        // fights: frail ones fall sooner, and heavy ones stand longer
        foe->maxHp = foe->hp = ForDifficulty(sArena->usualHit * (33 + min(sArena->wave, 20) * 4 / 5) / 10 * Toughness(foe->species) / 16 * (boss ? 5 : 1));
        foe->slowness = boss ? 64 : 104 - Quickness(foe->species) * 2 + Random() % 40;
        foe->wait = Random() % 20; // strikes soon after it comes in
        // Somewhere away from the player
        for (u32 tries = 0; tries < 8; tries++)
        {
            foe->x = (RING_LEFT + 10 + Random() % (RING_RIGHT - RING_LEFT - 20)) << 8;
            foe->y = (RING_TOP + 6 + Random() % (RING_BOTTOM - RING_TOP - 10)) << 8;
            KeepInside(&foe->x, &foe->y);
            if (Distance((foe->x - us->x) >> 8, (foe->y - us->y) >> 8) > 70)
                break;
        }
        foe->facing = FacingFrom(us->x - foe->x, us->y - foe->y);
        AddFighterSprites(foe, foe->species + OBJ_EVENT_MON);
        sArena->alive++;
        sArena->toCome--;
        PlaySE(SE_M_TELEPORT);
        if (boss)
            PlayCry_Normal(foe->species, 0);
        return;
    }
}

// ---- waves ----

static void FreeFoePictures(void)
{
    u32 paletteNum = gSprites[sArena->fighters[0].sprite].oam.paletteNum;

    for (u32 i = 0; i < sArena->foeCount; i++)
    {
        u16 species = sArena->foes[i].species;
        u32 paletteTag;

        FreeFx(MAX_MON_MOVES + i);
        if (species == sArena->fighters[0].species || species == SPECIES_NONE)
            continue;
        FreeSpriteTilesByTag(COMP_OW_TILE_TAG_BASE + species + OBJ_EVENT_MON);
        paletteTag = species + OBJ_EVENT_MON;
        if (IndexOfSpritePaletteTag(paletteTag) != 0xFF && IndexOfSpritePaletteTag(paletteTag) != paletteNum)
            FreeSpritePaletteByTag(paletteTag);
    }
}

static void NextWave(void)
{
    FreeFoePictures();
    sArena->wave++;
    if (sArena->wave % BOSS_EVERY == 0)
    {
        sArena->foeCount = 1;
        sArena->foes[0].species = sBosses[(sArena->wave / BOSS_EVERY - 1) % ARRAY_COUNT(sBosses)];
        sArena->foes[0].kind = KIND_DASHER;
        sArena->toCome = 1;
    }
    else
    {
        u32 highest = min(sArena->wave + 1, ARRAY_COUNT(sFoes) - 1);
        u32 lowest = highest > 6 ? highest - 6 : 0;
        u32 first = lowest + Random() % (highest - lowest + 1), second;

        do
            second = lowest + Random() % (highest - lowest + 1);
        while (second == first);
        sArena->foeCount = 2;
        sArena->foes[0] = sFoes[first];
        sArena->foes[1] = sFoes[second];
        sArena->toCome = min(3 + sArena->wave / 2, 8);
    }
    for (u32 i = 0; i < sArena->foeCount; i++)
        LoadFx(MAX_MON_MOVES + i, gSpeciesInfo[sArena->foes[i].species].types[0]);
    sArena->state = STATE_ANNOUNCE;
    sArena->timer = 0;
    sArena->nextFoe = 0;
    DrawAnnouncement();
    DrawTop();
}

static void UpdateWave(void)
{
    struct Fighter *us = &sArena->fighters[0];

    switch (sArena->state)
    {
    case STATE_ANNOUNCE:
        if (sArena->timer == 90 || (sArena->timer > 20 && JOY_NEW(A_BUTTON)))
        {
            HideBig();
            sArena->state = STATE_FIGHT;
        }
        break;
    case STATE_FIGHT:
        if (sArena->comboTimer != 0 && --sArena->comboTimer == 0)
        {
            sArena->combo = 0;
            sArena->scoreShown = FALSE;
        }
        if (sArena->nextFoe != 0)
            sArena->nextFoe--;
        if (sArena->toCome != 0 && sArena->nextFoe == 0 && sArena->alive < min(2 + sArena->wave / 3, MAX_FOES))
        {
            AddFoe();
            sArena->nextFoe = 50;
        }
        if (sArena->toCome == 0 && sArena->alive == 0)
        {
            sArena->state = STATE_CLEARED;
            sArena->timer = 0;
            AddScore(100 * sArena->wave);
            us->hp = min(us->maxHp, us->hp + us->maxHp / 4);
            PlaySE(SE_APPLAUSE);
        }
        break;
    case STATE_CLEARED:
        if (sArena->timer == 70)
        {
            for (u32 i = 0; i < SHOTS; i++)
            {
                if (sArena->shots[i].used)
                    RemoveShot(&sArena->shots[i]);
            }
            NextWave();
        }
        break;
    case STATE_OVER:
        us->timer++;
        if (sArena->timer == 50)
        {
            gSprites[us->sprite].invisible = TRUE;
            DrawResult();
            PlayFanfare(sArena->newBest ? MUS_OBTAIN_ITEM : MUS_LEVEL_UP);
        }
        if (sArena->timer > 90 && JOY_NEW(A_BUTTON | B_BUTTON | START_BUTTON))
        {
            sArena->state = STATE_LEAVING;
            BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        }
        break;
    }
}

// ---- running it ----

static void VBlankCB_Arena(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void CloseArena(void)
{
    MainCallback exitCallback = sArena->exitCallback;

    gSpecialVar_Result = sArena->score;
    SetVBlankCallback(NULL);
    ResetSpriteData();
    FreeAllSpritePalettes();
    FreeAllWindowBuffers();
    TRY_FREE_AND_SET_NULL(sArena);
    SetMainCallback2(exitCallback);
}

static void CB2_RunArena(void)
{
    if (sArena->state == STATE_LEAVING && !gPaletteFade.active)
    {
        CloseArena();
        return;
    }
    if (sArena->state != STATE_LEAVING)
    {
        if (sArena->timer < 0xFFF0)
            sArena->timer++;
        UpdateWave();
        UpdateUs();
        for (u32 i = 1; i < FIGHTERS; i++)
        {
            if (sArena->fighters[i].used)
                UpdateFoe(i);
        }
        UpdateShots();
        UpdateFlashes();
        for (u32 i = 0; i < FIGHTERS; i++)
        {
            if (sArena->fighters[i].used && !(i == 0 && sArena->state == STATE_OVER && sArena->timer >= 50))
                PoseFighter(&sArena->fighters[i]);
        }
        UpdateBars();
        if (!sArena->scoreShown || sArena->shownHp != (sArena->fighters[0].hp <= 0 ? 0 : max(1, sArena->fighters[0].hp * HP_WIDTH / sArena->fighters[0].maxHp)))
            DrawTop();
    }
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void InitSlots(struct Pokemon *mon)
{
    s32 level = GetMonData(mon, MON_DATA_LEVEL);
    s32 usual = 5 + level * 17 / 10;
    u32 species = sArena->fighters[0].species;
    s32 best = 0, second = 0;

    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        struct Slot *slot = &sArena->slots[i];
        u32 move = GetMonData(mon, MON_DATA_MOVE1 + i);
        s32 power, stat;
        u32 target;

        if (move == MOVE_NONE)
            continue;
        slot->move = move;
        slot->type = GetMoveType(move);
        target = GetMoveTarget(move);
        power = GetMovePower(move);
        power = power <= 1 ? 60 : Clamp(power, 30, 150);
        stat = GetMonData(mon, GetMoveCategory(move) == DAMAGE_CATEGORY_PHYSICAL ? MON_DATA_ATK : MON_DATA_SPATK);
        // Small moves are quick, big ones are slow: both are worth using
        slot->power = (40 + power * 3 / 5) * Clamp(stat * 16 / usual, 10, 24) / 64;
        if (slot->type == gSpeciesInfo[species].types[0] || slot->type == gSpeciesInfo[species].types[1])
            slot->power = slot->power * 3 / 2;
        if (GetMoveCategory(move) == DAMAGE_CATEGORY_STATUS)
        {
            slot->action = ACT_SHIELD;
            slot->fullWait = 420;
        }
        else if (target == TARGET_BOTH || target == TARGET_FOES_AND_ALLY || target == TARGET_ALL_BATTLERS)
        {
            slot->action = ACT_BURST;
            slot->fullWait = 90 + power / 2;
        }
        else if (GetMoveCategory(move) == DAMAGE_CATEGORY_PHYSICAL)
        {
            slot->action = ACT_STRIKE;
            slot->fullWait = 24 + power / 3;
        }
        else
        {
            slot->action = ACT_SHOT;
            slot->fullWait = 16 + power / 3;
        }
        slot->fullWait = slot->fullWait * 48 / (32 + Quickness(species));
        if (slot->action != ACT_SHIELD)
        {
            if (slot->power > best)
                second = best, best = slot->power;
            else if (slot->power > second)
                second = slot->power;
        }
        slot->fx = i;
        if (slot->action == ACT_SHOT || slot->action == ACT_BURST)
            LoadFx(i, slot->type);
    }
    // Halfway between this POKéMON and an average one: a strong one still feels strong,
    // a weak one can still win, and nobody walks through
    sArena->usualHit = (36 + (best + (second != 0 ? second : best)) / 2) / 2;
}

static void InitArena(void)
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][sArena->partySlot];
    struct Fighter *us = &sArena->fighters[0];
    s32 level = GetMonData(mon, MON_DATA_LEVEL);
    s32 bulk = GetMonData(mon, MON_DATA_MAX_HP) + GetMonData(mon, MON_DATA_DEF) + GetMonData(mon, MON_DATA_SPDEF);
    u32 graphicsId;

    LoadSpriteSheets(sSheets);
    LoadSpritePalette(&sPropsPalette);
    LoadCompressedSpriteSheetUsingHeap(&gBattleAnimTable[ANIM_TAG_IMPACT - ANIM_SPRITES_START].pic);
    LoadSpritePalette(&gBattleAnimTable[ANIM_TAG_IMPACT - ANIM_SPRITES_START].palette);

    us->used = TRUE;
    us->species = GetMonData(mon, MON_DATA_SPECIES);
    us->facing = DIR_SOUTH;
    us->state = FOE_MOVES;
    us->x = 120 << 8;
    us->y = 92 << 8;
    us->maxHp = us->hp = Clamp(bulk * 100 / (20 + level * 11 / 2), 75, 150);
    sArena->walkSpeed = 0x150 + Quickness(us->species) * 5;
    graphicsId = us->species + OBJ_EVENT_MON;
    if (IsMonShiny(mon))
        graphicsId += OBJ_EVENT_MON_SHINY;
    AddFighterSprites(us, graphicsId);
    InitSlots(mon);
    for (u32 i = 0; i < FLASHES; i++)
        sArena->flashSprites[i] = AddSprite(ANIM_TAG_IMPACT, ANIM_TAG_IMPACT, &sOam_32x32);
    sArena->shieldSprite = AddSprite(TAG_SHIELD, TAG_PROPS, &sOam_32x32);
    PutWindowTilemap(WIN_TOP);
    PutWindowTilemap(WIN_MOVES);
    DrawMoves();
    CopyWindowToVram(WIN_MOVES, COPYWIN_FULL);
    NextWave();
    CopyWindowToVram(WIN_TOP, COPYWIN_FULL);
}

static void CB2_LoadArena(void)
{
    switch (gMain.state)
    {
    case 0:
        SetVBlankHBlankCallbacksToNull();
        ClearScheduledBgCopiesToVram();
        ScanlineEffect_Stop();
        SetGpuReg(REG_OFFSET_DISPCNT, 0);
        DmaClearLarge16(3, (void *)VRAM, VRAM_SIZE, 0x1000);
        ResetPaletteFade();
        ResetTasks();
        ResetSpriteData();
        FreeAllSpritePalettes();
        CpuFill16(RGB_BLACK, (void *)PLTT, PLTT_SIZE);
        gMain.state++;
        break;
    case 1:
        ResetAllBgsCoordinates();
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
        SetBgTilemapBuffer(0, sArena->tilemaps[0]);
        SetBgTilemapBuffer(1, sArena->tilemaps[1]);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDALPHA, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
        LoadBgTiles(1, sRing_Gfx, sizeof(sRing_Gfx), 0);
        CpuCopy16(sRing_Map, sArena->tilemaps[1], sizeof(sRing_Map));
        LoadPalette(sRing_Pal, BG_PLTT_ID(1), sizeof(sRing_Pal));
        LoadPalette(sPanel_Pal, BG_PLTT_ID(15), PLTT_SIZE_4BPP);
        CopyBgTilemapBufferToVram(1);
        gMain.state++;
        break;
    case 2:
        InitWindows(sWindowTemplates);
        DeactivateAllTextPrinters();
        InitArena();
        gMain.state++;
        break;
    default:
        if (IsDma3ManagerBusyWithBgCopy())
            break;
        BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        PlayBGM(MUS_VS_FRONTIER_BRAIN);
        ShowBg(0);
        ShowBg(1);
        SetVBlankCallback(VBlankCB_Arena);
        SetMainCallback2(CB2_RunArena);
        break;
    }
}

void StartLiveArena(MainCallback exitCallback, u32 partySlot)
{
    sArena = AllocZeroed(sizeof(*sArena));
    if (sArena == NULL)
    {
        gSpecialVar_Result = 0;
        SetMainCallback2(exitCallback);
        return;
    }
    sArena->exitCallback = exitCallback;
    sArena->partySlot = min(partySlot, PARTY_SIZE - 1);
    gMain.state = 0;
    SetMainCallback2(CB2_LoadArena);
}

static void Task_StartFromField(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        CleanupOverworldWindowsAndTilemaps();
        DestroyTask(taskId);
        StartLiveArena(CB2_ReturnToFieldContinueScriptPlayMapMusic, gSpecialVar_0x8004);
    }
}

// callnative Script_LiveArena, then waitstate. VAR_0x8004 is the party slot.
// VAR_RESULT comes back holding the score; the best is kept in VAR_LIVE_ARENA_BEST.
void Script_LiveArena(void)
{
    LockPlayerFieldControls();
    FadeOutBGM(1);
    FadeScreen(FADE_TO_BLACK, 0);
    CreateTask(Task_StartFromField, 0);
}
