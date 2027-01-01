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
#define TAG_NUMBERS  0x5604
#define TAG_SIGNS    0x5605
#define TAG_SPARK    0x5606
#define TAG_BOSS     0x5607

// Colours of the ring picture that the game turns: 4 x 6 lights on the edge, 8 rows of the scoreboard
#define LIGHT_EDGE   112
#define LIGHT_BOARD  136
#define CROWD_OTHER  20 // so many rows further down: the crowd in its other pose

#define MAX_FOES     4
#define FIGHTERS     (MAX_FOES + 1) // the player's POKéMON is number 0
#define SHOTS        20
#define FLASHES      6
#define NUMBERS      5
#define SPARKS       7
#define FOE_FX       2
#define FX_BODY      (MAX_MON_MOVES + FOE_FX) // what the player's POKéMON itself leaves behind
#define FX_SLOTS     (FX_BODY + 1)

// Where the feet may be
#define RING_LEFT    20
#define RING_RIGHT   219
#define RING_TOP     52
#define RING_BOTTOM  125
#define RING_CORNER  20

#define SHIELD_TIME  130
#define BOSS_EVERY   5
#define BOOST_TIME   420
#define TIME_ATTACK  (90 * 60)

enum { WIN_TOP, WIN_MOVES, WIN_BIG };
enum { STATE_ANNOUNCE, STATE_FIGHT, STATE_CLEARED, STATE_OVER, STATE_LEAVING, STATE_PAUSED };
enum { FOE_APPEARS, FOE_MOVES, FOE_WINDS_UP, FOE_DASHES, FOE_FALLS };
enum { KIND_CHASER, KIND_SHOOTER, KIND_DASHER, KIND_GUARD };
enum { ACT_NONE, ACT_STRIKE, ACT_SHOT, ACT_BURST, ACT_SHIELD, ACT_HEX, ACT_BOOST, ACT_HEAL };
// In the order of signs.png
enum { AIL_NONE, AIL_BURN, AIL_POISON, AIL_PARALYSIS, AIL_SLEEP, AIL_FREEZE, AIL_WEAK, AIL_CONFUSED, SIGN_STRONG };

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
    u8 pictures;    // the big one: pictures of its battle sprite that fit, 0 if it is the small one made bigger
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
    u8 ailment;
    u8 guard;       // frames it still holds its guard up
    u8 sign;
    u16 ailmentTime;
};

struct Spark
{
    u8 sprite;
    u8 timer;
    bool8 ours;
};

struct Shot
{
    bool8 used;
    bool8 ours;
    u8 fx;
    u8 life;
    u8 type;
    u8 sprite;
    u8 struck;      // bits of the fighters it has gone through
    s16 power;
    s32 x, y, vx, vy;
    u16 flags;
    u8 range;       // frames it lives, 0 for as far as it goes
    s8 orbit;       // where on the circle around its owner, -1 once it is off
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
    u8 mode;
    u8 rift;
    bool8 won;
    bool8 bossCame;
    u8 pausedState;
    u8 buffered;    // a button pressed a little too early, 1 to 4
    u8 bufferTimer;
    u8 shake;
    u8 bestCombo;
    u8 numberSprites[NUMBERS];
    u8 numberTimers[NUMBERS];
    struct Spark sparks[SPARKS];
    u16 boost;      // frames left
    u8 boostKind;
    u8 crowdPose;
    u16 clock;      // time attack: what is left
    u16 beaten;
    u32 played;     // frames
    // How this kind of body moves, see sBodies
    s32 walkX, walkY;
    u8 body;        // its type
    u8 dodge;       // frames left of a dodge
    u8 dodgeTime;
    u8 dodgeWait;
    u8 tapKey;
    u8 tapTimer;
};

static EWRAM_DATA struct LiveArena *sArena = NULL;
static EWRAM_DATA u8 sRiftLosses = 0; // in a row

static const u32 sRing_Gfx[] = INCBIN_U32("graphics/live_arena/ring_tiles.bin");
static const u16 sRing_Map[] = INCBIN_U16("graphics/live_arena/ring_map.bin");
static const u16 sRing_Pal[] = INCGFX_U16("graphics/live_arena/ring.pal", ".gbapal");
static const u32 sBar_Gfx[] = INCGFX_U32("graphics/live_arena/hp_bar.png", ".4bpp", "-mwidth 4 -mheight 1");
static const u32 sWarning_Gfx[] = INCGFX_U32("graphics/live_arena/warning.png", ".4bpp");
static const u32 sShadow_Gfx[] = INCGFX_U32("graphics/live_arena/shadow.png", ".4bpp");
static const u32 sShield_Gfx[] = INCGFX_U32("graphics/live_arena/shield.png", ".4bpp");
static const u32 sDigits_Gfx[] = INCGFX_U32("graphics/live_arena/digits.png", ".4bpp");
static const u32 sSigns_Gfx[] = INCGFX_U32("graphics/live_arena/signs.png", ".4bpp");
static const u32 sSpark_Gfx[] = INCGFX_U32("graphics/live_arena/spark.png", ".4bpp");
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
    [WIN_BIG] =   {.bg = 0, .tilemapLeft = 5, .tilemapTop = 6,  .width = 20, .height = 8, .paletteNum = 15, .baseBlock = 151},
    DUMMY_WIN_TEMPLATE,
};

static const struct SpriteSheet sSheets[] =
{
    {sBar_Gfx, sizeof(sBar_Gfx), TAG_PROPS},
    {sWarning_Gfx, sizeof(sWarning_Gfx), TAG_WARNING},
    {sShadow_Gfx, sizeof(sShadow_Gfx), TAG_SHADOW},
    {sShield_Gfx, sizeof(sShield_Gfx), TAG_SHIELD},
    {sBar_Gfx, NUMBERS * 4 * TILE_SIZE_4BPP, TAG_NUMBERS}, // only holds the place: numbers are drawn into it
    {sSigns_Gfx, sizeof(sSigns_Gfx), TAG_SIGNS},
    {sSpark_Gfx, sizeof(sSpark_Gfx), TAG_SPARK},
    {}
};
static const struct SpritePalette sPropsPalette = {sProps_Pal, TAG_PROPS};

static const struct OamData sOam_64x64 = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
static const struct OamData sOam_32x32 = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};
static const struct OamData sOam_16x16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
static const struct OamData sOam_32x8 = {.shape = SPRITE_SHAPE(32x8), .size = SPRITE_SIZE(32x8), .priority = 1};
static const struct OamData sOam_8x8 = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};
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
// And how it sounds
static const u16 sTypeSounds[NUMBER_OF_MON_TYPES] =
{
    [TYPE_FIGHTING] = SE_M_VITAL_THROW,  [TYPE_FLYING] = SE_M_GUST,          [TYPE_POISON] = SE_M_BUBBLE3,
    [TYPE_GROUND] = SE_M_SAND_ATTACK,    [TYPE_ROCK] = SE_M_ROCK_THROW,      [TYPE_BUG] = SE_M_RAZOR_WIND2,
    [TYPE_GHOST] = SE_M_CONFUSE_RAY,     [TYPE_STEEL] = SE_M_SWORDS_DANCE,   [TYPE_FIRE] = SE_M_EMBER,
    [TYPE_WATER] = SE_M_BUBBLE,          [TYPE_GRASS] = SE_M_RAZOR_WIND,     [TYPE_ELECTRIC] = SE_M_THUNDER_WAVE,
    [TYPE_PSYCHIC] = SE_M_PSYBEAM,       [TYPE_ICE] = SE_M_ICY_WIND,         [TYPE_DRAGON] = SE_M_DRAGON_RAGE,
    [TYPE_DARK] = SE_M_FAINT_ATTACK,     [TYPE_FAIRY] = SE_M_CHARM,          [TYPE_COSMIC] = SE_M_MOONLIGHT,
};

// ---- every type fights its own way ----

enum
{
    SHOT_PIERCES = 1 << 0,
    SHOT_HOMES = 1 << 1,    // follows whoever is near
    SHOT_RETURNS = 1 << 2,  // comes back, and hits again
    SHOT_CHAINS = 1 << 3,   // jumps over to the next one
    SHOT_STAYS = 1 << 4,    // lies where it lands
    SHOT_ORBITS = 1 << 5,   // goes round its owner first
    SHOT_SHOVES = 1 << 6,
    SHOT_ONCE = 1 << 7,     // one of a burst: whoever is hit by one is not hit by the others
};

struct ShotStyle
{
    u8 count;   // side by side
    u8 speed;   // 8 is usual
    u8 range;   // frames, 0 for as far as it goes
    u8 power;   // each, 16 is all of it
    u8 flags;
};

static const struct ShotStyle sShotStyles[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NONE]     = {1, 8, 0, 16, 0},
    [TYPE_NORMAL]   = {1, 8, 0, 16, 0},
    [TYPE_FIGHTING] = {1, 11, 26, 20, 0},                           // a fist of air, short and hard
    [TYPE_FLYING]   = {1, 11, 0, 13, SHOT_PIERCES | SHOT_SHOVES},   // wind that blows them all away
    [TYPE_POISON]   = {1, 7, 20, 9, SHOT_STAYS | SHOT_PIERCES},     // a puddle that stays
    [TYPE_GROUND]   = {1, 6, 40, 20, SHOT_PIERCES | SHOT_SHOVES},
    [TYPE_ROCK]     = {1, 5, 0, 22, SHOT_PIERCES | SHOT_SHOVES},    // slow, and it goes on
    [TYPE_BUG]      = {3, 9, 60, 7, SHOT_HOMES},                    // a swarm
    [TYPE_GHOST]    = {1, 6, 0, 14, SHOT_HOMES | SHOT_PIERCES},
    [TYPE_STEEL]    = {1, 13, 0, 14, SHOT_PIERCES},                 // a bullet
    [TYPE_MYSTERY]  = {1, 8, 0, 16, 0},
    [TYPE_FIRE]     = {3, 7, 24, 9, 0},                             // a breath: all three only up close
    [TYPE_WATER]    = {2, 7, 0, 9, SHOT_SHOVES},
    [TYPE_GRASS]    = {2, 9, 56, 7, SHOT_RETURNS | SHOT_PIERCES},   // blades that come back
    [TYPE_ELECTRIC] = {1, 15, 0, 13, SHOT_CHAINS},
    [TYPE_PSYCHIC]  = {1, 6, 0, 16, SHOT_HOMES},
    [TYPE_ICE]      = {3, 9, 44, 7, SHOT_PIERCES},                  // a fan of shards
    [TYPE_DRAGON]   = {1, 10, 0, 17, SHOT_PIERCES},
    [TYPE_DARK]     = {2, 12, 30, 11, SHOT_PIERCES},
    [TYPE_FAIRY]    = {2, 6, 0, 10, SHOT_HOMES},
    [TYPE_STELLAR]  = {3, 8, 120, 8, SHOT_ORBITS | SHOT_PIERCES},
    [TYPE_COSMIC]   = {3, 8, 120, 8, SHOT_ORBITS | SHOT_PIERCES},   // stars that circle first
};

enum { STRIKE_THROUGH = 1, STRIKE_QUAKE = 2, STRIKE_RUSH = 4 };

