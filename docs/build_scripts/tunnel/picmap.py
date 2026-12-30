"""Turns a whole picture (or several states of it) into tiles, palettes, blocks and a layout.
states: list of (picture, kind, behaviours); kind 0 = still, k = patch k-1; patches: list of (frames, period_h, period_w) laid on an 8-pixel grid"""
import sys,os,re,json;sys.path[:0]=['/home/claude/w']
import numpy as np
from PIL import Image
from coast_helpers import *
EN={}
for i,l in enumerate(re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)):EN.setdefault(l,i)
def merge(pics,limit):                                      # nearly equal colours become one, rare ones follow common ones
    u,n=np.unique(np.concatenate([p.reshape(-1,3) for p in pics]),axis=0,return_counts=True);o=np.argsort(-n);W_=np.array([.8,1.2,.7]);keep=[];mp={}
    for i in o:
        c=u[i].astype(float);b=min(((np.linalg.norm((c-k)*W_),j) for j,k in enumerate(keep)),default=(1e9,0))
        if b[0]<limit:mp[tuple(int(v) for v in u[i])]=tuple(int(v) for v in keep[b[1]])
        else:keep.append(c)
    out=[]
    for p in pics:
        q=p.copy()
        for a,b in mp.items():q[(p==np.array(a)).all(-1)]=b
        out.append(q)
    print('colours',len(u),'->',len(keep));return out
