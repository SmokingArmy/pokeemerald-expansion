def sub(p,a,b,c=1):
    s=open(p).read();assert a in s,(p,a);open(p,'w').write(s.replace(a,b,c))
sub('include/battle_transition.h','    B_TRANSITION_COUNT\n','    B_TRANSITION_MULTIVERSE_WILD,\n    B_TRANSITION_MULTIVERSE_TRAINER,\n    B_TRANSITION_COUNT\n')
p='src/battle_transition.c'
sub(p,'static void Task_ShredSplit(u8);\n','static void Task_ShredSplit(u8);\nstatic void Task_MultiverseWild(u8);\nstatic void Task_MultiverseTrainer(u8);\n')
s=open(p).read();a='    [B_TRANSITION_FRONTIER_CIRCLES_SYMMETRIC_SPIRAL_IN_SEQ] = Task_FrontierCirclesSymmetricSpiralInSeq,\n';assert a in s
s=s.replace(a,a+'    [B_TRANSITION_MULTIVERSE_WILD] = Task_MultiverseWild,\n    [B_TRANSITION_MULTIVERSE_TRAINER] = Task_MultiverseTrainer,\n',1)
s=s.rstrip('\n')+'''

// Multiverse: a portal opens over the map, the player flies into it, and the emblem slams in.
// The spiral is one still picture. Its 13 colours run along the spiral, so rotating the palette moves it.

static const u32 sMultiverseTunnel_Gfx[] = INCGFX_U32("graphics/battle_transitions/multiverse_tunnel.png", ".4bpp");
static const u32 sMultiverseEmblem_Gfx[] = INCGFX_U32("graphics/battle_transitions/multiverse_emblem.png", ".4bpp");
static const u32 sMultiverseWord_Gfx[] = INCGFX_U32("graphics/battle_transitions/multiverse_word.png", ".4bpp");
static const u16 sMultiverseWild_Pal[] = INCGFX_U16("graphics/battle_transitions/multiverse_wild.pal", ".gbapal");
static const u16 sMultiverseTrainer_Pal[] = INCGFX_U16("graphics/battle_transitions/multiverse_trainer.pal", ".gbapal");
static const u16 sMultiverseEmblem_Pal[] = INCGFX_U16("graphics/battle_transitions/multiverse_emblem.pal", ".gbapal");

// The logo is drawn when the portal hides the whole map, so it takes tiles and a palette that the map
// no longer shows. The battle loads all of them again.
#define MV_EMBLEM_TILE  832
#define MV_WORD_TILE    (MV_EMBLEM_TILE + 128)
#define MV_OBJ_PAL      0
#define MV_CYCLE_COLORS 13
#define MV_FULL_RADIUS  148
#define MV_CENTER_X     (DISPLAY_WIDTH / 2)
#define MV_EMBLEM_Y     66
#define MV_WORD_Y       140

#define tMvState   data[0]
#define tMvTimer   data[1]
#define tMvTrainer data[2]
#define tMvCycle   data[3]
#define tMvMatrixA data[4]
#define tMvMatrixB data[5]
#define tMvSprite(i) data[6 + (i)] // 0-3 emblem, 4-5 word
#define tMvVBlank  data[12]

static const struct OamData sOam_MultiverseEmblem = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 0};
static const struct OamData sOam_MultiverseWord = {.shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 0};

static void MultiverseUpdateTunnelPalette(struct Task *task, u32 blend, u16 color)
{
    const u16 *src = task->tMvTrainer ? sMultiverseTrainer_Pal : sMultiverseWild_Pal;
    u16 pal[16];
    u32 i;

    task->tMvCycle++;
    for (i = 0; i < ARRAY_COUNT(pal); i++)
        pal[i] = src[i];
    for (i = 0; i < MV_CYCLE_COLORS; i++)
        pal[1 + i] = src[1 + (i + task->tMvCycle / 2) % MV_CYCLE_COLORS];
    LoadPalette(pal, BG_PLTT_ID(15), sizeof(pal));
    if (blend != 0)
        BlendPalette(BG_PLTT_ID(15), 16, blend, color);
}

static void MultiversePlaceEmblem(struct Task *task, s32 scale) // 256 is full size
{
    s32 inverse = 0x10000 / scale;
    s32 offset = 32 * scale / 256;
    u32 i;

    if (task->tMvMatrixA == 0xFF || task->tMvMatrixB == 0xFF)
        return;
    SetOamMatrix(task->tMvMatrixA, inverse, 0, 0, inverse);
    SetOamMatrix(task->tMvMatrixB, -inverse, 0, 0, inverse);
    for (i = 0; i < 4; i++)
    {
        struct Sprite *sprite = &gSprites[task->tMvSprite(i)];

        if (task->tMvSprite(i) >= MAX_SPRITES)
            continue;
        sprite->oam.affineMode = scale > 256 ? ST_OAM_AFFINE_DOUBLE : ST_OAM_AFFINE_NORMAL;
        sprite->centerToCornerVecX = sprite->centerToCornerVecY = scale > 256 ? -64 : -32;
        sprite->x = MV_CENTER_X + ((i & 1) ? offset : -offset);
        sprite->y = MV_EMBLEM_Y + ((i & 2) ? offset : -offset);
        sprite->invisible = FALSE;
    }
}

static void MultiverseCreateLogo(struct Task *task)
{
    struct SpriteTemplate template = gDummySpriteTemplate;
    u32 i;

    CpuCopy32(sMultiverseEmblem_Gfx, (void *)(OBJ_VRAM0 + MV_EMBLEM_TILE * TILE_SIZE_4BPP), 128 * TILE_SIZE_4BPP);
    CpuCopy32(sMultiverseWord_Gfx, (void *)(OBJ_VRAM0 + MV_WORD_TILE * TILE_SIZE_4BPP), 64 * TILE_SIZE_4BPP);
    LoadPalette(sMultiverseEmblem_Pal, OBJ_PLTT_ID(MV_OBJ_PAL), PLTT_SIZE_4BPP);
    task->tMvMatrixA = AllocOamMatrix();
    task->tMvMatrixB = AllocOamMatrix();
    template.callback = SpriteCallbackDummy;
    for (i = 0; i < 6; i++)
    {
        u32 id;

        template.oam = i < 4 ? &sOam_MultiverseEmblem : &sOam_MultiverseWord;
        id = CreateSprite(&template, i < 4 ? MV_CENTER_X : MV_CENTER_X - 32 + 64 * (i - 4), i < 4 ? MV_EMBLEM_Y : DISPLAY_HEIGHT + 24, 0);
        task->tMvSprite(i) = id;
        if (id == MAX_SPRITES)
            continue;
        gSprites[id].oam.paletteNum = MV_OBJ_PAL;
        gSprites[id].animPaused = TRUE;
        if (i < 4)
        {
            // Left half and its mirror image, top and bottom
            gSprites[id].oam.tileNum = MV_EMBLEM_TILE + ((i & 2) ? 64 : 0);
            gSprites[id].oam.matrixNum = (i & 1) ? task->tMvMatrixB : task->tMvMatrixA;
            gSprites[id].invisible = TRUE;
        }
        else
        {
            gSprites[id].oam.tileNum = MV_WORD_TILE + (i - 4) * 32;
        }
    }
}

static void MultiverseSetRadius(struct Task *task, s32 radius)
{
    sTransitionData->VBlank_DMA = FALSE;
    SetCircularMask(gScanlineEffectRegBuffers[0], MV_CENTER_X, DISPLAY_HEIGHT / 2, radius);
    if (!task->tMvVBlank)
    {
        task->tMvVBlank = TRUE;
        SetVBlankCallback(VBlankCB_CircularMask);
    }
    sTransitionData->VBlank_DMA++;
}

static void Task_MultiverseTransition(u8 taskId, bool32 trainer)
{
    struct Task *task = &gTasks[taskId];
    s32 openTime = trainer ? 40 : 30;
    s32 holdTime = trainer ? 52 : 30;
    s32 time = task->tMvTimer++;
    u16 *tilemap, *tileset;
    s32 i, x, y;

    switch (task->tMvState)
    {
    case 0:
        InitTransitionData();
        ScanlineEffect_Clear();
        task->tMvTrainer = trainer;
        task->tMvMatrixA = task->tMvMatrixB = 0xFF;
        sTransitionData->WININ = WININ_WIN0_BG0 | WININ_WIN0_OBJ;
        sTransitionData->WINOUT = WINOUT_WIN01_BG1 | WINOUT_WIN01_BG2 | WINOUT_WIN01_BG3 | WINOUT_WIN01_OBJ;
        sTransitionData->WIN0V = DISPLAY_HEIGHT;
        SetGpuReg(REG_OFFSET_BG0HOFS, 0);
        SetGpuReg(REG_OFFSET_BG0VOFS, 0);
        SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(2) | BGCNT_SCREENBASE(26) | BGCNT_16COLOR | BGCNT_TXT256x256);
        MultiverseSetRadius(task, 1);
        task->tMvState++;
        break;
    case 1:
        GetBg0TilesDst(&tilemap, &tileset);
        CpuCopy32(sMultiverseTunnel_Gfx, tileset, 30 * 20 * TILE_SIZE_4BPP);
        for (y = 0; y < 32; y++)
        {
            for (x = 0; x < 32; x++)
                tilemap[y * 32 + x] = (x < 30 && y < 20) ? ((y * 30 + x) | (15 << 12)) : (15 << 12);
        }
        MultiverseUpdateTunnelPalette(task, 0, 0);
        PlaySE(SE_WARP_IN);
        task->tMvTimer = 0;
        task->tMvState++;
        break;
    case 2: // The portal opens: a small tear first, then all at once
        MultiverseUpdateTunnelPalette(task, 0, 0);
        i = time * MV_FULL_RADIUS / openTime;
        MultiverseSetRadius(task, 1 + (i * i / MV_FULL_RADIUS + i / 3) * 3 / 4);
        if (time >= openTime)
        {
            MultiverseSetRadius(task, MV_FULL_RADIUS);
            MultiverseCreateLogo(task);
            task->tMvTimer = 0;
            task->tMvState++;
        }
        break;
    case 3: // The emblem comes out of the portal
        if (time <= 12)
            MultiversePlaceEmblem(task, 20 + 270 * time * time / 144);
        else if (time <= 16)
            MultiversePlaceEmblem(task, 290 - 34 * (time - 12) / 4);
        if (time == 12)
            PlaySE(trainer ? SE_M_THUNDERBOLT2 : SE_M_COMET_PUNCH);
        for (i = 4; i < 6; i++)
        {
            if (time >= 10 && task->tMvSprite(i) < MAX_SPRITES)
                gSprites[task->tMvSprite(i)].y = max(MV_WORD_Y, DISPLAY_HEIGHT + 24 - (time - 10) * 8);
        }
        MultiverseUpdateTunnelPalette(task, time < 12 ? 0 : max(0, 14 - (time - 12) * 2), RGB_WHITE);
        if (time >= 16 + holdTime)
        {
            task->tMvTimer = 0;
            task->tMvState++;
        }
        break;
    case 4: // Into the light
        MultiverseUpdateTunnelPalette(task, min(16, time * 2), RGB_WHITE);
        BlendPalette(OBJ_PLTT_ID(MV_OBJ_PAL), 16, min(16, time * 2), RGB_WHITE);
        MultiversePlaceEmblem(task, 256 + time * 14);
        if (time >= 8)
        {
            task->tMvTimer = 0;
            task->tMvState++;
        }
        break;
    case 5:
        i = max(0, 31 - time * 4);
        BlendPalettes(PALETTES_ALL, 16, RGB(i, i, i));
        if (i == 0)
        {
            for (i = 0; i < 6; i++)
            {
                if (task->tMvSprite(i) < MAX_SPRITES)
                {
                    gSprites[task->tMvSprite(i)].oam.affineMode = ST_OAM_AFFINE_OFF;
                    DestroySprite(&gSprites[task->tMvSprite(i)]);
                }
            }
            if (task->tMvMatrixA != 0xFF)
                FreeOamMatrix(task->tMvMatrixA);
            if (task->tMvMatrixB != 0xFF)
                FreeOamMatrix(task->tMvMatrixB);
            SetVBlankCallback(NULL);
            DmaStop(0);
            FadeScreenBlack();
            DestroyTask(taskId);
        }
        break;
    }
}

static void Task_MultiverseWild(u8 taskId)
{
    Task_MultiverseTransition(taskId, FALSE);
}

static void Task_MultiverseTrainer(u8 taskId)
{
    Task_MultiverseTransition(taskId, TRUE);
}
'''
open(p,'w').write(s)
import re
p='src/battle_setup.c';s=open(p).read()
for t,n in(('Wild','WILD'),('Trainer','TRAINER')):
    i=s.index(f'static const u8 sBattleTransitionTable_{t}[][2] =');j=s.index('};',i);b=re.sub(r'\{B_TRANSITION_\w+,\s*B_TRANSITION_\w+\}',f'{{B_TRANSITION_MULTIVERSE_{n}, B_TRANSITION_MULTIVERSE_{n}}}',s[i:j]);s=s[:i]+b+s[j:]
open(p,'w').write(s)
