#include "global.h"
#include "decompress.h"
#include "gpu_regs.h"
#include "mugshot.h"
#include "outfit_pics.h"
#include "palette.h"
#include "player_colors.h"
#include "script.h"
#include "sprite.h"
#include "constants/rgb.h"

// Dialogue portraits. Scripts use the "mugshot" and "hidemugshot" macros:
//     mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY
//     msgbox Text, MSGBOX_DEFAULT
// closemessage and release take the portrait away.
// New character: add six 64x64 images that share one palette, a line in sMugshots, and a constant.

#define TAG_MUGSHOT       (0x2E00 | BLEND_IMMUNE_FLAG)
#define TAG_MUGSHOT_FRAME (0x2E20 | BLEND_IMMUNE_FLAG)
#define TAG_MUGSHOT_FRAME_DIM (0x2E21 | BLEND_IMMUNE_FLAG)

#define MUGSHOT_SIZE (64 * 64 / 2)
#define FIELD_MUGSHOT_X 42
#define FIELD_MUGSHOT_Y 74

#define sFrameId data[0]
#define sWho     data[1]
#define sTimer   data[2]
#define sOwner   data[0]

static const u32 sBoy_Neutral[] = INCGFX_U32("graphics/mugshots/boy_neutral.png", ".4bpp");
static const u32 sBoy_Happy[] = INCGFX_U32("graphics/mugshots/boy_happy.png", ".4bpp");
static const u32 sBoy_Surprised[] = INCGFX_U32("graphics/mugshots/boy_surprised.png", ".4bpp");
static const u32 sBoy_Angry[] = INCGFX_U32("graphics/mugshots/boy_angry.png", ".4bpp");
static const u32 sBoy_Sad[] = INCGFX_U32("graphics/mugshots/boy_sad.png", ".4bpp");
static const u32 sBoy_Determined[] = INCGFX_U32("graphics/mugshots/boy_determined.png", ".4bpp");
static const u16 sBoy_Pal[] = INCGFX_U16("graphics/mugshots/boy.pal", ".gbapal");
static const u32 sGirl_Neutral[] = INCGFX_U32("graphics/mugshots/girl_neutral.png", ".4bpp");
static const u32 sGirl_Happy[] = INCGFX_U32("graphics/mugshots/girl_happy.png", ".4bpp");
static const u32 sGirl_Surprised[] = INCGFX_U32("graphics/mugshots/girl_surprised.png", ".4bpp");
static const u32 sGirl_Angry[] = INCGFX_U32("graphics/mugshots/girl_angry.png", ".4bpp");
static const u32 sGirl_Sad[] = INCGFX_U32("graphics/mugshots/girl_sad.png", ".4bpp");
static const u32 sGirl_Determined[] = INCGFX_U32("graphics/mugshots/girl_determined.png", ".4bpp");
static const u16 sGirl_Pal[] = INCGFX_U16("graphics/mugshots/girl.pal", ".gbapal");
static const u32 sProfessor_Neutral[] = INCGFX_U32("graphics/mugshots/professor.png", ".4bpp");
static const u16 sProfessor_Pal[] = INCGFX_U16("graphics/mugshots/professor.pal", ".gbapal");
static const u16 sProfessorHologram_Pal[] = INCGFX_U16("graphics/mugshots/professor_hologram.pal", ".gbapal");
static const u32 sMom_Neutral[] = INCGFX_U32("graphics/mugshots/mom.png", ".4bpp");
static const u16 sMom_Pal[] = INCGFX_U16("graphics/mugshots/mom.pal", ".gbapal");
static const u32 sOldMan_Neutral[] = INCGFX_U32("graphics/mugshots/old_man.png", ".4bpp");
static const u16 sOldMan_Pal[] = INCGFX_U16("graphics/mugshots/old_man.pal", ".gbapal");
static const u32 sMystery_Neutral[] = INCGFX_U32("graphics/mugshots/mystery.png", ".4bpp");
static const u32 sMystery_Glitch[] = INCGFX_U32("graphics/mugshots/mystery_glitch.png", ".4bpp");
static const u32 sStranger_Neutral[] = INCGFX_U32("graphics/mugshots/stranger.png", ".4bpp");
static const u32 sStranger_Glitch[] = INCGFX_U32("graphics/mugshots/stranger_glitch.png", ".4bpp");
static const u16 sStranger_Pal[] = INCGFX_U16("graphics/mugshots/stranger.pal", ".gbapal");
static const u16 sMystery_Pal[] = INCGFX_U16("graphics/mugshots/mystery.pal", ".gbapal");
static const u32 sFrame_Gfx[] = INCGFX_U32("graphics/mugshots/frame.png", ".4bpp");
static const u16 sFrame_Pal[] = INCGFX_U16("graphics/mugshots/frame.pal", ".gbapal");

