// Outfit Box menu.
// Screen layout and the Outfit Box idea come from mudskip's Outfits System (Team Aqua's Asset Repo),
// itself inspired by Slawter666's costume menu. Rewritten for Multiverse: overworld previews and a save-compatible var.
#include "global.h"
#include "battle_pyramid.h"
#include "bg.h"
#include "decompress.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "gpu_regs.h"
#include "item.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "outfit_menu.h"
#include "outfit_pics.h"
#include "overworld.h"
#include "script.h"
#include "palette.h"
#include "player_colors.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/event_object_movement.h"
#include "constants/event_objects.h"
#include "constants/items.h"
#include "constants/rgb.h"
#include "constants/songs.h"

#define VISIBLE_ROWS 4
#define LIST_X       224
#define LIST_Y(row)  (36 + (row) * 32)
#define PREVIEW_Y    64

enum { BG_TEXT, BG_FRAME, BG_BACKDROP };
enum { PREVIEW_FRONT, PREVIEW_BACK, PREVIEW_COUNT };
enum { TAG_OUTFIT_CURSOR = 0x9000, TAG_OUTFIT_WORN };

struct Outfit
{
    const u8 *name;
    const u8 *hint; // where to get it, shown while it is locked
};

struct OutfitMenu
{
    MainCallback exitCallback;
    u8 frameTilemap[BG_SCREEN_SIZE];
    u8 backdropTilemap[BG_SCREEN_SIZE];
    u8 selected;
    u8 top;
    u8 colorPart;
    u8 previewSpriteIds[PREVIEW_COUNT];
    u8 iconSpriteIds[VISIBLE_ROWS];
    u8 cursorSpriteId;
    u8 wornSpriteId;
};

static EWRAM_DATA struct OutfitMenu *sOutfitMenu = NULL;

// The hero's own pictures in the order of enum OutfitState, boy and girl
static const u16 sHeroGfx[GENDER_COUNT][NUM_OUTFIT_STATES] =
{
    [MALE] = {OBJ_EVENT_GFX_BRENDAN_NORMAL, OBJ_EVENT_GFX_BRENDAN_MACH_BIKE, OBJ_EVENT_GFX_BRENDAN_SURFING, OBJ_EVENT_GFX_BRENDAN_FIELD_MOVE, OBJ_EVENT_GFX_BRENDAN_FISHING, OBJ_EVENT_GFX_JET_PACK_MALE, OBJ_EVENT_GFX_BRENDAN_ACRO_BIKE},
    [FEMALE] = {OBJ_EVENT_GFX_MAY_NORMAL, OBJ_EVENT_GFX_MAY_MACH_BIKE, OBJ_EVENT_GFX_MAY_SURFING, OBJ_EVENT_GFX_MAY_FIELD_MOVE, OBJ_EVENT_GFX_MAY_FISHING, OBJ_EVENT_GFX_JET_PACK_FEMALE, OBJ_EVENT_GFX_MAY_ACRO_BIKE},
};

static const struct Outfit sOutfits[OUTFIT_COUNT] =
{
    [OUTFIT_DEFAULT] = {COMPOUND_STRING("Training Suit"), NULL},
    [OUTFIT_EVERYDAY] = {COMPOUND_STRING("Everyday Clothes"), NULL},
    [OUTFIT_NEXUS_CAPE] = {COMPOUND_STRING("Nexus Cape"), COMPOUND_STRING("It waits in a base among stars.")},
    [OUTFIT_FROST_NOVA] = {COMPOUND_STRING("Frost Nova"), COMPOUND_STRING("Somebody up north can sew.")},
    [OUTFIT_RIFT_RUNNER] = {COMPOUND_STRING("Rift Runner"), COMPOUND_STRING("For those who fell and came back.")},
    [OUTFIT_DARK_AGENT] = {COMPOUND_STRING("Dark Agent"), COMPOUND_STRING("NEON CITY's arena gives it away.")},
    [OUTFIT_STAR_WALKER] = {COMPOUND_STRING("Star Walker"), COMPOUND_STRING("Only a CHAMPION wears this.")},
};

