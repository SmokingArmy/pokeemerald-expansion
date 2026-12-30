"""Signal Platform into the game: tiles, blocks, map, antenna frames"""
import sys,json,re,os;sys.path[:0]=['/home/claude/w','/home/claude/w/signal','/home/claude/w/coast']
import sigart as art;from sigart import *
from coast_helpers import R,ed
EN={}
for i,l in enumerate(re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)):EN.setdefault(l,i)
G0,T0=scene(False);G1,T1=scene(True);GR,I=art.SOLID;OBJ=GR[...,3]>0
FR=[scene(False)[1]]+[scene(True,t)[1] for t in range(8)]
DX,DY,DW,DH=368,256,8,7                                  # the antenna, in tiles of 8
tiles=lambda a:[(y,x,a[y*8:y*8+8,x*8:x*8+8]) for y in range(H*2) for x in range(W*2)]
cs=lambda q:frozenset(tuple(int(v) for v in c) for c in q[q[...,3]>0][:,:3])
# colours that are nearly the same become the same, the rare one gives way, until seven palettes are enough
AL=[G0,G1,T0,T1]+FR;u,cn=np.unique(np.concatenate([x[x[...,3]>0][:,:3] for x in AL]),axis=0,return_counts=True);KEEPC={C(c) for c in('202830','f0f8f8','48d8f0','c84038')}
COL={tuple(int(v) for v in c):int(n) for c,n in zip(u,cn)};MAP={c:c for c in COL};print('colours',len(COL))
def pack():
    S_=set();dc=frozenset(MAP[c] for f in FR for c in cs(f[DY:DY+DH*8,DX:DX+DW*8]));
    for s in RAW:S_.add(frozenset(MAP[c] for c in s))
    if len(dc)>15 or max(map(len,S_))>15:return None
    best=None
    for sd in range(40):
        r=np.random.RandomState(sd);P=[set(dc)]
        for s in sorted(S_,key=lambda s:(-len(s)-r.rand()*3*(sd>0),sorted(s))):
            b_=[(len(s-p),r.rand(),k) for k,p in enumerate(P) if len(s|p)<=15]
            if b_:P[min(b_)[2]]|=s
            else:P.append(set(s))
        if best is None or len(P)<len(best):best=P
    return best
RAW={cs(q) for x in(G0,G1,T0,T1) for _,_,q in tiles(x)}-{frozenset()}
while True:
    best=pack()
    if best and len(best)<=7:break
    L=[c for c in COL if MAP[c]==c];w=np.array([1.4,2,1.4]);bst=None
    for i,c in enumerate(L):
        for d in L[:i]:
            lo,hi=(c,d) if COL[c]<COL[d] else (d,c)
            if lo in KEEPC:
                if hi in KEEPC:continue
                lo,hi=hi,lo
            e=float((((np.array(c)-np.array(d))**2)*w).sum())*min(COL[lo],400)**.35
            if bst is None or e<bst[0]:bst=(e,lo,hi)
    _,lo,hi=bst;COL[hi]+=COL[lo]
    for k in MAP:
        if MAP[k]==lo:MAP[k]=hi
print('colours left',len(set(MAP.values())),'palettes',[len(p) for p in best])
def remap(x):
    o=x.copy();
    for c,d in MAP.items():
        if c!=d:o[(x[...,:3]==c).all(2)&(x[...,3]>0),:3]=d
    return o
G0,G1,T0,T1=map(remap,(G0,G1,T0,T1));FR=[remap(f) for f in FR];P=[sorted(p) for p in best]
PN=lambda s,force=None:next(k for k,p in enumerate(P) if s<=set(p)) if force is None else force
def enc(q,k):
    z=np.zeros((8,8),np.uint8);L={c:i+1 for i,c in enumerate(P[k])}
    for y,x in np.argwhere(q[...,3]>0):z[y,x]=L[tuple(int(v) for v in q[y,x,:3])]
    return z
AN=[[enc(f[DY+r*8:DY+r*8+8,DX+c*8:DX+c*8+8],0) for r in range(DH) for c in range(DW)] for f in FR]
TS=[np.zeros((8,8),np.uint8)]+AN[0];seen={TS[0].tobytes():0}
def tl(q):
    s=cs(q)
    if not s:return 0
    k=PN(s);z=enc(q,k)
    for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
        if v.tobytes() in seen and seen[v.tobytes()]:return 512+seen[v.tobytes()]|f|(6+k)<<12
    c=np.array([(0,0,0)]+P[k])[z] if len(z) else None    # nearly the same as one we have, in the same colours
    for t_,k_,c_,z_ in NEAR:
        if k_!=k:continue
        for f,v,cv in((0,z_,c_),(1024,z_[:,::-1],c_[:,::-1])):
            if ((v>0)==(z>0)).all() and ((cv-c)**2).sum()<TOL:FOLD.append(1);return 512+t_|f|(6+k)<<12
    NEAR.append((len(TS),k,c,z))
    TS.append(z);seen[z.tobytes()]=len(TS)-1;return 512+len(TS)-1|(6+k)<<12
