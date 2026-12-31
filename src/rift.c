#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_effect.h"
#include "field_player_avatar.h"
#include "field_screen_effect.h"
#include "fieldmap.h"
#include "heal_location.h"
#include "overworld.h"
#include "script.h"
#include "sound.h"
#include "sprite.h"
#include "task.h"
#include "trig.h"
#include "constants/event_objects.h"
#include "constants/layouts.h"
#include "constants/songs.h"
#include "constants/vars.h"

// The rift: a hole in the air that leads into another universe. Used by the jumps into Kanto.
// Scripts open it over a spot of the map, let it pull the player in, and drop the player out on the other side.

#define TAG_RIFT 0x2E70

static const u32 sRift_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/rift.png", ".4bpp");
static const u16 sRift_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/rift.pal", ".gbapal");

#define sTimer   data[0]
#define sScale   data[1] // 0 shut, 256 open
#define sClosing data[2]

#define tX     data[0]
#define tY     data[1]
#define tTimer data[2]

static const struct SpriteFrameImage sPicTable_Rift[] =
{
    overworld_frame(sRift_Gfx, 8, 8, 0),
    overworld_frame(sRift_Gfx, 8, 8, 1),
    overworld_frame(sRift_Gfx, 8, 8, 2),
    overworld_frame(sRift_Gfx, 8, 8, 3),
    overworld_frame(sRift_Gfx, 8, 8, 4),
    overworld_frame(sRift_Gfx, 8, 8, 5),
    overworld_frame(sRift_Gfx, 8, 8, 6),
    overworld_frame(sRift_Gfx, 8, 8, 7),
};

static const union AnimCmd sAnim_Rift[] =
{
    ANIMCMD_FRAME(0, 5),
    ANIMCMD_FRAME(1, 5),
    ANIMCMD_FRAME(2, 5),
    ANIMCMD_FRAME(3, 5),
    ANIMCMD_FRAME(4, 5),
    ANIMCMD_FRAME(5, 5),
    ANIMCMD_FRAME(6, 5),
    ANIMCMD_FRAME(7, 5),
    ANIMCMD_JUMP(0),
};

static const union AnimCmd *const sAnims_Rift[] = {sAnim_Rift};

static const struct OamData sOam_Rift =
{
    .affineMode = ST_OAM_AFFINE_NORMAL,
    .shape = SPRITE_SHAPE(64x64),
    .size = SPRITE_SIZE(64x64),
    .priority = 2,
};

static void SpriteCB_Rift(struct Sprite *sprite)
{
    s32 scale;

    sprite->sTimer++;
    if (sprite->sClosing)
        sprite->sScale -= 12;
    else if (sprite->sScale < 256)
        sprite->sScale += 8;

    if (sprite->sScale <= 0)
    {
        DestroySpriteAndFreeResources(sprite);
        return;
    }
    // it breathes a little
    scale = 0x10000 / max(24, sprite->sScale + gSineTable[(sprite->sTimer * 3) & 0xFF] / 16);
    SetOamMatrix(sprite->oam.matrixNum, scale, 0, 0, scale);
}

static struct Sprite *GetRift(void)
{
    for (u32 i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Rift)
            return &gSprites[i];
    }
    return NULL;
}

static void OpenRift(s32 mapX, s32 mapY, s32 right)
{
    struct SpritePalette palette = {sRift_Pal, TAG_RIFT};
    struct SpriteTemplate template =
    {
        .tileTag = TAG_NONE,
        .paletteTag = TAG_RIFT,
        .oam = &sOam_Rift,
        .anims = sAnims_Rift,
        .images = sPicTable_Rift,
        .affineAnims = gDummySpriteAffineAnimTable,
        .callback = SpriteCB_Rift,
    };
    s16 x = mapX + MAP_OFFSET, y = mapY + MAP_OFFSET;
    struct Sprite *rift = GetRift();
    u32 spriteId;

    if (rift != NULL && !rift->sClosing)
        return; // it is open already
    if (LoadSpritePalette(&palette) == 0xFF)
        return;
    SetSpritePosToOffsetMapCoords(&x, &y, 8 + right, 8);
    spriteId = CreateSprite(&template, x, y, 0xFE);
    if (spriteId == MAX_SPRITES)
        return;
    gSprites[spriteId].coordOffsetEnabled = TRUE;
    gSprites[spriteId].sScale = 8;
    SpriteCB_Rift(&gSprites[spriteId]);
}

