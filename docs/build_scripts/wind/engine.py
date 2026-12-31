"""Windward Highlands and Aerie Town, engine side: the valley below, gusts, rotors, kites"""
import sys,re,os,json,pickle;sys.path[:0]=['/home/claude/w/wind','/home/claude/w/tunnel','/home/claude/w']
import numpy as np,picmap
from PIL import Image
from coast_helpers import *
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
def jasc(p,c):open(R+p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in t) for t in (list(c)+[(0,0,0)]*16)[:16]))
def pic(a,pal,p):i=Image.fromarray(np.asarray(a).astype(np.uint8),'P');i.putpalette([int(v) for c in (list(pal)+[(0,0,0)]*16)[:16] for v in c]);i.save(R+p,bits=4)
ZR,ZT=(pickle.load(open(f'/home/claude/w/wind/{n}.pkl','rb')) for n in('route','town'))
picmap.write(ZR,'Windward','windward','LAYOUT_WINDWARD','InitTilesetAnim_Windward');picmap.write(ZT,'Aerie','aerie','LAYOUT_AERIE','InitTilesetAnim_Aerie')
arr=lambda n,z:'static const u16 sValleyBorder_%s[32] = {%s};\n'%(n,', '.join('0x%X'%v for v in z['SK']))
wr('src/data/valley_border.h','// Written by docs/build_scripts/wind: the valley far below, 8x4 blocks that fit themselves\n'+arr('Windward',ZR)+arr('Aerie',ZT))
s=rd('src/tileset_anims.c');s=re.sub(r'// The valley: .*?// end of the valley\n\n','',s,flags=re.S)
wr('src/tileset_anims.c',s.replace('void InitTilesetAnim_General(void)\n','''// The valley: it lies far below the highlands, so it passes by at half the speed of the ground
extern const u32 gTilesetTiles_Windward[];
extern const u32 gTilesetTiles_Aerie[];

static void AnimateValley(const u32 *tiles)
{
    u32 x = ((s16)gTotalCameraPixelOffsetX >> 1) & (SKY_WIDTH * 8 - 1);
    u32 y = ((s16)gTotalCameraPixelOffsetY >> 1) & (SKY_HEIGHT * 8 - 1);
    u32 seen = 1 + x + y * 256;

    if (seen == sMirrorSeen)
        return;
    sMirrorSeen = seen;
    ShiftMirror(tiles + SKY_FIRST_TILE * 8, sSkyTiles, x, y);
    AppendTilesetAnimToBuffer((const u16 *)sSkyTiles, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(SKY_FIRST_TILE)), sizeof(sSkyTiles));
}

static void TilesetAnim_Windward(u16 timer)
{
    AnimateValley(gTilesetTiles_Windward);
}

static void TilesetAnim_Aerie(u16 timer)
{
    AnimateValley(gTilesetTiles_Aerie);
}

void InitTilesetAnim_Windward(void)
{
    InitTilesetAnim_MirrorPlain();
    sPrimaryTilesetAnimCallback = TilesetAnim_Windward;
}

void InitTilesetAnim_Aerie(void)
{
    InitTilesetAnim_MirrorPlain();
    sPrimaryTilesetAnimCallback = TilesetAnim_Aerie;
}
// end of the valley

void InitTilesetAnim_General(void)
''',1))
ed('include/tileset_anims.h',('void InitTilesetAnim_MirrorStation(void);','void InitTilesetAnim_MirrorStation(void);\nvoid InitTilesetAnim_Windward(void);\nvoid InitTilesetAnim_Aerie(void);'))
# ---- vars and flags
s=rd('include/constants/vars.h');s=re.sub(r'#define VAR_ROUTE132_STATE( +)(0x\w+).*',r'#define VAR_WIND_STATE                                   \2 // Chapter 7: 0 not yet, 1 the friend has called, 2 the turbines run, 3 been to Aerie Town, 4 met the friend at the harp',s);assert 'VAR_WIND_STATE' in s;wr('include/constants/vars.h',s)
FL=dict(CALL_WIND='124_CARBOS',MISSION_WIND_ACTIVE='124_GREEN_SHARD',MISSION_WIND_DONE='124_PEARL',TURBINE_1='124_BIG_PEARL',TURBINE_2='126_BLUE_SHARD',TURBINE_3='124_HEART_SCALE_1',ITEM_WIND_1='126_HEART_SCALE',ITEM_WIND_2='126_ULTRA_BALL',ITEM_WIND_3='126_STARDUST',AERIE_KITE='126_PEARL',ITEM_WIND_4='126_YELLOW_SHARD')
s=rd('include/constants/flags.h')
if 'FLAG_TURBINE_1' not in s:
    i=s.rindex('#endif');wr('include/constants/flags.h',s[:i]+'// Chapter 7, in the slots of things that lie on the ground of a sea nobody can dive into\n'+''.join(f'#define FLAG_{k:<24}FLAG_HIDDEN_ITEM_UNDERWATER_{v}\n' for k,v in FL.items())+'\n'+s[i:])