struct StrikeStyle
{
    u8 speed;   // 8 is usual
    u8 time;    // frames, 11 is usual
    u8 flags;
};

static const struct StrikeStyle sStrikeStyles[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NONE]     = {8, 11, 0},
    [TYPE_NORMAL]   = {8, 11, 0},
    [TYPE_FIGHTING] = {9, 9, STRIKE_RUSH},      // one after the other
    [TYPE_FLYING]   = {9, 14, STRIKE_THROUGH},
    [TYPE_POISON]   = {8, 10, 0},
    [TYPE_GROUND]   = {6, 12, STRIKE_QUAKE},
    [TYPE_ROCK]     = {6, 12, STRIKE_QUAKE},    // everybody near feels it
    [TYPE_BUG]      = {10, 8, STRIKE_RUSH},
    [TYPE_GHOST]    = {8, 13, STRIKE_THROUGH},
    [TYPE_STEEL]    = {7, 12, STRIKE_QUAKE},
    [TYPE_MYSTERY]  = {8, 11, 0},
    [TYPE_FIRE]     = {9, 11, 0},
    [TYPE_WATER]    = {8, 14, STRIKE_THROUGH},
    [TYPE_GRASS]    = {8, 11, 0},
    [TYPE_ELECTRIC] = {12, 10, STRIKE_THROUGH},
    [TYPE_PSYCHIC]  = {10, 9, 0},
    [TYPE_ICE]      = {8, 15, STRIKE_THROUGH},
    [TYPE_DRAGON]   = {9, 14, STRIKE_THROUGH},
    [TYPE_DARK]     = {11, 9, 0},
    [TYPE_FAIRY]    = {8, 11, 0},
    [TYPE_STELLAR]  = {8, 12, STRIKE_THROUGH},
    [TYPE_COSMIC]   = {8, 12, STRIKE_THROUGH},
};

enum { DODGE_DASH, DODGE_ZIP, DODGE_TRAIL, DODGE_GLIDE, DODGE_LEAP, DODGE_CHARGE, DODGE_BLINK };

// How a body of this type moves. grip: 16 turns on the spot, 2 is a slide on ice.
struct Body
{
    u8 walk;        // in a hundred of what its SPEED gives
    u8 grip;
    u8 dodge;
    const u8 *dodgeName;
};

static const struct Body sBodies[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NONE]     = {100, 11, DODGE_DASH,   COMPOUND_STRING("DASH")},
    [TYPE_NORMAL]   = {100, 11, DODGE_DASH,   COMPOUND_STRING("DASH")},
    [TYPE_FIGHTING] = {106, 14, DODGE_DASH,   COMPOUND_STRING("SIDESTEP")},
    [TYPE_FLYING]   = {112,  6, DODGE_LEAP,   COMPOUND_STRING("SOAR")},
    [TYPE_POISON]   = { 94,  8, DODGE_TRAIL,  COMPOUND_STRING("TOXIC STEP")},
    [TYPE_GROUND]   = { 86,  5, DODGE_CHARGE, COMPOUND_STRING("EARTH CHARGE")},
    [TYPE_ROCK]     = { 78,  3, DODGE_CHARGE, COMPOUND_STRING("ROCK CHARGE")},
    [TYPE_BUG]      = {110, 14, DODGE_LEAP,   COMPOUND_STRING("HOP")},
    [TYPE_GHOST]    = { 98,  4, DODGE_BLINK,  COMPOUND_STRING("VANISH")},
    [TYPE_STEEL]    = { 80,  4, DODGE_CHARGE, COMPOUND_STRING("IRON CHARGE")},
    [TYPE_MYSTERY]  = {100, 11, DODGE_DASH,   COMPOUND_STRING("DASH")},
    [TYPE_FIRE]     = {102,  9, DODGE_TRAIL,  COMPOUND_STRING("FLAME DASH")},
    [TYPE_WATER]    = { 98,  5, DODGE_GLIDE,  COMPOUND_STRING("WAVE RIDE")},
    [TYPE_GRASS]    = { 96, 10, DODGE_LEAP,   COMPOUND_STRING("VINE SWING")},
    [TYPE_ELECTRIC] = {120, 16, DODGE_ZIP,    COMPOUND_STRING("ZIP")},
    [TYPE_PSYCHIC]  = { 94,  8, DODGE_BLINK,  COMPOUND_STRING("TELEPORT")},
    [TYPE_ICE]      = {106,  2, DODGE_GLIDE,  COMPOUND_STRING("ICE SLIDE")},
    [TYPE_DRAGON]   = {100,  6, DODGE_LEAP,   COMPOUND_STRING("DRAGON LEAP")},
    [TYPE_DARK]     = {108, 12, DODGE_ZIP,    COMPOUND_STRING("SHADOW STEP")},
    [TYPE_FAIRY]    = {100,  8, DODGE_BLINK,  COMPOUND_STRING("TWINKLE")},
    [TYPE_STELLAR]  = {102,  5, DODGE_BLINK,  COMPOUND_STRING("WARP")},
    [TYPE_COSMIC]   = {102,  5, DODGE_BLINK,  COMPOUND_STRING("WARP")},
};

static const struct { u8 time; u8 wait; u16 speed; } sDodges[] =
{
    [DODGE_DASH]   = { 9,  60, 0x440},
    [DODGE_ZIP]    = { 6,  34, 0x800},
    [DODGE_TRAIL]  = {11,  75, 0x3C0},
    [DODGE_GLIDE]  = {18,  70, 0x340},
    [DODGE_LEAP]   = {22,  70, 0x2C0},
    [DODGE_CHARGE] = {18, 100, 0x2C0},
    [DODGE_BLINK]  = { 8,  80, 0},
};

static const struct Foe sFoes[] =
{
    {SPECIES_RATTATA, KIND_CHASER},   {SPECIES_ODDISH, KIND_SHOOTER},   {SPECIES_SHINX, KIND_DASHER},
    {SPECIES_VULPIX, KIND_SHOOTER},   {SPECIES_SANDSHREW, KIND_GUARD}, {SPECIES_MACHOP, KIND_CHASER},    {SPECIES_GASTLY, KIND_SHOOTER},
    {SPECIES_SNEASEL, KIND_DASHER},   {SPECIES_MAGNETON, KIND_SHOOTER}, {SPECIES_SCYTHER, KIND_DASHER},
    {SPECIES_LUDICOLO, KIND_SHOOTER}, {SPECIES_LAIRON, KIND_GUARD},    {SPECIES_HOUNDOOM, KIND_SHOOTER},
    {SPECIES_ABSOL, KIND_DASHER},     {SPECIES_GENGAR, KIND_SHOOTER},   {SPECIES_HERACROSS, KIND_CHASER},
    {SPECIES_SLOWBRO, KIND_GUARD}, {SPECIES_ALAKAZAM, KIND_SHOOTER}, {SPECIES_ZANGOOSE, KIND_DASHER},  {SPECIES_ELECTIVIRE, KIND_CHASER},
};
enum { BOOST_POWER = 1, BOOST_BODY = 2, BOOST_SPEED = 4 };
static const u16 sBosses[] = {SPECIES_ARCANINE, SPECIES_TYRANITAR, SPECIES_METAGROSS, SPECIES_SALAMENCE, SPECIES_GARCHOMP};

// Rifts out in the world: a few short fights without turns, on the ground they happen on. docs/build_scripts/riftbg.py
static const u32 sRiftVerdant_Gfx[] = INCGFX_U32("graphics/live_arena/rift_verdant_tiles.bin", ".smol");
static const u16 sRiftVerdant_Map[] = INCBIN_U16("graphics/live_arena/rift_verdant_map.bin");
static const u16 sRiftVerdant_Pal[] = INCBIN_U16("graphics/live_arena/rift_verdant_pal.bin");
static const u32 sRiftRiver_Gfx[] = INCGFX_U32("graphics/live_arena/rift_river_tiles.bin", ".smol");
static const u16 sRiftRiver_Map[] = INCBIN_U16("graphics/live_arena/rift_river_map.bin");
static const u16 sRiftRiver_Pal[] = INCBIN_U16("graphics/live_arena/rift_river_pal.bin");
static const u32 sRiftCrystal_Gfx[] = INCGFX_U32("graphics/live_arena/rift_crystal_tiles.bin", ".smol");
static const u16 sRiftCrystal_Map[] = INCBIN_U16("graphics/live_arena/rift_crystal_map.bin");
static const u16 sRiftCrystal_Pal[] = INCBIN_U16("graphics/live_arena/rift_crystal_pal.bin");
static const u32 sRiftThalassa_Gfx[] = INCGFX_U32("graphics/live_arena/rift_thalassa_tiles.bin", ".smol");
static const u16 sRiftThalassa_Map[] = INCBIN_U16("graphics/live_arena/rift_thalassa_map.bin");
static const u16 sRiftThalassa_Pal[] = INCBIN_U16("graphics/live_arena/rift_thalassa_pal.bin");
static const u32 sRiftSky_Gfx[] = INCGFX_U32("graphics/live_arena/rift_sky_tiles.bin", ".smol");
static const u16 sRiftSky_Map[] = INCBIN_U16("graphics/live_arena/rift_sky_map.bin");
static const u16 sRiftSky_Pal[] = INCBIN_U16("graphics/live_arena/rift_sky_pal.bin");
static const u32 sRiftFrost_Gfx[] = INCGFX_U32("graphics/live_arena/rift_frost_tiles.bin", ".smol");
static const u16 sRiftFrost_Map[] = INCBIN_U16("graphics/live_arena/rift_frost_map.bin");
static const u16 sRiftFrost_Pal[] = INCBIN_U16("graphics/live_arena/rift_frost_pal.bin");

#define RIFT_WAVES 2

struct RiftFight
{
    const u32 *tiles;
    const u16 *map;
    const u16 *palette;
    u16 paletteSize;
    u16 boss;
    struct Foe foes[2];
    u8 heat;
    u8 level;       // of the big one
};

static const struct RiftFight sRifts[RIFT_COUNT] =
{
    [RIFT_VERDANT] = {sRiftVerdant_Gfx, sRiftVerdant_Map, sRiftVerdant_Pal, sizeof(sRiftVerdant_Pal), SPECIES_STARCURL, {{SPECIES_SHROOMISH, KIND_SHOOTER}, {SPECIES_SEEDOT, KIND_CHASER}}, 2, 18},
    [RIFT_RIVER] = {sRiftRiver_Gfx, sRiftRiver_Map, sRiftRiver_Pal, sizeof(sRiftRiver_Pal), SPECIES_NEBCLAW, {{SPECIES_SCYTHER, KIND_DASHER}, {SPECIES_SURSKIT, KIND_SHOOTER}}, 3, 23},
    [RIFT_CRYSTAL] = {sRiftCrystal_Gfx, sRiftCrystal_Map, sRiftCrystal_Pal, sizeof(sRiftCrystal_Pal), SPECIES_RIFTCAIRN, {{SPECIES_GRAVELER, KIND_GUARD}, {SPECIES_SABLEYE, KIND_SHOOTER}}, 4, 31},
    [RIFT_THALASSA] = {sRiftThalassa_Gfx, sRiftThalassa_Map, sRiftThalassa_Pal, sizeof(sRiftThalassa_Pal), SPECIES_ASTRORAY, {{SPECIES_CARVANHA, KIND_DASHER}, {SPECIES_STARMIE, KIND_SHOOTER}}, 3, 40},
    [RIFT_SKY] = {sRiftSky_Gfx, sRiftSky_Map, sRiftSky_Pal, sizeof(sRiftSky_Pal), SPECIES_NOVAWREN, {{SPECIES_SWABLU, KIND_SHOOTER}, {SPECIES_SKARMORY, KIND_DASHER}}, 6, 46},
    [RIFT_FROST] = {sRiftFrost_Gfx, sRiftFrost_Map, sRiftFrost_Pal, sizeof(sRiftFrost_Pal), SPECIES_VOIDLOP, {{SPECIES_SNORUNT, KIND_SHOOTER}, {SPECIES_SNEASEL, KIND_DASHER}}, 6, 53},
};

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