// VAR_0x8004, VAR_0x8005: tile of the map; VAR_0x8006: pixels further to the right
void RiftOpen(void)
{
    OpenRift(gSpecialVar_0x8004, gSpecialVar_0x8005, gSpecialVar_0x8006);
}

// For rifts that belong to a place: looks after them from time to time
void Rift_KeepOpen(s32 mapX, s32 mapY, s32 right)
{
    s32 dx = gSaveBlock1Ptr->pos.x - mapX, dy = gSaveBlock1Ptr->pos.y - mapY;
    struct Sprite *rift = GetRift();

    if (abs(dx) > 11 || abs(dy) > 9)
    {
        if (rift != NULL)
            DestroySpriteAndFreeResources(rift);
    }
    else if (rift == NULL && (gMapHeader.mapLayoutId == LAYOUT_CORRUPTED_WORLD || !ArePlayerFieldControlsLocked()))
    {
        OpenRift(mapX, mapY, right);
    }
}

void RiftClose(void)
{
    struct Sprite *rift = GetRift();

    if (rift != NULL)
        rift->sClosing = TRUE;
}

static void Task_RiftPull(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    struct Sprite *sprite = &gSprites[player->spriteId];
    static const u8 sTurn[] = {DIR_SOUTH, DIR_WEST, DIR_NORTH, DIR_EAST};
    s32 t = ++task->tTimer;

    // slow at first, then faster and faster, turning around all the way
    sprite->x2 = task->tX * t * t / (64 * 64);
    sprite->y2 = task->tY * t * t / (64 * 64);
    if (t % (t < 32 ? 8 : 4) == 0)
        ObjectEventTurn(player, sTurn[(t / (t < 32 ? 8 : 4)) % ARRAY_COUNT(sTurn)]);
    if (t >= 64)
    {
        player->invisible = TRUE;
        sprite->invisible = TRUE;
        DestroyTask(taskId);
        ScriptContext_Enable();
    }
}

// The player flies into the open rift. The script waits with waitstate.
void RiftPull(void)
{
    struct Sprite *rift = GetRift(), *sprite = &gSprites[gObjectEvents[gPlayerAvatar.objectEventId].spriteId];
    u32 i, taskId = CreateTask(Task_RiftPull, 80);

    if (rift != NULL)
    {
        gTasks[taskId].tX = rift->x + gSpriteCoordOffsetX - sprite->x - (sprite->coordOffsetEnabled ? gSpriteCoordOffsetX : 0);
        gTasks[taskId].tY = rift->y + gSpriteCoordOffsetY - sprite->y - (sprite->coordOffsetEnabled ? gSpriteCoordOffsetY : 0);
    }
    for (i = 0; i < OBJECT_EVENTS_COUNT; i++) // the Pokemon that walks along goes back into its ball
    {
        if (gObjectEvents[i].active && gObjectEvents[i].localId == OBJ_EVENT_ID_FOLLOWER)
            gObjectEvents[i].invisible = TRUE;
    }
}

// Out of the sky on the other side. VAR_0x8004: map, VAR_0x8005 and VAR_0x8006: where
void RiftFall(void)
{
    SetWarpDestination(gSpecialVar_0x8004 >> 8, gSpecialVar_0x8004 & 0xFF, WARP_ID_NONE, gSpecialVar_0x8005, gSpecialVar_0x8006);
    DoFallWarp();
    ResetInitialPlayerAvatarState();
}

// The home Pokemon Center waits until the player is back in the own universe
void RiftSaveHealLocation(void)
{
    VarSet(VAR_KANTO_HOME_HEAL, GetHealLocationIndexByWarpData(&gSaveBlock1Ptr->lastHealLocation));
}

void RiftRestoreHealLocation(void)
{
    if (VarGet(VAR_KANTO_HOME_HEAL) != 0)
        SetLastHealLocationWarp(VarGet(VAR_KANTO_HOME_HEAL));
}
