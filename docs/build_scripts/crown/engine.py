"""Summit Road and Crownreach, engine side: stones that roll down the stairs, a bell that swings, the man on the screen"""
import sys,json,re,os,pickle,subprocess;sys.path[:0]=['/home/claude/w/crown','/home/claude/w/wind','/home/claude/w/tunnel','/home/claude/w']
import numpy as np,picmap
from PIL import Image
from coast_helpers import *
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
def need(s,a,b,n=1):assert a in s,a;return s if b in s else s.replace(a,b,n)
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
def jasc(p,c):open(R+p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in t) for t in (list(c)+[(0,0,0)]*16)[:16]))
def pic(a,pal,p):i=Image.fromarray(np.asarray(a).astype(np.uint8),'P');i.putpalette([int(v) for c in (list(pal)+[(0,0,0)]*16)[:16] for v in c]);i.save(R+p,bits=4)
ZS,ZC=(pickle.load(open(f'/home/claude/w/crown/{n}.pkl','rb')) for n in('summit','crown'));ZN=pickle.load(open('/home/claude/w/frost/north.pkl','rb'))
picmap.write(ZN,'Northveil','northveil','LAYOUT_NORTHVEIL','InitTilesetAnim_Northveil')      # Northveil got a bridge to the west
picmap.write(ZS,'SummitRoad','summit_road','LAYOUT_SUMMIT_ROAD','InitTilesetAnim_SummitRoad');picmap.write(ZC,'Crownreach','crownreach','LAYOUT_CROWNREACH','InitTilesetAnim_Crownreach')
arr=lambda n,z:'static const u16 sValleyBorder_%s[32] = {%s};\n'%(n,', '.join('0x%X'%v for v in z['SK']))
s=rd('src/data/valley_border.h');s=re.sub(r'static const u16 sValleyBorder_(Northveil|SummitRoad|Crownreach)\[.*\n','',s);wr('src/data/valley_border.h',s+arr('Northveil',ZN)+arr('SummitRoad',ZS)+arr('Crownreach',ZC))
NN=('SummitRoad','Crownreach')
s=rd('src/tileset_anims.c')
if 'SummitRoad' not in s:
    s=s.replace('extern const u32 gTilesetTiles_Aerie[];\n','extern const u32 gTilesetTiles_Aerie[];\n'+''.join(f'extern const u32 gTilesetTiles_{n}[];\n' for n in NN))
    s=s.replace('// end of the valley\n',''.join(f'''
static void TilesetAnim_{n}(u16 timer)
{{
    AnimateValley(gTilesetTiles_{n});
}}

void InitTilesetAnim_{n}(void)
{{
    InitTilesetAnim_MirrorPlain();
    sPrimaryTilesetAnimCallback = TilesetAnim_{n};
}}
''' for n in NN)+'// end of the valley\n');wr('src/tileset_anims.c',s)
ed('include/tileset_anims.h',('void InitTilesetAnim_Aerie(void);','void InitTilesetAnim_Aerie(void);\n'+'\n'.join(f'void InitTilesetAnim_{n}(void);' for n in NN)))
s=rd('src/windward.c')
if 'SUMMIT' not in s:
    s=s.replace(' || InFrostland();\n}',' || InFrostland() || InSummitland();\n}').replace('    else if (gMapHeader.mapLayoutId == LAYOUT_AERIE_PEAK)','    else if (gMapHeader.mapLayoutId == LAYOUT_SUMMIT_ROAD)\n        border = sValleyBorder_SummitRoad;\n    else if (gMapHeader.mapLayoutId == LAYOUT_CROWNREACH)\n        border = sValleyBorder_Crownreach;\n    else if (gMapHeader.mapLayoutId == LAYOUT_AERIE_PEAK)').replace('#include "windward.h"\n','#include "summit.h"\n#include "windward.h"\n');assert 'InSummitland' in s;wr('src/windward.c',s)