// Expressions that a character does not have show the neutral picture.
struct Mugshot
{
    const u32 *images[MUGSHOT_EXPRESSION_COUNT];
    const u16 *palette;
};

static const struct Mugshot sMugshots[MUGSHOT_COUNT] =
{
    [MUGSHOT_BOY] =
    {
        .images =
        {
            [MUGSHOT_NEUTRAL] = sBoy_Neutral,
            [MUGSHOT_HAPPY] = sBoy_Happy,
            [MUGSHOT_SURPRISED] = sBoy_Surprised,
            [MUGSHOT_ANGRY] = sBoy_Angry,
            [MUGSHOT_SAD] = sBoy_Sad,
            [MUGSHOT_DETERMINED] = sBoy_Determined,
        },
        .palette = sBoy_Pal,
    },
    [MUGSHOT_GIRL] =
    {
        .images =
        {
            [MUGSHOT_NEUTRAL] = sGirl_Neutral,
            [MUGSHOT_HAPPY] = sGirl_Happy,
            [MUGSHOT_SURPRISED] = sGirl_Surprised,
            [MUGSHOT_ANGRY] = sGirl_Angry,
            [MUGSHOT_SAD] = sGirl_Sad,
            [MUGSHOT_DETERMINED] = sGirl_Determined,
        },
        .palette = sGirl_Pal,
    },
    [MUGSHOT_PROFESSOR] =
    {
        .images = {[MUGSHOT_NEUTRAL] = sProfessor_Neutral},
        .palette = sProfessor_Pal,
    },
    [MUGSHOT_PROFESSOR_HOLOGRAM] =
    {
        .images = {[MUGSHOT_NEUTRAL] = sProfessor_Neutral},
        .palette = sProfessorHologram_Pal,
    },
    [MUGSHOT_MOM] =
    {
        .images = {[MUGSHOT_NEUTRAL] = sMom_Neutral},
        .palette = sMom_Pal,
    },
    [MUGSHOT_OLD_MAN] =
    {
        .images = {[MUGSHOT_NEUTRAL] = sOldMan_Neutral},
        .palette = sOldMan_Pal,
    },
    [MUGSHOT_MYSTERY] =
    {
        .images = {[MUGSHOT_NEUTRAL] = sMystery_Neutral, [MUGSHOT_SURPRISED] = sMystery_Glitch},
        .palette = sMystery_Pal,
    },
    [MUGSHOT_STRANGER] =
    {
        .images = {[MUGSHOT_NEUTRAL] = sStranger_Neutral, [MUGSHOT_SURPRISED] = sStranger_Glitch},
        .palette = sStranger_Pal,
    },
};

static const struct OamData sOam_Mugshot = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64)};
static const struct OamData sOam_Frame = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8)};

#define FRAME_PIECE(px, py, dims, tile) {.x = px, .y = py, .shape = SPRITE_SHAPE(dims), .size = SPRITE_SIZE(dims), .tileOffset = tile}
static const struct Subsprite sSubsprites_Frame[] =
{
    FRAME_PIECE(-36, -36, 8x8, 0),
    FRAME_PIECE( 28, -36, 8x8, 1),
    FRAME_PIECE(-36,  28, 8x8, 2),
    FRAME_PIECE( 28,  28, 8x8, 3),
    FRAME_PIECE(-28, -36, 32x8, 4),
    FRAME_PIECE( -4, -36, 32x8, 4),
    FRAME_PIECE(-28,  28, 32x8, 8),
    FRAME_PIECE( -4,  28, 32x8, 8),
    FRAME_PIECE(-36, -28, 8x32, 12),
    FRAME_PIECE(-36,  -4, 8x32, 12),
    FRAME_PIECE( 28, -28, 8x32, 16),
    FRAME_PIECE( 28,  -4, 8x32, 16),
};
static const struct SubspriteTable sSubspriteTable_Frame[] = {{ARRAY_COUNT(sSubsprites_Frame), sSubsprites_Frame}};

static EWRAM_DATA u8 sFieldMugshotId = 0;
static EWRAM_DATA bool8 sFieldMugshotShown = FALSE;
static EWRAM_DATA bool8 sInCostume = FALSE; // not while choosing a hero, before there is a save

static void SpriteCB_Mugshot(struct Sprite *sprite)
{
    // The mystery caller's picture breaks up now and then
    if (sprite->sWho == MUGSHOT_MYSTERY || sprite->sWho == MUGSHOT_STRANGER)
    {
        u32 t = ++sprite->sTimer % 96;

        if (t == 40 || t == 52 || t == 90)
            SetMugshotExpression(sprite - gSprites, MUGSHOT_SURPRISED);
        else if (t == 46 || t == 55 || t == 0)
            SetMugshotExpression(sprite - gSprites, MUGSHOT_NEUTRAL);
    }
}

