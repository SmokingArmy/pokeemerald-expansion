#include "global.h"
#include "multiverse_title_screen.h"
#include "gpu_regs.h"
#include "constants/rgb.h"

// Mode 3 remains a static, native-resolution RGB555 backdrop.
// All moving elements are 4bpp OBJ sprites. No per-pixel VBlank renderer.
#define TITLE_W 240
#define TITLE_H 160
#define GLYPH_COUNT 28
#define CORE_TILE 25
#define CORE_FRAME_TILES 16
#define CORE_FRAME_COUNT 4
#define CORE_X 104
#define CORE_Y 103
#define GLOW_TILE (CORE_TILE + CORE_FRAME_TILES * CORE_FRAME_COUNT)
#define GLOW_FRAME_TILES 64
#define GLOW_X (CORE_X - 16)
#define GLOW_Y (CORE_Y - 16)
#define ATTR1_64 0xC000
#define GLOW_FRAME_DURATION 32 // 192 frames / 6 steps: slower than the orb
#define OBJ_TILE_BASE ((void *)0x06014000) // Bitmap modes reserve OBJ VRAM here.
#define OBJ_PALETTE ((volatile u16 *)0x05000200)
#define HW_OAM ((volatile u16 *)0x07000000)
#define ATTR0_HIDE 0x0200
#define ATTR0_4BPP 0x0000
#define ATTR0_SQUARE 0x0000
#define ATTR1_8 0x0000
#define ATTR1_32 0x8000
#define ATTR2_PRIORITY0 0x0000

static const u16 sBackground[TITLE_W * TITLE_H] = INCBIN_U16("graphics/title_screen_multiverse/background.16bpp");
static const u16 sObjPalette[32] = INCBIN_U16("graphics/title_screen_multiverse/obj_palette.gbapal");
static const u16 sObjTiles[7568] = INCBIN_U16("graphics/title_screen_multiverse/obj_tiles.4bpp");

#define CREDIT_X 71 // the name at the bottom, centred
#define CREDIT_Y 144

struct ObjAttr { u16 attr0, attr1, attr2, filler; };
EWRAM_DATA static struct ObjAttr sOam[128] = {0}; // not IWRAM: that is also the stack
static volatile u16 sFrame;
static bool8 sFading;
static bool8 sFadeComplete;
static u8 sFadeLevel;

static u16 Hash(u16 n)
{
    n ^= n >> 7;
    n *= 109;
    n ^= n >> 5;
    return n;
}

static void PutObj(u8 index, s16 x, s16 y, u16 tile, bool8 large)
{
    if (x < -32 || x >= TITLE_W || y < -32 || y >= TITLE_H)
    {
        sOam[index].attr0 = ATTR0_HIDE;
        return;
    }
    sOam[index].attr0 = (y & 255) | ATTR0_4BPP | ATTR0_SQUARE;
    sOam[index].attr1 = (x & 511) | (large ? ATTR1_32 : ATTR1_8);
    sOam[index].attr2 = (tile & 1023) | ATTR2_PRIORITY0;
}

void MultiverseTitleScreen_Init(void)
{
    u16 i;
    sFrame = 0;
    sFading = FALSE;
    sFadeComplete = FALSE;
    sFadeLevel = 0;
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDY, 0);
    DmaCopy16(3, sBackground, (void *)VRAM, sizeof(sBackground));
    // OBJ tile indices 512.. map to the bitmap-mode OBJ VRAM base.
    DmaCopy16(3, sObjTiles, OBJ_TILE_BASE, sizeof(sObjTiles));
    DmaCopy16(3, sObjPalette, (void *)OBJ_PALETTE, sizeof(sObjPalette));
    for (i = 0; i < 128; i++)
    {
        sOam[i].attr0 = ATTR0_HIDE;
        sOam[i].attr1 = 0;
        sOam[i].attr2 = 0;
        sOam[i].filler = 0;
    }
    PutObj(GLYPH_COUNT, CORE_X, CORE_Y, 512 + CORE_TILE, TRUE);
    // Backlight uses a separate palette bank and a 64x64 OBJ behind the orb.
    sOam[GLYPH_COUNT + 1].attr0 = (GLOW_Y & 255) | ATTR0_4BPP | ATTR0_SQUARE;
    sOam[GLYPH_COUNT + 1].attr1 = (GLOW_X & 511) | ATTR1_64;
    sOam[GLYPH_COUNT + 1].attr2 = (512 + GLOW_TILE) | (1 << 12);
    DmaCopy16(3, sOam, (void *)HW_OAM, sizeof(sOam));
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_3 | DISPCNT_BG2_ON | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
}