wr('include/summit.h','''#ifndef GUARD_SUMMIT_H
#define GUARD_SUMMIT_H

extern u8 gTumblePath[];

bool32 InSummitland(void);
s32 GetStairs(s32 y);
u32 GetStairsEnd(u32 stairs);
u32 GetStairsStart(u32 stairs);
void Summit_Tumble(void);

#endif // GUARD_SUMMIT_H
''')
wr('src/summit.c','''// Summit Road: three long flights of stairs. The GOLEMS up there roll down for fun, and whoever gets in the way goes down too.
// The rolling itself and the bell of Crownreach are in multiverse_ambient.c
#include "global.h"
#include "event_data.h"
#include "fieldmap.h"
#include "summit.h"
#include "constants/event_object_movement.h"
#include "constants/layouts.h"

static const u8 sStairs[][2] = {{62, 76}, {36, 52}, {12, 28}}; // first row, row after the last

EWRAM_DATA u8 gTumblePath[24] = {0};

bool32 InSummitland(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_SUMMIT_ROAD || gMapHeader.mapLayoutId == LAYOUT_CROWNREACH;
}

// Which flight is this row of the map part of? -1: none
s32 GetStairs(s32 y)
{
    for (u32 i = 0; i < ARRAY_COUNT(sStairs); i++)
        if (y >= sStairs[i][0] && y < sStairs[i][1])
            return i;
    return -1;
}

u32 GetStairsStart(u32 stairs) { return sStairs[stairs][0]; }
u32 GetStairsEnd(u32 stairs) { return sStairs[stairs][1]; }

// callnative: all the way down to the foot of the stairs, head over heels
void Summit_Tumble(void)
{
    static const u8 sSpin[] = {MOVEMENT_ACTION_FACE_LEFT, MOVEMENT_ACTION_FACE_UP, MOVEMENT_ACTION_FACE_RIGHT, MOVEMENT_ACTION_FACE_DOWN};
    s32 y = gSaveBlock1Ptr->pos.y, stairs = GetStairs(y);
    u32 n = 0, k = 0;

    gTumblePath[n++] = sSpin[1];
    if (stairs >= 0)
    {
        s32 rows = sStairs[stairs][1] - y;

        while (rows >= 2 && n < ARRAY_COUNT(gTumblePath) - 4)
        {
            gTumblePath[n++] = MOVEMENT_ACTION_JUMP_2_DOWN;
            rows -= 2;
            k++;
        }
        if (rows > 0)
            gTumblePath[n++] = MOVEMENT_ACTION_WALK_FASTER_DOWN;
    }
    gTumblePath[n++] = MOVEMENT_ACTION_FACE_DOWN;
    gTumblePath[n] = MOVEMENT_ACTION_STEP_END;
}
''')
# ---- pictures: the rolling stone, the bell
SP=[(0,255,0)]+[C(c) for c in('d8c8a8','b8a480','907c60','685848','383028','f0e8d0','a08860','587040')]
b=np.zeros((32,128),int);Y,X=np.mgrid[0:32,0:32];q=np.random.RandomState(4);pt=[(q.uniform(-3.1,3.1),q.uniform(-.9,.9),q.uniform(1.6,3.2)) for _ in range(9)]
for f in range(4):
    o=b[:,f*32:f*32+32];r=np.hypot(X-15.5,Y-15.5);o[r<14.6]=5;o[r<13.4]=2;o[(r<13.4)&((X-15.5)+(Y-15.5)<-7)]=1;o[(r<13.4)&((X-15.5)+(Y-15.5)>8)]=3;o[(r<13.4)&((X-15.5)+(Y-15.5)>14)]=4
    lat=(Y-15.5)/13.4;lon=(X-15.5)/13.4                    # plates that wander downwards as it turns
    for a_,b_,s_ in pt:
        t=a_+f*np.pi/2;y_=np.sin(t)*np.sqrt(1-b_*b_);z_=np.cos(t)*np.sqrt(1-b_*b_)
        if z_<.1:continue
        d=np.hypot((lon-b_)*13.4,(lat-y_)*13.4/max(.35,z_));e=(d<s_+1.6)&(r<13);o[e&(d>=s_)]=4;o[e&(d<s_)]=7;o[e&(d<s_)&((X+Y)%5==0)]=3
    o[(np.hypot(X-10,Y-9)<1.8)]=6
