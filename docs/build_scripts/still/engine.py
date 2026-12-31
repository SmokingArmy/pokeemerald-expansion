"""Stillworld, engine side: searchlights over the yard, the machine that drinks the light"""
import sys,json,re,os,pickle,subprocess;sys.path[:0]=['/home/claude/w/still','/home/claude/w/tunnel','/home/claude/w']
import numpy as np,picmap
from PIL import Image
from coast_helpers import *
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
def need(s,a,b,n=1):assert a in s,a;return s if b in s else s.replace(a,b,n)
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
def pic(a,pal,n):
    P=(list(pal)+[(0,0,0)]*16)[:16];i=Image.fromarray(np.asarray(a).astype(np.uint8),'P');i.putpalette([v for c in P for v in c]);D='graphics/field_effects/pics/ambient/';i.save(R+D+n+'.png',bits=4)
    open(R+D+n+'.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in P))
Z=pickle.load(open('/home/claude/w/still/still.pkl','rb'));low=lambda x,y:int(Z['g'][y,x])&0x3FF
picmap.write(Z,'Stillworld','stillworld','LAYOUT_STILLWORLD','InitTilesetAnim_Stillworld')
s=rd('src/data/valley_border.h');s=re.sub(r'static const u16 sValleyBorder_Stillworld\[.*\n','',s);wr('src/data/valley_border.h',s+'static const u16 sValleyBorder_Stillworld[32] = {%s};\n'%', '.join('0x%X'%v for v in Z['SK']))
s=rd('src/tileset_anims.c')
if 'Stillworld' not in s:
    s=s.replace('extern const u32 gTilesetTiles_Aerie[];\n','extern const u32 gTilesetTiles_Aerie[];\nextern const u32 gTilesetTiles_Stillworld[];\n').replace('// end of the valley\n','''
static void TilesetAnim_Stillworld(u16 timer)
{
    AnimateValley(gTilesetTiles_Stillworld);
}

void InitTilesetAnim_Stillworld(void)
{
    InitTilesetAnim_MirrorPlain();
    sPrimaryTilesetAnimCallback = TilesetAnim_Stillworld;
}
// end of the valley
''');wr('src/tileset_anims.c',s)
ed('include/tileset_anims.h',('void InitTilesetAnim_Aerie(void);','void InitTilesetAnim_Aerie(void);\nvoid InitTilesetAnim_Stillworld(void);'))
s=rd('src/windward.c')
if 'STILLWORLD' not in s:
    s=need(s,' || InSummitland();',' || InSummitland() || gMapHeader.mapLayoutId == LAYOUT_STILLWORLD;');s=need(s,'    else if (gMapHeader.mapLayoutId == LAYOUT_CROWNREACH)\n','    else if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)\n        border = sValleyBorder_Stillworld;\n    else if (gMapHeader.mapLayoutId == LAYOUT_CROWNREACH)\n');wr('src/windward.c',s)
ed('src/overworld.c',('    case MAPSEC_CORRUPTED_WORLD:\n    case MAPSEC_NEON_CITY:\n','    case MAPSEC_CORRUPTED_WORLD:\n    case MAPSEC_STILLWORLD:\n    case MAPSEC_NEON_CITY:\n'))
# ---- pictures
Y,X=np.mgrid[0:64,0:64];r=np.hypot(X-31.5,Y-31.5);a=np.zeros((64,64),int);a[r<30.5]=3;a[r<28.5]=1;a[r<27]=2;a[(r<27)&(r>20)&((X+Y)%2==0)]=1;a[(r<27)&(np.abs(X-31.5)<.6)&(r>21)]=3;a[(r<27)&(np.abs(Y-31.5)<.6)&(r>21)]=3
pic(a,[(0,255,0)]+[C(c) for c in('f8f8d8','e8e0a8','f8f8f8')],'searchlight')
a=np.zeros((16,16),int);Y,X=np.mgrid[0:16,0:16];r=np.hypot((X-7.5)/7.4,(Y-7)/4.4);a[r<1]=4;a[r<.82]=3;a[(r<.82)&(Y<6)]=2;a[(np.hypot(X-7.5,(Y-8.5))<2.6)]=4;a[(np.hypot(X-7.5,(Y-8.5))<1.8)]=5;a[7:9,7]=6;a[1:3,2:5]=2;a[1:3,11:14]=2;a[3,3]=4;a[3,12]=4;a[12:14,5]=4;a[12:14,10]=4
DP=[(0,255,0)]+[C(c) for c in('f8f8f8','a0a8b8','586078','202438','f048b0','ffd0f0')];pic(a,DP,'drone')
a=np.zeros((32*4,32),int)
for f in range(4):
    Y,X=np.mgrid[0:32,0:32];r=np.hypot(X-15.5,Y-15.5);t=np.degrees(np.arctan2(Y-15.5,X-15.5))+f*22;o=a[f*32:f*32+32];R_=11+np.sin(np.radians(t*5))*(2+f%2)+(f%2);o[r<R_]=3;o[r<R_-2.5]=2;o[r<5.5+(f%2)]=1;q=(r>R_)&(r<15)&(t%60<7);o[q]=4
CP=[(0,255,0)]+[C(c) for c in('f8fff8','a0f8e8','40d0d0','187888','d8ffff')];pic(a,CP,'collector_core')
a=np.zeros((8,16),int);Y,X=np.mgrid[0:8,0:8];r=np.abs(X-3.5)+np.abs(Y-3.5);a[:,:8][r<4]=3;a[:,:8][r<2.4]=2;a[:,:8][r<1.2]=1;a[:,8:][r<2.6]=3;a[:,8:][r<1.2]=2;pic(a,CP,'light_mote')
LIG=((33,43.9,11,512,0,18),(31.5,37.4,12.5,560,90,8),(31,31.9,12.5,600,200,14))
s=rd('src/multiverse_ambient.c')
if 'UpdateStillworld' not in s:
    s=need(s,'static void UpdateHighlands(void)\n{','''// ---- Stillworld: searchlights over the yard, and a machine that drinks the light

#define TAG_SEARCHLIGHT 0x5354
#define TAG_DRONE       0x5355
#define TAG_CORE        0x5356 // tiles and the palette of everything that glows here
#define TAG_MOTE        0x5357
#define TAG_LIGHT_PAL   (TAG_SEARCHLIGHT | BLEND_IMMUNE_FLAG)

static const u32 sSearchlight_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/searchlight.png", ".4bpp");
static const u16 sSearchlight_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/searchlight.pal", ".gbapal");
static const u32 sDrone_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/drone.png", ".4bpp");
static const u16 sDrone_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/drone.pal", ".gbapal");
static const u32 sCore_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/collector_core.png", ".4bpp");
static const u16 sCore_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/collector_core.pal", ".gbapal");
static const u32 sMote_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/light_mote.png", ".4bpp", "-mwidth 1 -mheight 1");

#include "data/stillworld.h"

#define COLLECTOR_X 488
#define COLLECTOR_Y 312

extern const u8 Still_EventScript_Seen[];
static EWRAM_DATA u32 sStillClock = 0;

// Where on the map is searchlight i now?
static void GetSearchlight(u32 i, s32 *x, s32 *y)
{
    u32 t = VarGet(VAR_STILL_SEEN) >= 3 ? sStillClock / 2 : sStillClock; // half of the power is gone
    u32 angle = (t * 256 / sSearchlights[i].period + sSearchlights[i].phase) & 0xFF;

    *x = sSearchlights[i].x + Sin(angle, sSearchlights[i].width);
    *y = sSearchlights[i].y + Sin((angle * 3) & 0xFF, sSearchlights[i].bob);
}

static void SpriteCB_Searchlight(struct Sprite *sprite)
{
    s32 x, y;

    GetSearchlight(sprite->data[0], &x, &y);
    if (FlagGet(FLAG_STILL_POWER) || !GetMapSpot(x, y, &x, &y, 60))
    {
        DestroySprite(sprite);
        return;
    }
    sprite->x = x - gSpriteCoordOffsetX;
    sprite->y = y - gSpriteCoordOffsetY - (sprite->data[1] ? 46 + ((sStillClock / 16) & 1) : 0);
}

static void SpriteCB_Core(struct Sprite *sprite)
{
    sprite->oam.tileNum = sprite->sBase + (sAmbientClock / 6) % 4 * 16;
    if (ScreenX(sprite) < -60 || ScreenX(sprite) > DISPLAY_WIDTH + 60 || ScreenY(sprite) < -60 || ScreenY(sprite) > DISPLAY_HEIGHT + 60)
        DestroySprite(sprite);
}

// Runs round the ring. data[0]: angle
static void SpriteCB_RingLight(struct Sprite *sprite)
{
    sprite->data[0] += 1 + (sAmbientClock & 1);
    sprite->x2 = Cos(sprite->data[0] & 0xFF, 41);
    sprite->y2 = Sin(sprite->data[0] & 0xFF, 41);
    if (ScreenX(sprite) < -100 || ScreenX(sprite) > DISPLAY_WIDTH + 100 || ScreenY(sprite) < -100 || ScreenY(sprite) > DISPLAY_HEIGHT + 100)
        DestroySprite(sprite);
}

// From a crystal into the machine, slowly at first. data[0]: frames, data[1], data[2]: where it began, seen from the machine
static void SpriteCB_Mote(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0], left = 256 * 256 - t * t * 2;

    if (left <= 0)
    {
        DestroySprite(sprite);
        return;
    }
    left /= 256;
    sprite->x2 = sprite->data[1] * left / 256;
    sprite->y2 = sprite->data[2] * left / 256 + Sin((t * 3) & 0xFF, 4) * left / 256;
    sprite->oam.tileNum = sprite->sBase + ((t / 5) & 1);
    sprite->invisible = ArePlayerFieldControlsLocked() && ScreenY(sprite) > 104;
}

static void UpdateStillworld(void)
{
    static const struct OamData sOamLight = {.objMode = ST_OAM_OBJ_BLEND, .shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 2};
    static const struct OamData sOam16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
    static const struct OamData sOam32 = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 1};
    static const struct OamData sOam8 = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};
    struct Sprite *player = &gSprites[gPlayerAvatar.spriteId], *sprite;
    bool32 locked = ArePlayerFieldControlsLocked();
    u32 i, k, palette, palette2;
    s32 x, y;

    if (!locked)
        sStillClock++;
    if (!FlagGet(FLAG_STILL_POWER))
    {
        for (i = 0; i < ARRAY_COUNT(sSearchlights); i++)
        {
            bool32 shown = FALSE;

            GetSearchlight(i, &x, &y);
            if (!GetMapSpot(x, y, &x, &y, 40))
                continue;
            if (!locked)
            {
                s32 dx = x - (player->x + player->x2 + gSpriteCoordOffsetX), dy = y - (player->y + player->y2 + gSpriteCoordOffsetY + 2);

                if (dx * dx + dy * dy < 22 * 22)
                {
                    ScriptContext_SetupScript(Still_EventScript_Seen);
                    return;
                }
            }
            for (k = 0; k < MAX_SPRITES; k++)
                shown |= gSprites[k].inUse && gSprites[k].callback == SpriteCB_Searchlight && gSprites[k].data[0] == i;
            if (shown || !HasRoom(3, 0) || !LoadGfx(sSearchlight_Gfx, sizeof(sSearchlight_Gfx), TAG_SEARCHLIGHT) || !LoadGfx(sDrone_Gfx, sizeof(sDrone_Gfx), TAG_DRONE))
                continue;
            palette = LoadPal(sSearchlight_Pal, TAG_LIGHT_PAL);
            palette2 = LoadPal(sDrone_Pal, TAG_DRONE);
            if (palette == 0xFF || palette2 == 0xFF)
                continue;
            sprite = CreateAmbientSprite(&sOamLight, TAG_SEARCHLIGHT, palette, SpriteCB_Searchlight, x, y, 200);
            if (sprite != NULL)
                sprite->data[0] = i;
            sprite = CreateAmbientSprite(&sOam16, TAG_DRONE, palette2, SpriteCB_Searchlight, x, y - 46, 1);
            if (sprite != NULL)
            {
                sprite->data[0] = i;
                sprite->data[1] = TRUE;
            }
        }
    }
    if (sAmbientClock % 8 != 5 || !GetMapSpot(COLLECTOR_X, COLLECTOR_Y, &x, &y, 50) || !LoadGfx(sCore_Gfx, sizeof(sCore_Gfx), TAG_CORE) || !LoadGfx(sMote_Gfx, sizeof(sMote_Gfx), TAG_MOTE))
        return;
    palette = LoadPal(sCore_Pal, TAG_CORE);
    if (palette == 0xFF || !HasRoom(8, 0))
        return;
    if (CountSprites(SpriteCB_Core) == 0)
        CreateAmbientSprite(&sOam32, TAG_CORE, palette, SpriteCB_Core, x, y, 3);
    if (CountSprites(SpriteCB_RingLight) == 0)
    {
        for (i = 0; i < 6; i++)
        {
            sprite = CreateAmbientSprite(&sOam8, TAG_MOTE, palette, SpriteCB_RingLight, x, y, 2);
            if (sprite != NULL)
                sprite->data[0] = i * 43;
        }
    }
    if (sAmbientClock % 16 == 5 && CountSprites(SpriteCB_Mote) < 9)
    {
        i = Random() % ARRAY_COUNT(sCrystals);
        sprite = CreateAmbientSprite(&sOam8, TAG_MOTE, palette, SpriteCB_Mote, x, y, 4);
        if (sprite != NULL)
        {
            sprite->data[1] = sCrystals[i][0] - COLLECTOR_X;
            sprite->data[2] = sCrystals[i][1] - COLLECTOR_Y;
            sprite->x2 = sprite->data[1];
            sprite->y2 = sprite->data[2];
        }
    }
}

static void UpdateHighlands(void)
{''')
    s=need(s,'    else if (InSummitland())\n        UpdateSummitland();\n','    else if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)\n        UpdateStillworld();\n    else if (InSummitland())\n        UpdateSummitland();\n');s=need(s,'    case MAPSEC_THALASSA:\n        if (gMapHeader.mapLayoutId == LAYOUT_THALASSA)\n','    case MAPSEC_STILLWORLD: // nothing flies here any more\n        return;\n    case MAPSEC_THALASSA:\n        if (gMapHeader.mapLayoutId == LAYOUT_THALASSA)\n')
    wr('src/multiverse_ambient.c',s)
cr=[c for c in Z['CRY'] if c[1]<29*16]
wr('src/data/stillworld.h','// Written by docs/build_scripts/still: the searchlights (in pixels of the map) and the crystals round the machine\nstatic const struct { u16 x, y, width, period; u8 phase, bob; } sSearchlights[] =\n{\n'+''.join('    {%d, %d, %d, %d, %d, %d},\n'%(x*16,y*16,w*16,p,f,v) for x,y,w,p,f,v in LIG)+'};\n\nstatic const u16 sCrystals[][2] = {'+', '.join('{%d, %d}'%tuple(c) for c in cr)+'};\n')
# ---- battle background
s=rd('src/data/battle_environment.h');m=re.search(r'    \[BATTLE_ENVIRONMENT_SUMMIT\] =.*?\n    \},\n',s,re.S)[0]
if 'ENVIRONMENT_STILLWORLD]' not in s:
    t=m.replace('ENVIRONMENT_SUMMIT]','ENVIRONMENT_STILLWORLD]').replace('(Summit)','(Stillworld)').replace('Palette_Summit','Palette_Stillworld').replace('_("Summit")','_("Stillworld")').replace('MOVE_DRAGON_PULSE','MOVE_POWER_GEM').replace('TYPE_DRAGON','TYPE_ROCK');wr('src/data/battle_environment.h',s.replace(m,m+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=rd(f);b='\n'.join(l for l in s.split('\n') if '_Summit[' in l);assert b in s,f;wr(f,s.replace(b,b+'\n'+b.replace('_Summit[','_Stillworld[').replace('/summit/','/stillworld/')))
ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_SUMMIT,\n','    BATTLE_ENVIRONMENT_SUMMIT,\n    BATTLE_ENVIRONMENT_STILLWORLD,\n'))
ed('src/battle_setup.c',('    if (InSummitland())\n','    if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)\n        return BATTLE_ENVIRONMENT_STILLWORLD;\n    if (InSummitland())\n'))
# ---- vars and flags
s=rd('include/constants/vars.h');s=s.replace('7 found the gate shut\n','7 found the gate shut, 8 has the key, 9 came to Stillworld, 10 stood in front of the round door\n');s=re.sub(r'#define VAR_ROUTE127_STATE( +)(0x\w+).*',r'#define VAR_STILL_SEEN                                   \2 // how often a searchlight of Stillworld has caught the player',s);assert 'VAR_STILL_SEEN' in s and '10 stood' in s;wr('include/constants/vars.h',s)
free=open('/home/claude/w/free_flags.txt').read().split()[26:]
s=rd('include/constants/flags.h')
if 'FLAG_STILL_POWER' not in s:i=s.rindex('#endif');wr('include/constants/flags.h',s[:i]+'// Stillworld\n'+''.join(f'#define FLAG_{k:<24}{v}\n' for k,v in zip(('STILL_POWER','ITEM_STILL_1','ITEM_STILL_2','ITEM_STILL_3','STILL_FRIEND'),free))+'\n'+s[i:])
# ---- rooms of the old game that are needed again
old=json.loads(subprocess.run(['git','-C',R,'show','before-room-3:data/layouts/layouts.json'],capture_output=True,text=True).stdout)['layouts'];old={l['id']:l for l in old if l.get('id')}
ROOMS=dict(OFFICE='LAYOUT_ABANDONED_SHIP_CAPTAINS_OFFICE',HUT='LAYOUT_ABANDONED_SHIP_ROOM_B1F');OUT=dict(OFFICE=[(7,6),(8,6)],HUT=[(4,7),(5,7)])
j=json.loads(rd('data/layouts/layouts.json'))
for k,l in enumerate(j['layouts']):
    if l.get('id') in ROOMS.values():j['layouts'][k]=old[l['id']]
wr('data/layouts/layouts.json',json.dumps(j,indent=2))
def grid(k):l=old[ROOMS[k]];return np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width'])