static void Spark(s32 x, s32 y, bool32 ours)
{
    for (u32 i = 0; i < SPARKS; i++)
    {
        struct Spark *spark = &sArena->sparks[i];
        struct Sprite *sprite = &gSprites[spark->sprite];

        if (spark->timer != 0)
            continue;
        spark->timer = 15;
        spark->ours = ours;
        sprite->x = x;
        sprite->y = y;
        sprite->subpriority = 205;
        return;
    }
}

static void UpdateSparks(void)
{
    for (u32 i = 0; i < SPARKS; i++)
    {
        struct Spark *spark = &sArena->sparks[i];
        struct Sprite *sprite = &gSprites[spark->sprite];

        if (spark->timer != 0)
            spark->timer--;
        sprite->invisible = spark->timer == 0;
        sprite->oam.tileNum = sprite->sheetTileStart + (spark->ours ? 0 : 3) + 2 - spark->timer / 5;
    }
}

// What a hit took off goes up from it. color is one of the props' colours.
static void ShowNumber(s32 value, u32 color, s32 x, s32 y)
{
    u32 pixels[4 * 8] = {0};
    u8 digits[4];
    u32 count = 0, slot = 0;
    struct Sprite *sprite;

    for (u32 i = 1; i < NUMBERS; i++)
    {
        if (sArena->numberTimers[i] < sArena->numberTimers[slot])
            slot = i;
    }
    value = Clamp(value, 1, 999);
    do
    {
        digits[count++] = value % 10;
        value /= 10;
    } while (value != 0);
    for (u32 i = 0; i < count; i++)
    {
        const u32 *digit = &sDigits_Gfx[digits[count - 1 - i] * 8];
        u32 left = 16 - count * 5 / 2 - 1 + i * 5;

        for (u32 row = 0; row < 8; row++)
        {
            for (u32 column = 0; column < 7; column++)
            {
                u32 pixel = (digit[row] >> (column * 4)) & 0xF;
                u32 at = left + column;
                u32 *target = &pixels[at / 8 * 8 + row];
                u32 shift = at % 8 * 4;

                if (pixel == 2)
                    *target = (*target & ~(0xF << shift)) | (color << shift);
                else if (pixel != 0 && ((*target >> shift) & 0xF) == 0)
                    *target |= pixel << shift;
            }
        }
    }
    sprite = &gSprites[sArena->numberSprites[slot]];
    sprite->oam.tileNum = sprite->sheetTileStart + slot * 4;
    CpuCopy32(pixels, (void *)(OBJ_VRAM0 + sprite->oam.tileNum * TILE_SIZE_4BPP), sizeof(pixels));
    sprite->x = Clamp(x, 14, 226);
    sprite->y = max(y, 24);
    sprite->subpriority = 0;
    sArena->numberTimers[slot] = 34;
}

static void UpdateNumbers(void)
{
    for (u32 i = 0; i < NUMBERS; i++)
    {
        struct Sprite *sprite = &gSprites[sArena->numberSprites[i]];

        if (sArena->numberTimers[i] != 0 && --sArena->numberTimers[i] > 18 && sprite->y > 22)
            sprite->y--;
        sprite->invisible = sArena->numberTimers[i] == 0;
    }
}

static void SetLight(u32 color, u16 value)
{
    gPlttBufferUnfaded[color] = value;
    gPlttBufferFaded[color] = value;
}

// The edge runs, the scoreboard plays, the crowd jumps (more so when it goes well), and a heavy hit shakes the floor
static void UpdateHall(void)
{
    u32 cheer = sArena->state == STATE_CLEARED || sArena->combo >= 4 ? 10 : sArena->combo >= 2 ? 18 : 32;

    if (sArena->mode != LIVE_ARENA_RIFT && !gPaletteFade.active)
    {
        if (sArena->timer % 5 == 0)
        {
            u32 step = sArena->timer / 5;

            for (u32 i = 0; i < 24; i++)
                SetLight(LIGHT_EDGE + i / 6 * 6 + (i + step) % 6, sRing_Pal[LIGHT_EDGE + i - 16]);
        }
        if (sArena->timer % 7 == 0)
        {
            u32 level = 2 + Random() % 6;

            for (u32 i = 0; i < 8; i++)
                SetLight(LIGHT_BOARD + i, i <= level ? sRing_Pal[LIGHT_BOARD + i - 16] : RGB(2, 3, 6));
        }
    }
    if (sArena->mode != LIVE_ARENA_RIFT && sArena->timer % cheer == 0)
    {
        sArena->crowdPose ^= 1;
        CpuCopy16(&sRing_Map[(1 + (sArena->crowdPose ? CROWD_OTHER : 0)) * 32], &sArena->tilemaps[1][1 * 32], 4 * 32 * sizeof(u16));
        ScheduleBgCopyTilemapToVram(1);
    }
    if (sArena->shake != 0)
        sArena->shake--;
    SetGpuReg(REG_OFFSET_BG1HOFS, sArena->shake == 0 ? 0 : sArena->shake & 2 ? 2 : -2);
    SetGpuReg(REG_OFFSET_BG1VOFS, sArena->shake & 1);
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
    if (sArena->mode == LIVE_ARENA_TIME)
    {
        u32 seconds = (sArena->clock + 59) / 60;

        ConvertIntToDecimalStringN(gStringVar1, seconds / 60, STR_CONV_MODE_LEFT_ALIGN, 1);
        ConvertIntToDecimalStringN(gStringVar2, seconds % 60, STR_CONV_MODE_LEADING_ZEROS, 2);
        StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("TIME {STR_VAR_1}:{STR_VAR_2}"));
        Print(WIN_TOP, FONT_NARROW, 134, 1, seconds <= 10 ? sTextColor_Gold : sTextColor_Bright, gStringVar4);
    }
    else
    {
        ConvertIntToDecimalStringN(gStringVar1, sArena->wave, STR_CONV_MODE_LEFT_ALIGN, 2);
        StringExpandPlaceholders(gStringVar4, sArena->mode == LIVE_ARENA_RIFT ? COMPOUND_STRING("RIFT") : sArena->mode == LIVE_ARENA_TRAINING ? COMPOUND_STRING("TRAINING") : sArena->mode == LIVE_ARENA_BOSSES ? COMPOUND_STRING("BOSS {STR_VAR_1}") : COMPOUND_STRING("WAVE {STR_VAR_1}"));
        Print(WIN_TOP, FONT_NARROW, 134, 1, sTextColor_Bright, gStringVar4);
    }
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

static bool32 IsBossWave(void)
{
    return sArena->mode == LIVE_ARENA_BOSSES || (sArena->mode == LIVE_ARENA_RIFT && sArena->wave == RIFT_WAVES) || (sArena->mode == LIVE_ARENA_SURVIVAL && sArena->wave % BOSS_EVERY == 0);
}

static u32 RecordVar(void)
{
    static const u16 sVars[] = {VAR_LIVE_ARENA_BEST, VAR_LIVE_ARENA_BEST_TIME, VAR_LIVE_ARENA_BEST_BOSSES};

    return sVars[min(sArena->mode, ARRAY_COUNT(sVars) - 1)];
}

static void DrawAnnouncement(void)
{
    DrawPanel(WIN_BIG);
    ConvertIntToDecimalStringN(gStringVar1, sArena->wave, STR_CONV_MODE_LEFT_ALIGN, 2);
    StringExpandPlaceholders(gStringVar4, sArena->mode == LIVE_ARENA_RIFT ? COMPOUND_STRING("RIFT BATTLE")
                                        : sArena->mode == LIVE_ARENA_TIME ? COMPOUND_STRING("TIME ATTACK")
                                        : sArena->mode == LIVE_ARENA_TRAINING ? COMPOUND_STRING("TRAINING")
                                        : sArena->mode == LIVE_ARENA_BOSSES ? COMPOUND_STRING("BOSS {STR_VAR_1}") : COMPOUND_STRING("WAVE {STR_VAR_1}"));
    PrintCentered(6, sTextColor_Bright, gStringVar4);
    if (IsBossWave())
    {
        StringCopy(gStringVar1, GetSpeciesName(sArena->foes[0].species));
        StringExpandPlaceholders(gStringVar4, sArena->mode == LIVE_ARENA_RIFT ? COMPOUND_STRING("{STR_VAR_1} appears!") : COMPOUND_STRING("{STR_VAR_1} enters the ring!"));
        PrintCentered(28, sTextColor_Gold, gStringVar4);
    }
    else if (sArena->mode == LIVE_ARENA_TIME)
    {
        PrintCentered(24, sTextColor_White, COMPOUND_STRING("90 seconds. Beat as many"));
        PrintCentered(38, sTextColor_White, COMPOUND_STRING("as you can!"));
    }
    else if (sArena->mode == LIVE_ARENA_TRAINING)
    {
        PrintCentered(21, sTextColor_White, COMPOUND_STRING("Nothing can hurt you here."));
        PrintCentered(34, sTextColor_White, COMPOUND_STRING("D-pad twice, or SELECT:"));
        PrintCentered(46, sTextColor_Gold, sBodies[sArena->body].dodgeName);
    }
    else if (sArena->wave == 1)
    {
        PrintCentered(21, sTextColor_White, COMPOUND_STRING("Attack with A, B, L and R."));
        PrintCentered(34, sTextColor_White, COMPOUND_STRING("D-pad twice, or SELECT:"));
        PrintCentered(46, sTextColor_Gold, sBodies[sArena->body].dodgeName);
    }
    else
    {
        PrintCentered(28, sTextColor_White, COMPOUND_STRING("Get ready!"));
    }
    ShowBig();
}

static void DrawPause(void)
{
    DrawPanel(WIN_BIG);
    PrintCentered(6, sTextColor_Bright, COMPOUND_STRING("PAUSED"));
    PrintCentered(24, sTextColor_White, COMPOUND_STRING("START: back to the fight"));
    PrintCentered(36, sTextColor_White, sArena->mode == LIVE_ARENA_RIFT ? COMPOUND_STRING("SELECT: leave the rift") : COMPOUND_STRING("SELECT: leave the ring"));
    ConvertIntToDecimalStringN(gStringVar1, VarGet(RecordVar()), STR_CONV_MODE_LEFT_ALIGN, 5);
    StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("Best score {STR_VAR_1}"));
    if (sArena->mode < LIVE_ARENA_TRAINING)
        PrintCentered(48, sTextColor_Gold, gStringVar4);
    ShowBig();
}