// The rows of the list, in the order the story hands them out
static const u8 sOrder[OUTFIT_COUNT] = {OUTFIT_DEFAULT, OUTFIT_EVERYDAY, OUTFIT_NEXUS_CAPE, OUTFIT_FROST_NOVA, OUTFIT_RIFT_RUNNER, OUTFIT_DARK_AGENT, OUTFIT_STAR_WALKER};

static const u8 sText_Unknown[] = _("? ? ?");
static const u8 sText_NotYet[] = _("You don't have this one yet.");
static const u8 sText_Wearing[] = _("Now wearing this outfit!");
static const u8 sText_NextPart[] = _("SELECT: Next");
static const u8 sText_ColorLine[] = _("{LEFT_ARROW} {STR_VAR_1}: {STR_VAR_2} {RIGHT_ARROW}");

static const u32 sFrame_Gfx[] = INCGFX_U32("graphics/outfit_menu/main.png", ".4bpp");
static const u16 sFrame_Pal[] = INCGFX_U16("graphics/outfit_menu/main.png", ".gbapal");
static const u32 sFrame_Tilemap[] = INCGFX_U32("graphics/outfit_menu/main.bin", ".smolTM");
static const u32 sBackdrop_Tilemap[] = INCGFX_U32("graphics/outfit_menu/scroll.bin", ".smolTM");
static const u32 sCursor_Gfx[] = INCGFX_U32("graphics/outfit_menu/cursor.png", ".4bpp");
static const u16 sCursor_Pal[] = INCGFX_U16("graphics/outfit_menu/cursor.png", ".gbapal");
static const u32 sWorn_Gfx[] = INCGFX_U32("graphics/outfit_menu/indicator.png", ".4bpp");
static const u16 sWorn_Pal[] = INCGFX_U16("graphics/outfit_menu/indicator.png", ".gbapal");

static const struct BgTemplate sBgTemplates[] =
{
    {.bg = BG_TEXT,     .charBaseIndex = 1, .mapBaseIndex = 29, .priority = 1},
    {.bg = BG_FRAME,    .charBaseIndex = 0, .mapBaseIndex = 30, .priority = 2},
    {.bg = BG_BACKDROP, .charBaseIndex = 0, .mapBaseIndex = 31, .priority = 3},
};

static const struct WindowTemplate sWindowTemplates[] =
{
    {.bg = BG_TEXT, .tilemapLeft = 1, .tilemapTop = 15, .width = 23, .height = 4, .paletteNum = 0, .baseBlock = 1},
    DUMMY_WIN_TEMPLATE,
};

static const u8 sTextColors[] = {TEXT_COLOR_TRANSPARENT, 1, 10};

static const struct SpriteSheet sCursorSheet = {sCursor_Gfx, 32 * 32 / 2, TAG_OUTFIT_CURSOR};
static const struct SpriteSheet sWornSheet = {sWorn_Gfx, 16 * 32 / 2, TAG_OUTFIT_WORN};
static const struct SpritePalette sCursorPalette = {sCursor_Pal, TAG_OUTFIT_CURSOR};
static const struct SpritePalette sWornPalette = {sWorn_Pal, TAG_OUTFIT_WORN};

static const struct OamData sCursorOam = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 2};
static const struct OamData sWornOam = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};

static const struct SpriteTemplate sCursorTemplate =
{
    .tileTag = TAG_OUTFIT_CURSOR,
    .paletteTag = TAG_OUTFIT_CURSOR,
    .oam = &sCursorOam,
    .callback = SpriteCallbackDummy,
};

static const struct SpriteTemplate sWornTemplate =
{
    .tileTag = TAG_OUTFIT_WORN,
    .paletteTag = TAG_OUTFIT_WORN,
    .oam = &sWornOam,
    .callback = SpriteCallbackDummy,
};