# ---- pictures: one blade, a streak of wind, kites
BP=[(0,255,0)]+[C(c) for c in('f8f8f8','e0e4f0','b0b8d0','8088a8','505878','e06050','f0c850','5890d8','a03838','f0f8f8')]
a=np.zeros((64,64),int)
for x in range(1,63):
    w=2.0+(3.2*(1-abs(x-14)/16) if x<30 else 1.6*(62-x)/32)
    for y in range(64):
        d=y-31.5
        if abs(d)<w:a[y,x]=1 if d<-w*.2 else 2 if d<w*.45 else 3
        elif abs(d)<w+1:a[y,x]=5
a[29:35,54:58]=np.where(a[29:35,54:58]>0,6,0);a[:,0:1]=0
pic(a,BP,'graphics/field_effects/pics/ambient/turbine_blade.png')
h=np.zeros((16,16),int);Y,X=np.mgrid[0:16,0:16];r=np.hypot(X-7.5,Y-7.5);h[r<5.6]=5;h[r<4.7]=2;h[(r<4.7)&(X+Y<14)]=1;h[(r<4.7)&(X+Y>18)]=3;h[r<1.6]=4;pic(h,BP,'graphics/field_effects/pics/ambient/turbine_hub.png')
w=np.zeros((8,32),int)
for x in range(32):
    y=3+int(1.5*np.sin(x*.28));
    if 2<x<30:w[y,x]=1 if x>9 else 2
    if 12<x<26:w[y+2 if y<5 else y,x]=max(w[y,x],2)
pic(w,BP,'graphics/field_effects/pics/ambient/wind_streak.png')
k=np.zeros((32,96),int)
for n,(c1,c2) in enumerate(((6,7),(8,1),(7,6))):
    o=k[:,n*32:n*32+32];Y,X=np.mgrid[0:32,0:32];u,v=X-15.5,Y-9.5;d=np.abs(u)/7+np.abs(v)/9;o[d<1]=c1;o[(d<1)&((u<0)!=(v<0))]=c2;o[(d<1)&(np.abs(u)<.8)]=5;o[(d<1)&(np.abs(v)<.8)]=5;o[(d<1)&(d>.86)]=5
    for i,y in enumerate(range(19,32)):x=int(15+2.6*np.sin(i*.8));o[y,x]=5;(o.__setitem__((slice(y,y+1),slice(x-1,x+3)),c1) if i%4==2 else None)
