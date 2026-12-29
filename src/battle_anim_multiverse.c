#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_interface.h"
#include "palette.h"
#include "sprite.h"
#include "task.h"
#include "constants/battle_anim.h"
#include "constants/species.h"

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

static const u8 sCrestFlare_Charge[] = INCGFX_U8("graphics/battle_anims/multiverse/crest_flare_charge.png", ".4bpp");
static const u8 sCrestFlare_Burst[] = INCGFX_U8("graphics/battle_anims/multiverse/crest_flare_burst.png", ".4bpp");
static const u16 sCrestFlare_Pal[] = INCGFX_U16("graphics/battle_anims/multiverse/crest_flare_charge.png", ".gbapal");
static const u8 sVoidCurrent_Charge[] = INCGFX_U8("graphics/battle_anims/multiverse/void_current_charge.png", ".4bpp");
static const u8 sVoidCurrent_Burst[] = INCGFX_U8("graphics/battle_anims/multiverse/void_current_burst.png", ".4bpp");
static const u16 sVoidCurrent_Pal[] = INCGFX_U16("graphics/battle_anims/multiverse/void_current_charge.png", ".gbapal");
static const u8 sDreamPulse_Charge[] = INCGFX_U8("graphics/battle_anims/multiverse/dream_pulse_charge.png", ".4bpp");
static const u8 sDreamPulse_Burst[] = INCGFX_U8("graphics/battle_anims/multiverse/dream_pulse_burst.png", ".4bpp");
static const u16 sDreamPulse_Pal[] = INCGFX_U16("graphics/battle_anims/multiverse/dream_pulse_charge.png", ".gbapal");
static const u8 sArcOrbit_Charge[] = INCGFX_U8("graphics/battle_anims/multiverse/arc_orbit_charge.png", ".4bpp");
static const u8 sArcOrbit_Burst[] = INCGFX_U8("graphics/battle_anims/multiverse/arc_orbit_burst.png", ".4bpp");
static const u16 sArcOrbit_Pal[] = INCGFX_U16("graphics/battle_anims/multiverse/arc_orbit_charge.png", ".gbapal");