static u16 GetOutfitGraphicsId(u32 outfit, u16 graphicsId)
{
    if (outfit == OUTFIT_DEFAULT)
        return graphicsId;
    for (u32 gender = 0; gender < GENDER_COUNT; gender++)
    {
        for (u32 state = 0; state < NUM_OUTFIT_STATES; state++)
        {
            if (sHeroGfx[gender][state] == graphicsId)
                return OBJ_EVENT_GFX_OUTFITS_START + ((outfit - 1) * GENDER_COUNT + gender) * NUM_OUTFIT_STATES + state;
        }
    }
    return graphicsId;
}

// Default player graphics id -> the worn outfit's version of it
u16 ApplyPlayerOutfit(u16 graphicsId)
{
    return GetOutfitGraphicsId(GetWornOutfit(), graphicsId);
}

// Any outfit's graphics id -> the default player graphics id
u16 RemovePlayerOutfit(u16 graphicsId)
{
    u32 id = graphicsId - OBJ_EVENT_GFX_OUTFITS_START;

    if (graphicsId < OBJ_EVENT_GFX_OUTFITS_START || id >= NUM_OBJ_EVENT_GFX_OUTFITS)
        return graphicsId;
    return sHeroGfx[(id / NUM_OUTFIT_STATES) % GENDER_COUNT][id % NUM_OUTFIT_STATES];
}

void GiveOutfitBoxIfMissing(void)
{
    if (IS_FRLG || CurrentBattlePyramidLocation() != PYRAMID_LOCATION_NONE)
        return;
    if (!CheckBagHasItem(ITEM_OUTFIT_BOX, 1))
        AddBagItem(ITEM_OUTFIT_BOX, 1);
}

static void PrintOutfitText(const u8 *description)
{
    FillWindowPixelBuffer(0, PIXEL_FILL(0));
    u32 outfit = sOrder[sOutfitMenu->selected];
    bool32 unlocked = IsOutfitUnlocked(outfit);

    AddTextPrinterParameterized4(0, FONT_NORMAL, 4, 0, 0, 0, sTextColors, 0, unlocked ? sOutfits[outfit].name : sText_Unknown);
    if (!unlocked && description == NULL)
        description = sOutfits[outfit].hint;
    if (unlocked)
        AddTextPrinterParameterized4(0, FONT_SMALL, 184 - 4 - GetStringWidth(FONT_SMALL, sText_NextPart, 0), 1, 0, 0, sTextColors, 0, sText_NextPart);
    if (description == NULL)
    {
        // The colour being changed
        StringCopy(gStringVar1, GetPlayerColorPartName(sOutfitMenu->colorPart));
        StringCopy(gStringVar2, GetPlayerColorName(sOutfitMenu->colorPart));
        StringExpandPlaceholders(gStringVar4, sText_ColorLine);
        description = gStringVar4;
    }
    AddTextPrinterParameterized4(0, FONT_NORMAL, 4, 16, 0, 0, sTextColors, 0, description);
    CopyWindowToVram(0, COPYWIN_FULL);
}

// Only its shape. Every costume has a palette of its own.
static void HideLockedOutfit(u32 outfit, u32 spriteId)
{
    if (!IsOutfitUnlocked(outfit))
        FillPalette(RGB(9, 9, 16), OBJ_PLTT_ID(gSprites[spriteId].oam.paletteNum), PLTT_SIZE_4BPP);
}

static u8 CreateOutfitSprite(u32 outfit, s16 x, s16 y, u32 anim)
{
    u16 graphicsId = GetPlayerAvatarGraphicsIdByStateIdAndGender(PLAYER_AVATAR_STATE_NORMAL, gSaveBlock2Ptr->playerGender);
    u8 spriteId = CreateObjectGraphicsSprite(GetOutfitGraphicsId(outfit, graphicsId), SpriteCallbackDummy, x, y, 0);

    gSprites[spriteId].subspriteMode = SUBSPRITES_OFF;
    gSprites[spriteId].oam.priority = 2;
    StartSpriteAnim(&gSprites[spriteId], anim);
    HideLockedOutfit(outfit, spriteId);
    return spriteId;
}