pic(b,SP,'graphics/field_effects/pics/ambient/golem_ball.png');jasc('graphics/field_effects/pics/ambient/golem_ball.pal',SP)
BP=[(0,255,0)]+[C(c) for c in('f8f0b0','e8c050','b88830','785018','382810','c8b890','f8f8f8','886838')]
b=np.zeros((32,32),int);w=np.interp(np.arange(32),[0,3,4,8,14,20,24,27,28],[0,0,3.5,6.5,8,9,11.5,13.5,13.5])
for y in range(4,28):
    for x in range(32):
        d=x-15.5
        if abs(d)<=w[y]:b[y,x]=5 if abs(d)>w[y]-1.2 or y in(4,27) else 1 if -.62<d/w[y]<-.3 else 2 if d/w[y]<.25 else 3 if d/w[y]<.7 else 4
b[20,5:27]=np.where(b[20,5:27]>0,4,0);b[21,5:27]=np.where(b[21,5:27]>0,1,0);b[10,8:24]=np.where(b[10,8:24]>0,4,0);b[0:4,15:17]=6;b[28:31,13:19]=np.where(np.hypot(np.arange(13,19)-15.5,0)<3,5,0);b[28:30,14:18]=3
pic(b,BP,'graphics/field_effects/pics/ambient/bell.png');jasc('graphics/field_effects/pics/ambient/bell.pal',BP)
BX,BY=16*16,(33+3+1)*16-56+11                              # where the bell hangs, in pixels of the map
s=rd('src/multiverse_ambient.c')
if 'UpdateSummitland' not in s:
    s=s.replace('    if (t > 260 || gSaveBlock1Ptr->location.mapNum != MAP_NUM(MAP_OLDALE_TOWN)','    sprite->invisible = ArePlayerFieldControlsLocked() && ScreenY(sprite) > 100; // not over the text\n    if (t > 260 || gSaveBlock1Ptr->location.mapNum != MAP_NUM(MAP_OLDALE_TOWN)',1);s=s.replace('t > 260 || gSaveBlock1Ptr->location.mapNum != MAP_NUM(MAP_OLDALE_TOWN)','t > 260 || (gSaveBlock1Ptr->location.mapNum != MAP_NUM(MAP_OLDALE_TOWN) && gMapHeader.mapLayoutId != LAYOUT_CROWNREACH)').replace('    palette = LoadPal(sLeaf_Pal, TAG_LEAF);','    if (gMapHeader.mapLayoutId == LAYOUT_CROWNREACH) // cherry petals\n        palette = LoadPal(sPetal_Pal, TAG_PETAL);\n    else\n        palette = LoadPal(sLeaf_Pal, TAG_LEAF);').replace('static const u16 sLeaf_Pal[]','#define TAG_PETAL 0x5350\nstatic const u16 sPetal_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/petal.pal", ".gbapal");\nstatic const u16 sLeaf_Pal[]',1);assert 'TAG_PETAL)' in s
    s=s.replace('static void UpdateHighlands(void)\n{','''// ---- Summit Road: stones that roll down the stairs

#define TAG_GOLEM_BALL 0x534D
#define TAG_BELL       0x534E

static const u32 sGolemBall_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/golem_ball.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sGolemBall_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/golem_ball.pal", ".gbapal");
static const u32 sBell_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/bell.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sBell_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/bell.pal", ".gbapal");
static const struct OamData sOam_Rolling = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 2};

extern const u8 Summit_EventScript_Hit[];

static EWRAM_DATA u16 sRollTimer = 0;
static EWRAM_DATA u8 sBellSwing = 0;    // how far the bell swings, in pixels
static EWRAM_DATA u16 sBellPhase = 0;

// data[0]: flight, data[1]: how far it has rolled
static void SpriteCB_GolemBall(struct Sprite *sprite)
{
    struct Sprite *player = &gSprites[gPlayerAvatar.spriteId];
    s32 dx, dy;

    sprite->y += 2 + (sAmbientClock & 1);
    sprite->data[1] += 5;
    sprite->oam.tileNum = sprite->sBase + (sprite->data[1] / 24) %% 4 * 16;
    sprite->y2 = -((sprite->data[1] / 10) %% 3 == 0); // it rattles over the steps
    dx = sprite->x - player->x;
    dy = sprite->y - player->y;
    sprite->subpriority = dy > 0 ? 1 : 160;
    if (!ArePlayerFieldControlsLocked() && GetStairs(gSaveBlock1Ptr->pos.y) == sprite->data[0]
     && gSaveBlock1Ptr->pos.x >= 21 && gSaveBlock1Ptr->pos.x <= 26 && abs(dx) < 17 && abs(dy) < 14)
    {
        ScriptContext_SetupScript(Summit_EventScript_Hit);
        DestroySprite(sprite);
        return;
    }
    GetMapSpot(0, GetStairsEnd(sprite->data[0]) * 16 - 10, &dx, &dy, 0);
    if (ScreenY(sprite) > dy) // it stays on the steps
        DestroySprite(sprite);
}

static void UpdateRollingStones(void)
{
    s32 stairs = GetStairs(gSaveBlock1Ptr->pos.y - 1), x, y;
    u32 palette;
    struct Sprite *sprite;

    if (stairs < 0)
        stairs = GetStairs(gSaveBlock1Ptr->pos.y + 1);
    if (stairs < 0 || ArePlayerFieldControlsLocked())
        return;
    if (sRollTimer != 0)
    {
        sRollTimer--;
        return;
    }
    sRollTimer = 46 + Random() %% 34;
    palette = LoadPal(sGolemBall_Pal, TAG_GOLEM_BALL);
    if (palette == 0xFF || CountSprites(SpriteCB_GolemBall) >= 5 || !HasRoom(2, 0) || !LoadGfx(sGolemBall_Gfx, sizeof(sGolemBall_Gfx), TAG_GOLEM_BALL))
        return;
    GetMapSpot((22 + Random() %% 3 * 2) * 16, GetStairsStart(stairs) * 16 + 4, &x, &y, 0);
    sprite = CreateAmbientSprite(&sOam_Rolling, TAG_GOLEM_BALL, palette, SpriteCB_GolemBall, x, y, 160);
    if (sprite != NULL)
        sprite->data[0] = stairs;
}

// ---- the bell of Crownreach

static s32 GetBellOffset(void)
{
    return Sin(sBellPhase & 0xFF, sBellSwing);
}

static void SpriteCB_Bell(struct Sprite *sprite)
{
    s32 x, y, off = GetBellOffset();

    GetMapSpot(%d, %d, &x, &y, 0);
    sprite->x = x - gSpriteCoordOffsetX;
    sprite->y = y - gSpriteCoordOffsetY + 14;
    off = off * 11 / 20;
    sprite->x2 = off;
    sprite->y2 = -(off * off) / 24;
    sprite->invisible = y < -30 || y > DISPLAY_HEIGHT + 20;
    if (x < -60 || x > DISPLAY_WIDTH + 60 || y < -60 || y > DISPLAY_HEIGHT + 60)
        DestroySprite(sprite);
}

static void UpdateBell(void)
{
    s32 x, y;
    u32 palette;

    sBellPhase += 4;
    if (sBellSwing > 3 && sAmbientClock %% 40 == 0 && !ArePlayerFieldControlsLocked())
        sBellSwing--;
    if (sBellSwing < 2)
        sBellSwing = 2;
    if (sAmbientClock %% 8 != 3 || CountSprites(SpriteCB_Bell) != 0 || !GetMapSpot(%d, %d, &x, &y, 40) || !HasRoom(2, 0))
        return;
    palette = LoadPal(sBell_Pal, TAG_BELL);
    if (palette != 0xFF && LoadGfx(sBell_Gfx, sizeof(sBell_Gfx), TAG_BELL))
        CreateAmbientSprite(&sOam_Rolling, TAG_BELL, palette, SpriteCB_Bell, x, y, 140);
}

#define tGood data[0]
#define tWait data[1]

// Pull the rope each time the bell is far out on the left. Five good pulls and the whole valley hears it.
static void Task_BellGame(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    if (tWait != 0)
        tWait--;
    if (JOY_NEW(B_BUTTON))
    {
        gSpecialVar_Result = FALSE;
    }
    else if (JOY_NEW(A_BUTTON) && tWait == 0)
    {
        tWait = 20;
        if (GetBellOffset() * 3 <= -(s32)sBellSwing * 2)
        {
            tGood++;
            sBellSwing += 2;
            PlaySE(SE_M_HEAL_BELL);
        }
        else
        {
            PlaySE(SE_FAILURE);
            if (tGood > 0)
                tGood--;
            sBellSwing = max(10, sBellSwing - 2);
        }
        if (tGood < 5)
            return;
        gSpecialVar_Result = TRUE;
    }
    else
    {
        return;
    }
    DestroyTask(taskId);
    ScriptContext_Enable();
}

// special, then waitstate
void StartBellGame(void)
{
    sBellSwing = 10;
    CreateTask(Task_BellGame, 80);
}

#undef tGood
#undef tWait

// ---- the window of HQ turns into somebody else's screen

#define TAG_WALL_SCREEN 0x534F

static const u32 sWallScreen_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/wall_screen.png", ".4bpp");
static const u16 sWallScreen_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/wall_screen.pal", ".gbapal");
static const struct OamData sOam_WallBig = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 2};
static const struct OamData sOam_WallSmall = {.shape = SPRITE_SHAPE(32x64), .size = SPRITE_SIZE(32x64), .priority = 2};

static void SpriteCB_WallScreen(struct Sprite *sprite)
{
}

// data[0]: 0 only static, 1 he appears, 2 he goes; data[1]: frames
static void Task_WallScreen(u8 taskId)
{
    static const u8 sNoise[] = {1, 2, 3, 4, 10, 2};
    s16 *data = gTasks[taskId].data;
    u32 slot = IndexOfSpritePaletteTag(TAG_WALL_SCREEN), t = ++data[1];
    u16 *pal, *pal2;

    if (slot == 0xFF)
    {
        DestroyTask(taskId);
        return;
    }
    if (t %% 3 != 0)
        return;
    pal = &gPlttBufferFaded[OBJ_PLTT_ID(slot)];
    pal2 = &gPlttBufferUnfaded[OBJ_PLTT_ID(slot)];
    for (u32 i = 0; i < ARRAY_COUNT(sNoise); i++)
        pal[sNoise[i]] = pal2[sNoise[i]] = sWallScreen_Pal[sNoise[(i + t / 3) %% 5]];
    for (u32 i = 5; i < 10; i++)
    {
        bool32 there = data[0] == 1 ? (t >= 60 || Random() %% 60 < t) && Random() %% 90 != 0 : data[0] == 2 && Random() %% 50 > t;

        pal[i] = pal2[i] = there ? sWallScreen_Pal[i] : sWallScreen_Pal[sNoise[(t / 3 + i) %% 5]];
    }
}

// special: VAR_0x8004 = 0 static on the window, 1 the man appears, 2 he goes, 3 the window is a window again
void SetWallScreen(void)
{
    u32 mode = gSpecialVar_0x8004, palette, i;
    s32 x, y;

    if (mode == 0)
    {
        if (!LoadGfx(sWallScreen_Gfx, sizeof(sWallScreen_Gfx), TAG_WALL_SCREEN) || (palette = LoadPal(sWallScreen_Pal, TAG_WALL_SCREEN)) == 0xFF)
            return;
        GetMapSpot(136, 10, &x, &y, 0);
        for (i = 0; i < 3; i++)
        {
            struct Sprite *sprite = CreateAmbientSprite(i == 2 ? &sOam_WallSmall : &sOam_WallBig, TAG_WALL_SCREEN, palette, SpriteCB_WallScreen, x + (i == 2 ? 144 : 32 + i * 64), y + 32, 220);

            if (sprite != NULL)
                sprite->oam.tileNum += i * 64;
        }
        i = CreateTask(Task_WallScreen, 82);
        return;
    }
    i = FindTaskIdByFunc(Task_WallScreen);
    if (mode < 3)
    {
        if (i != TASK_NONE)
        {
            gTasks[i].data[0] = mode;
            gTasks[i].data[1] = 0;
        }
        return;
    }
    if (i != TASK_NONE)
        DestroyTask(i);
    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_WallScreen)
            DestroySprite(&gSprites[i]);
    FreeSpriteTilesByTag(TAG_WALL_SCREEN);
    FreeSpritePaletteByTag(TAG_WALL_SCREEN);
}

static void UpdateSummitland(void)
{
    sAmbientClockLong++;
    if (gMapHeader.mapLayoutId == LAYOUT_SUMMIT_ROAD)
        UpdateRollingStones();
    else
    {
        UpdateBell();
        UpdateLeaves();
    }
}

static void UpdateHighlands(void)
{'''%(BX,BY,BX,BY),1)
    a='    if (InFrostland())\n        UpdateFrostland();\n';assert a in s
    s=s.replace(a,a+'    else if (InSummitland())\n        UpdateSummitland();\n').replace('#include "windward.h"\n','#include "summit.h"\n#include "windward.h"\n',1);s=s if '#include "task.h"' in s else s.replace('#include "sprite.h"\n','#include "sprite.h"\n#include "task.h"\n',1);assert '"task.h"' in s;wr('src/multiverse_ambient.c',s)
