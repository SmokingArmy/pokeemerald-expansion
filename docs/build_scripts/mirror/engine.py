"""The mirror world, engine side: the sky in the water, going too far, the friend who walks along"""
import sys,re,os,json,pickle;sys.path[:0]=['/home/claude/w/mirror','/home/claude/w/tunnel','/home/claude/w']
import numpy as np,picmap
from PIL import Image
from coast_helpers import *
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
def jasc(p,c):open(R+p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in t) for t in (list(c)+[(0,0,0)]*16)[:16]))
def pic(a,pal,p):i=Image.fromarray(np.asarray(a).astype(np.uint8),'P');i.putpalette([int(v) for c in (list(pal)+[(0,0,0)]*16)[:16] for v in c]);i.save(R+p,bits=4)
def save_pic(*a):pic(*a)
ZP,ZS=(pickle.load(open(f'/home/claude/w/mirror/{n}.pkl','rb')) for n in('plain','station'))
picmap.write(ZP,'MirrorPlain','mirror_plain','LAYOUT_MIRROR_PLAIN','InitTilesetAnim_MirrorPlain');picmap.write(ZS,'MirrorStation','mirror_station','LAYOUT_MIRROR_STATION','InitTilesetAnim_MirrorStation')
arr=lambda n,z:'static const u16 sMirrorBorder_%s[32] = {%s};\n'%(n,', '.join('0x%X'%v for v in z['SK']))
wr('src/data/mirror_border.h','// Written by docs/build_scripts/mirror: open water, 8x4 blocks that fit themselves\n'+arr('Plain',ZP)+arr('Station',ZS)+f"#define MIRROR_PALETTE_PLAIN   {ZP['SKYP']}\n#define MIRROR_PALETTE_STATION {ZS['SKYP']}\n")
s=rd('src/tileset_anims.c');s=re.sub(r'// The mirror world: .*?// end of the mirror world\n\n','',s,flags=re.S)
wr('src/tileset_anims.c',s.replace('void InitTilesetAnim_General(void)\n','''// The mirror world: the water shows the sky, and a sky does not come nearer when you walk. So the
// tiles are moved against the camera, one pixel for every pixel it takes. The clouds drift as well.
extern const u32 gTilesetTiles_MirrorPlain[];
extern const u32 gTilesetTiles_MirrorStation[];
static EWRAM_DATA u32 sMirrorSeen = 0;

static void ARM_FUNC NOINLINE ShiftMirror(const u32 *tiles, u32 *dest, u32 shiftX, u32 shiftY)
{
    u32 bits = (shiftX % 8) * 4, skip = shiftX / 8;

    for (u32 y = 0; y < SKY_HEIGHT * 8; y++)
    {
        u32 from = (y + shiftY) % (SKY_HEIGHT * 8);
        const u32 *src = tiles + (from / 8) * SKY_WIDTH * 8 + from % 8;
        u32 *out = dest + (y / 8) * SKY_WIDTH * 8 + y % 8;
        u32 now = src[skip * 8];

        for (u32 x = 1; x <= SKY_WIDTH; x++)
        {
            u32 next = src[((skip + x) % SKY_WIDTH) * 8];

            *out = bits == 0 ? now : (now >> bits) | (next << (32 - bits));
            out += 8;
            now = next;
        }
    }
}

static void AnimateMirror(const u32 *tiles, u16 timer)
{
    static EWRAM_DATA u32 sDrift = 0;
    u32 x, y, seen;

    UpdateMirrorLight();
    if (timer % 16 == 0)
        sDrift++;
    x = (gTotalCameraPixelOffsetX + sDrift) % (SKY_WIDTH * 8);
    y = gTotalCameraPixelOffsetY % (SKY_HEIGHT * 8);
    seen = 1 + x + y * 256;
    if (seen == sMirrorSeen)
        return;
    sMirrorSeen = seen;
    ShiftMirror(tiles + SKY_FIRST_TILE * 8, sSkyTiles, x, y);
    AppendTilesetAnimToBuffer((const u16 *)sSkyTiles, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(SKY_FIRST_TILE)), sizeof(sSkyTiles));
}

static void TilesetAnim_MirrorPlain(u16 timer)
{
    AnimateMirror(gTilesetTiles_MirrorPlain, timer);
}

static void TilesetAnim_MirrorStation(u16 timer)
{
    AnimateMirror(gTilesetTiles_MirrorStation, timer);
}

void InitTilesetAnim_MirrorPlain(void)
{
    sMirrorSeen = 0;
    sPrimaryTilesetAnimCounter = 0;
    sPrimaryTilesetAnimCounterMax = 256;
    sPrimaryTilesetAnimCallback = TilesetAnim_MirrorPlain;
}

void InitTilesetAnim_MirrorStation(void)
{
    InitTilesetAnim_MirrorPlain();
    sPrimaryTilesetAnimCallback = TilesetAnim_MirrorStation;
}
// end of the mirror world

void InitTilesetAnim_General(void)
''',1))
ed('src/tileset_anims.c',('#include "global.h"\n','#include "global.h"\n#include "field_camera.h"\n#include "mirror_world.h"\n'))
ed('include/tileset_anims.h',('void InitTilesetAnim_SilverLake(void);','void InitTilesetAnim_SilverLake(void);\nvoid InitTilesetAnim_MirrorPlain(void);\nvoid InitTilesetAnim_MirrorStation(void);'))
# ---- vars and flags
s=rd('include/constants/vars.h');s=re.sub(r'#define VAR_ROUTE133_STATE( +)(0x\w+).*',r'#define VAR_RING_STATE                                   \2 // Chapter 6: 0 not yet, 1 called, 2 the smith knows, 3 both bands are cast, 4 the ring is dialling, 5 arrived, 6 walking there, 7 the two are beaten, 8 at the station, 9 father found, 10 on the way home, 11 a cake is waiting, 12 done',s);assert 'VAR_RING_STATE' in s;wr('include/constants/vars.h',s)
FL=dict(CALL_RING='0x4E8',MISSION_RING_ACTIVE='0x4E9',MISSION_RING_DONE='0x4EA',MISSION_FATHER_ACTIVE='0x4EB',MISSION_FATHER_DONE='0x4EC',RING_NOTE='0x4ED',RING_FEATHER='0x4EE',ITEM_MIRROR_1='0x4EF',ITEM_MIRROR_2='0x4F9')
s=rd('include/constants/flags.h')
for n,h in FL.items():s,c=re.subn(r'FLAG_UNUSED_%s\b.*'%h,f'FLAG_{n}  {h} // Chapter 6',s);assert c==1,(n,h)
wr('include/constants/flags.h',s)
# ---- the friend walks along
ed('include/config/follower_npc.h',('FNPC_ENABLE_NPC_FOLLOWERS                 FALSE','FNPC_ENABLE_NPC_FOLLOWERS                 TRUE '),('FNPC_NPC_FOLLOWER_PARTY_PREVIEW           TRUE','FNPC_NPC_FOLLOWER_PARTY_PREVIEW           FALSE'))
s=rd('include/global.h');m='#if FNPC_ENABLE_NPC_FOLLOWERS\n    struct NPCFollower NPCfollower;\n#endif\n'
if s.count(m)==1 and 'last, so that older saves' not in s:s=s.replace(m,'').replace('}; /* max size 1624 bytes */','#if FNPC_ENABLE_NPC_FOLLOWERS\n    struct NPCFollower NPCfollower; // last, so that older saves keep fitting\n#endif\n}; /* max size 1624 bytes */');wr('include/global.h',s)
s=rd('include/constants/battle_partner.h')
if 'PARTNER_FRIEND_KAI' not in s:wr('include/constants/battle_partner.h',s.replace('#define PARTNER_STEVEN 1\n','#define PARTNER_STEVEN 1\n#define PARTNER_FRIEND_KAI 2\n#define PARTNER_FRIEND_MIA 3\n'))
s=rd('include/constants/battle_partner.h');wr('include/constants/battle_partner.h',s.replace('#define PARTNER_COUNT 2\n','#define PARTNER_COUNT 4\n'))
s=rd('src/data/battle_partners.party')
iv='IVs: '+' / '.join(f'22 {q}' for q in('HP','Atk','Def','SpA','SpD','Spe'))
def par(k,n,p,g):return f'=== PARTNER_FRIEND_{k} ===\nName: {n}\nClass: Rival\nPic: {p}\nGender: {g}\nMusic: {g}\nAI: Basic Trainer\n\nNovawren\nLevel: 50\n{iv}\n\nArcanine\nLevel: 50\n{iv}\n\nLucario @ Sitrus Berry\nLevel: 51\n{iv}\n\n'
if 'PARTNER_FRIEND_KAI' not in s:wr('src/data/battle_partners.party',s.rstrip()+'\n\n'+par('KAI','KAI','Brendan','Male')+par('MIA','MIA','May','Female'))
# ---- the father: a hiker with the hair of his kid; the dog comes from the POKeMON sheets
a=np.array(Image.open(R+'graphics/object_events/pics/people/hiker.png'));p=[tuple(v) for v in np.array(Image.open(R+'graphics/object_events/pics/people/hiker.png').getpalette()).reshape(-1,3)[:16]]
new=dict(p=0);q=list(p)
for i,h in {3:'6078a8',11:'485890',10:'384878',6:'e85048',5:'f8f8f8',13:'302030',7:'302030',8:'58405a',9:'48c0c8'}.items():pass
import json as _j
open('/tmp/fr/hik.txt','w').write(str(p))
HP=_j.load(open('/home/claude/w/mirror/dad.json')) if os.path.exists('/home/claude/w/mirror/dad.json') else p
pic(a,HP,'graphics/object_events/pics/people/silver/dad.png');jasc('graphics/object_events/palettes/silver/dad.pal',HP)
H='include/constants/event_objects.h';OB='src/data/object_events/object_event_';s=rd(H)
if 'GFX_MIRROR_DAD' not in s:
    s=s.replace('    NUM_OBJ_EVENT_GFX,\n','    OBJ_EVENT_GFX_MIRROR_DAD,\n    NUM_OBJ_EVENT_GFX,\n',1).replace('#define OBJ_EVENT_PAL_TAG_SILVER_GYARADOS 0x1ab9\n','#define OBJ_EVENT_PAL_TAG_SILVER_GYARADOS 0x1ab9\n#define OBJ_EVENT_PAL_TAG_MIRROR_DAD 0x1aba\n');wr(H,s)
    def after(f,mark,t):s=rd(f);assert mark in s,(f,mark);wr(f,s.replace(mark,mark+t,1))
    after(OB+'graphics.h',re.search(r'const u16 gObjectEventPal_KantoRed.*\n',rd(OB+'graphics.h'))[0],'const u32 gObjectEventPic_MirrorDad[] = INCGFX_U32("graphics/object_events/pics/people/silver/dad.png", ".4bpp", "-mwidth 4 -mheight 4");\nconst u16 gObjectEventPal_MirrorDad[] = INCGFX_U16("graphics/object_events/palettes/silver/dad.pal", ".gbapal");\n')
    after(OB+'pic_tables.h',re.search(r'static const struct SpriteFrameImage sPicTable_KantoRed\[\] = \{\n.*\n\};\n',rd(OB+'pic_tables.h'))[0],'static const struct SpriteFrameImage sPicTable_MirrorDad[] = {\n    overworld_ascending_frames(gObjectEventPic_MirrorDad, 4, 4),\n};\n')
    k=re.search(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KantoRed = \{.*?\n\};\n',rd(OB+'graphics_info.h'),re.S)[0];after(OB+'graphics_info.h',k,k.replace('_KantoRed','_MirrorDad').replace('PAL_TAG_KANTO_RED','PAL_TAG_MIRROR_DAD'))
    after(OB+'graphics_info_pointers.h','extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KantoRed;\n','extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_MirrorDad;\n')
    after(OB+'graphics_info_pointers.h',re.search(r'    \[OBJ_EVENT_GFX_KANTO_RED\].*\n',rd(OB+'graphics_info_pointers.h'))[0],'    [OBJ_EVENT_GFX_MIRROR_DAD] = &gObjectEventGraphicsInfo_MirrorDad,\n')
    after('src/event_object_movement.c',re.search(r'    \{gObjectEventPal_KantoRed, .*\n',rd('src/event_object_movement.c'))[0],'    {gObjectEventPal_MirrorDad, OBJ_EVENT_PAL_TAG_MIRROR_DAD},\n')
# ---- an iron feather, a parcel
BP=[(0,255,0)]+[C(c) for c in('181828','383850','606880','98a0b8','e0e8f0','a02838','e05048','f89080','f8d060','c08828','fff8e0')]
Y,X=np.mgrid[0:16,0:16];f=np.zeros((16,16),int);u=(X-3)+(12-Y);v=(X-3)-(12-Y);m=(u>1)&(u<21)&(np.abs(v)<4.4*np.sin(np.clip(u/21,0,1)*np.pi)**.7);f[m]=np.where(v[m]>1.5,2,np.where(v[m]<-1.5,4,3));f[(np.abs(v)<1)&(u>-4)&(u<19)]=5;e=nd_e=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));f[e]=1
g=np.zeros((16,16),int);g[4:15,2:14]=7;g[4:15,12:14]=6;g[4:15,2]=8;g[4,2:14]=8;g[4:15,7:9]=9;g[9:11,2:14]=9;g[9:11,12:14]=10;g[4:15,[2,13]]=1;g[[3,15],2:14]=1;g[1:4,4:7]=9;g[1:4,9:12]=9;g[2,5]=10;g[2,10]=10;g[3,7:9]=10
s=rd(H)
for n,a_ in(('feather',f),('gift',g)):pic(np.hstack([a_]*9),BP,f'graphics/object_events/pics/people/silver/{n}.png')
jasc('graphics/object_events/palettes/silver/feather.pal',BP)
if 'GFX_MIRROR_FEATHER' not in s:
    s=s.replace('    NUM_OBJ_EVENT_GFX,\n','    OBJ_EVENT_GFX_MIRROR_FEATHER,\n    OBJ_EVENT_GFX_MIRROR_GIFT,\n    NUM_OBJ_EVENT_GFX,\n',1).replace('#define OBJ_EVENT_PAL_TAG_MIRROR_DAD 0x1aba\n','#define OBJ_EVENT_PAL_TAG_MIRROR_DAD 0x1aba\n#define OBJ_EVENT_PAL_TAG_MIRROR_FEATHER 0x1abb\n');wr(H,s)
    for N in('Feather','Gift'):
        after(OB+'graphics.h',re.search(r'const u16 gObjectEventPal_MirrorDad.*\n',rd(OB+'graphics.h'))[0],f'const u32 gObjectEventPic_Mirror{N}[] = INCGFX_U32("graphics/object_events/pics/people/silver/{N.lower()}.png", ".4bpp", "-mwidth 2 -mheight 2");\n')
        after(OB+'pic_tables.h',re.search(r'static const struct SpriteFrameImage sPicTable_MirrorDad\[\] = \{\n.*\n\};\n',rd(OB+'pic_tables.h'))[0],f'static const struct SpriteFrameImage sPicTable_Mirror{N}[] = {{\n    overworld_ascending_frames(gObjectEventPic_Mirror{N}, 2, 2),\n}};\n')
        k=re.search(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_SilverMast = \{.*?\n\};\n',rd(OB+'graphics_info.h'),re.S)[0];after(OB+'graphics_info.h',k,k.replace('_SilverMast','_Mirror'+N).replace('PAL_TAG_SILVER_MAST','PAL_TAG_MIRROR_FEATHER'))
        after(OB+'graphics_info_pointers.h','extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KantoRed;\n',f'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Mirror{N};\n')
        after(OB+'graphics_info_pointers.h',re.search(r'    \[OBJ_EVENT_GFX_KANTO_RED\].*\n',rd(OB+'graphics_info_pointers.h'))[0],f'    [OBJ_EVENT_GFX_MIRROR_{N.upper()}] = &gObjectEventGraphicsInfo_Mirror{N},\n')
    after(OB+'graphics.h',re.search(r'const u16 gObjectEventPal_MirrorDad.*\n',rd(OB+'graphics.h'))[0],'const u16 gObjectEventPal_MirrorFeather[] = INCGFX_U16("graphics/object_events/palettes/silver/feather.pal", ".gbapal");\n')
    after('src/event_object_movement.c',re.search(r'    \{gObjectEventPal_KantoRed, .*\n',rd('src/event_object_movement.c'))[0],'    {gObjectEventPal_MirrorFeather, OBJ_EVENT_PAL_TAG_MIRROR_FEATHER},\n')
# ---- what hangs in the sky, seen in the water: a planet with rings (upside down), two moons
WP=[(0,255,0)]+[C(c) for c in('f8f0f0','f8d8c8','f0b0b0','d890b8','b078c0','8860b8','f8f8f8','f8e0a0','d8b0e0')]
a=np.zeros((64,128),int);Y,X=np.mgrid[0:64,0:64]
def ball(o,cx,cy,r,cols,band=0,lx=-.4,ly=.45):
    d=np.hypot(X-cx,Y-cy);m=d<r;u,v=(X-cx)/r,(Y-cy)/r;l=u*lx+v*ly+np.sqrt(np.clip(1-u*u-v*v,0,1))*.7
    t=np.clip(((1-l)*len(cols)*.95+(np.sin((v*7+u*1.6))*.45 if band else 0)+((X+Y)%2)*.28),0,len(cols)-1).astype(int);o[m]=np.array(cols)[t][m]
o=a[:,:64];cx,cy=31.5,32;u=(X-cx)*np.cos(.35)+(Y-cy)*np.sin(.35);v=-(X-cx)*np.sin(.35)+(Y-cy)*np.cos(.35);rr=np.hypot(u,v*3.6)
ring=(rr<31)&(rr>22)&~((rr>25.4)&(rr<26.6));back=ring&(v>0);o[back]=np.where(rr[back]>26,9,8);ball(o,cx,cy,18,[1,2,3,4,5,6],1);f=ring&(v<=0);o[f]=np.where(rr[f]>26,9,8)
o=a[:,64:];ball(o,24,34,17,[7,1,9,5,6],0);ball(o,51,14,7,[7,8,2,3],0)
for x,y,r in((18,30,3),(30,42,2.4),(27,26,1.6)):
    m=np.hypot(X-x,Y-y)<r;o[m&(o>0)]=9
save_pic(a,WP,'graphics/field_effects/pics/ambient/mirror_sky.png');jasc('graphics/field_effects/pics/ambient/mirror_sky.pal',WP)
st=np.zeros((32,32),int)                                   # a falling star
for i in range(26):
    t=i/25;x,y=28-i,4+i*.62
    for k in range(1+(t<.25)):st[int(y)+k,int(x)]=7 if t<.35 else 1 if t<.6 else 9
st[3:6,28]=7;st[4,27:30]=7
save_pic(st,WP,'graphics/field_effects/pics/ambient/mirror_star.png')
s=rd('src/multiverse_ambient.c')
if 'the mirror world' not in s:
    s=s.replace('void UpdateMapAmbience(void)\n{','''// ---------------------------------------------------------------- the mirror world

#define TAG_MIRROR_SKY  0x5344
#define TAG_MIRROR_STAR 0x5345

static const u32 sMirrorSky_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/mirror_sky.png", ".4bpp", "-mwidth 8 -mheight 8");
static const u16 sMirrorSky_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/mirror_sky.pal", ".gbapal");
static const u32 sMirrorStar_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/mirror_star.png", ".4bpp", "-mwidth 4 -mheight 4");
// Under the salt and under everybody's reflection, but on top of the water
static const struct OamData sOam_MirrorSky = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 3};
static const struct OamData sOam_MirrorStar = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 3};

// It hangs in the sky, so its picture stays where it is on the screen
static void SpriteCB_MirrorSky(struct Sprite *sprite)
{
}

static void SpriteCB_MirrorStar(struct Sprite *sprite)
{
    sprite->data[0]++;
    sprite->x += 4;
    sprite->y -= 2 + (sprite->data[0] & 1);
    if (sprite->data[0] > 26)
        DestroySprite(sprite);
}

static void UpdateMirror(void)
{
    bool32 station = gMapHeader.mapLayoutId == LAYOUT_MIRROR_STATION;
    u32 palette = LoadPal(sMirrorSky_Pal, TAG_MIRROR_SKY);
    struct Sprite *sprite;

    if (palette == 0xFF)
        return;
    if (CountSprites(SpriteCB_MirrorSky) == 0 && LoadGfx(sMirrorSky_Gfx, sizeof(sMirrorSky_Gfx), TAG_MIRROR_SKY))
    {
        sprite = CreateAmbientSprite(&sOam_MirrorSky, TAG_MIRROR_SKY, palette, SpriteCB_MirrorSky, station ? 200 : 188, station ? 130 : 122, 0xFF);
        if (sprite != NULL)
        {
            sprite->coordOffsetEnabled = FALSE;
            sprite->x = station ? 200 : 188;
            sprite->y = station ? 130 : 122;
            if (station)
                sprite->oam.tileNum += 64;
        }
    }
    if (sAmbientClock % 128 == 77 && Random() % 2 == 0 && CountSprites(SpriteCB_MirrorStar) == 0 && LoadGfx(sMirrorStar_Gfx, sizeof(sMirrorStar_Gfx), TAG_MIRROR_STAR))
    {
        s32 x = Random() % 160, y = 90 + Random() % 60;

        sprite = CreateAmbientSprite(&sOam_MirrorStar, TAG_MIRROR_STAR, palette, SpriteCB_MirrorStar, x, y, 0xFE);
        if (sprite != NULL)
        {
            sprite->coordOffsetEnabled = FALSE;
            sprite->x = x;
            sprite->y = y;
        }
    }
}

void UpdateMapAmbience(void)
{''').replace('    if (gMapHeader.mapLayoutId == LAYOUT_SILVER_LAKE)\n        UpdateLakeVillage();\n','    if (gMapHeader.mapLayoutId == LAYOUT_SILVER_LAKE)\n        UpdateLakeVillage();\n    if (InMirrorWorld())\n        UpdateMirror();\n',1)
    s=s.replace('#include "silver_world.h"\n','#include "mirror_world.h"\n#include "silver_world.h"\n',1);assert 'mirror_world.h' in s;wr('src/multiverse_ambient.c',s)
wr('include/mirror_world.h','''#ifndef GUARD_MIRROR_WORLD_H
#define GUARD_MIRROR_WORLD_H

bool32 InMirrorWorld(void);
u16 GetMirrorBorderBlock(s32 x, s32 y);
void UpdateMirrorLight(void);
void StopMirrorLight(void);
bool32 TryCrossMirrorEdge(void);

#endif // GUARD_MIRROR_WORLD_H
''')
wr('src/mirror_world.c','''#include "global.h"
#include "event_data.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "main.h"
#include "mirror_world.h"
#include "palette.h"
#include "scanline_effect.h"
#include "script.h"
#include "constants/layouts.h"
#include "constants/rgb.h"
#include "constants/vars.h"
#include "data/mirror_border.h"

// The mirror world: a plain without end under ankle-deep water. The water shows the sky.
// Whoever loses the trail comes back to where he started.

extern const u8 Mirror_EventScript_Right[];
extern const u8 Mirror_EventScript_Lost[];
extern const u8 Mirror_EventScript_Around[];

#define LIGHT_COLORS 2 // the clear sky and the thin clouds, entries 2 and 3 of the palette

static EWRAM_DATA bool8 sLightOn = FALSE;
static EWRAM_DATA u32 sLightFade = 0;

// Water near you shows what is high above, water far away shows the horizon
static const u16 sLight[][LIGHT_COLORS] =
{
    {RGB(31, 24, 19), RGB(31, 28, 24)},
    {RGB(31, 20, 20), RGB(31, 25, 24)},
    {RGB(27, 16, 22), RGB(30, 21, 25)},
    {RGB(20, 13, 23), RGB(24, 17, 26)},
    {RGB(13, 11, 23), RGB(17, 14, 26)},
    {RGB(8, 9, 21), RGB(12, 12, 24)},
};

bool32 InMirrorWorld(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_MIRROR_PLAIN || gMapHeader.mapLayoutId == LAYOUT_MIRROR_STATION;
}

u16 GetMirrorBorderBlock(s32 x, s32 y)
{
    const u16 *border = gMapHeader.mapLayoutId == LAYOUT_MIRROR_PLAIN ? sMirrorBorder_Plain : sMirrorBorder_Station;

    return border[((x - MAP_OFFSET) & 7) + ((y - MAP_OFFSET) & 3) * 8] | MAPGRID_IMPASSABLE | (3 << MAPGRID_ELEVATION_SHIFT);
}

static u32 Mix(u32 a, u32 b, u32 part, u32 whole)
{
    return (a * (whole - part) + b * part + whole / 2) / whole;
}

static u16 MixColor(u16 a, u16 b, u32 part, u32 whole)
{
    return RGB(Mix(GET_R(a), GET_R(b), part, whole), Mix(GET_G(a), GET_G(b), part, whole), Mix(GET_B(a), GET_B(b), part, whole));
}

// One pair of colours for every line of the screen, faded along with everything else
static void PaintLight(void)
{
    const u32 span = DISPLAY_HEIGHT / (ARRAY_COUNT(sLight) - 1);

    for (u32 line = 0; line < DISPLAY_HEIGHT; line++)
    {
        for (u32 i = 0; i < LIGHT_COLORS; i++)
        {
            u16 color = MixColor(sLight[line / span][i], sLight[line / span + 1][i], line % span, span);

            if (gPaletteFade.y != 0)
                color = MixColor(color, gPaletteFade.blendColor, gPaletteFade.y, 16);
            gScanlineEffectRegBuffers[0][line * 2 + i] = color;
            gScanlineEffectRegBuffers[1][line * 2 + i] = color;
        }
    }
}

// Every frame on the map
void UpdateMirrorLight(void)
{
    u32 palette = gMapHeader.mapLayoutId == LAYOUT_MIRROR_PLAIN ? MIRROR_PALETTE_PLAIN : MIRROR_PALETTE_STATION;
    u32 fade = 1 + gPaletteFade.y + (gPaletteFade.blendColor << 8);
    struct ScanlineEffectParams params =
    {
        .dmaDest = (volatile u16 *)(BG_PLTT + PLTT_SIZEOF(BG_PLTT_ID(palette) + 2)),
        .dmaControl = SCANLINE_EFFECT_DMACNT_32BIT,
        .initState = 1,
    };

    if (gMain.inBattle || gScanlineEffect.state == 3 || (!sLightOn && gScanlineEffect.state != 0))
        return;
    if (fade != sLightFade || !sLightOn || gScanlineEffect.state == 0)
    {
        sLightFade = fade;
        PaintLight();
    }
    if (gScanlineEffect.state == 0)
    {
        gScanlineEffect.srcBuffer = 0;
        ScanlineEffect_SetParams(params);
    }
    sLightOn = TRUE;
}

// A battle needs the lines of the screen for itself
void StopMirrorLight(void)
{
    if (!InMirrorWorld() || !sLightOn)
        return;
    sLightOn = FALSE;
    gScanlineEffect.state = 0;
    DmaStop(0);
}

static const struct {u8 left, top, right, bottom, way;} sPlains[] = // way: the one direction that leads on
{
    {7, 8, 33, 26, DIR_WEST},
    {7, 40, 33, 58, DIR_NORTH},
    {7, 72, 33, 90, DIR_EAST},
};

bool32 TryCrossMirrorEdge(void)
{
    s32 x = gSaveBlock1Ptr->pos.x, y = gSaveBlock1Ptr->pos.y;

    if (gMapHeader.mapLayoutId == LAYOUT_MIRROR_STATION)
    {
        // A small world: leave it on one side and you come in on the other
        if (x >= 2 && x < 44 && y >= 5 && y < 35)
            return FALSE;
        gSpecialVar_0x8004 = x < 2 ? 43 : x >= 44 ? 2 : x;
        gSpecialVar_0x8005 = y < 5 ? 34 : y >= 35 ? 5 : y;
        ScriptContext_SetupScript(Mirror_EventScript_Around);
        return TRUE;
    }
    if (gMapHeader.mapLayoutId != LAYOUT_MIRROR_PLAIN)
        return FALSE;
    for (u32 i = 0; i < ARRAY_COUNT(sPlains); i++)
    {
        u32 way;

        if (y < sPlains[i].top - 6 || y >= sPlains[i].bottom + 6)
            continue;
        way = x < sPlains[i].left ? DIR_WEST : x >= sPlains[i].right ? DIR_EAST : y < sPlains[i].top ? DIR_NORTH : y >= sPlains[i].bottom ? DIR_SOUTH : DIR_NONE;
        if (way == DIR_NONE)
            return FALSE;
        gSpecialVar_0x8004 = i;
        gSpecialVar_0x8005 = sPlains[i].top + 16; // where you start on this one
        ScriptContext_SetupScript(way == sPlains[i].way ? Mirror_EventScript_Right : Mirror_EventScript_Lost);
        return TRUE;
    }
    return FALSE;
}
''')
ed('src/fieldmap.c',('    if (InSkyMap())\n        return GetSkyBorderBlock(x, y);\n','    if (InSkyMap())\n        return GetSkyBorderBlock(x, y);\n    if (InMirrorWorld())\n        return GetMirrorBorderBlock(x, y);\n'),('#include "global.h"\n','#include "global.h"\n#include "mirror_world.h"\n'))
ed('src/field_control_avatar.c',('    if (TryFindSilverMast())\n        return TRUE;\n','    if (TryFindSilverMast())\n        return TRUE;\n    if (TryCrossMirrorEdge())\n        return TRUE;\n'),('#include "global.h"\n','#include "global.h"\n#include "mirror_world.h"\n'))
ed('src/battle_transition.c',('void BattleTransition_StartOnField(u8 transitionId)\n{\n','void BattleTransition_StartOnField(u8 transitionId)\n{\n    StopMirrorLight();\n'),('#include "global.h"\n','#include "global.h"\n#include "mirror_world.h"\n'))
# ---- two songs. Both are built on the four notes of the stone that sings: C G E C
src=open('/home/claude/w/blue/engine.py').read();ns={};exec('import re\n'+src[src.index("NN={n:i"):src.index("E=12\nA1=")],ns);track,seq=ns['track'],ns['seq']
def song(n,L):return ''.join(L)+f'{n}::\n\t.byte {len(L)}, 0, 10, 158\n\t.4byte voicegroup_sootopolis, '+', '.join(re.match(r'\w+',x)[0] for x in L)+'\n\t.align 2\n\n'
AR=dict(C='C4 G4 B4 E5 G5 E5 B4 G4',D='C4 F#4 A4 D5 F#5 D5 A4 F#4',A='A3 E4 G4 C5 E5 C5 G4 E4',E='B3 E4 G4 B4 E5 B4 G4 E4',F='F3 C4 E4 A4 C5 A4 E4 C4',G='G3 D4 F4 B4 D5 B4 F4 D4')
PR='C D C D A E F G C D C D A E F G'.split()
harp=seq(' '.join(AR[c] for c in PR),12)
mel=seq('C5:1 G5:1 E5:1 C6:1 B5:2 A5:1 F#5:1 G5:3 -:1 A5:1 F#5:1 D5:2 E5:1 A5:1 G5:1 E5:1 B5:2 G5:2 A5:1 C6:1 E5:1 A5:1 G5:3 D5:1 '+'C5:1 G5:1 E5:1 C6:1 D6:2 C6:1 A5:1 B5:3 G5:1 A5:1.5 G5:.5 F#5:2 E5:1 C6:1 B5:1 A5:1 G5:2 E5:2 F5:1 A5:1 E5:1 C5:1 D5:3 -:1 ',24)
glk=seq('-:4 '*3+'C6:.5 G6:.5 E6:.5 C7:2.5 '+'-:4 '*3+'-:2 G5:1 B5:1 '+'-:4 '*3+'C6:.5 G6:.5 E6:.5 C7:2.5 '+'-:4 '*4,24)
hi=dict(C='E4',D='F#4',A='E4',E='G4',F='A4',G='B4');lo=dict(C='G3',D='A3',A='C4',E='B3',F='C4',G='D4');ba=dict(C='C2',D='C2',A='A1',E='E2',F='F1',G='G1')
pad=lambda d:seq(' '.join(d[c]+':4' for c in PR),24)
W8='C C G A F C D G C C G A F G C C'.split();BR=dict(C='E4 G4 C5 G4',G='D4 G4 B4 G4',A='E4 A4 C5 A4',F='F4 A4 C5 A4',D='F4 A4 D5 A4');RT=dict(C='C3',G='G2',A='A2',F='F2',D='D3')
hm=seq('C5:1 G5:1 E5:1 C6:3 B5:1 A5:1 G5:1 E5:3 F5:1 A5:1 G5:1 E5:2 D5:1 C5:1 D5:1 E5:1 D5:3 C5:1 G5:1 E5:1 C6:3 B5:1 D6:1 B5:1 C6:2 A5:1 F5:1 A5:1 C6:1 B5:1 A5:1 G5:1 C6:3 -:3 ',24)
ha=[x for c in W8 for x in seq('-:1 '+' '.join(n+':.5' for n in BR[c].split()),24)];hb=seq(' '.join(RT[c]+':3' for c in W8),24)
hs=dict(C='G4',G='B4',A='C5',F='A4',D='A4')
o='@ The mirror world, and a table in Evermere\n'+song('mus_mirror',[track('Mirror0',46,58,harp,76,.95,-18),track('Mirror1',73,74,mel,None,.96,10),track('Mirror2',48,40,pad(hi),None,1,24),track('Mirror3',48,36,pad(lo),None,1,-28),track('Mirror4',35,70,pad(ba),None,.95),track('Mirror5',9,44,glk,None,.9,30)])+song('mus_mirror_home',[track('MirrorHome0',1,84,hm,104,.95,6),track('MirrorHome1',46,50,ha,None,.95,-20),track('MirrorHome2',35,72,hb,None,.8),track('MirrorHome3',48,34,seq(' '.join(hs[c]+':3' for c in W8),24),None,1,24)])
for l in(harp,mel,glk,pad(hi),hm,ha,hb):print(sum(q for _,q in l)/96,end=' ')
s=rd('sound/blue_songs.inc').split('@ The mirror world')[0];wr('sound/blue_songs.inc',s.rstrip()+'\n\n'+o)
ed('sound/song_table.inc',('	song mus_silver_sun, MUSIC_PLAYER_BGM, 0\n','	song mus_silver_sun, MUSIC_PLAYER_BGM, 0\n	song mus_mirror, MUSIC_PLAYER_BGM, 0\n	song mus_mirror_home, MUSIC_PLAYER_BGM, 0\n'))
ed('include/constants/songs.h',('#define MUS_SILVER_SUN 622\n','#define MUS_SILVER_SUN 622\n#define MUS_MIRROR 623 // the mirror world\n#define MUS_MIRROR_HOME 624\n'))
# ---- the battle background
import subprocess;subprocess.run([sys.executable,'/home/claude/w/mirror/bgart.py'],check=True,stdout=subprocess.DEVNULL)
s=rd('src/data/battle_environment.h');m=re.search(r'    \[BATTLE_ENVIRONMENT_SKY_ISLES\] =.*?\n    \},\n',s,re.S)[0]
if 'ENVIRONMENT_MIRROR]' not in s:
    t=m.replace('ENVIRONMENT_SKY_ISLES]','ENVIRONMENT_MIRROR]').replace('(SkyIsles)','(Mirror)').replace('Palette_SkyIsles','Palette_Mirror').replace('_("Open Sky")','_("Mirror Plain")').replace('TYPE_FLYING','TYPE_PSYCHIC');t=re.sub(r'naturePower = \w+','naturePower = MOVE_PSYCHIC',t);wr('src/data/battle_environment.h',s.replace(m,m+'\n'+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=rd(f);b='\n'.join(l for l in s.split('\n') if '_SkyIsles[' in l);assert b in s,f;wr(f,s.replace(b,b+'\n'+b.replace('_SkyIsles[','_Mirror[').replace('/sky_isles/','/mirror/')))
ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_SKY_ISLES,\n','    BATTLE_ENVIRONMENT_SKY_ISLES,\n    BATTLE_ENVIRONMENT_MIRROR,\n'))
ed('src/battle_setup.c',('    if (InSkyMap())\n        return BATTLE_ENVIRONMENT_SKY_ISLES;\n','    if (InSkyMap())\n        return BATTLE_ENVIRONMENT_SKY_ISLES;\n    if (InMirrorWorld())\n        return BATTLE_ENVIRONMENT_MIRROR;\n'),('#include "global.h"\n','#include "global.h"\n#include "mirror_world.h"\n'))