void MultiverseTitleScreen_Update(void)
{
    u8 lane, event, index = 0;
    u16 frame = sFrame;
    if (sFading)
    {
        if (sFadeLevel < 16) sFadeLevel++;
        SetGpuReg(REG_OFFSET_BLDY, sFadeLevel);
        if (sFadeLevel >= 16) sFadeComplete = TRUE;
        return;
    }
    // Each lane contains either three or four independent 8x8 glyph sprites.
    // Movement happens in the main callback; OAM upload happens in VBlank.
    for (lane = 0; lane < 8; lane++)
    {
        for (event = 0; event < 3 + ((lane & 1) == 0); event++)
        {
            u16 seed = Hash(lane * 79 + event * 331 + 17);
            // Independent symbol cycles: differing fall speeds, reset gaps and phase.
            // Allow symbols to travel past the final visible scanline (159).
            u8 speed = 3 + ((seed >> 4) % 4);
            u16 period = 188 + ((seed >> 9) % 69);
            s16 y = -8 + (((u32)frame * speed / 4 + seed + event * 71) % period);
            s16 x = 13 + lane * 30 + ((seed >> 6) % 7) - 3;
            u16 tile = 512 + Hash(seed + 41) % 25;
            if (y >= TITLE_H || y < -7
             || (y > CREDIT_Y - 8 && x > CREDIT_X - 8 && x < TITLE_W - CREDIT_X)) // never in front of the name
                sOam[index].attr0 = ATTR0_HIDE;
            else
                PutObj(index, x, y, tile, FALSE);
            index++;
        }
    }
    // Compact dimensional orb replaces the old start prompt image; existing Start behavior is unchanged.
    // Four native 32x32 indexed sprite frames; gentle 96-frame pulse.
    // Do not alter shared palette entries: Matrix glyph colors stay constant.
    {
        u8 step = (frame / 24) & 3;
        u8 pulseFrame = (step == 3) ? 1 : step; // 0,1,2,1
        PutObj(GLYPH_COUNT, CORE_X, CORE_Y, 512 + CORE_TILE + pulseFrame * CORE_FRAME_TILES, TRUE);
        // Independent slow backlight. OAM index 29 draws behind index 28.
        sOam[GLYPH_COUNT + 1].attr2 = (512 + GLOW_TILE + ((frame / GLOW_FRAME_DURATION) % 6) * GLOW_FRAME_TILES) | (1 << 12);
    }
}

void MultiverseTitleScreen_VBlank(void)
{
    if (sFading)
        return;
    sFrame++;
    DmaCopy16(3, sOam, (void *)HW_OAM, sizeof(sOam));
}

void MultiverseTitleScreen_BeginFadeOut(u16 color)
{
    sFading = TRUE;
    sFadeComplete = FALSE;
    sFadeLevel = 0;
    SetGpuReg(REG_OFFSET_BLDY, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG2 | BLDCNT_TGT1_OBJ |
              (color == RGB_BLACK ? BLDCNT_EFFECT_DARKEN : BLDCNT_EFFECT_LIGHTEN));
}
bool8 MultiverseTitleScreen_IsFadeComplete(void) { return sFadeComplete; }
void MultiverseTitleScreen_Shutdown(void)
{
    sFading = FALSE;
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDY, 0);
}