static void CreatePreviews(void)
{
    for (u32 i = 0; i < PREVIEW_COUNT; i++)
    {
        u32 anim = (i == PREVIEW_FRONT) ? ANIM_STD_GO_SOUTH : ANIM_STD_GO_NORTH;
        u8 spriteId = CreateOutfitSprite(sOrder[sOutfitMenu->selected], (i == PREVIEW_FRONT) ? 59 : 149, PREVIEW_Y, anim);
        struct Sprite *sprite = &gSprites[spriteId];

        // Draw at double size
        sprite->affineAnims = gDummySpriteAffineAnimTable; // player graphics have none
        sprite->oam.affineMode = ST_OAM_AFFINE_DOUBLE;
        sprite->oam.matrixNum = AllocOamMatrix();
        SetOamMatrix(sprite->oam.matrixNum, 0x80, 0, 0, 0x80);
        CalcCenterToCornerVec(sprite, sprite->oam.shape, sprite->oam.size, sprite->oam.affineMode);
        sOutfitMenu->previewSpriteIds[i] = spriteId;
    }
}

static void DestroyPreviews(void)
{
    for (u32 i = 0; i < PREVIEW_COUNT; i++)
    {
        struct Sprite *sprite = &gSprites[sOutfitMenu->previewSpriteIds[i]];
        FreeOamMatrix(sprite->oam.matrixNum);
        sprite->oam.affineMode = ST_OAM_AFFINE_OFF;
        DestroySprite(sprite);
    }
}

static void CreateListIcons(void)
{
    for (u32 row = 0; row < VISIBLE_ROWS; row++)
    {
        u32 index = sOutfitMenu->top + row;
        if (index < OUTFIT_COUNT)
            sOutfitMenu->iconSpriteIds[row] = CreateOutfitSprite(sOrder[index], LIST_X, LIST_Y(row), ANIM_STD_FACE_SOUTH);
        else
            sOutfitMenu->iconSpriteIds[row] = SPRITE_NONE;
    }
}

static void DestroyListIcons(void)
{
    for (u32 row = 0; row < VISIBLE_ROWS; row++)
    {
        if (sOutfitMenu->iconSpriteIds[row] != SPRITE_NONE)
            DestroySprite(&gSprites[sOutfitMenu->iconSpriteIds[row]]);
    }
}

static u32 GetRow(u32 outfit)
{
    u32 row = 0;

    while (row < OUTFIT_COUNT - 1 && sOrder[row] != outfit)
        row++;
    return row;
}

static void UpdateListMarkers(void)
{
    u32 worn = GetRow(GetWornOutfit());
    struct Sprite *marker = &gSprites[sOutfitMenu->wornSpriteId];

    gSprites[sOutfitMenu->cursorSpriteId].y = LIST_Y(sOutfitMenu->selected - sOutfitMenu->top);
    marker->invisible = (worn < sOutfitMenu->top || worn >= sOutfitMenu->top + VISIBLE_ROWS);
    marker->y = LIST_Y((s32)worn - sOutfitMenu->top) - 8;

    for (u32 row = 0; row < VISIBLE_ROWS; row++)
    {
        if (sOutfitMenu->iconSpriteIds[row] != SPRITE_NONE)
            StartSpriteAnim(&gSprites[sOutfitMenu->iconSpriteIds[row]],
                            sOutfitMenu->top + row == sOutfitMenu->selected ? ANIM_STD_GO_SOUTH : ANIM_STD_FACE_SOUTH);
    }
}