NEAR=[];FOLD=[];TOL=float(os.environ.get('TOL','40000'))
SEAE=[int(v) for v in SM.P.meta[97*12:97*12+4]];PM,PA,IX=[],[],{}
rect=lambda x0,y0,x1,y1:{(x,y) for y in range(y0,y1+1) for x in range(x0,x1+1)}
deckc=rect(*DK);dockc=rect(17,32,18,33)
def block(e,b):
    k=(tuple(e),b)
    if k not in IX:IX[k]=len(PM);PM.append(list(e));PA.append(b)
    return 512+IX[k]
quad=lambda a,x,y:[a[y*16+j*8:y*16+j*8+8,x*16+i*8:x*16+i*8+8] for j in(0,1) for i in(0,1)]
def cell(G,T,x,y):
    g=quad(G,x,y);t=quad(T,x,y);e=[0]*12;wet=False
    for i in range(4):
        full=(g[i][...,3]>0).all()
        if full:e[i]=tl(g[i])
        else:e[i]=SEAE[i];e[4+i]=tl(g[i]);wet=True
        yy,xx=y*2+i//2-DY//8,x*2+i%2-DX//8
        if 0<=yy<DH and 0<=xx<DW:e[8+i]=512+1+yy*DW+xx|6<<12
        else:e[8+i]=tl(t[i])
    if e[4:]==[0]*8 and wet and e[:4]==SEAE:return 97,wet
    land=(I[y*16:y*16+16,x*16:x*16+16]).mean()>.55
    return block(e,EN['MB_NORMAL'] if land or not wet else EN['MB_OCEAN_WATER']),wet