def make(states,patches,origin,walk,beh,dark,seed=0,limit=0):
    if limit:
        n=len(states);fl=[f for p in patches for f in p];q=merge([s[0] for s in states]+[np.array(f) for f in fl],limit);states=[(q[i],)+tuple(states[i][1:]) for i in range(n)];it=iter(q[n:]);patches=[[next(it) for _ in p] for p in patches]
    """origin(k): where patch k starts, in pixels, for every cell x,y"""
    H,W=[v//16 for v in states[0][0].shape[:2]];full=np.ones((8,8),bool)
    S_=set();key=lambda q:frozenset(tuple(int(v) for v in t) for t in q.reshape(-1,3))
    for fr in patches:
        fh,fw=fr[0].shape[:2]
        for r in range(0,fh,8):
            for c in range(0,fw,8):S_.add(key(np.stack([f[r:r+8,c:c+8] for f in fr])))
    cells=[(0,x,y) for y in range(H) for x in range(W)]
    for s in range(1,len(states)):
        a,b=states[s][0],states[0][0];ka,kb=states[s][1],states[0][1]
        cells+=[(s,x,y) for y in range(H) for x in range(W) if (a[y*16:y*16+16,x*16:x*16+16]!=b[y*16:y*16+16,x*16:x*16+16]).any() or (ka[y*16:y*16+16,x*16:x*16+16]!=kb[y*16:y*16+16,x*16:x*16+16]).any()]
    def parts(s,x,y):
        a,w=states[s][0],states[s][1]
        for i in range(4):r=(slice(y*16+i//2*8,y*16+i//2*8+8),slice(x*16+i%2*8,x*16+i%2*8+8));yield i,a[r],int(w[r][0,0])
    for c in cells:
        for i,q,w in parts(*c):
            if not w:S_.add(key(q))
    best=None
    for sd in range(40):                                  # several orders of packing, the shortest wins
        r=np.random.RandomState(sd);P=[]
        for s in sorted(S_,key=lambda q:(-len(q)+(r.rand()*3 if sd else 0),sorted(q))):
            assert len(s)<=15,len(s);b=[(len(s-p),len(p),k) for k,p in enumerate(P) if len(p|s)<=15]
            if b:P[min(b)[2]]|=s
            else:P.append(set(s))
        if best is None or len(P)<len(best):best=P
    PALS=[sorted(p) for p in best];print('palettes',[len(p) for p in PALS]);assert len(PALS)<=13
    def pick(s):return next(k for k,v in enumerate(PALS) if s<=set(v))
    def enc(q,p):L={c:i+1 for i,c in enumerate(PALS[p])};return np.array([[L[tuple(int(v) for v in t)] for t in r] for r in q],np.uint8)
    TS=[np.zeros((8,8),np.uint8)];AN=[[] for _ in range(max([len(f) for f in patches] or [1]))];base=[];ppal=[]
    runs=[]
    for fr in patches:
        fh,fw=fr[0].shape[:2];base.append(len(TS));pp=[];F=[[] for _ in fr]
        for r in range(0,fh,8):
            for c in range(0,fw,8):
                p=pick(key(np.stack([f[r:r+8,c:c+8] for f in fr])));pp.append(p)
                for k,f in enumerate(fr):F[k].append(enc(f[r:r+8,c:c+8],p))
        ppal.append(pp);TS+=F[0];runs.append(F)
    seen={TS[0].tobytes():0}
    def tl(q):
        p=pick(key(q));z=enc(q,p)
        for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
            if v.tobytes() in seen:return seen[v.tobytes()]|f|p<<12
        TS.append(z);seen[z.tobytes()]=len(TS)-1;return len(TS)-1|p<<12
    PM=[[0]*12];A=[0];IX={(tuple([0]*12),0):0};g=np.zeros((H,W),int);LOW=[{} for _ in states]
    for s,x,y in cells:
        e=[0]*12
        for i,q,w in parts(s,x,y):
            if w:
                ox,oy=origin(s,w-1,x,y);fw=patches[w-1][0].shape[1]//8;n=(y*2+i//2-oy//8)*fw+(x*2+i%2-ox//8);e[i]=(base[w-1]+n)|ppal[w-1][n]<<12
            else:e[i]=tl(q)
        b=EN[beh(s,x,y)];k=(tuple(e),b)
        if k not in IX:IX[k]=len(PM);PM.append(e);A.append(b)
        if s:LOW[s][x,y]=(IX[k],walk(s,x,y))
        else:g[y,x]=IX[k]|(0 if walk(0,x,y) else 1)<<10|3<<12
    dk=tl(np.full((8,8,3),dark,np.uint8)) if any(tuple(dark) in p for p in PALS) else 0
    PM.append([dk]*4+[0]*8);A.append(0);BLACK=len(PM)-1|1<<10|3<<12
    print('tiles',len(TS),'blocks',len(PM),'changing',[len(l) for l in LOW]);assert len(TS)<=1008 and len(PM)<=1023
    return dict(TS=TS,PM=PM,A=A,PALS=PALS,g=g,LOW=LOW,runs=runs,base=base,BLACK=BLACK,W=W,H=H)
def write(z,name,snake,lid,cb='NULL'):
    TS,PM,A,PALS=z['TS'],z['PM'],z['A'],z['PALS']
    def png(ts,path):
        n=len(ts);a=np.zeros(((n+15)//16*8,128),np.uint8)
        for i,t in enumerate(ts):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
        im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(path,bits=4)
    dirs=(f'data/tilesets/primary/{snake}',f'data/tilesets/secondary/{snake}_b');Z=np.zeros((8,8),np.uint8);pm=np.array(PM).astype('<u2');at=np.array(A).astype('<u2')
    for q,d in enumerate(dirs):
        os.makedirs(R+d+'/palettes',exist_ok=True)
        for k in range(16):p=[(0,0,0)]+(PALS[k] if k<len(PALS) else []);p+=[(0,0,0)]*(16-len(p));open(R+d+f'/palettes/{k:02d}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in p))
        t=TS[:512] if not q else TS[512:]+[Z]*16;t=t+[Z]*(-len(t)%16);png(t,R+d+'/tiles.png');m=pm[:512] if not q else pm[512:];a=at[:512] if not q else at[512:]
        if not len(m):m=np.zeros((1,12),'<u2');a=np.zeros(1,'<u2')
        m.tofile(R+d+'/metatiles.bin');a.tofile(R+d+'/metatile_attributes.bin')
    hd=open(R+'src/data/tilesets/headers.h').read();G=open(R+'src/data/tilesets/graphics.h').read();MT=open(R+'src/data/tilesets/metatiles.h').read()
    for n,p,sec,c in((name,dirs[0],'FALSE',cb),(name+'B',dirs[1],'TRUE','NULL')):
        if f'gTileset_{n} =' in hd:continue
        hd=hd.replace('const struct Tileset gTileset_EvermereOutdoors =',f'const struct Tileset gTileset_{n} =\n{{\n    .isCompressed = FALSE,\n    .isSecondary = {sec},\n    .tiles = gTilesetTiles_{n},\n    .palettes = gTilesetPalettes_{n},\n    .metatiles = gMetatiles_{n},\n    .metatileAttributes = gMetatileAttributes_{n},\n    .callback = {c},\n}};\n\nconst struct Tileset gTileset_EvermereOutdoors =')
        i=G.index('const u32 gTilesetTiles_EvermereOutdoors[]');G=G[:i]+f'const u32 gTilesetTiles_{n}[] = INCGFX_U32("{p}/tiles.png", ".4bpp");\nconst u16 ALIGNED(4) gTilesetPalettes_{n}[][16] =\n{{\n'+''.join(f'    INCGFX_U16("{p}/palettes/{k:02d}.pal", ".gbapal"),\n' for k in range(16))+'};\n\n'+G[i:]
        i=MT.index('const u16 gMetatiles_EvermereOutdoors[]');MT=MT[:i]+f'const u16 gMetatiles_{n}[] = INCBIN_U16("{p}/metatiles.bin");\nconst u16 gMetatileAttributes_{n}[] = INCBIN_U16("{p}/metatile_attributes.bin");\n'+MT[i:]
    open(R+'src/data/tilesets/headers.h','w').write(hd);open(R+'src/data/tilesets/graphics.h','w').write(G);open(R+'src/data/tilesets/metatiles.h','w').write(MT)
    f=R+'data/layouts/layouts.json';j=json.load(open(f));l=dict(id=lid,name=name+'_Layout',width=z['W'],height=z['H'],primary_tileset='gTileset_'+name,secondary_tileset='gTileset_'+name+'B',border_filepath=f'data/layouts/{name}/border.bin',blockdata_filepath=f'data/layouts/{name}/map.bin',layout_version='emerald')
    i=[i for i,x in enumerate(j['layouts']) if x.get('id')==lid]
    if i:j['layouts'][i[0]]=l
    else:j['layouts'].append(l)
    json.dump(j,open(f,'w'),indent=2);os.makedirs(R+f'data/layouts/{name}',exist_ok=True);z['g'].astype('<u2').tofile(R+f'data/layouts/{name}/map.bin');np.array([z['BLACK']]*4).astype('<u2').tofile(R+f'data/layouts/{name}/border.bin')
    os.makedirs(R+dirs[0]+'/anim',exist_ok=True)
    for k,F in enumerate(z['runs']):q=np.array(F,np.uint8).reshape(-1,64);(q[:,0::2]|q[:,1::2]<<4).astype(np.uint8).tofile(R+dirs[0]+f'/anim/{k}.bin')
SM=lambda D:''.join(f'\tsetmetatile {x}, {y}, {v}, {"FALSE" if w else "TRUE"}\n' for (x,y),(v,w) in sorted(D.items(),key=lambda q:(q[0][1],q[0][0])))
