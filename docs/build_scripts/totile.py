# image(s) -> native expansion tileset pair (primary+secondary) and metatile ids
import numpy as np,os,re
from PIL import Image
R='/home/claude/repo/'
F=[lambda t:t,lambda t:t[:,::-1],lambda t:t[::-1],lambda t:t[::-1,::-1]]
EN=re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)
W2=np.sqrt(np.array([2,4,1.5],np.float32))
def convert(imgs,seeds=30,maxtiles=1015,K=13):
    ims={k:(np.array(v.convert('RGB'))>>3).astype(int) for k,v in imgs.items()}
    tl=[];idx={};ref={}
    for n,a in ims.items():
        h,w=a.shape[0]//8,a.shape[1]//8;r=np.zeros((h,w,2),int)
        for y in range(h):
            for x in range(w):
                t=a[y*8:y*8+8,x*8:x*8+8];ks=[f(t).tobytes() for f in F];k=min(ks);f=ks.index(k)
                if k not in idx:idx[k]=len(tl);tl.append(F[f](t).copy())
                r[y,x]=idx[k],f
        ref[n]=r
    tl=np.array(tl);N=len(tl);assert N<=maxtiles,N
    allc,inv=np.unique(tl.reshape(-1,3),axis=0,return_inverse=True);inv=inv.reshape(N,64);nc=len(allc);C=allc.astype(np.float32)*W2;D2=((C[:,None]-C[None])**2).sum(2)
    cnt=np.zeros(N);[np.add.at(cnt,r[...,0].ravel(),1) for r in ref.values()]
    h=np.stack([np.bincount(inv[i],minlength=nc) for i in range(N)]).astype(np.float32);hw=h*np.sqrt(cnt)[:,None].astype(np.float32)
    best=None
    for s in range(seeds):
        r=np.random.RandomState(s);P=[list(np.where(h[i]>0)[0][:15]) for i in r.permutation(N)[:K]];P+=[P[0]]*(K-len(P));last=1e18
        for it in range(40):
            E=np.stack([D2[:,p].min(1) for p in P]);cost=hw@E.T;asg=cost.argmin(1);tot=cost.min(1).sum()
            if it>8 and tot>last*.9995:break
            last=tot
            for k in range(K):
                m=asg==k
                if not m.any():P[k]=list(np.where(h[cost.min(1).argmax()]>0)[0][:15]);continue
                u=hw[m].sum(0);cand=np.where(u>0)[0];S=[];cur=np.full(nc,4000.,np.float32)
                for _ in range(min(15,len(cand))):
                    b=cand[(u[cand][:,None]*np.maximum(cur[cand][:,None]-D2[np.ix_(cand,cand)],0)).sum(0).argmax()];S.append(b);cur=np.minimum(cur,D2[:,b])
                P[k]=S
        if best is None or last<best[0]:best=(last,P,asg)
    last,P,asg=best;pal=np.zeros((13,16,3),int)
    for k,p in enumerate(P):pal[k,1:1+len(p)]=allc[p]
    T=np.stack([(D2[inv[i]][:,P[asg[i]]].argmin(1)+1).reshape(8,8) for i in range(N)]).astype(np.uint8)
    err=np.mean([np.sqrt(D2[inv[i],np.array(P[asg[i]])[T[i].ravel()-1]].mean()) for i in range(N)])
    ent={n:(r[...,0]+1)|(r[...,1]<<10)|(asg[r[...,0]]<<12) for n,r in ref.items()}
    print('tiles',N,'colours',nc,'mean rms/31 %.2f'%err);return T,pal,ent
class Meta:
    def __init__(s):s.k={};s.m=[];s.b=[]
    def add(s,e,x,y,b='MB_NORMAL',uniq=None):
        w=[int(e[y*2+j,x*2+i]) for j in(0,1) for i in(0,1)];k=(tuple(w),b,uniq)
        if k not in s.k:s.k[k]=len(s.m);s.m.append(w+[0]*8);s.b.append(EN.index(b))
        return s.k[k]