m=np.zeros((H,W),int);swaps=[]
for y in range(H):
    for x in range(W):
        if (x,y) in art.ROCKS:m[y,x]=art.ROCKS[x,y]|1<<10|3<<12;continue
        i,wet=cell(G0,T0,x,y);land=I[y*16:y*16+16,x*16:x*16+16].mean()>.55;ob=OBJ[y*16:y*16+16,x*16:x*16+16]
        if (x,y) in deckc:
            solid=x in(DK[0],DK[2]) or y==DK[1] or (y==DK[3] and x not in GATE) or ob.mean()>.2;el=3
        elif (x,y) in dockc:solid=0;el=3
        elif land:solid=(ob.mean()>.2 and not (I&~OBJ)[y*16:y*16+16,x*16:x*16+16].mean()>.5);el=3
        else:
            g=G0[y*16:y*16+16,x*16:x*16+16,3]>0;sand=I[y*16:y*16+16,x*16:x*16+16].any() or ((g&~ob).any() and not ob.any() and y<DK[1]-0 or (g.any() and x>30 and y<22) or (x<11 and y>32 and g.any()))
            solid=g.mean()>.12 and not sand;el=1
        m[y,x]=i|int(bool(solid))<<10|(3 if solid else el)<<12
        j,_=cell(G1,T1,x,y)
        if j!=i and not(DX//16<=x<(DX+DW*8)//16 and DY//16<=y<=(DY+DH*8-1)//16):swaps.append((x,y,j,int(bool(solid))))
m[0,34:]|=1<<10
print('tiles',len(TS),'blocks',len(PM),'changes when lit',swaps);assert len(TS)<=512 and len(PM)<=512
sys.path[:0]=['/home/claude/w/tgym']
def png(ts,path):
    n=len(ts);a=np.zeros(((n+15)//16*8,128),np.uint8)
    for i,t in enumerate(ts):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
    im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(path,bits=4)
q='data/tilesets/secondary/signal_platform';os.makedirs(R+q+'/palettes',exist_ok=True);os.makedirs(R+q+'/anim',exist_ok=True)
for k in range(16):
    if 6<=k<6+len(P):p=[(0,0,0)]+P[k-6]
    else:p=[(0,0,0)]
    p=p+[(0,0,0)]*(16-len(p));open(R+q+f'/palettes/{k:02d}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in p))
png(TS,R+q+'/tiles.png');np.array(PM).astype('<u2').tofile(R+q+'/metatiles.bin');np.array(PA).astype('<u2').tofile(R+q+'/metatile_attributes.bin')
z=np.array(AN).reshape(-1,64);(z[:,0::2]|z[:,1::2]<<4).astype(np.uint8).tofile(R+q+'/anim/antenna.bin')
hd=open(R+'src/data/tilesets/headers.h').read();Gh=open(R+'src/data/tilesets/graphics.h').read();MT=open(R+'src/data/tilesets/metatiles.h').read();n='SignalPlatform'
if f'gTileset_{n} =' not in hd:
    hd=hd.replace('const struct Tileset gTileset_EvermereOutdoors =',f'const struct Tileset gTileset_{n} =\n{{\n    .isCompressed = FALSE,\n    .isSecondary = TRUE,\n    .tiles = gTilesetTiles_{n},\n    .palettes = gTilesetPalettes_{n},\n    .metatiles = gMetatiles_{n},\n    .metatileAttributes = gMetatileAttributes_{n},\n    .callback = InitTilesetAnim_{n},\n}};\n\nconst struct Tileset gTileset_EvermereOutdoors =',1)
    i=Gh.index('const u32 gTilesetTiles_EvermereOutdoors[]');Gh=Gh[:i]+f'const u32 gTilesetTiles_{n}[] = INCGFX_U32("{q}/tiles.png", ".4bpp");\nconst u16 ALIGNED(4) gTilesetPalettes_{n}[][16] =\n{{\n'+''.join(f'    INCGFX_U16("{q}/palettes/{k:02d}.pal", ".gbapal"),\n' for k in range(16))+'};\n\n'+Gh[i:]
    i=MT.index('const u16 gMetatiles_EvermereOutdoors[]');MT=MT[:i]+f'const u16 gMetatiles_{n}[] = INCBIN_U16("{q}/metatiles.bin");\nconst u16 gMetatileAttributes_{n}[] = INCBIN_U16("{q}/metatile_attributes.bin");\n'+MT[i:]
    open(R+'src/data/tilesets/headers.h','w').write(hd);open(R+'src/data/tilesets/graphics.h','w').write(Gh);open(R+'src/data/tilesets/metatiles.h','w').write(MT)
ed('include/tileset_anims.h',('void InitTilesetAnim_TideGym(void);','void InitTilesetAnim_TideGym(void);\nvoid InitTilesetAnim_SignalPlatform(void);'))
ed('src/tileset_anims.c',('void InitTilesetAnim_General(void)\n',f'''// Signal Platform: the antenna turns once the station has power. build_scripts/signal/inst.py writes antenna.bin.
#define ANTENNA_TILES {DW*DH}
static const u16 sTilesetAnims_Antenna[] = INCBIN_U16("data/tilesets/secondary/signal_platform/anim/antenna.bin");

static void TilesetAnim_SignalPlatform(u16 timer)
{{
    if (timer % 14 == 0 && VarGet(VAR_SIGNAL_STATE) >= 4)
        AppendTilesetAnimToBuffer(sTilesetAnims_Antenna + (1 + (timer / 14) % 8) * ANTENNA_TILES * TILE_SIZE_4BPP / 2, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(NUM_TILES_IN_PRIMARY + 1)), ANTENNA_TILES * TILE_SIZE_4BPP);
}}

void InitTilesetAnim_SignalPlatform(void)
{{
    sSecondaryTilesetAnimCounter = 0;
    sSecondaryTilesetAnimCounterMax = 112;
    sSecondaryTilesetAnimCallback = TilesetAnim_SignalPlatform;
}}

void InitTilesetAnim_General(void)
'''))
f=R+'data/layouts/layouts.json';j=json.load(open(f))
if not any(l.get('id')=='LAYOUT_SIGNAL_PLATFORM' for l in j['layouts']):j['layouts'].append(dict(id='LAYOUT_SIGNAL_PLATFORM',name='SignalPlatform_Layout',width=W,height=H,primary_tileset='gTileset_TidehavenHarbor',secondary_tileset='gTileset_SignalPlatform',border_filepath='data/layouts/SignalPlatform/border.bin',blockdata_filepath='data/layouts/SignalPlatform/map.bin',layout_version='emerald'));json.dump(j,open(f,'w'),indent=2)
os.makedirs(R+'data/layouts/SignalPlatform',exist_ok=True);m.astype('<u2').tofile(R+'data/layouts/SignalPlatform/map.bin');np.array([97|1<<10|1<<12]*4).astype('<u2').tofile(R+'data/layouts/SignalPlatform/border.bin')
json.dump(swaps,open('/home/claude/w/signal/swaps.json','w'));np.save('/home/claude/w/signal/map.npy',m)
a=np.array(Image.open('/tmp/fr/sig1.png'));
for q_ in(G1,T1):k_=q_[...,3]>0;a[k_]=q_[k_][:,:3]
Image.fromarray(a).crop((192,240,640,560)).resize((1344,960),0).save('/tmp/fr/sigq.png')
i=Image.fromarray(a);d=ImageDraw.Draw(i,'RGBA')
for y in range(H):
    for x in range(W):
        c=m[y,x]>>10&3;e=m[y,x]>>12
        if c:d.rectangle((x*16,y*16,x*16+15,y*16+15),fill=(255,0,0,80))
        elif e==3:d.rectangle((x*16,y*16,x*16+15,y*16+15),fill=(255,255,0,70))
i.save('/tmp/fr/sigc.png')