pic(k,BP,'graphics/field_effects/pics/ambient/kites.png');jasc('graphics/field_effects/pics/ambient/turbine.pal',BP)
HUB=ZR['HUB'];print('hubs',HUB);REAL={0:'TURBINE_1',1:'TURBINE_2',2:'TURBINE_3'}
wr('include/windward.h','''#ifndef GUARD_WINDWARD_H
#define GUARD_WINDWARD_H

bool32 InHighlands(void);
u16 GetValleyBorderBlock(s32 x, s32 y);
void ScriptIsGusting(void);

#endif // GUARD_WINDWARD_H
''')
s=rd('src/multiverse_ambient.c')
if 'the highlands' not in s:
    s=s.replace('void UpdateMapAmbience(void)\n{','''// ---------------------------------------------------------------- the highlands

#define TAG_BLADE  0x5346
#define TAG_HUB    0x5347
#define TAG_STREAK 0x5348
#define TAG_KITE   0x5349

#define CALM_TIME 380
#define GUST_TIME 170
#define SHOVE_TIME 34 // frames between two steps you did not want to take
#define BLADE_REACH 30 // from the hub to the middle of a blade

static const u32 sBlade_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/turbine_blade.png", ".4bpp", "-mwidth 8 -mheight 8");
static const u32 sHub_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/turbine_hub.png", ".4bpp", "-mwidth 2 -mheight 2");
static const u32 sStreak_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/wind_streak.png", ".4bpp", "-mwidth 4 -mheight 1");
static const u32 sKite_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/kites.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sTurbine_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/turbine.pal", ".gbapal");
static const struct OamData sOam_Blade = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
static const struct OamData sOam_Hub = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
static const struct OamData sOam_Streak = {.shape = SPRITE_SHAPE(32x8), .size = SPRITE_SIZE(32x8), .priority = 1};
static const struct OamData sOam_Kite = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};

// Middle of the rotor, in pixels from the corner of the map. A flag: it stands still until somebody releases the brake
static const struct {s16 x, y; u16 flag;} sTurbines[] =
{
'''+''.join(f'    {{{x}, {y}, {"FLAG_"+REAL[i] if i in REAL else 0}}},\n' for i,(x,y) in enumerate(HUB))+'''};

// Where nothing breaks the wind, in map cells
static const struct {u8 left, top, right, bottom;} sLanes[] =
{
    {42, 34, 58, 41},
    {31, 14, 56, 19},
    {67, 7, 75, 11},
};

static const struct {s16 x, y; u8 look;} sKites[] = {{1012, 268, 0}, {1120, 330, 1}, {464, 330, 2}, {830, 190, 0}};

extern const u8 Windward_EventScript_Shove[];

static EWRAM_DATA u16 sWindClock = 0;
static EWRAM_DATA u16 sShoveClock = 0;
static EWRAM_DATA u16 sRotorAngle = 0; // of 256 * 16
static EWRAM_DATA u8 sRotorMatrix[6] = {0}; // three blades that turn, three that stand

#define IsGusting() (sWindClock >= CALM_TIME)

// callnative: VAR_RESULT
void ScriptIsGusting(void)
{
    gSpecialVar_Result = IsGusting();
}

static bool32 GetMapSpot(s32 x, s32 y, s32 *screenX, s32 *screenY, s32 margin)
{
    s16 originX, originY;

    SetSpritePosToMapCoords(gSaveBlock1Ptr->pos.x, gSaveBlock1Ptr->pos.y, &originX, &originY);
    *screenX = originX + x - (gSaveBlock1Ptr->pos.x - MAP_OFFSET) * 16 + gSpriteCoordOffsetX;
    *screenY = originY + y - (gSaveBlock1Ptr->pos.y - MAP_OFFSET) * 16 + gSpriteCoordOffsetY;
    return *screenX > -margin && *screenX < DISPLAY_WIDTH + margin && *screenY > -margin && *screenY < DISPLAY_HEIGHT + margin;
}

static u32 GetBladeAngle(u32 blade, bool32 turning)
{
    return ((turning ? sRotorAngle / 16 : 20) + blade * 85) & 0xFF;
}

// data[0]: turbine, data[1]: blade, data[2], data[3]: hub
static void SpriteCB_Blade(struct Sprite *sprite)
{
    bool32 turning = sTurbines[sprite->data[0]].flag == 0 || FlagGet(sTurbines[sprite->data[0]].flag);
    u32 angle = GetBladeAngle(sprite->data[1], turning);
    s32 x = ScreenX(sprite), y = ScreenY(sprite);

    sprite->oam.matrixNum = sRotorMatrix[sprite->data[1] + (turning ? 0 : 3)];
    sprite->x2 = gSineTable[angle + 64] * BLADE_REACH / 256;
    sprite->y2 = gSineTable[angle] * BLADE_REACH / 256;
    sprite->invisible = ScreenY(sprite) < -32 || ScreenY(sprite) > DISPLAY_HEIGHT + 32 || ScreenX(sprite) < -32 || ScreenX(sprite) > DISPLAY_WIDTH + 32;
    if (x < -90 || x > DISPLAY_WIDTH + 90 || y < -90 || y > DISPLAY_HEIGHT + 90)
        DestroySprite(sprite);
}

static void SpriteCB_Hub(struct Sprite *sprite)
{
    s32 x = ScreenX(sprite), y = ScreenY(sprite);

    sprite->invisible = y < -8 || y > DISPLAY_HEIGHT + 8;
    if (x < -90 || x > DISPLAY_WIDTH + 90 || y < -90 || y > DISPLAY_HEIGHT + 90)
        DestroySprite(sprite);
}

static bool32 HasRotorMatrices(void)
{
    if (CountSprites(SpriteCB_Hub) != 0)
        return TRUE;
    for (u32 i = 0; i < ARRAY_COUNT(sRotorMatrix); i++)
    {
        u32 matrix = AllocOamMatrix();

        if (matrix == 0xFF)
        {
            while (i-- != 0)
                FreeOamMatrix(sRotorMatrix[i]);
            return FALSE;
        }
        sRotorMatrix[i] = matrix;
    }
    return TRUE;
}

static void UpdateRotors(u32 palette)
{
    bool32 any = CountSprites(SpriteCB_Hub) != 0;

    sRotorAngle = (sRotorAngle + (IsGusting() ? 44 : 15)) % (256 * 16);
    if (sAmbientClock % 4 == 1)
    {
        for (u32 i = 0; i < ARRAY_COUNT(sTurbines); i++)
        {
            s32 x, y;
            struct Sprite *hub;
            bool32 shown = FALSE;

            if (!GetMapSpot(sTurbines[i].x, sTurbines[i].y, &x, &y, 80))
                continue;
            for (u32 k = 0; k < MAX_SPRITES; k++)
                shown |= gSprites[k].inUse && gSprites[k].callback == SpriteCB_Hub && gSprites[k].data[0] == i;
            if (shown || !HasRoom(5, 0) || !LoadGfx(sBlade_Gfx, sizeof(sBlade_Gfx), TAG_BLADE) || !LoadGfx(sHub_Gfx, sizeof(sHub_Gfx), TAG_HUB) || !HasRotorMatrices())
                continue;
            hub = CreateAmbientSprite(&sOam_Hub, TAG_HUB, palette, SpriteCB_Hub, x, y, 2);
            if (hub == NULL)
                continue;
            hub->data[0] = i;
            any = TRUE;
            for (u32 blade = 0; blade < 3; blade++)
            {
                struct Sprite *sprite = CreateAmbientSprite(&sOam_Blade, TAG_BLADE, palette, SpriteCB_Blade, x, y, 3);

                if (sprite == NULL)
                    break;
                sprite->data[0] = i;
                sprite->data[1] = blade;
                sprite->oam.affineMode = ST_OAM_AFFINE_NORMAL;
                SpriteCB_Blade(sprite);
            }
        }
    }
    if (!any)
        return;
    for (u32 i = 0; i < ARRAY_COUNT(sRotorMatrix); i++)
    {
        u32 angle = GetBladeAngle(i % 3, i < 3);
        s32 sin = gSineTable[angle], cos = gSineTable[angle + 64];

        SetOamMatrix(sRotorMatrix[i], cos, sin, -sin, cos);
    }
}

static void SpriteCB_Streak(struct Sprite *sprite)
{
    sprite->x += sprite->data[0];
    sprite->invisible = ScreenY(sprite) > 104 && ArePlayerFieldControlsLocked(); // not across a text box
    sprite->y2 = Sin((sprite->x * 2) & 0xFF, 3);
    if (ScreenX(sprite) > DISPLAY_WIDTH + 24)
        DestroySprite(sprite);
}

static bool32 IsInTheOpen(void)
{
    s32 x = gSaveBlock1Ptr->pos.x, y = gSaveBlock1Ptr->pos.y;

    if (gMapHeader.mapLayoutId != LAYOUT_WINDWARD)
        return FALSE;
    for (u32 i = 0; i < ARRAY_COUNT(sLanes); i++)
    {
        if (x >= sLanes[i].left && x < sLanes[i].right && y >= sLanes[i].top && y < sLanes[i].bottom)
            return TRUE;
    }
    return FALSE;
}

// A gust pushes you one step to the east, unless a rock or a tree stands right behind you
static void TryShovePlayer(void)
{
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    s32 x = player->currentCoords.x, y = player->currentCoords.y;

    if (sShoveClock != 0)
        sShoveClock--;
    if (!IsGusting() || sShoveClock != 0 || ArePlayerFieldControlsLocked() || !IsInTheOpen()
     || !IsPlayerStandingStill() || MapGridGetCollisionAt(x - 1, y) != 0 || GetCollisionAtCoords(player, x + 1, y, DIR_EAST) != COLLISION_NONE)
        return;
    sShoveClock = SHOVE_TIME;
    ScriptContext_SetupScript(Windward_EventScript_Shove);
}

// data[0]: which
static void SpriteCB_Kite(struct Sprite *sprite)
{
    u32 t = sAmbientClockLong + sprite->data[0] * 77;
    s32 x = ScreenX(sprite), y = ScreenY(sprite);

    sprite->x2 = Sin((t / 2) & 0xFF, 14) + (IsGusting() ? 4 : 0);
    sprite->y2 = Cos((t / 3 * 2) & 0xFF, 8);
    sprite->invisible = y < -16 || y > DISPLAY_HEIGHT + 16 || (y > 90 && ArePlayerFieldControlsLocked());
    if (x < -70 || x > DISPLAY_WIDTH + 70 || y < -70 || y > DISPLAY_HEIGHT + 70)
        DestroySprite(sprite);
}

static void UpdateKites(u32 palette)
{
    for (u32 i = 0; i < ARRAY_COUNT(sKites); i++)
    {
        s32 x, y;
        bool32 shown = FALSE;
        struct Sprite *sprite;

        if (!GetMapSpot(sKites[i].x, sKites[i].y, &x, &y, 40))
            continue;
        for (u32 k = 0; k < MAX_SPRITES; k++)
            shown |= gSprites[k].inUse && gSprites[k].callback == SpriteCB_Kite && gSprites[k].data[0] == i;
        if (shown || !HasRoom(2, 0) || !LoadGfx(sKite_Gfx, sizeof(sKite_Gfx), TAG_KITE))
            continue;
        sprite = CreateAmbientSprite(&sOam_Kite, TAG_KITE, palette, SpriteCB_Kite, x, y, 1);
        if (sprite != NULL)
        {
            sprite->data[0] = i;
            sprite->oam.tileNum += sKites[i].look * 16;
        }
    }
}

static void UpdateHighlands(void)
{
    u32 palette = LoadPal(sTurbine_Pal, TAG_BLADE);

    sAmbientClockLong++;
    if (++sWindClock >= CALM_TIME + GUST_TIME)
        sWindClock = 0;
    if (sWindClock == CALM_TIME && !ArePlayerFieldControlsLocked() && gMapHeader.mapLayoutId == LAYOUT_WINDWARD)
        PlaySE(SE_M_GUST);
    if (palette == 0xFF)
        return;
    if (gMapHeader.mapLayoutId == LAYOUT_WINDWARD)
        UpdateRotors(palette);
    else if (sAmbientClock % 8 == 3)
        UpdateKites(palette);
    if (sAmbientClock % (IsGusting() ? 7 : 71) == 3 && CountSprites(SpriteCB_Streak) < 7 && HasRoom(3, 0) && LoadGfx(sStreak_Gfx, sizeof(sStreak_Gfx), TAG_STREAK))
    {
        struct Sprite *sprite = CreateAmbientSprite(&sOam_Streak, TAG_STREAK, palette, SpriteCB_Streak, -20, Random() % DISPLAY_HEIGHT, 1);

        if (sprite != NULL)
            sprite->data[0] = IsGusting() ? 7 + Random() % 3 : 3;
    }
    TryShovePlayer();
}

void UpdateMapAmbience(void)
{''',1)
    s=s.replace('    if (InMirrorWorld())\n        UpdateMirror();\n','    if (InMirrorWorld())\n        UpdateMirror();\n    if (InHighlands())\n        UpdateHighlands();\n',1)
    s=s.replace('#include "mirror_world.h"\n','#include "mirror_world.h"\n#include "field_player_avatar.h"\n#include "field_screen_effect.h"\n#include "script.h"\n#include "windward.h"\n#include "constants/event_object_movement.h"\n',1);wr('src/multiverse_ambient.c',s)