def png(ts,path):
    a=np.zeros(((len(ts)+15)//16*8,128),np.uint8)
    for i,t in enumerate(ts):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
    im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(path,bits=4)
def install(names,dirs,T,pal,M):
    allT=[np.zeros((8,8),np.uint8)]+list(T);allT+=[np.zeros((8,8),np.uint8)]*max(0,528-len(allT));mt=M.m+[[0]*12]*(1024-len(M.m));bh=M.b+[0]*(1024-len(M.b));assert len(mt)==1024
    f=R+'src/data/tilesets/';H,G,Q=[open(f+n).read() for n in('headers.h','graphics.h','metatiles.h')]
    for sec,(name,d) in enumerate(zip(names,dirs)):
        p=R+'data/tilesets/'+d;os.makedirs(p+'/palettes',exist_ok=True);png(allT[512:] if sec else allT[:512],p+'/tiles.png');s=slice(sec*512,sec*512+512)
        np.array(mt[s],'<u2').tofile(p+'/metatiles.bin');np.array(bh[s],'<u2').tofile(p+'/metatile_attributes.bin')
        for k in range(16):
            q=pal[k] if k<13 else np.zeros((16,3),int);open(p+f'/palettes/{k:02d}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v)*8 for v in c) for c in q))
        if f'gTileset_{name} ' in H:continue
        i=H.index('const struct Tileset gTileset_EvermereTown ');H=H[:i]+f'const struct Tileset gTileset_{name} =\n{{\n    .isCompressed = FALSE,\n    .isSecondary = {"TRUE" if sec else "FALSE"},\n    .tiles = gTilesetTiles_{name},\n    .palettes = gTilesetPalettes_{name},\n    .metatiles = gMetatiles_{name},\n    .metatileAttributes = gMetatileAttributes_{name},\n    .callback = NULL,\n}};\n\n'+H[i:]
        i=G.index('const u32 gTilesetTiles_EvermereTown[]');G=G[:i]+f'const u32 gTilesetTiles_{name}[] = INCGFX_U32("data/tilesets/{d}/tiles.png", ".4bpp");\nconst u16 ALIGNED(4) gTilesetPalettes_{name}[][16] =\n{{\n'+''.join(f'    INCGFX_U16("data/tilesets/{d}/palettes/{k:02d}.pal", ".gbapal"),\n' for k in range(16))+'};\n\n'+G[i:]
        i=Q.index('const u16 gMetatiles_EvermereTown[]');Q=Q[:i]+f'const u16 gMetatiles_{name}[] = INCBIN_U16("data/tilesets/{d}/metatiles.bin");\nconst u16 gMetatileAttributes_{name}[] = INCBIN_U16("data/tilesets/{d}/metatile_attributes.bin");\n'+Q[i:]
    for n,t in(('headers.h',H),('graphics.h',G),('metatiles.h',Q)):open(f+n,'w').write(t)
def addmap(name,lid,mid,blk,border,tiles,base,**ov):
    import json
    for d in('layouts','maps'):os.makedirs(R+f'data/{d}/{name}',exist_ok=True)
    np.asarray(blk).astype('<u2').tofile(R+f'data/layouts/{name}/map.bin');np.array([border]*4,'<u2').tofile(R+f'data/layouts/{name}/border.bin')
    p=R+'data/layouts/layouts.json';j=json.load(open(p));l=dict(next(x for x in j['layouts'] if x.get('id')=='LAYOUT_PETALBURG_CITY'))
    l.update(id=lid,name=name+'_Layout',width=blk.shape[1],height=blk.shape[0],primary_tileset='gTileset_'+tiles[0],secondary_tileset='gTileset_'+tiles[1],border_filepath=f'data/layouts/{name}/border.bin',blockdata_filepath=f'data/layouts/{name}/map.bin')
    j['layouts']=[x for x in j['layouts'] if x.get('id')!=lid]+[l];json.dump(j,open(p,'w'),indent=2)
    m=json.load(open(R+f'data/maps/{base}/map.json'));m.pop('shared_events_map',None);m.pop('shared_scripts_map',None);m.update(id=mid,name=name,layout=lid,connections=None,warp_events=[],coord_events=[],bg_events=[],object_events=[],show_map_name=False);m.update(ov);json.dump(m,open(R+f'data/maps/{name}/map.json','w'),indent=2)
    p=R+'data/maps/map_groups.json';g=json.load(open(p));k=g['group_order'][0]
    if name not in g[k]:g[k].append(name);json.dump(g,open(p,'w'),indent=2)
    p=R+'data/event_scripts.s';t=open(p).read();a='\t.include "data/maps/EvermereLakeside/scripts.inc"'
    if f'maps/{name}/' not in t:t=t.replace(a,a+f'\n\t.include "data/maps/{name}/scripts.inc"');open(p,'w').write(t)
