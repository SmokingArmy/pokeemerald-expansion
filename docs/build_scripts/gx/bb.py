from inst import *
w,h=512,112
rs=np.random.RandomState(41)
def wrapn(seed,sx,sy):
    n=vn(seed,sx,sy,w+96,h);t=np.linspace(0,1,96)[None];o=n[:,:w].copy();o[:,:96]=n[:,w:]*(1-t)+n[:,:96]*t;return o
f=.6*wrapn(4,70,26)+.3*wrapn(5,22,9)+.14*wrapn(6,7,4)+.1*wrapn(7,2.5,2);q=np.digitize(f,[.56,.66,.75,.84])
im=np.dstack([SKYC[q],np.full((h,w),255,np.uint8)])
for _ in range(120):
    x,y=rs.randint(0,64),rs.randint(0,6)
    if q[y*8:y*8+8,x*8:x*8+8].max()<=1:put(im,STAR[rs.choice((0,0,1,2))],x*8,y*8)
# forest floor, then the treeline standing on it, further rows darker
FY=52;gt=np.tile(FLOOR,(7,32,1));im[FY:,:,:3]=gt[:h-FY]
def dim(a,k):
    a=a.copy();a[...,:3]=(a[...,:3]*np.array(k)).astype(int)//8*8;return a
def row(base,k,off,step,seed):
    r=random.Random(seed)
    for x in range(-32,w,step):
        o=off+x+r.choice((0,0,8));t=dim(TREE,k) if k else TREE
        for d in(0,w):put(im,t,o+d,base-40+r.choice((0,0,2,-2)))
row(48,(.45,.5,.6),0,24,1);row(55,(.62,.66,.75),12,24,2);row(60,None,4,32,3)
for x in range(0,w,16):
    if rs.rand()<.55:put(im,FLO if rs.rand()<.45 else GRS,x,58+8*rs.randint(0,2))
OG=np.tile(G,(8,32,1));rag=vn(9,3,2,w,h)-.5
def plat(cx,cy,rx,ry):
    Y,X=np.mgrid[0:h,0:w];e=lambda a,b,dy=0,n=0:np.sqrt(((X-cx)/a)**2+((Y-cy-dy)/b)**2)+rag*n<=1
    im[e(rx,ry,2,.10)]=(8,16,48,255);im[e(rx-1,ry-.5,0,.10)]=(128,80,40,255);im[e(rx-4,ry-2.5,0,.12),:3]=OG[np.clip((Y*2)%128,0,127),X%512][e(rx-4,ry-2.5,0,.12)]
    for ang in range(0,360,24):
        x,y=cx+rx*math.cos(math.radians(ang)),cy+ry*math.sin(math.radians(ang))
        if rs.rand()<.5 and math.sin(math.radians(ang))<.4:put(im,GRS,int(x)-8,int(y)-12)
plat(176,66,64,14);plat(62,117,68.4,16.8)
if __name__=='__main__':
    Image.fromarray(im[...,:3]).resize((1536,336),0).save('z.png')
    T_,P_,en,_,_=convertL({'a':im},40,K=3);n=len(T_)+1;assert n<=640,n
    d=RP+'graphics/battle_environment/space/';os.makedirs(d,exist_ok=True);TT.png([np.zeros((8,8),np.uint8)]+list(T_),d+'tiles.png')
    m=np.zeros((64,32),'<u2');e=en['a']+0;e=np.where(e>0,(e&0xFFF)|(((e>>12)+2)<<12),0)
    m[0:14]=e[:14,:32];m[32:46]=e[:14,32:];m[14:32]=e[0:1,:32]*0+e[0,0];m[46:64]=e[0,0];m.tofile(d+'map.bin')
    open(d+'palette.pal','w',newline='').write('JASC-PAL\r\n0100\r\n48\r\n'+''.join('%d %d %d\r\n'%tuple(int(v)*8 for v in c) for k in range(3) for c in P_[k]))
    TT.png([np.zeros((8,8),np.uint8)]*16,d+'anim_tiles.png');np.zeros(1024,'<u2').tofile(d+'anim_map.bin')
    p=RP+'src/data/graphics/battle_environment.h';t=open(p).read()
    if '_Space[]' not in t:
        t=t.rstrip()+'''

const u32 gBattleEnvironmentTiles_Space[] = INCGFX_U32("graphics/battle_environment/space/tiles.png", ".4bpp.smol");
const u16 gBattleEnvironmentPalette_Space[] = INCGFX_U16("graphics/battle_environment/space/palette.pal", ".gbapal");
const u32 gBattleEnvironmentTilemap_Space[] = INCGFX_U32("graphics/battle_environment/space/map.bin", ".smolTM");
const u32 gBattleEnvironmentAnimTiles_Space[] = INCGFX_U32("graphics/battle_environment/space/anim_tiles.png", ".4bpp.smol");
const u32 gBattleEnvironmentAnimTilemap_Space[] = INCGFX_U32("graphics/battle_environment/space/anim_map.bin", ".smolTM");
''';open(p,'w').write(t)
    p=RP+'include/graphics.h';t=open(p).read()
    if 'Tiles_Space' not in t:open(p,'w').write(t.replace('extern const u32 gBattleEnvironmentTiles_Cave[];','extern const u32 gBattleEnvironmentTiles_Space[];\nextern const u16 gBattleEnvironmentPalette_Space[];\nextern const u32 gBattleEnvironmentTilemap_Space[];\nextern const u32 gBattleEnvironmentAnimTiles_Space[];\nextern const u32 gBattleEnvironmentAnimTilemap_Space[];\nextern const u32 gBattleEnvironmentTiles_Cave[];'))
    p=RP+'src/data/battle_environment.h';t=open(p).read()
    if 'ENVIRONMENT_BACKGROUND(Space)' not in t:
        i=t.index('[BATTLE_ENVIRONMENT_SPACE]');k=t.index('.camouflageBlend',i);e_=t.index('\n',k);t=t[:e_]+'\n        .entry = ENVIRONMENT_ENTRY(Space),\n        .background = ENVIRONMENT_BACKGROUND(Space),\n        .palette = gBattleEnvironmentPalette_Space,\n        .battleIntroSlide = BUILDING_BATTLE_INTRO_SLIDE,'+t[e_:];open(p,'w').write(t)
    p=RP+'src/battle_setup.c';t=open(p).read()
    if 'BATTLE_ENVIRONMENT_SPACE' not in t:
        a='    if (ShouldUseFishingEnvironmentInBattle())\n        GetXYCoordsOneStepInFrontOfPlayer(&x, &y);';i=t.index('enum BattleEnvironments BattleSetup_GetEnvironmentId(void)');k=t.index(a,i);t=t[:k]+'    if (gMapHeader.regionMapSectionId == MAPSEC_GALAXY_ROUTE)\n        return BATTLE_ENVIRONMENT_SPACE;\n\n'+t[k:]
        if 'region_map_sections.h' not in t:t=t.replace('#include "constants/items.h"','#include "constants/items.h"\n#include "constants/region_map_sections.h"',1)
        open(p,'w').write(t)