wr('src/windward.c','''#include "global.h"
#include "fieldmap.h"
#include "windward.h"
#include "constants/layouts.h"
#include "data/valley_border.h"

// The highlands east of Meridian: Windward Highlands and Aerie Town. Wind, rotors and kites are in multiverse_ambient.c

bool32 InHighlands(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_WINDWARD || gMapHeader.mapLayoutId == LAYOUT_AERIE;
}

// The valley goes on past the end of the map, and it has to fit
u16 GetValleyBorderBlock(s32 x, s32 y)
{
    const u16 *border = gMapHeader.mapLayoutId == LAYOUT_WINDWARD ? sValleyBorder_Windward : sValleyBorder_Aerie;

    return border[((x - MAP_OFFSET) & 7) + ((y - MAP_OFFSET) & 3) * 8] | MAPGRID_IMPASSABLE | (1 << MAPGRID_ELEVATION_SHIFT);
}
''')
ed('src/fieldmap.c',('    if (InMirrorWorld())\n        return GetMirrorBorderBlock(x, y);\n','    if (InMirrorWorld())\n        return GetMirrorBorderBlock(x, y);\n    if (InHighlands())\n        return GetValleyBorderBlock(x, y);\n'),('#include "mirror_world.h"\n','#include "mirror_world.h"\n#include "windward.h"\n'))
# ---- the battle background
import subprocess;subprocess.run([sys.executable,'/home/claude/w/wind/bgart.py'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
s=rd('src/data/battle_environment.h');m=re.search(r'    \[BATTLE_ENVIRONMENT_MIRROR\] =.*?\n    \},\n',s,re.S)[0]
if 'ENVIRONMENT_HIGHLANDS]' not in s:
    t=m.replace('ENVIRONMENT_MIRROR]','ENVIRONMENT_HIGHLANDS]').replace('(Mirror)','(Highlands)').replace('Palette_Mirror','Palette_Highlands').replace('_("Mirror Plain")','_("Highlands")').replace('TYPE_PSYCHIC','TYPE_FLYING');t=re.sub(r'naturePower = \w+','naturePower = MOVE_AIR_SLASH',t);wr('src/data/battle_environment.h',s.replace(m,m+'\n'+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=rd(f);b='\n'.join(l for l in s.split('\n') if '_Mirror[' in l);assert b in s,f;wr(f,s.replace(b,b+'\n'+b.replace('_Mirror[','_Highlands[').replace('/mirror/','/highlands/')))
ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_MIRROR,\n','    BATTLE_ENVIRONMENT_MIRROR,\n    BATTLE_ENVIRONMENT_HIGHLANDS,\n'))
ed('src/battle_setup.c',('    if (InMirrorWorld())\n        return BATTLE_ENVIRONMENT_MIRROR;\n','    if (InMirrorWorld())\n        return BATTLE_ENVIRONMENT_MIRROR;\n    if (InHighlands())\n        return BATTLE_ENVIRONMENT_HIGHLANDS;\n'),('#include "mirror_world.h"\n','#include "mirror_world.h"\n#include "windward.h"\n'))