static void SpriteCB_MugshotFrame(struct Sprite *sprite)
{
    struct Sprite *owner = &gSprites[sprite->sOwner];

    sprite->x = owner->x;
    sprite->y = owner->y;
    sprite->invisible = owner->invisible;
    sprite->oam.objMode = owner->oam.objMode;
}

static u32 ResolveMugshot(u32 who)
{
    if (who == MUGSHOT_PLAYER || who >= MUGSHOT_COUNT)
        return gSaveBlock2Ptr->playerGender == MALE ? MUGSHOT_BOY : MUGSHOT_GIRL;
    return who;
}

static const struct OutfitMugshot *GetCostume(u32 who)
{
    if (!sInCostume || who != (gSaveBlock2Ptr->playerGender == MALE ? MUGSHOT_BOY : MUGSHOT_GIRL))
        return NULL;
    return GetOutfitMugshot();
}

static const u32 *GetMugshotImage(u32 who, u32 expression)
{
    const struct OutfitMugshot *costume = GetCostume(who);

    if (expression >= MUGSHOT_EXPRESSION_COUNT || sMugshots[who].images[expression] == NULL)
        expression = MUGSHOT_NEUTRAL;
    if (costume != NULL)
        return DressMugshot(sMugshots[who].images[expression], costume);
    return sMugshots[who].images[expression];
}

static const u16 *GetMugshotPalette(u32 who)
{
    if (who == (gSaveBlock2Ptr->playerGender == MALE ? MUGSHOT_BOY : MUGSHOT_GIRL))
    {
        const struct OutfitMugshot *costume = GetCostume(who);
        return RecolorPlayerPalette(costume != NULL ? costume->palette : sMugshots[who].palette, gSaveBlock2Ptr->playerGender);
    }
    return sMugshots[who].palette;
}

static bool32 LoadPart(const u32 *gfx, u32 size, u16 tileTag, const u16 *pal, u16 palTag)
{
    if (GetSpriteTileStartByTag(tileTag) == 0xFFFF)
    {
        struct SpriteSheet sheet = {gfx, size, tileTag};
        LoadSpriteSheet(&sheet);
        if (GetSpriteTileStartByTag(tileTag) == 0xFFFF)
            return FALSE;
    }
    if (IndexOfSpritePaletteTag(palTag) == 0xFF)
    {
        struct SpritePalette palette = {pal, palTag};
        if (LoadSpritePalette(&palette) == 0xFF)
            return FALSE;
    }
    return TRUE;
}

static void FreePart(u16 tileTag, u16 palTag)
{
    FreeSpriteTilesByTag(tileTag);
    FreeSpritePaletteByTag(palTag);
}

static u8 CreatePart(u16 tileTag, u16 palTag, const struct OamData *oam, void (*callback)(struct Sprite *), s16 x, s16 y, u8 subpriority)
{
    struct SpriteTemplate template = gDummySpriteTemplate;

    template.tileTag = tileTag;
    template.paletteTag = palTag;
    template.oam = oam;
    template.callback = callback;
    return CreateSprite(&template, x, y, subpriority);
}

static u8 CreateMugshotIn(bool32 costume, u32 who, u32 expression, s16 x, s16 y)
{
    u8 spriteId, frameId;
    u16 tag;

    sInCostume = costume;
    who = ResolveMugshot(who);
    tag = TAG_MUGSHOT + who;

    // Better no portrait than a broken one if the map has used up its sprite memory.
    if (!LoadPart(GetMugshotImage(who, expression), MUGSHOT_SIZE, tag, GetMugshotPalette(who), tag))
    {
        FreePart(tag, tag);
        return MAX_SPRITES;
    }
    spriteId = CreatePart(tag, tag, &sOam_Mugshot, SpriteCB_Mugshot, x, y, 0);
    if (spriteId == MAX_SPRITES)
    {
        FreePart(tag, tag);
        return MAX_SPRITES;
    }
    gSprites[spriteId].sWho = who;
    gSprites[spriteId].sFrameId = MAX_SPRITES;

    if (LoadPart(sFrame_Gfx, sizeof(sFrame_Gfx), TAG_MUGSHOT_FRAME, sFrame_Pal, TAG_MUGSHOT_FRAME))
    {
        frameId = CreatePart(TAG_MUGSHOT_FRAME, TAG_MUGSHOT_FRAME, &sOam_Frame, SpriteCB_MugshotFrame, x, y, 1);
        if (frameId != MAX_SPRITES)
        {
            SetSubspriteTables(&gSprites[frameId], sSubspriteTable_Frame);
            gSprites[frameId].subspriteMode = SUBSPRITES_IGNORE_PRIORITY;
            gSprites[frameId].sOwner = spriteId;
            gSprites[spriteId].sFrameId = frameId;
        }
    }
    return spriteId;
}