static const u8 *RankName(u32 score)
{
    return score >= 18000 ? COMPOUND_STRING("NEXUS RANK") : score >= 10000 ? COMPOUND_STRING("PLATINUM RANK") : score >= 6000 ? COMPOUND_STRING("GOLD RANK")
         : score >= 3000 ? COMPOUND_STRING("SILVER RANK") : score >= 1000 ? COMPOUND_STRING("BRONZE RANK") : COMPOUND_STRING("What a fight!");
}

static void PrintBoth(u32 y, const u8 *color, const u8 *format, u32 first, u32 second)
{
    ConvertIntToDecimalStringN(gStringVar1, first, STR_CONV_MODE_LEFT_ALIGN, 5);
    ConvertIntToDecimalStringN(gStringVar2, second, STR_CONV_MODE_LEFT_ALIGN, 5);
    StringExpandPlaceholders(gStringVar4, format);
    PrintCentered(y, color, gStringVar4);
}

static void DrawResult(void)
{
    u32 seconds = sArena->played / 60;

    DrawPanel(WIN_BIG);
    if (sArena->mode == LIVE_ARENA_RIFT)
    {
        PrintCentered(10, sTextColor_Bright, sArena->won ? COMPOUND_STRING("THE RIFT IS CALM!") : COMPOUND_STRING("It was too fast!"));
        PrintBoth(28, sTextColor_Gold, COMPOUND_STRING("Beaten {STR_VAR_1}   Best combo x{STR_VAR_2}"), sArena->beaten, sArena->bestCombo);
        ConvertIntToDecimalStringN(gStringVar1, seconds / 60, STR_CONV_MODE_LEFT_ALIGN, 2);
        ConvertIntToDecimalStringN(gStringVar2, seconds % 60, STR_CONV_MODE_LEADING_ZEROS, 2);
        StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("Time {STR_VAR_1}:{STR_VAR_2}"));
        PrintCentered(42, sTextColor_White, gStringVar4);
        ShowBig();
        return;
    }
    if (sArena->mode == LIVE_ARENA_TRAINING)
        PrintCentered(3, sTextColor_Bright, COMPOUND_STRING("Good training!"));
    else if (sArena->newBest)
        PrintCentered(3, sTextColor_Bright, COMPOUND_STRING("NEW RECORD!"));
    else
        PrintCentered(3, sTextColor_Bright, RankName(sArena->score));
    if (sArena->newBest && sArena->mode == LIVE_ARENA_SURVIVAL && sArena->score >= 1000)
        PrintCentered(15, sTextColor_Gold, RankName(sArena->score));
    else if (sArena->mode != LIVE_ARENA_TRAINING)
        PrintBoth(15, sTextColor_Dim, COMPOUND_STRING("Best score {STR_VAR_1}"), VarGet(RecordVar()), 0);
    PrintBoth(27, sTextColor_Gold, COMPOUND_STRING("Score {STR_VAR_1}   Wave {STR_VAR_2}"), sArena->score, sArena->wave);
    PrintBoth(38, sTextColor_White, COMPOUND_STRING("Beaten {STR_VAR_1}   Best combo x{STR_VAR_2}"), sArena->beaten, sArena->bestCombo);
    ConvertIntToDecimalStringN(gStringVar1, seconds / 60, STR_CONV_MODE_LEFT_ALIGN, 2);
    ConvertIntToDecimalStringN(gStringVar2, seconds % 60, STR_CONV_MODE_LEADING_ZEROS, 2);
    StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("Time {STR_VAR_1}:{STR_VAR_2}"));
    PrintCentered(49, sTextColor_White, gStringVar4);
    ShowBig();
}

// ---- fighters ----

// The big one is drawn as in a battle: nothing is stretched, so its lines stay as fine as they were drawn
static bool32 AddBossPicture(struct Fighter *fighter)
{
    u8 *pictures = Alloc(MON_PIC_SIZE * MAX_MON_PIC_FRAMES);
    struct SpritePalette palette = {GetMonSpritePalFromSpeciesAndPersonality(fighter->species, FALSE, 0), TAG_BOSS};

    if (pictures == NULL)
        return FALSE;
    LoadSpecialPokePic(pictures, fighter->species, 0, TRUE);
    for (fighter->pictures = MAX_MON_PIC_FRAMES; fighter->pictures != 0; fighter->pictures--)
    {
        struct SpriteSheet sheet = {pictures, fighter->pictures * MON_PIC_SIZE, TAG_BOSS};

        LoadSpriteSheet(&sheet);
        if (GetSpriteTileStartByTag(TAG_BOSS) != TAG_NONE)
            break;
    }
    Free(pictures);
    if (fighter->pictures == 0)
        return FALSE;
    LoadSpritePalette(&palette);
    fighter->sprite = AddSprite(TAG_BOSS, TAG_BOSS, &sOam_64x64);
    return TRUE;
}

static void AddFighterSprites(struct Fighter *fighter, u32 graphicsId)
{
    struct Sprite *sprite;
    bool32 picture = fighter->boss && AddBossPicture(fighter);

    if (!picture)
        fighter->sprite = CreateObjectGraphicsSprite(graphicsId, SpriteCallbackDummy, 0, -64, 0);
    sprite = &gSprites[fighter->sprite];
    sprite->oam.priority = 1;
    sprite->invisible = TRUE;
    if (fighter->boss && !picture)
    {
        sprite->subspriteTables = NULL;
        sprite->subspriteMode = SUBSPRITES_OFF;
        sprite->affineAnims = gDummySpriteAffineAnimTable;
        sprite->oam.affineMode = ST_OAM_AFFINE_DOUBLE;
        sprite->oam.matrixNum = AllocOamMatrix();
        CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, ST_OAM_AFFINE_DOUBLE);
    }
    fighter->shadow = AddSprite(TAG_SHADOW, TAG_PROPS, &sOam_16x8);
    fighter->sign = AddSprite(TAG_SIGNS, TAG_PROPS, &sOam_8x8);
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

    if (fighter->boss && fighter->pictures == 0)
    {
        FreeOamMatrix(sprite->oam.matrixNum);
        sprite->oam.affineMode = ST_OAM_AFFINE_OFF;
    }
    DestroySprite(sprite);
    if (fighter->pictures != 0)
    {
        FreeSpriteTilesByTag(TAG_BOSS);
        FreeSpritePaletteByTag(TAG_BOSS);
    }
    DestroySprite(&gSprites[fighter->shadow]);
    DestroySprite(&gSprites[fighter->sign]);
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

    if (fighter->pictures == 0 && sprite->animNum != anim)
        StartSpriteAnim(sprite, anim);
    sprite->x = x;
    sprite->y = y + 2 - height / 2;
    if (fighter == &sArena->fighters[0] && sArena->dodge != 0)
    {
        u32 kind = sBodies[sArena->body].dodge;

        if (kind == DODGE_LEAP)
            sprite->y -= gSineTable[sArena->dodge * 128 / sArena->dodgeTime] * 26 / 256;
        blink = kind == DODGE_BLINK || (kind == DODGE_ZIP && (sArena->dodge & 1));
    }
    if (fighter->pictures != 0)
    {
        u32 picture = fighter->pictures > 1 && (fighter->state == FOE_WINDS_UP || fighter->state == FOE_DASHES || (sArena->timer & 16)) ? MON_PIC_SIZE / TILE_SIZE_4BPP : 0;

        // Battle sprites look to the left
        sprite->oam.matrixNum = sArena->fighters[0].x > fighter->x ? ST_OAM_HFLIP : 0;
        sprite->oam.tileNum = sprite->sheetTileStart + picture;
        sprite->y = y + 6 - height / 2 + gSpeciesInfo[fighter->species].frontPicYOffset;
        height = 36; // the sign and the bar
    }
    else if (fighter->boss)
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
    {
        struct Sprite *sign = &gSprites[fighter->sign];
        bool32 us = fighter == &sArena->fighters[0];
        u32 shown = fighter->ailment != AIL_NONE ? fighter->ailment : us && sArena->boost != 0 ? SIGN_STRONG : 0;

        sign->x = us ? x : x + 20;
        sign->y = max(fighter->boss ? y - height * 8 / 5 + 8 : y - height + 2 - (us ? 3 : 0), 24);
        sign->subpriority = 0;
        sign->oam.tileNum = sign->sheetTileStart + (shown != 0 ? shown - 1 : 0);
        sign->invisible = shown == 0 || fighter->state == FOE_FALLS || (us && fighter->ailment == AIL_NONE && sArena->boost < 60 && (sArena->boost & 4));
    }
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
        warning->oam.tileNum = warning->sheetTileStart + (fighter->guard != 0 ? 4 : 0);
        warning->invisible = fighter->state != FOE_WINDS_UP && fighter->guard == 0;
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
    modifier = modifier >= 64 ? 28 : modifier > 16 ? 24 : modifier == 16 ? 16 : modifier >= 8 ? 11 : 7;
    // Nobody knows beforehand what comes out of a rift, so there it counts for half
    return sArena->mode == LIVE_ARENA_RIFT ? (modifier + 16) / 2 : modifier;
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