static void MoveSelection(s32 delta)
{
    u32 oldTop = sOutfitMenu->top;

    sOutfitMenu->selected = (sOutfitMenu->selected + OUTFIT_COUNT + delta) % OUTFIT_COUNT;
    if (sOutfitMenu->selected < sOutfitMenu->top)
        sOutfitMenu->top = sOutfitMenu->selected;
    else if (sOutfitMenu->selected >= sOutfitMenu->top + VISIBLE_ROWS)
        sOutfitMenu->top = sOutfitMenu->selected - VISIBLE_ROWS + 1;

    if (sOutfitMenu->top != oldTop)
    {
        DestroyListIcons();
        CreateListIcons();
    }
    DestroyPreviews();
    CreatePreviews();
    UpdateListMarkers();
    PrintOutfitText(NULL);
    PlaySE(SE_SELECT);
}

static void WearSelectedOutfit(void)
{
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];

    if (!IsOutfitUnlocked(sOrder[sOutfitMenu->selected]))
    {
        PrintOutfitText(sText_NotYet);
        PlaySE(SE_FAILURE);
        return;
    }
    VarSet(VAR_PLAYER_OUTFIT, sOrder[sOutfitMenu->selected]);
    if (sOrder[sOutfitMenu->selected] != OUTFIT_DEFAULT)
        FlagSet(FLAG_CHANGED_CLOTHES);
    // The field recreates the player's sprite from this id on return, whatever they are riding
    player->graphicsId = ApplyPlayerOutfit(RemovePlayerOutfit(player->graphicsId));
    UpdateListMarkers();
    PrintOutfitText(sText_Wearing);
    PlaySE(SE_SUCCESS);
}

static void Task_CloseOutfitMenu(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        SetMainCallback2(sOutfitMenu->exitCallback);
        ResetSpriteData();
        FreeAllSpritePalettes();
        FreeAllWindowBuffers();
        TRY_FREE_AND_SET_NULL(sOutfitMenu);
        DestroyTask(taskId);
    }
}

static void Task_HandleInput(u8 taskId)
{
    if (gPaletteFade.active)
        return;

    if (JOY_NEW(DPAD_UP))
    {
        MoveSelection(-1);
    }
    else if (JOY_NEW(DPAD_DOWN))
    {
        MoveSelection(1);
    }
    else if (JOY_NEW(DPAD_LEFT | DPAD_RIGHT | L_BUTTON | R_BUTTON))
    {
        if (!IsOutfitUnlocked(sOrder[sOutfitMenu->selected]))
        {
            PlaySE(SE_FAILURE);
            return;
        }
        ChangePlayerColor(sOutfitMenu->colorPart, JOY_NEW(DPAD_LEFT | L_BUTTON) ? -1 : 1);
        RefreshPlayerObjectPalettes();
        for (u32 row = 0; row < VISIBLE_ROWS; row++)
        {
            if (sOutfitMenu->iconSpriteIds[row] != SPRITE_NONE)
                HideLockedOutfit(sOrder[sOutfitMenu->top + row], sOutfitMenu->iconSpriteIds[row]);
        }
        PrintOutfitText(NULL);
        PlaySE(SE_SELECT);
    }
    else if (JOY_NEW(SELECT_BUTTON) && IsOutfitUnlocked(sOrder[sOutfitMenu->selected]))
    {
        sOutfitMenu->colorPart = (sOutfitMenu->colorPart + 1) % PLAYER_COLOR_COUNT;
        PrintOutfitText(NULL);
        PlaySE(SE_SELECT);
    }
    else if (JOY_NEW(A_BUTTON))
    {
        WearSelectedOutfit();
    }
    else if (JOY_NEW(B_BUTTON | START_BUTTON))
    {
        PlaySE(SE_SELECT);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        gTasks[taskId].func = Task_CloseOutfitMenu;
    }
}

static void VBlankCB_OutfitMenu(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    ChangeBgX(BG_BACKDROP, 96, BG_COORD_SUB);
    ChangeBgY(BG_BACKDROP, 96, BG_COORD_SUB);
}

