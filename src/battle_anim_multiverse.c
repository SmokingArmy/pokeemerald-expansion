#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_interface.h"
#include "palette.h"
#include "sprite.h"
#include "task.h"
#include "constants/battle_anim.h"

// Signature moves of the Multiverse starters. The art is made by 64x64 sheets that are streamed one
// frame at a time, so a move never holds more than two frames in VRAM.
//   charge sheet: frames 0-3 gather at the attacker, frames 4-7 fly to the target
//   burst sheet:  plays on the target. A "quad" burst is the top left quarter of a 128x128 picture

#define TAG_MV_CHARGE 55190
#define TAG_MV_BURST  55191

#define FRAME_SIZE (64 * 64 / 2)
#define CHARGE_TIME 40
#define TRAVEL_TIME 26
#define MOON_TIME   60
#define BURST_FRAME_TIME 6

struct MultiverseMoveAnim
{
    const u8 *charge;
    const u8 *burst;
    const u16 *palette;
    u8 burstFrames;
    bool8 quad;
    bool8 moon; // The charge sheet rises in the sky and stays there
    s8 arc;     // Height of the flight curve
};

static const u8 sMeteorSpark_Charge[] = INCGFX_U8("graphics/battle_anims/multiverse/meteor_spark_charge.png", ".4bpp");
static const u8 sMeteorSpark_Burst[] = INCGFX_U8("graphics/battle_anims/multiverse/meteor_spark_burst.png", ".4bpp");
static const u16 sMeteorSpark_Pal[] = INCGFX_U16("graphics/battle_anims/multiverse/meteor_spark_charge.png", ".gbapal");
static const u8 sNovaBurst_Charge[] = INCGFX_U8("graphics/battle_anims/multiverse/nova_burst_charge.png", ".4bpp");
static const u8 sNovaBurst_Burst[] = INCGFX_U8("graphics/battle_anims/multiverse/nova_burst_burst.png", ".4bpp");
static const u16 sNovaBurst_Pal[] = INCGFX_U16("graphics/battle_anims/multiverse/nova_burst_charge.png", ".gbapal");
static const u8 sMoonSplash_Charge[] = INCGFX_U8("graphics/battle_anims/multiverse/moon_splash_charge.png", ".4bpp");
static const u8 sMoonSplash_Burst[] = INCGFX_U8("graphics/battle_anims/multiverse/moon_splash_burst.png", ".4bpp");
static const u16 sMoonSplash_Pal[] = INCGFX_U16("graphics/battle_anims/multiverse/moon_splash_charge.png", ".gbapal");
static const u8 sLunarTide_Charge[] = INCGFX_U8("graphics/battle_anims/multiverse/lunar_tide_charge.png", ".4bpp");
static const u8 sLunarTide_Burst[] = INCGFX_U8("graphics/battle_anims/multiverse/lunar_tide_burst.png", ".4bpp");
static const u16 sLunarTide_Pal[] = INCGFX_U16("graphics/battle_anims/multiverse/lunar_tide_charge.png", ".gbapal");
static const u8 sStarSeed_Charge[] = INCGFX_U8("graphics/battle_anims/multiverse/star_seed_charge.png", ".4bpp");
static const u8 sStarSeed_Burst[] = INCGFX_U8("graphics/battle_anims/multiverse/star_seed_burst.png", ".4bpp");
static const u16 sStarSeed_Pal[] = INCGFX_U16("graphics/battle_anims/multiverse/star_seed_charge.png", ".gbapal");
static const u8 sAstralBloom_Charge[] = INCGFX_U8("graphics/battle_anims/multiverse/astral_bloom_charge.png", ".4bpp");
static const u8 sAstralBloom_Burst[] = INCGFX_U8("graphics/battle_anims/multiverse/astral_bloom_burst.png", ".4bpp");
static const u16 sAstralBloom_Pal[] = INCGFX_U16("graphics/battle_anims/multiverse/astral_bloom_charge.png", ".gbapal");

static const struct MultiverseMoveAnim sMultiverseMoveAnims[] =
{
    {sMeteorSpark_Charge, sMeteorSpark_Burst, sMeteorSpark_Pal, 8,  FALSE, FALSE, 14},
    {sNovaBurst_Charge,   sNovaBurst_Burst,   sNovaBurst_Pal,   10, TRUE,  FALSE, 34},
    {sMoonSplash_Charge,  sMoonSplash_Burst,  sMoonSplash_Pal,  8,  FALSE, FALSE, 8},
    {sLunarTide_Charge,   sLunarTide_Burst,   sLunarTide_Pal,   10, TRUE,  TRUE,  0},
    {sStarSeed_Charge,    sStarSeed_Burst,    sStarSeed_Pal,    8,  FALSE, FALSE, 20},
    {sAstralBloom_Charge, sAstralBloom_Burst, sAstralBloom_Pal, 10, TRUE,  FALSE, 10},
};

#define tKind        data[0]
#define tTime        data[1]
#define tChargeId    data[2]
#define tBurstId(i)  data[3 + (i)]
#define tChargeFrame data[7]
#define tBurstFrame  data[8]