// How far on the fight is. The boss rush starts where it hurts.
static s32 Heat(void)
{
    if (sArena->mode == LIVE_ARENA_RIFT)
        return sRifts[sArena->rift].heat + sArena->wave;
    return sArena->mode == LIVE_ARENA_BOSSES ? 3 + sArena->wave * 2 : sArena->wave;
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

// ---- ailments: burn and poison wear it down, paralysis slows it, sleep and ice stop it for a moment ----

static u32 AilmentOf(u32 moveEffect)
{
    switch (moveEffect)
    {
    case MOVE_EFFECT_BURN:
        return AIL_BURN;
    case MOVE_EFFECT_POISON:
    case MOVE_EFFECT_TOXIC:
        return AIL_POISON;
    case MOVE_EFFECT_PARALYSIS:
        return AIL_PARALYSIS;
    case MOVE_EFFECT_SLEEP:
        return AIL_SLEEP;
    case MOVE_EFFECT_FREEZE:
        return AIL_FREEZE;
    case MOVE_EFFECT_CONFUSION:
        return AIL_CONFUSED;
    default:
        return AIL_NONE;
    }
}

// What the move does besides, and how often in a hundred
static u32 MoveAilment(u32 move, u32 *chance)
{
    *chance = 100;
    if (GetMoveCategory(move) == DAMAGE_CATEGORY_STATUS)
    {
        u32 ailment = AilmentOf(GetMoveNonVolatileStatus(move));

        if (ailment != AIL_NONE)
            return ailment;
        if (GetMoveEffect(move) == EFFECT_CONFUSE)
            return AIL_CONFUSED;
        if (GetMoveEffect(move) == EFFECT_LEECH_SEED)
            return AIL_POISON;
    }
    for (u32 i = 0; i < GetMoveAdditionalEffectCount(move); i++)
    {
        const struct AdditionalEffect *effect = GetMoveAdditionalEffectById(move, i);
        u32 ailment = AilmentOf(effect->moveEffect);

        if (effect->self)
            continue;
        if (effect->moveEffect == STAT_CHANGE_EFFECT_MINUS)
            ailment = AIL_WEAK;
        if (ailment == AIL_NONE)
            continue;
        if (effect->chance != 0)
            *chance = effect->chance + 5;
        return ailment;
    }
    return AIL_NONE;
}

static bool32 HasType(u32 species, u32 type)
{
    return gSpeciesInfo[species].types[0] == type || gSpeciesInfo[species].types[1] == type;
}

static void Afflict(struct Fighter *fighter, u32 ailment)
{
    static const u16 sTimes[] = {[AIL_BURN] = 300, [AIL_POISON] = 360, [AIL_PARALYSIS] = 300, [AIL_SLEEP] = 140, [AIL_FREEZE] = 90, [AIL_WEAK] = 300, [AIL_CONFUSED] = 150};
    bool32 us = fighter == &sArena->fighters[0];

    if (ailment == AIL_NONE || fighter->ailment != AIL_NONE || fighter->hp <= 0)
        return;
    if ((ailment == AIL_BURN && HasType(fighter->species, TYPE_FIRE)) || (ailment == AIL_FREEZE && HasType(fighter->species, TYPE_ICE))
     || (ailment == AIL_PARALYSIS && HasType(fighter->species, TYPE_ELECTRIC))
     || (ailment == AIL_POISON && (HasType(fighter->species, TYPE_POISON) || HasType(fighter->species, TYPE_STEEL))))
        return;
    if ((us || fighter->boss) && (ailment == AIL_SLEEP || ailment == AIL_FREEZE || ailment == AIL_CONFUSED))
        ailment = AIL_PARALYSIS; // nobody takes the pad out of the player's hands, or the big one out of the fight
    fighter->ailment = ailment;
    fighter->ailmentTime = us ? 200 : sTimes[ailment];
    if (!us && (ailment == AIL_SLEEP || ailment == AIL_FREEZE))
    {
        fighter->state = FOE_MOVES;
        fighter->guard = 0;
        fighter->wait = fighter->slowness;
    }
}

static void FoeFalls(struct Fighter *foe)
{
    foe->hp = 0;
    foe->state = FOE_FALLS;
    foe->timer = 0;
    foe->guard = 0;
    foe->ailment = AIL_NONE;
    foe->moving = FALSE;
    PlayCry_Normal(foe->species, 0);
    sArena->beaten++;
    sArena->combo = min(sArena->combo + 1, 9);
    sArena->bestCombo = max(sArena->bestCombo, sArena->combo);
    sArena->comboTimer = 150;
    if (foe->boss)
        sArena->shake = 24;
    AddScore((foe->boss ? 500 : 50 + sArena->wave * 5) * sArena->combo);
}

// Every so often a burn or poison takes its share
static void AilmentWorks(struct Fighter *fighter)
{
    bool32 us = fighter == &sArena->fighters[0];

    if (fighter->ailment == AIL_NONE)
        return;
    if (--fighter->ailmentTime == 0)
    {
        fighter->ailment = AIL_NONE;
        return;
    }
    if ((fighter->ailment == AIL_BURN || fighter->ailment == AIL_POISON) && fighter->ailmentTime % 45 == 0)
    {
        s32 share = max(1, fighter->maxHp / (us ? 40 : fighter->boss ? 60 : fighter->ailment == AIL_POISON ? 16 : 22));

        if (us)
        {
            fighter->hp = max(min(1, fighter->hp), fighter->hp - share);
            return;
        }
        fighter->hp -= share;
        ShowNumber(share, fighter->ailment == AIL_BURN ? 11 : 10, fighter->x >> 8, (fighter->y >> 8) - 22);
        if (fighter->hp <= 0)
            FoeFalls(fighter);
    }
}

// move is what hit it; without power it only carries its ailment
static void HurtFoe(u32 i, s32 power, u32 type, u32 move, bool32 shoves, s32 fromX, s32 fromY)
{
    struct Fighter *foe = &sArena->fighters[i];
    u32 modifier = TypeModifier(type, foe->species), chance = 0;
    s32 dx = (foe->x - fromX) >> 8, dy = (foe->y - fromY) >> 8;
    s32 distance = max(1, Distance(dx, dy));
    s32 push = foe->boss ? 0x100 : foe->guard != 0 ? 0x80 : 0x300;
    u32 ailment = move == MOVE_NONE ? AIL_NONE : MoveAilment(move, &chance);

    if (shoves)
        push = push * 2;
    if (power != 0)
    {
        if (sArena->boost != 0 && (sArena->boostKind & BOOST_POWER))
            power = power * 3 / 2;
        if (foe->ailment == AIL_WEAK)
            power = power * 5 / 4;
        if (foe->ailment == AIL_SLEEP || foe->ailment == AIL_FREEZE)
        {
            power = power * 3 / 2;
            foe->ailment = AIL_NONE;
        }
        power = max(1, power * (s32)modifier / 16);
        if (foe->guard != 0)
            power = max(1, power / 4);
        foe->hp -= power;
        ShowNumber(power, foe->guard != 0 ? 13 : modifier > 16 ? 4 : modifier < 16 ? 13 : 2, foe->x >> 8, (foe->y >> 8) - 24);
        if (power * 3 >= foe->maxHp || modifier > 16)
            sArena->shake = max(sArena->shake, 8);
    }
    foe->hurt = 12;
    foe->vx = dx * push / distance;
    foe->vy = dy * push / distance;
    Flash(foe->x >> 8, (foe->y >> 8) - 12);
    if (foe->guard != 0)
        PlaySE(SE_M_REFLECT);
    else
        PlaySE(modifier > 16 ? SE_SUPER_EFFECTIVE : modifier < 16 ? SE_NOT_EFFECTIVE : SE_EFFECTIVE);
    // Only a heavy hit breaks what it was about to do, and never what the big one does
    if (!foe->boss && power * 5 >= foe->maxHp * 2 && (foe->state == FOE_WINDS_UP || foe->state == FOE_DASHES))
    {
        foe->state = FOE_MOVES;
        foe->wait = foe->slowness;
    }
    if (foe->hp <= 0)
        FoeFalls(foe);
    else if (foe->guard == 0 && Random() % 100 < chance)
        Afflict(foe, ailment);
}

static void EndRun(void)
{
    struct Fighter *us = &sArena->fighters[0];

    if (sArena->mode < LIVE_ARENA_TRAINING)
    {
        sArena->newBest = sArena->score > VarGet(RecordVar());
        if (sArena->newBest)
            VarSet(RecordVar(), sArena->score);
    }
    sArena->state = STATE_OVER;
    sArena->timer = 0;
    us->moving = FALSE;
    FadeOutBGM(3);
}

static void HurtUs(const struct Fighter *foe, s32 power, u32 moveType, s32 fromX, s32 fromY)
{
    static const u8 sTypeAilments[NUMBER_OF_MON_TYPES] = {[TYPE_FIRE] = AIL_BURN, [TYPE_ELECTRIC] = AIL_PARALYSIS, [TYPE_ICE] = AIL_PARALYSIS, [TYPE_POISON] = AIL_POISON};
    struct Fighter *us = &sArena->fighters[0];
    s32 dx = (us->x - fromX) >> 8, dy = (us->y - fromY) >> 8;
    s32 distance = max(1, Distance(dx, dy));

    if (us->hurt != 0 || sArena->strike != 0 || sArena->dodge != 0 || us->hp <= 0 || sArena->state != STATE_FIGHT)
        return;
    // The heavy ones hardly move
    us->vx = dx * (sBodies[sArena->body].dodge == DODGE_CHARGE ? 0xC0 : 0x280) / distance;
    us->vy = dy * (sBodies[sArena->body].dodge == DODGE_CHARGE ? 0xC0 : 0x280) / distance;
    if (sArena->shield != 0)
    {
        us->hurt = 16;
        PlaySE(SE_M_REFLECT);
        return;
    }
    power = max(1, power * (s32)TypeModifier(moveType, us->species) / 16);
    if (sArena->boost != 0 && (sArena->boostKind & BOOST_BODY))
        power = max(1, power * 2 / 3);
    us->hurt = 50;
    sArena->combo = 0;
    sArena->scoreShown = FALSE;
    sArena->shake = max(sArena->shake, 10);
    Flash(us->x >> 8, (us->y >> 8) - 12);
    PlaySE(SE_EFFECTIVE);
    if (sArena->mode == LIVE_ARENA_TRAINING)
        return;
    us->hp = max(0, us->hp - power);
    ShowNumber(power, 5, us->x >> 8, (us->y >> 8) - 26);
    if (us->hp == 0)
    {
        us->state = FOE_FALLS;
        EndRun();
        PlayCry_Normal(us->species, 0);
    }
    else if (Random() % 6 == 0)
    {
        Afflict(us, sTypeAilments[moveType]);
    }
}

// ---- what flies ----

static struct Shot *Shoot(bool32 ours, u32 fx, u32 type, s32 power, u32 flags, s32 x, s32 y, s32 vx, s32 vy)
{
    for (u32 i = 0; i < SHOTS; i++)
    {
        struct Shot *shot = &sArena->shots[i];
        const struct Fx *look = &sArena->fx[fx];

        if (shot->used)
            continue;
        CpuFill16(0, shot, sizeof(*shot));
        shot->sprite = AddSprite(look->tag, look->tag, look->size == 4 ? &sOam_32x32 : &sOam_16x16);
        if (shot->sprite == MAX_SPRITES)
            return NULL;
        shot->used = TRUE;
        shot->ours = ours;
        shot->flags = flags;
        shot->orbit = -1;
        shot->fx = fx;
        shot->type = type;
        shot->power = power;
        shot->x = x;
        shot->y = y;
        shot->vx = vx;
        shot->vy = vy;
        return shot;
    }
    return NULL;
}

static void RemoveShot(struct Shot *shot)
{
    DestroySprite(&gSprites[shot->sprite]);
    shot->used = FALSE;
}

static bool32 CanBeHit(const struct Fighter *foe)
{
    return foe->used && foe->state != FOE_APPEARS && foe->state != FOE_FALLS;
}

// The nearest one to hit, not counting those in the mask; 0 is nobody
static u32 Nearest(s32 x, s32 y, u32 not, s32 within)
{
    u32 nearest = 0;

    for (u32 i = 1; i < FIGHTERS; i++)
    {
        struct Fighter *foe = &sArena->fighters[i];
        s32 distance;

        if (!CanBeHit(foe) || (not & (1 << i)))
            continue;
        distance = Distance((foe->x - x) >> 8, (foe->y - y) >> 8);
        if (distance < within)
        {
            within = distance;
            nearest = i;
        }
    }
    return nearest;
}

// Turns a shot a little towards a point; keeps its speed
static void Steer(struct Shot *shot, s32 x, s32 y, s32 strength)
{
    s32 dx = (x - shot->x) >> 8, dy = (y - shot->y) >> 8;
    s32 distance = max(1, Distance(dx, dy)), speed = max(1, Distance(shot->vx, shot->vy)), now;

    shot->vx += dx * strength / distance;
    shot->vy += dy * strength / distance;
    now = max(1, Distance(shot->vx, shot->vy));
    shot->vx = shot->vx * speed / now;
    shot->vy = shot->vy * speed / now;
}

static void ShotHits(struct Shot *shot, u32 j)
{
    u32 move = shot->fx < MAX_MON_MOVES ? sArena->slots[shot->fx].move : MOVE_NONE;

    shot->struck |= 1 << j;
    if (shot->flags & SHOT_ONCE)
    {
        for (u32 i = 0; i < SHOTS; i++)
        {
            struct Shot *other = &sArena->shots[i];

            if (other->used && other->ours && (other->flags & SHOT_ONCE) && other->fx == shot->fx)
                other->struck |= 1 << j;
        }
    }
    HurtFoe(j, shot->power, shot->type, move, shot->flags & SHOT_SHOVES, shot->x - shot->vx * 4, shot->y - shot->vy * 4);
    if (shot->flags & SHOT_CHAINS)
    {
        u32 next = Nearest(shot->x, shot->y, shot->struck, 110);

        if (next != 0)
        {
            struct Fighter *foe = &sArena->fighters[next];
            s32 dx = (foe->x - shot->x) >> 8, dy = (foe->y - shot->y) >> 8, distance = max(1, Distance(dx, dy));

            shot->power = max(1, shot->power * 2 / 3);
            shot->vx = dx * 0x700 / distance;
            shot->vy = dy * 0x700 / distance;
            return;
        }
    }
    if (!(shot->flags & (SHOT_PIERCES | SHOT_STAYS)))
        RemoveShot(shot);
}

static void UpdateShots(void)
{
    struct Fighter *us = &sArena->fighters[0];

    for (u32 i = 0; i < SHOTS; i++)
    {
        struct Shot *shot = &sArena->shots[i];
        const struct Fx *look;
        struct Sprite *sprite;
        s32 x, y;

        if (!shot->used)
            continue;
        shot->life++;
        if (shot->orbit >= 0)
        {
            u32 angle = (shot->orbit * 2 + shot->life * 6) & 0xFF;

            shot->x = us->x + gSineTable[angle + 64] * 28;
            shot->y = us->y + gSineTable[angle] * 20;
            if (shot->life % 24 == 0)
                shot->struck = 0;
            if (shot->life >= 72)
            {
                // Off they go
                u32 target = Nearest(shot->x, shot->y, 0, 200);
                s32 dx = target != 0 ? (sArena->fighters[target].x - shot->x) >> 8 : sFourWays[us->facing][0];
                s32 dy = target != 0 ? (sArena->fighters[target].y - shot->y) >> 8 : sFourWays[us->facing][1];
                s32 distance = max(1, Distance(dx, dy));

                shot->orbit = -1;
                shot->struck = 0;
                shot->vx = dx * 0x480 / distance;
                shot->vy = dy * 0x480 / distance;
            }
        }
        else
        {
            if (shot->flags & SHOT_HOMES)
            {
                u32 target = Nearest(shot->x, shot->y, shot->struck, 120);

                if (target != 0)
                    Steer(shot, sArena->fighters[target].x, sArena->fighters[target].y, 70);
            }
            if ((shot->flags & SHOT_RETURNS) && shot->life >= shot->range / 2)
            {
                if (shot->life == shot->range / 2)
                    shot->struck = 0;
                Steer(shot, us->x, us->y, 200);
            }
            shot->x += shot->vx;
            shot->y += shot->vy;
        }
        if ((shot->flags & SHOT_STAYS) && shot->life >= shot->range)
        {
            shot->vx = shot->vy = 0;
            if (shot->life % 28 == 0)
                shot->struck = 0;
        }
        x = shot->x >> 8;
        y = shot->y >> 8;
        if ((shot->orbit < 0 && (x < 6 || x > 234 || y < RING_TOP - 10 || y > RING_BOTTOM + 8))
         || shot->life > (shot->range == 0 ? 150 : shot->flags & SHOT_STAYS ? shot->range + 110 : shot->range))
        {
            RemoveShot(shot);
            continue;
        }
        look = &sArena->fx[shot->fx];
        sprite = &gSprites[shot->sprite];
        sprite->x = x;
        sprite->y = shot->flags & SHOT_STAYS && shot->vx == 0 && shot->vy == 0 ? y - 3 : y - 10;
        sprite->subpriority = 199 - y;
        sprite->oam.tileNum = sprite->sheetTileStart + shot->life / 4 % look->frames * look->size * look->size;
        sprite->invisible = (shot->flags & SHOT_STAYS) && shot->life > shot->range + 85 && (shot->life & 2);
        if (shot->life % 5 == 2 && (shot->vx != 0 || shot->vy != 0))
            Spark(x, y - 9, shot->ours);
        if (shot->ours)
        {
            for (u32 j = 1; j < FIGHTERS && shot->used; j++)
            {
                struct Fighter *foe = &sArena->fighters[j];
                s32 reach = foe->boss ? 24 : 15;

                if (CanBeHit(foe) && !(shot->struck & (1 << j)) && abs((foe->x >> 8) - x) < reach && abs((foe->y >> 8) - y) < reach)
                    ShotHits(shot, j);
            }
        }
        else if (abs((us->x >> 8) - x) < 10 && abs((us->y >> 8) - y) < 10 && sArena->dodge == 0)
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
    const struct StrikeStyle *strike = &sStrikeStyles[slot->type < NUMBER_OF_MON_TYPES ? slot->type : TYPE_NORMAL];
    const struct ShotStyle *style = &sShotStyles[slot->type < NUMBER_OF_MON_TYPES ? slot->type : TYPE_NORMAL];
    s32 dx, dy;

    Aim(&dx, &dy);
    slot->wait = slot->fullWait;
    switch (slot->action)
    {
    case ACT_STRIKE:
        sArena->strike = strike->time;
        sArena->strikeSlot = i;
        sArena->struck = 0;
        us->vx = dx * strike->speed * 9 / 16;
        us->vy = dy * strike->speed * 9 / 16;
        if (GetMovePriority(slot->move) > 0 || GetMovePower(slot->move) <= 50)
        {
            // Light and quick ones reach further
            us->vx = us->vx * 5 / 4;
            us->vy = us->vy * 5 / 4;
        }
        PlaySE(slot->type == TYPE_NORMAL || sTypeSounds[slot->type] == 0 ? SE_M_JUMP_KICK : sTypeSounds[slot->type]);
        break;
    case ACT_SHOT:
    {
        // A strong one is a little slower, and goes through everybody
        s32 power = GetMovePower(slot->move), speed = style->speed * (power >= 100 ? 7 : power <= 65 ? 9 : 8);
        u32 flags = style->flags | (power >= 100 && !(style->flags & SHOT_CHAINS) ? SHOT_PIERCES : 0);

        for (s32 k = 0; k < style->count; k++)
        {
            s32 turn = style->count == 1 ? 0 : k * 2 - (style->count - 1); // -1 1, or -2 0 2
            struct Shot *shot = Shoot(TRUE, slot->fx, slot->type, max(1, slot->power * style->power / 16), flags, us->x, us->y,
                                      (dx - dy * turn / 7) * speed / 16, (dy + dx * turn / 7) * speed / 16);

            if (shot == NULL)
                break;
            shot->range = style->range;
            if (flags & SHOT_ORBITS)
                shot->orbit = k * 128 / style->count;
        }
        PlaySE(sTypeSounds[slot->type] == 0 ? SE_M_SWIFT : sTypeSounds[slot->type]);
        break;
    }
    case ACT_HEX:
        for (u32 j = 0; j < 8; j++)
            Shoot(TRUE, slot->fx, slot->type, 0, SHOT_PIERCES | SHOT_ONCE, us->x, us->y, sEightWays[j][0] * 9, sEightWays[j][1] * 9);
        PlaySE(sTypeSounds[slot->type] == 0 ? SE_M_STAT_DECREASE : sTypeSounds[slot->type]);
        break;
    case ACT_BOOST:
        sArena->boost = BOOST_TIME;
        sArena->boostKind = slot->power;
        Flash(us->x >> 8, (us->y >> 8) - 12);
        PlaySE(SE_M_STAT_INCREASE);
        break;
    case ACT_HEAL:
        us->hp = min(us->maxHp, us->hp + us->maxHp * 2 / 5);
        us->ailment = AIL_NONE;
        ShowNumber(us->maxHp * 2 / 5, 3, us->x >> 8, (us->y >> 8) - 26);
        PlaySE(SE_M_HEAL_BELL);
        break;
    case ACT_BURST:
        for (u32 j = 0; j < 8; j++)
            Shoot(TRUE, slot->fx, slot->type, slot->power, SHOT_PIERCES | SHOT_ONCE, us->x, us->y, sEightWays[j][0] * 13, sEightWays[j][1] * 13);
        sArena->shake = max(sArena->shake, 6);
        PlaySE(SE_M_HYPER_BEAM2);
        break;
    case ACT_SHIELD:
        sArena->shield = SHIELD_TIME;
        us->hp = min(us->maxHp, us->hp + us->maxHp / 8);
        PlaySE(SE_M_REFLECT);
        break;
    }
}

static void StartDodge(s32 dx, s32 dy)
{
    struct Fighter *us = &sArena->fighters[0];
    u32 kind = sBodies[sArena->body].dodge;
    s32 speed = sDodges[kind].speed;

    if (dx == 0 && dy == 0)
    {
        dx = sFourWays[us->facing][0];
        dy = sFourWays[us->facing][1];
    }
    if (dx != 0 && dy != 0)
        speed = speed * 3 / 4;
    sArena->dodge = sArena->dodgeTime = sDodges[kind].time;
    sArena->dodgeWait = sDodges[kind].wait;
    sArena->struck = 0;
    us->vx = dx * speed;
    us->vy = dy * speed;
    switch (kind)
    {
    case DODGE_BLINK:
        Flash(us->x >> 8, (us->y >> 8) - 12);
        us->x += dx * (dy != 0 ? 0x2C00 : 0x3C00);
        us->y += dy * (dx != 0 ? 0x2000 : 0x2C00);
        KeepInside(&us->x, &us->y);
        Flash(us->x >> 8, (us->y >> 8) - 12);
        PlaySE(SE_M_TELEPORT);
        break;
    case DODGE_ZIP:
        PlaySE(sArena->body == TYPE_ELECTRIC ? SE_M_THUNDER_WAVE : SE_M_FAINT_ATTACK);
        break;
    case DODGE_CHARGE:
        PlaySE(SE_M_ROCK_THROW);
        break;
    case DODGE_LEAP:
        PlaySE(SE_LEDGE);
        break;
    default:
        PlaySE(sTypeSounds[sArena->body] == 0 ? SE_M_RAZOR_WIND2 : sTypeSounds[sArena->body]);
        break;
    }
}

static void UpdateDodge(void)
{
    struct Fighter *us = &sArena->fighters[0];
    u32 kind = sBodies[sArena->body].dodge;

    sArena->dodge--;
    us->moving = TRUE;
    if (sArena->dodge % 3 == 0 && kind != DODGE_LEAP)
        Spark(us->x >> 8, (us->y >> 8) - 6, TRUE);
    if (kind == DODGE_TRAIL && sArena->dodge % 4 == 1)
    {
        struct Shot *shot = Shoot(TRUE, FX_BODY, sArena->body, max(1, sArena->usualHit / 4), SHOT_STAYS | SHOT_PIERCES, us->x, us->y, 0, 0);

        if (shot != NULL)
            shot->range = 1;
    }
    if (kind == DODGE_CHARGE)
    {
        for (u32 i = 1; i < FIGHTERS; i++)
        {
            struct Fighter *foe = &sArena->fighters[i];

            if (!CanBeHit(foe) || (sArena->struck & (1 << i)) || abs(foe->x - us->x) >> 8 >= 22 || abs(foe->y - us->y) >> 8 >= 20)
                continue;
            sArena->struck |= 1 << i;
            sArena->shake = max(sArena->shake, 10);
            HurtFoe(i, max(1, sArena->usualHit / 2), sArena->body, MOVE_NONE, TRUE, us->x, us->y);
        }
    }
    if (sArena->dodge == 0)
    {
        // Ice and water glide on, the others stand
        sArena->walkX = kind == DODGE_GLIDE ? us->vx / 2 : 0;
        sArena->walkY = kind == DODGE_GLIDE ? us->vy / 2 : 0;
        us->vx = us->vy = 0;
        us->hurt = max(us->hurt, 6);
    }
}

// Twice the same way on the D-pad, or SELECT
static bool32 WantsDodge(void)
{
    u32 key = gMain.newKeys & DPAD_ANY;

    if (sArena->tapTimer != 0)
        sArena->tapTimer--;
    if (JOY_NEW(SELECT_BUTTON))
        return TRUE;
    if (key == 0)
        return FALSE;
    if (sArena->tapTimer != 0 && sArena->tapKey == key)
    {
        sArena->tapTimer = 0;
        return TRUE;
    }
    sArena->tapKey = key;
    sArena->tapTimer = 14;
    return FALSE;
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
    if (sArena->boost != 0)
        sArena->boost--;
    if (sArena->state == STATE_FIGHT)
        AilmentWorks(us);
    // A press a moment too early still counts
    if (sArena->bufferTimer != 0 && --sArena->bufferTimer == 0)
        sArena->buffered = 0;
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        if (JOY_NEW(sButtons[i]))
        {
            sArena->buffered = i + 1;
            sArena->bufferTimer = 14;
        }
    }
    if (sArena->dodgeWait != 0)
        sArena->dodgeWait--;
    if (sArena->dodge != 0)
    {
        UpdateDodge();
    }
    else if (sArena->strike != 0)
    {
        struct Slot *slot = &sArena->slots[sArena->strikeSlot];
        u32 style = sStrikeStyles[slot->type].flags;

        if (sArena->strike % 3 == 0)
            Spark(us->x >> 8, (us->y >> 8) - 6, TRUE);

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
                HurtFoe(i, slot->power, slot->type, slot->move, FALSE, us->x, us->y);
                if (style & STRIKE_RUSH)
                    slot->wait = min(slot->wait, 14); // the next one comes at once
                if (style & STRIKE_QUAKE)
                {
                    // The floor carries it on to everybody near
                    sArena->shake = max(sArena->shake, 12);
                    for (u32 j = 1; j < FIGHTERS; j++)
                    {
                        struct Fighter *other = &sArena->fighters[j];

                        if (!CanBeHit(other) || (sArena->struck & (1 << j)) || Distance((other->x - us->x) >> 8, (other->y - us->y) >> 8) > 52)
                            continue;
                        sArena->struck |= 1 << j;
                        HurtFoe(j, max(1, slot->power / 2), slot->type, MOVE_NONE, TRUE, us->x, us->y);
                    }
                }
                us->hurt = max(us->hurt, 14);
                if (style & STRIKE_THROUGH)
                    continue;
                // Bounces off, out of its reach
                us->vx = -us->vx / 3;
                us->vy = -us->vy / 3;
                sArena->strike = min(sArena->strike, 5);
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
        s32 grip = sBodies[sArena->body].grip;

        if (us->ailment == AIL_PARALYSIS)
            speed = speed * 2 / 3;
        if (sArena->boost != 0 && (sArena->boostKind & BOOST_SPEED))
            speed = speed * 5 / 4;
        // The grip decides how soon it goes the way it should
        sArena->walkX += (dx * speed - sArena->walkX) * grip / 16;
        sArena->walkY += (dy * speed - sArena->walkY) * grip / 16;
        us->x += sArena->walkX;
        us->y += sArena->walkY;
        us->moving = dx != 0 || dy != 0;
        // Going diagonally it keeps looking where it looked, if that is still one of the two ways
        if (us->moving && !(dx != 0 && dx == sFourWays[us->facing][0]) && !(dy != 0 && dy == sFourWays[us->facing][1]))
            us->facing = dx < 0 ? DIR_WEST : dx > 0 ? DIR_EAST : dy < 0 ? DIR_NORTH : DIR_SOUTH;
        us->vx = us->vx * 7 / 8;
        us->vy = us->vy * 7 / 8;
        if (WantsDodge() && sArena->dodgeWait == 0 && sArena->state == STATE_FIGHT)
        {
            StartDodge(dx, dy);
        }
        else if (sArena->state == STATE_FIGHT)
        {
            for (u32 i = 0; i < MAX_MON_MOVES; i++)
            {
                if ((JOY_HELD(sButtons[i]) || sArena->buffered == i + 1) && sArena->slots[i].action != ACT_NONE && sArena->slots[i].wait == 0)
                {
                    sArena->buffered = 0;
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

static s32 FoePower(const struct Fighter *foe, s32 power)
{
    power = ForDifficulty(power * Strength(foe->species) / 16);
    if (foe->ailment == AIL_BURN || foe->ailment == AIL_WEAK)
        power = power * 2 / 3;
    // A rift gets calmer with each try
    if (sArena->mode == LIVE_ARENA_RIFT)
        power = power * (13 - sRiftLosses * 2) / 16;
    return max(1, power);
}

// The big one, once half of it is gone: faster, and it charges again and again
static bool32 Rages(const struct Fighter *foe)
{
    return foe->boss && foe->hp * 2 < foe->maxHp;
}

static void FoeAttacks(struct Fighter *foe, s32 dx, s32 dy, s32 distance)
{
    struct Fighter *us = &sArena->fighters[0];
    u32 type = gSpeciesInfo[foe->species].types[0];
    s32 power = FoePower(foe, 8 + Heat() * 3 / 2);

    foe->state = FOE_MOVES;
    foe->wait = Rages(foe) ? foe->slowness / 2 : foe->slowness;
    if (foe->boss && (Random() & 1))
    {
        for (u32 i = 0; i < 8; i++)
            Shoot(FALSE, foe->fx, type, power, 0, foe->x, foe->y, sEightWays[i][0] * 7, sEightWays[i][1] * 7);
        PlaySE(SE_M_HYPER_BEAM2);
    }
    else if (foe->kind == KIND_SHOOTER)
    {
        Shoot(FALSE, foe->fx, type, power, 0, foe->x, foe->y, dx * 0x1E0 / distance, dy * 0x1E0 / distance);
        PlaySE(sTypeSounds[type] == 0 ? SE_M_SWIFT : sTypeSounds[type]);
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
    if (foe->guard != 0)
        foe->guard--;
    if (foe->state != FOE_FALLS && foe->state != FOE_APPEARS)
        AilmentWorks(foe);
    if (foe->ailment == AIL_PARALYSIS || foe->guard != 0)
        speed /= 2;
    if (Rages(foe))
        speed = speed * 4 / 3;
    if (foe->state == FOE_MOVES && (foe->ailment == AIL_SLEEP || foe->ailment == AIL_FREEZE))
    {
        foe->moving = FALSE;
        return;
    }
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
        else if (foe->kind != KIND_SHOOTER && !foe->boss && Quickness(foe->species) >= 18 && distance > 44)
        {
            // The quick ones do not run into what comes their way: they swing round to the side
            mx = dx * 3 / 4 + (i & 1 ? dy : -dy);
            my = dy * 3 / 4 + (i & 1 ? -dx : dx);
        }
        if (foe->ailment == AIL_CONFUSED)
        {
            mx = -mx;
            my = -my;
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
        if (foe->wait == 0 && foe->kind == KIND_GUARD && foe->guard == 0 && !foe->boss && Random() % 3 != 0)
        {
            foe->guard = 75;
            foe->wait = 80;
        }
        if (foe->wait == 0 && (foe->kind != KIND_CHASER || foe->boss) && (foe->kind == KIND_SHOOTER || foe->boss || distance < 100) && us->hp > 0)
        {
            foe->state = FOE_WINDS_UP;
            foe->guard = 0;
            foe->timer = foe->boss ? (Rages(foe) ? 22 : 32) : max(38 - Quickness(foe->species) * 2 / 3 - sArena->wave / 3, 16); // the fast ones give less warning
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
            if (Rages(foe) && Random() % 3 != 0)
            {
                foe->state = FOE_WINDS_UP; // and again
                foe->timer = 14;
                foe->facing = FacingFrom(dx, dy);
            }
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
            HurtUs(foe, FoePower(foe, (foe->state == FOE_DASHES ? 11 : 6) + Heat() * 3 / 2), gSpeciesInfo[foe->species].types[0], foe->x, foe->y);
    }
}

static void AddFoe(void)
{
    struct Fighter *us = &sArena->fighters[0];
    bool32 boss = IsBossWave() && !sArena->bossCame;
    u32 kind = IsBossWave() ? !boss : sArena->toCome % sArena->foeCount;

    for (u32 i = 1; i < FIGHTERS; i++)
    {
        struct Fighter *foe = &sArena->fighters[i];

        if (foe->used)
            continue;
        CpuFill16(0, foe, sizeof(*foe));
        foe->used = TRUE;
        foe->boss = boss;
        sArena->bossCame |= boss;
        foe->species = sArena->foes[kind].species;
        foe->kind = sArena->foes[kind].kind;
        foe->fx = MAX_MON_MOVES + kind;
        // An average one takes three good hits in the first waves and six much later, whoever
        // fights: frail ones fall sooner, and heavy ones stand longer. A big one is worth eight.
        foe->maxHp = foe->hp = ForDifficulty(sArena->usualHit * (31 + min(Heat(), 30) * 3 / 2) / 10 * Toughness(foe->species) / 16 * (boss ? (sArena->mode == LIVE_ARENA_RIFT ? 5 : 8) : 1));
        foe->slowness = boss ? 48 : max(104 - Quickness(foe->species) * 2 - sArena->wave * 3, 30) + Random() % 40;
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
    if (sArena->mode == LIVE_ARENA_RIFT)
    {
        const struct RiftFight *rift = &sRifts[sArena->rift];

        sArena->foeCount = 2;
        sArena->foes[0] = rift->foes[0];
        sArena->foes[1] = rift->foes[1];
        sArena->toCome = 3;
        if (IsBossWave())
        {
            sArena->foes[0].species = rift->boss;
            sArena->foes[0].kind = KIND_DASHER;
            sArena->bossCame = FALSE;
            sArena->toCome = 2;
        }
    }
    else if (IsBossWave())
    {
        sArena->foes[0].species = sBosses[(sArena->mode == LIVE_ARENA_BOSSES ? sArena->wave - 1 : sArena->wave / BOSS_EVERY - 1) % ARRAY_COUNT(sBosses)];
        sArena->foes[0].kind = KIND_DASHER;
        // It does not come alone
        sArena->foeCount = 2;
        sArena->foes[1] = sFoes[min(sArena->wave / 2 + Random() % 3, ARRAY_COUNT(sFoes) - 1)];
        sArena->bossCame = FALSE;
        sArena->toCome = 1 + min(1 + sArena->wave / BOSS_EVERY, 4);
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
        sArena->toCome = min(3 + sArena->wave * 2 / 3, 12);
    }
    for (u32 i = 0; i < sArena->foeCount; i++)
        LoadFx(MAX_MON_MOVES + i, gSpeciesInfo[sArena->foes[i].species].types[0]);
    sArena->timer = 0;
    sArena->nextFoe = 0;
    if (sArena->wave != 1 && (sArena->mode == LIVE_ARENA_TIME || sArena->mode == LIVE_ARENA_TRAINING))
    {
        sArena->state = STATE_FIGHT; // straight on
    }
    else
    {
        sArena->state = STATE_ANNOUNCE;
        DrawAnnouncement();
    }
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
        sArena->played++;
        if (sArena->mode == LIVE_ARENA_TIME)
        {
            if (sArena->clock % 60 == 0)
            {
                sArena->scoreShown = FALSE;
                if (sArena->clock <= 5 * 60)
                    PlaySE(SE_SELECT);
            }
            if (--sArena->clock == 0)
            {
                sArena->scoreShown = FALSE;
                PlaySE(SE_APPLAUSE);
                EndRun();
                break;
            }
        }
        if (JOY_NEW(START_BUTTON))
        {
            sArena->pausedState = sArena->state;
            sArena->state = STATE_PAUSED;
            PlaySE(SE_WIN_OPEN);
            DrawPause();
            break;
        }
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
            sArena->nextFoe = IsBossWave() ? 420 : max(50 - (s32)sArena->wave * 2, 24);
        }
        if (sArena->toCome == 0 && sArena->alive == 0)
        {
            sArena->state = STATE_CLEARED;
            sArena->timer = 0;
            AddScore(100 * sArena->wave);
            us->hp = min(us->maxHp, us->hp + us->maxHp / (sArena->mode == LIVE_ARENA_BOSSES ? 3 : 4));
            if (sArena->mode == LIVE_ARENA_RIFT)
            {
                if (IsBossWave())
                {
                    sArena->won = TRUE;
                    EndRun();
                }
                break;
            }
            PlaySE(SE_APPLAUSE);
            if (sArena->mode == LIVE_ARENA_SURVIVAL || sArena->mode == LIVE_ARENA_BOSSES)
            {
                DrawPanel(WIN_BIG);
                PrintBoth(12, sTextColor_Bright, sArena->mode == LIVE_ARENA_BOSSES ? COMPOUND_STRING("BOSS {STR_VAR_1} DOWN!") : COMPOUND_STRING("WAVE {STR_VAR_1} CLEAR!"), sArena->wave, 0);
                PrintBoth(32, sTextColor_Gold, COMPOUND_STRING("+{STR_VAR_1} points"), 100 * sArena->wave, 0);
                ShowBig();
            }
        }
        break;
    case STATE_CLEARED:
        if (sArena->timer >= (sArena->mode == LIVE_ARENA_TIME || sArena->mode == LIVE_ARENA_TRAINING || sArena->mode == LIVE_ARENA_RIFT ? 20 : 80))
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
            if (us->hp == 0)
                gSprites[us->sprite].invisible = TRUE;
            DrawResult();
            PlayFanfare(sArena->newBest || sArena->won ? MUS_OBTAIN_ITEM : MUS_LEVEL_UP);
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

    gSpecialVar_Result = sArena->mode == LIVE_ARENA_RIFT ? sArena->won : sArena->score;
    if (sArena->mode == LIVE_ARENA_RIFT)
        sRiftLosses = sArena->won ? 0 : min(sRiftLosses + 1, 3);
    SetVBlankCallback(NULL);
    ResetSpriteData();
    FreeAllSpritePalettes();
    FreeAllWindowBuffers();
    TRY_FREE_AND_SET_NULL(sArena);
    SetMainCallback2(exitCallback);
}

static void UpdatePause(void)
{
    if (JOY_NEW(START_BUTTON | B_BUTTON))
    {
        PlaySE(SE_SELECT);
        HideBig();
        sArena->state = sArena->pausedState;
    }
    else if (JOY_NEW(SELECT_BUTTON))
    {
        PlaySE(SE_SELECT);
        HideBig();
        EndRun();
    }
}

static void CB2_RunArena(void)
{
    if (sArena->state == STATE_LEAVING && !gPaletteFade.active)
    {
        CloseArena();
        return;
    }
    if (sArena->state == STATE_PAUSED)
    {
        UpdatePause();
    }
    else if (sArena->state != STATE_LEAVING)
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
        UpdateSparks();
        UpdateNumbers();
        UpdateHall();
        for (u32 i = 0; i < FIGHTERS; i++)
        {
            if (sArena->fighters[i].used && !(i == 0 && sArena->fighters[0].hp == 0 && sArena->state == STATE_OVER && sArena->timer >= 50))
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

// Status moves do what they do elsewhere: heal, strengthen, or put something on everybody around. What is left is a shield.
static void InitStatusSlot(struct Slot *slot)
{
    u32 chance;

    slot->power = 0;
    slot->fullWait = 420;
    slot->action = ACT_SHIELD;
    if (IsHealingMove(slot->move) && GetMoveTarget(slot->move) == TARGET_USER)
    {
        slot->action = ACT_HEAL;
        slot->fullWait = 720;
        return;
    }
    if (MoveAilment(slot->move, &chance) != AIL_NONE)
    {
        slot->action = ACT_HEX;
        slot->fullWait = 360;
        return;
    }
    for (u32 i = 0; i < GetMoveAdditionalEffectCount(slot->move); i++)
    {
        const struct AdditionalEffect *effect = GetMoveAdditionalEffectById(slot->move, i);

        if (effect->moveEffect != STAT_CHANGE_EFFECT_PLUS)
            continue;
        if (effect->attack != 0 || effect->spAtk != 0)
            slot->power |= BOOST_POWER;
        if (effect->defense != 0 || effect->spDef != 0 || effect->evasion != 0)
            slot->power |= BOOST_BODY;
        if (effect->speed != 0)
            slot->power |= BOOST_SPEED;
    }
    if (slot->power != 0)
    {
        slot->action = ACT_BOOST;
        slot->fullWait = 840;
    }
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
            InitStatusSlot(slot);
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
        if (slot->action == ACT_STRIKE || slot->action == ACT_SHOT || slot->action == ACT_BURST)
        {
            if (slot->power > best)
                second = best, best = slot->power;
            else if (slot->power > second)
                second = slot->power;
        }
        slot->fx = i;
        if (slot->action == ACT_SHOT || slot->action == ACT_BURST || slot->action == ACT_HEX)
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
    us->maxHp = us->hp = Clamp(bulk * 100 / (20 + level * 11 / 2), sArena->mode == LIVE_ARENA_RIFT ? 100 : 75, 150);
    if (sArena->mode == LIVE_ARENA_RIFT) // training pays off
        us->maxHp = us->hp = us->maxHp + Clamp((level - sRifts[sArena->rift].level) * 3, -30, 45);
    sArena->body = gSpeciesInfo[us->species].types[0] < NUMBER_OF_MON_TYPES ? gSpeciesInfo[us->species].types[0] : TYPE_NORMAL;
    sArena->walkSpeed = (0x150 + Quickness(us->species) * 5) * sBodies[sArena->body].walk / 100;
    LoadFx(FX_BODY, sArena->body);
    graphicsId = us->species + OBJ_EVENT_MON;
    if (IsMonShiny(mon))
        graphicsId += OBJ_EVENT_MON_SHINY;
    AddFighterSprites(us, graphicsId);
    InitSlots(mon);
    for (u32 i = 0; i < FLASHES; i++)
        sArena->flashSprites[i] = AddSprite(ANIM_TAG_IMPACT, ANIM_TAG_IMPACT, &sOam_32x32);
    for (u32 i = 0; i < NUMBERS; i++)
        sArena->numberSprites[i] = AddSprite(TAG_NUMBERS, TAG_PROPS, &sOam_32x8);
    for (u32 i = 0; i < SPARKS; i++)
        sArena->sparks[i].sprite = AddSprite(TAG_SPARK, TAG_PROPS, &sOam_8x8);
    sArena->clock = TIME_ATTACK;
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
        if (sArena->mode == LIVE_ARENA_RIFT)
        {
            const struct RiftFight *rift = &sRifts[sArena->rift];

            DecompressDataWithHeaderVram(rift->tiles, (void *)BG_CHAR_ADDR(0));
            CpuCopy16(rift->map, sArena->tilemaps[1], sizeof(sRiftVerdant_Map));
            LoadPalette(rift->palette, BG_PLTT_ID(1), rift->paletteSize);
        }
        else
        {
            LoadBgTiles(1, sRing_Gfx, sizeof(sRing_Gfx), 0);
            CpuCopy16(sRing_Map, sArena->tilemaps[1], sizeof(sRing_Map));
            LoadPalette(sRing_Pal, BG_PLTT_ID(1), sizeof(sRing_Pal));
        }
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

void StartLiveArena(MainCallback exitCallback, u32 partySlot, u32 mode)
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
    sArena->mode = min(mode, LIVE_ARENA_RIFT);
    sArena->rift = min(gSpecialVar_0x8006, RIFT_COUNT - 1);
    gMain.state = 0;
    SetMainCallback2(CB2_LoadArena);
}

static void Task_StartFromField(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        CleanupOverworldWindowsAndTilemaps();
        DestroyTask(taskId);
        StartLiveArena(CB2_ReturnToFieldContinueScriptPlayMapMusic, gSpecialVar_0x8004, gSpecialVar_0x8005);
    }
}

// callnative Script_LiveArena, then waitstate. VAR_0x8004 is the party slot, VAR_0x8005 the mode.
// VAR_RESULT comes back holding the score; the best is kept in VAR_LIVE_ARENA_BEST.
// A rift (mode LIVE_ARENA_RIFT, VAR_0x8006 is where) is short, keeps no score, and VAR_RESULT is TRUE if it was won.
void Script_LiveArena(void)
{
    LockPlayerFieldControls();
    FadeOutBGM(1);
    FadeScreen(FADE_TO_BLACK, 0);
    CreateTask(Task_StartFromField, 0);
}