static void CB2_OutfitMenu(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void CB2_InitOutfitMenu(void)
{
    switch (gMain.state)
    {
    case 0:
        SetVBlankHBlankCallbacksToNull();
        ClearScheduledBgCopiesToVram();
        ScanlineEffect_Stop();
        DmaClearLarge16(3, (void *)VRAM, VRAM_SIZE, 0x1000);
        ResetPaletteFade();
        ResetTasks();
        ResetSpriteData();
        FreeAllSpritePalettes();
        gMain.state++;
        break;
    case 1:
        ResetAllBgsCoordinates();
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
        SetBgTilemapBuffer(BG_FRAME, sOutfitMenu->frameTilemap);
        SetBgTilemapBuffer(BG_BACKDROP, sOutfitMenu->backdropTilemap);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDALPHA, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
        ShowBg(BG_TEXT);
        ShowBg(BG_FRAME);
        ShowBg(BG_BACKDROP);
        LoadBgTiles(BG_FRAME, sFrame_Gfx, sizeof(sFrame_Gfx), 0);
        DecompressDataWithHeaderWram(sFrame_Tilemap, sOutfitMenu->frameTilemap);
        DecompressDataWithHeaderWram(sBackdrop_Tilemap, sOutfitMenu->backdropTilemap);
        ScheduleBgCopyTilemapToVram(BG_FRAME);
        ScheduleBgCopyTilemapToVram(BG_BACKDROP);
        LoadPalette(sFrame_Pal, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
        gMain.state++;
        break;
    case 2:
        InitWindows(sWindowTemplates);
        DeactivateAllTextPrinters();
        PutWindowTilemap(0);
        ScheduleBgCopyTilemapToVram(BG_TEXT);
        PrintOutfitText(NULL);
        gMain.state++;
        break;
    case 3:
        LoadSpriteSheet(&sCursorSheet);
        LoadSpriteSheet(&sWornSheet);
        LoadSpritePalette(&sCursorPalette);
        LoadSpritePalette(&sWornPalette);
        CreatePreviews();
        CreateListIcons();
        sOutfitMenu->cursorSpriteId = CreateSprite(&sCursorTemplate, LIST_X, LIST_Y(0), 2);
        sOutfitMenu->wornSpriteId = CreateSprite(&sWornTemplate, LIST_X - 10, LIST_Y(0), 0);
        UpdateListMarkers();
        gMain.state++;
        break;
    default:
        if (IsDma3ManagerBusyWithBgCopy())
            break;
        BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        CreateTask(Task_HandleInput, 0);
        SetVBlankCallback(VBlankCB_OutfitMenu);
        SetMainCallback2(CB2_OutfitMenu);
        break;
    }
}

void OpenOutfitMenu(MainCallback exitCallback)
{
    sOutfitMenu = AllocZeroed(sizeof(*sOutfitMenu));
    if (sOutfitMenu == NULL)
    {
        SetMainCallback2(exitCallback);
        return;
    }
    sOutfitMenu->exitCallback = exitCallback;
    sOutfitMenu->selected = GetRow(GetWornOutfit());
    if (!FlagGet(FLAG_CHANGED_CLOTHES) && !FlagGet(FLAG_SYS_POKEMON_GET))
        sOutfitMenu->selected = GetRow(OUTFIT_EVERYDAY); // the first morning
    if (sOutfitMenu->selected >= VISIBLE_ROWS)
        sOutfitMenu->top = sOutfitMenu->selected - VISIBLE_ROWS + 1;
    SetMainCallback2(CB2_InitOutfitMenu);
}

// The wardrobe in the bedroom: fade out in the script first, then this and waitstate
void Script_OpenWardrobe(struct ScriptContext *ctx)
{
    CleanupOverworldWindowsAndTilemaps();
    OpenOutfitMenu(CB2_ReturnToFieldContinueScript);
}