static const struct MultiverseMoveAnim sMultiverseMoveAnims[] =
{
    {sMeteorSpark_Charge, sMeteorSpark_Burst, sMeteorSpark_Pal, 8,  FALSE, FALSE, 14},
    {sNovaBurst_Charge,   sNovaBurst_Burst,   sNovaBurst_Pal,   10, TRUE,  FALSE, 34},
    {sMoonSplash_Charge,  sMoonSplash_Burst,  sMoonSplash_Pal,  8,  FALSE, FALSE, 8},
    {sLunarTide_Charge,   sLunarTide_Burst,   sLunarTide_Pal,   10, TRUE,  TRUE,  0},
    {sStarSeed_Charge,    sStarSeed_Burst,    sStarSeed_Pal,    8,  FALSE, FALSE, 20},
    {sAstralBloom_Charge, sAstralBloom_Burst, sAstralBloom_Pal, 10, TRUE,  FALSE, 10},
    {sCrestFlare_Charge, sCrestFlare_Burst, sCrestFlare_Pal, 10, TRUE, FALSE, 18},
    {sVoidCurrent_Charge, sVoidCurrent_Burst, sVoidCurrent_Pal, 10, TRUE, FALSE, 6},
    {sDreamPulse_Charge, sDreamPulse_Burst, sDreamPulse_Pal, 10, TRUE, FALSE, 10},
    {sArcOrbit_Charge, sArcOrbit_Burst, sArcOrbit_Pal, 10, TRUE, FALSE, 24},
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

// Cube Barrage: every hit throws one of the cubes that float around the user. It keeps the user's own colours.
#define TAG_CUBE    55192
#define CUBE_AIM    10
#define CUBE_FLIGHT 12

static const u8 sCubilumeCube[] = INCGFX_U8("graphics/battle_anims/multiverse/cube_cubilume.png", ".4bpp");
static const u8 sCubivaultCube[] = INCGFX_U8("graphics/battle_anims/multiverse/cube_cubivault.png", ".4bpp");
static const u8 sCubiverseCube[] = INCGFX_U8("graphics/battle_anims/multiverse/cube_cubiverse.png", ".4bpp");
static const s8 sCubilumeCubeSpots[][2] = {{-22, 18}, {22, 19}};
static const s8 sCubivaultCubeSpots[][2] = {{-22, -4}, {-20, 22}, {22, -4}, {17, 22}};
static const s8 sCubiverseCubeSpots[][2] = {{-22, -13}, {-24, 9}, {-15, 22}, {24, -14}, {25, 9}, {16, 22}};

static const union AffineAnimCmd sAffineAnim_CubeSpin[] =
{
    AFFINEANIMCMD_FRAME(0, 0, 0, CUBE_AIM),
    AFFINEANIMCMD_FRAME(0, 0, 21, 1),
    AFFINEANIMCMD_JUMP(1),
};

static const union AffineAnimCmd *const sAffineAnims_Cube[] = {sAffineAnim_CubeSpin};

#define sTime   data[0]
#define sStartX data[1]
#define sStartY data[2]
#define sTaskId data[3]

static void SpriteCB_ThrownCube(struct Sprite *sprite)
{
    s32 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s32 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s32 t = ++sprite->sTime;

    if (t <= CUBE_AIM) // Draw back before the throw
    {
        sprite->x = sprite->sStartX + (IsOnPlayerSide(gBattleAnimAttacker) ? -t : t) / 2;
        sprite->y = sprite->sStartY - t / 2;
        return;
    }
    t -= CUBE_AIM;
    if (t > CUBE_FLIGHT)
    {
        u32 taskId = sprite->sTaskId;

        FreeOamMatrix(sprite->oam.matrixNum);
        DestroySprite(sprite);
        FreeSpriteTilesByTag(TAG_CUBE);
        DestroyAnimVisualTask(taskId);
        return;
    }
    sprite->x = sprite->sStartX + (tx - sprite->sStartX) * t / CUBE_FLIGHT;
    sprite->y = sprite->sStartY - CUBE_AIM / 2 + (ty - sprite->sStartY + CUBE_AIM / 2) * t / CUBE_FLIGHT - 40 * t * (CUBE_FLIGHT - t) / (CUBE_FLIGHT * CUBE_FLIGHT);
}

static const struct SpriteTemplate sCubeTemplate =
{
    .tileTag = TAG_CUBE,
    .paletteTag = TAG_NONE,
    .oam = &gOamData_AffineDouble_ObjNormal_16x16,
    .anims = gDummySpriteAnimTable,
    .affineAnims = sAffineAnims_Cube,
    .callback = SpriteCB_ThrownCube,
};

static void AnimTask_WaitForCube(u8 taskId)
{
}

void AnimTask_CubeBarrage(u8 taskId)
{
    struct SpriteSheet sheet = {sCubilumeCube, 4 * TILE_SIZE_4BPP, TAG_CUBE};
    const s8 (*spots)[2] = sCubilumeCubeSpots;
    u32 count = ARRAY_COUNT(sCubilumeCubeSpots), spot, id;

    switch (gBattleMons[gBattleAnimAttacker].species)
    {
    case SPECIES_CUBIVAULT:
        sheet.data = sCubivaultCube;
        spots = sCubivaultCubeSpots;
        count = ARRAY_COUNT(sCubivaultCubeSpots);
        break;
    case SPECIES_CUBIVERSE:
        sheet.data = sCubiverseCube;
        spots = sCubiverseCubeSpots;
        count = ARRAY_COUNT(sCubiverseCubeSpots);
        break;
    default:
        break;
    }
    spot = gAnimMoveTurn % count;
    LoadSpriteSheet(&sheet);
    if (GetSpriteTileStartByTag(TAG_CUBE) != 0xFFFF)
    {
        id = CreateSprite(&sCubeTemplate,
                          GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) + spots[spot][0],
                          GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) + spots[spot][1], 0);
        if (id < MAX_SPRITES)
        {
            gSprites[id].sStartX = gSprites[id].x;
            gSprites[id].sStartY = gSprites[id].y;
            gSprites[id].sTaskId = taskId;
            gSprites[id].oam.paletteNum = gSprites[gBattlerSpriteIds[gBattleAnimAttacker]].oam.paletteNum;
            gTasks[taskId].func = AnimTask_WaitForCube;
            return;
        }
        FreeSpriteTilesByTag(TAG_CUBE);
    }
    DestroyAnimVisualTask(taskId);
}

#undef sTime
#undef sStartX
#undef sStartY
#undef sTaskId