static const struct SpriteTemplate sMultiverseMoveTemplate =
{
    .paletteTag = TAG_MV_CHARGE,
    .oam = &gOamData_AffineOff_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static void ShowFrame(const u8 *gfx, u32 frame, u32 tag, s16 *shown)
{
    if (*shown == frame)
        return;
    RequestSpriteCopy(gfx + frame * FRAME_SIZE, (u8 *)OBJ_VRAM0 + GetSpriteTileStartByTag(tag) * TILE_SIZE_4BPP, FRAME_SIZE);
    *shown = frame;
}

static u32 CreatePart(u32 tag, s32 x, s32 y, bool32 flipX, bool32 flipY)
{
    struct SpriteTemplate template = sMultiverseMoveTemplate;
    u32 id;

    template.tileTag = tag;
    id = CreateSprite(&template, x, y, 0);
    if (id < MAX_SPRITES)
    {
        gSprites[id].animPaused = TRUE;
        gSprites[id].oam.matrixNum = (flipX ? ST_OAM_HFLIP : 0) | (flipY ? ST_OAM_VFLIP : 0);
    }
    return id;
}

static void RemovePart(s16 *id)
{
    if (*id < MAX_SPRITES)
        DestroySprite(&gSprites[*id]);
    *id = MAX_SPRITES;
}

static void AnimTask_MultiverseMoveStep(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    const struct MultiverseMoveAnim *anim = &sMultiverseMoveAnims[task->tKind];
    s32 ax = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s32 ay = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    s32 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s32 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s32 burstStart = anim->moon ? MOON_TIME : CHARGE_TIME + TRAVEL_TIME;
    s32 burstEnd = burstStart + anim->burstFrames * BURST_FRAME_TIME;
    s32 time = task->tTime++;
    struct Sprite *charge = &gSprites[task->tChargeId];
    u32 i;

    if (time < burstStart || (anim->moon && time < burstEnd))
    {
        if (task->tChargeId < MAX_SPRITES)
        {
            if (anim->moon)
            {
                ShowFrame(anim->charge, time < 40 ? time / 8 : 5 + (time / 8) % 3, TAG_MV_CHARGE, &task->tChargeFrame);
                charge->x = DISPLAY_WIDTH / 2;
                charge->y = 58 - min(time, 26);
            }
            else if (time < CHARGE_TIME)
            {
                ShowFrame(anim->charge, time / 10, TAG_MV_CHARGE, &task->tChargeFrame);
                charge->x = ax;
                charge->y = ay;
            }
            else
            {
                s32 t = time - CHARGE_TIME;

                ShowFrame(anim->charge, 4 + (t / 4) % 4, TAG_MV_CHARGE, &task->tChargeFrame);
                if (t == 0 && !IsOnPlayerSide(gBattleAnimAttacker)) // The art flies up and to the right
                    charge->oam.matrixNum = ST_OAM_HFLIP | ST_OAM_VFLIP;
                charge->x = ax + (tx - ax) * t / TRAVEL_TIME;
                charge->y = ay + (ty - ay) * t / TRAVEL_TIME - 4 * anim->arc * t * (TRAVEL_TIME - t) / (TRAVEL_TIME * TRAVEL_TIME);
            }
            charge->invisible = FALSE;
        }
    }
    else
    {
        RemovePart(&task->tChargeId);
    }

    if (time == burstStart)
    {
        if (anim->quad)
        {
            for (i = 0; i < 4; i++)
                task->tBurstId(i) = CreatePart(TAG_MV_BURST, tx + ((i & 1) ? 32 : -32), ty + ((i & 2) ? 32 : -32), i & 1, i & 2);
        }
        else
        {
            task->tBurstId(0) = CreatePart(TAG_MV_BURST, tx, ty, FALSE, FALSE);
        }
    }
    if (time >= burstStart && time < burstEnd)
        ShowFrame(anim->burst, (time - burstStart) / BURST_FRAME_TIME, TAG_MV_BURST, &task->tBurstFrame);

    if (time >= burstEnd)
    {
        for (i = 0; i < 4; i++)
            RemovePart(&task->tBurstId(i));
        RemovePart(&task->tChargeId);
        FreeSpriteTilesByTag(TAG_MV_CHARGE);
        FreeSpriteTilesByTag(TAG_MV_BURST);
        FreeSpritePaletteByTag(TAG_MV_CHARGE);
        DestroyAnimVisualTask(taskId);
    }
}

// arg 0: index in sMultiverseMoveAnims
void AnimTask_MultiverseMove(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u32 kind = gBattleAnimArgs[0], i;

    if (kind < ARRAY_COUNT(sMultiverseMoveAnims))
    {
        const struct MultiverseMoveAnim *anim = &sMultiverseMoveAnims[kind];
        struct SpriteSheet charge = {anim->charge, FRAME_SIZE, TAG_MV_CHARGE};
        struct SpriteSheet burst = {anim->burst, FRAME_SIZE, TAG_MV_BURST};
        struct SpritePalette palette = {anim->palette, TAG_MV_CHARGE};

        LoadSpriteSheet(&charge);
        LoadSpriteSheet(&burst);
        if (GetSpriteTileStartByTag(TAG_MV_CHARGE) != 0xFFFF
         && GetSpriteTileStartByTag(TAG_MV_BURST) != 0xFFFF
         && LoadSpritePalette(&palette) != 0xFF)
        {
            task->tKind = kind;
            task->tTime = 0;
            task->tChargeFrame = task->tBurstFrame = 0;
            for (i = 0; i < 4; i++)
                task->tBurstId(i) = MAX_SPRITES;
            task->tChargeId = CreatePart(TAG_MV_CHARGE, 0, 0, FALSE, FALSE);
            if (task->tChargeId < MAX_SPRITES)
                gSprites[task->tChargeId].invisible = TRUE;
            task->func = AnimTask_MultiverseMoveStep;
            return;
        }
        FreeSpriteTilesByTag(TAG_MV_CHARGE);
        FreeSpriteTilesByTag(TAG_MV_BURST);
        FreeSpritePaletteByTag(TAG_MV_CHARGE);
    }
    DestroyAnimVisualTask(taskId);
}