u8 CreateMugshot(u32 who, u32 expression, s16 x, s16 y)
{
    return CreateMugshotIn(FALSE, who, expression, x, y);
}

void SetMugshotExpression(u8 spriteId, u32 expression)
{
    struct Sprite *sprite = &gSprites[spriteId];

    if (spriteId < MAX_SPRITES)
        RequestSpriteCopy((const u8 *)GetMugshotImage(sprite->sWho, expression), (u8 *)OBJ_VRAM0 + GetSpriteTileStartByTag(TAG_MUGSHOT + sprite->sWho) * TILE_SIZE_4BPP, MUGSHOT_SIZE);
}

static void LoadDimmedPalette(const u16 *src, u32 slot)
{
    u32 i;
    u16 pal[16];

    for (i = 0; i < ARRAY_COUNT(pal); i++)
        pal[i] = RGB(GET_R(src[i]) * 7 / 16, GET_G(src[i]) * 7 / 16, GET_B(src[i]) * 8 / 16);
    LoadPalette(pal, OBJ_PLTT_ID(slot), PLTT_SIZE_4BPP);
}

void SetMugshotDimmed(u8 spriteId, bool32 dimmed)
{
    struct Sprite *sprite = &gSprites[spriteId];
    u32 slot;

    if (spriteId >= MAX_SPRITES)
        return;
    slot = sprite->oam.paletteNum;
    if (dimmed)
        LoadDimmedPalette(GetMugshotPalette(sprite->sWho), slot);
    else
        LoadPalette(GetMugshotPalette(sprite->sWho), OBJ_PLTT_ID(slot), PLTT_SIZE_4BPP);

    if (sprite->sFrameId == MAX_SPRITES)
        return;
    slot = IndexOfSpritePaletteTag(dimmed ? TAG_MUGSHOT_FRAME_DIM : TAG_MUGSHOT_FRAME);
    if (slot == 0xFF)
    {
        struct SpritePalette palette = {sFrame_Pal, TAG_MUGSHOT_FRAME_DIM};
        slot = LoadSpritePalette(&palette);
        if (slot == 0xFF)
            return;
        LoadDimmedPalette(sFrame_Pal, slot);
    }
    gSprites[sprite->sFrameId].oam.paletteNum = slot;
}

void DestroyMugshot(u8 spriteId)
{
    struct Sprite *sprite = &gSprites[spriteId];
    u16 tag;

    if (spriteId >= MAX_SPRITES)
        return;
    tag = TAG_MUGSHOT + sprite->sWho;
    if (sprite->sFrameId != MAX_SPRITES)
        DestroySprite(&gSprites[sprite->sFrameId]);
    DestroySprite(sprite);
    FreePart(tag, tag);
    FreePart(TAG_MUGSHOT_FRAME, TAG_MUGSHOT_FRAME);
}

// A map change clears every sprite without telling us, so check that ours is still there.
static bool32 IsFieldMugshotAlive(void)
{
    return sFieldMugshotShown && gSprites[sFieldMugshotId].inUse && gSprites[sFieldMugshotId].callback == SpriteCB_Mugshot;
}

void HideFieldMugshot(void)
{
    if (IsFieldMugshotAlive())
        DestroyMugshot(sFieldMugshotId);
    sFieldMugshotShown = FALSE;
}

void ShowFieldMugshot(u32 who, u32 expression)
{
    who = ResolveMugshot(who);
    if (IsFieldMugshotAlive() && gSprites[sFieldMugshotId].sWho == who)
    {
        SetMugshotExpression(sFieldMugshotId, expression);
        return;
    }
    HideFieldMugshot();
    sFieldMugshotId = CreateMugshotIn(TRUE, who, expression, FIELD_MUGSHOT_X, FIELD_MUGSHOT_Y);
    sFieldMugshotShown = (sFieldMugshotId != MAX_SPRITES);
}

void Script_ShowMugshot(struct ScriptContext *ctx)
{
    u32 who = ScriptReadByte(ctx);
    u32 expression = ScriptReadByte(ctx);

    Script_RequestEffects(SCREFF_V1 | SCREFF_HARDWARE);
    ShowFieldMugshot(who, expression);
}

void Script_HideMugshot(struct ScriptContext *ctx)
{
    Script_RequestEffects(SCREFF_V1 | SCREFF_HARDWARE);
    HideFieldMugshot();
}