f='data/specials.inc';s=rd(f)
if 'StartBellGame' not in s:i=s.rindex('\tdef_special ');j=s.index('\n',i)+1;wr(f,s[:j]+'\tdef_special StartBellGame\n\tdef_special SetWallScreen\n'+s[j:])
P0=[tuple(int(v) for v in l.split()) for l in rd('graphics/field_effects/pics/ambient/leaf.pal').replace('\r','').split('\n')[3:19]]
def pink(c):l=(c[0]*.3+c[1]*.59+c[2]*.11);k=min(1,l/170);return tuple(int(a+(b-a)*k)//8*8 for a,b in zip((168,72,112),(255,224,232)))
jasc('graphics/field_effects/pics/ambient/petal.pal',[P0[0]]+[pink(c) for c in P0[1:]])
# ---- the man on the screen
import stranger;stranger.save(R);stranger.save_wall(R)
ed('include/constants/mugshots.h',('#define MUGSHOT_COUNT               8','#define MUGSHOT_STRANGER            8 // the man with the hat, from the dream\n#define MUGSHOT_COUNT               9'))
ed('src/mugshot.c',('static const u16 sMystery_Pal[]','static const u32 sStranger_Neutral[] = INCGFX_U32("graphics/mugshots/stranger.png", ".4bpp");\nstatic const u32 sStranger_Glitch[] = INCGFX_U32("graphics/mugshots/stranger_glitch.png", ".4bpp");\nstatic const u16 sStranger_Pal[] = INCGFX_U16("graphics/mugshots/stranger.pal", ".gbapal");\nstatic const u16 sMystery_Pal[]'),
 ('        .palette = sMystery_Pal,\n    },\n','        .palette = sMystery_Pal,\n    },\n    [MUGSHOT_STRANGER] =\n    {\n        .images = {[MUGSHOT_NEUTRAL] = sStranger_Neutral, [MUGSHOT_SURPRISED] = sStranger_Glitch},\n        .palette = sStranger_Pal,\n    },\n'),
 ('    if (sprite->sWho == MUGSHOT_MYSTERY)\n','    if (sprite->sWho == MUGSHOT_MYSTERY || sprite->sWho == MUGSHOT_STRANGER)\n'))
# ---- battle background
s=rd('src/data/battle_environment.h');m=re.search(r'    \[BATTLE_ENVIRONMENT_HIGHLANDS\] =.*?\n    \},\n',s,re.S)[0]
if 'ENVIRONMENT_SUMMIT]' not in s:
    t=m.replace('ENVIRONMENT_HIGHLANDS]','ENVIRONMENT_SUMMIT]').replace('(Highlands)','(Summit)').replace('Palette_Highlands','Palette_Summit').replace('_("Highlands")','_("Summit")').replace('MOVE_AIR_SLASH','MOVE_DRAGON_PULSE').replace('TYPE_FLYING','TYPE_DRAGON');wr('src/data/battle_environment.h',s.replace(m,m+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=rd(f);b='\n'.join(l for l in s.split('\n') if '_Highlands[' in l);assert b in s,f;wr(f,s.replace(b,b+'\n'+b.replace('_Highlands[','_Summit[').replace('/highlands/','/summit/')))
ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_HIGHLANDS,\n','    BATTLE_ENVIRONMENT_HIGHLANDS,\n    BATTLE_ENVIRONMENT_SUMMIT,\n'))
ed('src/battle_setup.c',('    if (InHighlands())\n','    if (InSummitland())\n        return BATTLE_ENVIRONMENT_SUMMIT;\n    if (InHighlands())\n'),('#include "windward.h"\n','#include "summit.h"\n#include "windward.h"\n'))
# ---- vars and flags
s=rd('include/constants/vars.h')
s=s.replace('5 saw the ring under the ice\n','5 saw the ring under the ice, 6 in front of the window at HQ, 7 saw the man on it\n')
s=re.sub(r'#define VAR_ROUTE129_STATE( +)(0x\w+).*',r'#define VAR_CROWN_STATE                                  \2 // Chapter 8: 0 not yet, 1 fought the friend before the gate of Crownreach, 2 rang the bell',s);assert 'VAR_CROWN_STATE' in s;wr('include/constants/vars.h',s)
free=open('/home/claude/w/free_flags.txt').read().split()[10:]
names=['MISSION_CROWN_ACTIVE','MISSION_CROWN_DONE','SUMMIT_TUMBLED','ITEM_SUMMIT_1','ITEM_SUMMIT_2','CROWN_BELL','CROWN_MONK']
s=rd('include/constants/flags.h')
if 'FLAG_SUMMIT_TUMBLED' not in s:i=s.rindex('#endif');wr('include/constants/flags.h',s[:i]+'// Summit Road and Crownreach\n'+''.join(f'#define FLAG_{k:<24}{v}\n' for k,v in zip(names,free))+'\n'+s[i:])
# ---- rooms of the old game that are needed again
old=json.loads(subprocess.run(['git','-C',R,'show','before-room-3:data/layouts/layouts.json'],capture_output=True,text=True).stdout)['layouts'];old={l['id']:l for l in old if l.get('id')}
ROOMS=dict(HA='LAYOUT_SOOTOPOLIS_CITY_HOUSE2',HB='LAYOUT_PACIFIDLOG_TOWN_HOUSE2',PAGODA='LAYOUT_MOSSDEEP_CITY_STEVENS_HOUSE')
j=json.loads(rd('data/layouts/layouts.json'))
for k,l in enumerate(j['layouts']):
    if l.get('id') in ROOMS.values():j['layouts'][k]=old[l['id']]
wr('data/layouts/layouts.json',json.dumps(j,indent=2))
OUT=dict(HA=[(3,6),(4,6)],HB=[(4,8),(5,8)],PAGODA=[(3,7),(4,7)])
def grid(k):l=old[ROOMS[k]];return np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width'])
