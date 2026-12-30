"""Map builder: three layers of 8x8 tile entries. New art is cut, coloured and stored; old blocks of a neighbour map can be kept."""
import sys,re,json,os;sys.path[:0]=['/home/claude/w']
from mapr import *
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
C=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
_a=np.array(Image.open('/mnt/user-data/uploads/b4c0dd78-image.png').convert('RGB'));_b=np.array(Image.open('/mnt/user-data/uploads/a034d183-image.png'))
def A(x0,y0,x1,y1,trim=1,fill=1):                      # sheet A, white ground
    q=_a[y0:y1,x0:x1];m=(q<250).any(2);m=nd.binary_fill_holes(m) if fill else m;return cut(q,m) if trim else (q.copy(),m)
def B(x0,y0,x1,y1,trim=1,thr=200):                     # sheet B, with alpha; soft shadows left out
    q=_b[y0:y1,x0:x1];m=q[...,3]>thr;return cut(q[...,:3],m) if trim else (q[...,:3].copy(),m)
def cut(q,m):
    l,n=nd.label(m,np.ones((3,3)));s=np.bincount(l.ravel());s[0]=0;m=m&(s[l]>=6);y,x=np.nonzero(m);s=(slice(y.min(),y.max()+1),slice(x.min(),x.max()+1));return q[s].copy(),m[s]
def rgba(i):a=np.array(i);return a[...,:3],a[...,3]>0
W3=np.array([1.18,1.41,1.18])
class Kit:
    def __init__(s,prim,sec,keep=()):
        s.PT=TS('gTileset_'+prim);s.ST=TS('gTileset_'+sec);f=lambda t:np.concatenate([np.asarray(t.tiles).astype(np.uint8),np.zeros((max(0,512-len(t.tiles)),8,8),np.uint8)])[:512]
        s.T=np.concatenate([f(s.PT),f(s.ST)]);m=lambda t:np.vstack([np.asarray(t.meta).reshape(-1,12),np.zeros((512,12),'<u2')])[:512].astype(int);a=lambda t:np.r_[np.asarray(t.attr),np.zeros(512,int)][:512].astype(int)
        s.M=np.vstack([m(s.PT),m(s.ST)]);s.A=np.r_[a(s.PT),a(s.ST)];s.pal={k:np.array((s.PT if k<6 else s.ST).pals[k],float) for k in range(13)}
        s.keep={int(k) for k in keep}|{0};tl={int(v)&1023 for k in s.keep for v in s.M[k]}|{0};s.kp={int(v)>>12 for k in s.keep for v in s.M[k] if int(v)&1023}
        for k in range(1,1024):
            if k not in s.keep:s.M[k]=0;s.A[k]=0
        for k in range(1,1024):
            if k not in tl:s.T[k]=0
        s.free=[k for k in list(range(1,1008)) if k not in tl and k!=512];s.fm=[k for k in range(1,1024) if k not in s.keep and k!=512];s.seen={}
        for k in sorted(tl):
            if s.T[k].any():s.seen.setdefault(s.T[k].tobytes(),k)
        s.idx={};[s.idx.setdefault((tuple(int(v) for v in s.M[k]),int(s.A[k])),k) for k in sorted(s.keep)];s.conf=[];s.err={}
        print('kept blocks',len(s.keep),'tiles',len(tl),'colours',sorted(s.kp),'free tiles',len(s.free),'blocks',len(s.fm))
    def px(s,e):z=s.T[e&1023];z=z[:,::-1] if e>>10&1 else z;return z[::-1] if e>>11&1 else z
    def tile(s,z,p):
        z=z.astype(np.uint8)
        if not z.any():return 0
        for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
            if v.tobytes() in s.seen:return s.seen[v.tobytes()]|f|p<<12
        if getattr(s,'tol',0):                         # near enough to a picture we have: water edges
            L=s.wt=getattr(s,'wt',[]);
            if L:
                n_=(np.stack([q for q,_ in L])!=z).sum((1,2));i=int(n_.argmin())
                if n_[i]<=s.tol:return L[i][1]|p<<12
            if s.free:
                k=s.free.pop(0);s.T[k]=z;s.seen[z.tobytes()]=k
                for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):L.append((v.copy(),k|f))
                return k|p<<12
        if getattr(s,'tolc',0):                        # buildings: a picture that looks the same in these colours will do
            L=s.wc=getattr(s,'wc',{});L=L.setdefault(p,[]);c=s.pal[p]
            if L:
                S_=np.stack([q for q,_ in L]);ok=((S_>0)==(z>0)).all((1,2));e=(((c[S_]-c[z])**2).sum(-1)).mean((1,2))+1e9*~ok;i=int(e.argmin())
                if e[i]<s.tolc**2:s.fold=getattr(s,'fold',0)+1;return L[i][1]|p<<12
            if s.free:
                k=s.free.pop(0);s.T[k]=z;s.seen[z.tobytes()]=k
                for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):L.append((v.copy(),k|f))
                return k|p<<12
        if not s.free:s.over=getattr(s,'over',0)+1;return 1|p<<12
        k=s.free.pop(0);s.T[k]=z;s.seen[z.tobytes()]=k;return k|p<<12
    def reserve(s,n,lo=1):                             # a run of tiles for something that moves
        k=next(t for t in range(lo,1008-n) if all(t+j in s.freeset() for j in range(n)));[s.free.remove(k+j) for j in range(n)];return k
    def freeset(s):return set(s.free)
    def colors(s,p,arts,fix=None,n=15,seeds=8):        # one palette for a group of pictures
        zz=[]
        for a,m in arts:u,c=np.unique(a[m].astype(float),axis=0,return_counts=True);zz.append(np.repeat(u,np.ceil(np.sqrt(c/c.sum()*4000)).astype(int),0))
        X=np.concatenate(zz)*W3;best=None;fx=np.array(fix,float) if fix else np.zeros((0,3));Y=X[((X[:,None]-(fx*W3)[None])**2).sum(2).min(1)>120] if len(fx) else X
        for sd in range(seeds):
            np.random.seed(sd);c,l=kmeans2(Y,min(n-len(fx),len(np.unique(Y,axis=0))),minit='++',seed=sd,iter=60);e=((Y-c[l])**2).sum(1).mean()
            if best is None or e<best[0]:best=(e,c)
        c=np.r_[fx,np.round(best[1]/W3/8).clip(0,31)*8];q=np.zeros((16,3));q[1:1+len(c)]=c;s.pal[p]=q;s.used=getattr(s,'used',{});s.used[p]=len(c);print('palette',p,'rms %.1f'%best[0]**.5)
    def enc(s,a,m,p):
        n=getattr(s,'used',{}).get(p,15);c=s.pal[p][1:1+n]*W3;return np.where(m,((a.astype(float)[...,None,:]*W3-c)**2).sum(-1).argmin(-1)+1,0).astype(np.uint8)
    def map(s,w,h,lawn):s.w,s.h=w,h;s.L=np.zeros((3,h*2,w*2),int);s.L[0]=np.tile(np.array(lawn).reshape(2,2),(h,w));s.col=np.zeros((h,w),int);s.att=np.zeros((h,w),int);s.elev=np.full((h,w),3);s.block=np.zeros((h,w),int)-1;s.busy=np.zeros((h,w),bool)
    def put(s,l,ty,tx,e,why=''):                       # one entry; the same colours melt together, others go one layer up
        if not(0<=ty<s.h*2 and 0<=tx<s.w*2) or not e&1023:return
        o=int(s.L[l,ty,tx]);z=s.px(e)
        if not o&1023 or z.all():
            s.L[l,ty,tx]=e;
            return
        if o>>12==e>>12:s.L[l,ty,tx]=s.tile(np.where(z>0,z,s.px(o)),e>>12);return
        if l<1:return s.put(l+1,ty,tx,e,why)
        if l==1 and s.px(o).any() and not s.L[2,ty,tx]:s.conf.append((tx//2,ty//2,why,'up'));return s.put(2,ty,tx,e,why)
        s.conf.append((tx//2,ty//2,why,o>>12,e>>12));s.L[l,ty,tx]=e
    def draw(s,l,x,y,art,p,over=0,solid=None,name=''):  # x,y in pixels; over: that many pixel rows from the top go above people
        n0_=len(s.free);s.use_=getattr(s,'use_',{});a,m=art
        if y<0:a,m=a[-y:],m[-y:];over+=min(0,y)*1;y=0;over=max(0,over)
        if x<0:a,m=a[:,-x:],m[:,-x:];x=0
        if not m.any():return set()
        h,w=m.shape;X0,Y0=x//8*8,y//8*8;H=-(-(y+h-Y0)//8)*8;W=-(-(x+w-X0)//8)*8;Q=np.zeros((H,W),np.uint8);Q[y-Y0:y-Y0+h,x-X0:x-X0+w]=s.enc(a,m,p)
        for j in range(H//8):
            for i in range(W//8):
                z=Q[j*8:j*8+8,i*8:i*8+8]
                if z.any():s.put(2 if Y0+j*8<y+over else l,Y0//8+j,X0//8+i,s.tile(z,p),name)
        cells=set();cy0,cy1=Y0//16,(Y0+H-1)//16;R=np.zeros(((cy1+1)*16,((X0+W)//16+1)*16),bool);R[y:y+h,x:x+w]=m
        for cy in range(max(0,cy0),min(s.h,cy1+1)):
            for cx in range(max(0,X0//16),min(s.w,(X0+W-1)//16+1)):
                n=R[cy*16:cy*16+16,cx*16:cx*16+16].sum()
                if n:s.busy[cy,cx]=1;cells.add((cx,cy))
                if solid and n>solid and cy*16+8>=y+over:s.col[cy,cx]=1
        s.use_[name or p]=s.use_.get(name or p,0)+n0_-len(s.free);return cells
    def finish(s):
        d=np.zeros((s.h,s.w),int)
        for y in range(s.h):
            for x in range(s.w):
                if s.block[y,x]>=0:d[y,x]=s.block[y,x];continue
                e=[int(s.L[l,y*2+j,x*2+i]) for l in range(3) for j in(0,1) for i in(0,1)]
                for q in range(4):
                    if e[4+q] and s.px(e[4+q]).all():e[q]=e[4+q];e[4+q]=0
                k=(tuple(e),int(s.att[y,x]))
                if k not in s.idx:
                    if not s.fm:s.ovm=getattr(s,'ovm',0)+1;continue
                    i=s.fm.pop(0);s.idx[k]=i;s.M[i]=e;s.A[i]=k[1]
                d[y,x]=s.idx[k]|int(s.col[y,x])<<10|int(s.elev[y,x])<<12
        s.d=d;print('tiles left',len(s.free),'over',getattr(s,'over',0),'blocks left',len(s.fm),'over',getattr(s,'ovm',0),'conflicts',len(s.conf),s.conf[:14]);return d
    def show(s,path,z=1,walk=0,crop=None):
        O=np.zeros((s.h*16,s.w*16,3),np.uint8);P=np.stack([s.pal[k] for k in range(13)]+[np.zeros((16,3))]*3).clip(0,255).astype(np.uint8)
        for y in range(s.h):
            for x in range(s.w):
                e=s.M[int(s.d[y,x])&1023]
                for q in range(12):
                    if e[q]&1023:
                        t=s.px(int(e[q]));yy,xx=y*16+q%4//2*8,x*16+q%2*8;o=O[yy:yy+8,xx:xx+8];o[t>0]=P[int(e[q])>>12][t[t>0]]
        i=Image.fromarray(O)
        if walk:
            D=ImageDraw.Draw(i,'RGBA')
            for y in range(s.h):
                for x in range(s.w):
                    if int(s.d[y,x])>>10&3:D.rectangle((x*16,y*16,x*16+15,y*16+15),fill=(255,0,0,70))
            for x in range(0,s.w,4):D.text((x*16+1,0),str(x),fill='yellow')
            for y in range(0,s.h,4):D.text((0,y*16+1),str(y),fill='yellow')
        if crop:i=i.crop(tuple(v*16 for v in crop))
        i.resize((i.width*z,i.height*z),0).save(path);return i
EN={}
for i,l in enumerate(re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)):EN.setdefault(l,i)

def install(k,name,prim,sec,lid,cb='NULL',border=None,cbs=None,old=None):
    """writes the two tilesets and the layout of a finished map. name: MountainRoad -> gTileset_MountainRoad and gTileset_MountainRoadB"""
    ns=(name,name+'B');dirs=('data/tilesets/primary/'+prim,'data/tilesets/secondary/'+sec);H=open(R+'src/data/tilesets/headers.h').read();G=open(R+'src/data/tilesets/graphics.h').read();M=open(R+'src/data/tilesets/metatiles.h').read()
    for q,(n,d) in enumerate(zip(ns,dirs)):
        os.makedirs(R+d+'/palettes',exist_ok=True);t=k.T[q*512:q*512+512];a=np.zeros((256,128),np.uint8)
        for i,z in enumerate(t):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=z
        im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(R+d+'/tiles.png',bits=4)
        k.M[q*512:q*512+512].astype('<u2').tofile(R+d+'/metatiles.bin');k.A[q*512:q*512+512].astype('<u2').tofile(R+d+'/metatile_attributes.bin')
        for p in range(16):
            c=k.pal.get(p,np.zeros((16,3)));open(R+d+'/palettes/%02d.pal'%p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in w) for w in c))
        if f'gTileset_{n} =' not in H:
            H=H.replace('const struct Tileset gTileset_EvermereOutdoors =',f'const struct Tileset gTileset_{n} =\n{{\n    .isCompressed = FALSE,\n    .isSecondary = {"TRUE" if q else "FALSE"},\n    .tiles = gTilesetTiles_{n},\n    .palettes = gTilesetPalettes_{n},\n    .metatiles = gMetatiles_{n},\n    .metatileAttributes = gMetatileAttributes_{n},\n    .callback = {"NULL" if q else cb},\n}};\n\nconst struct Tileset gTileset_EvermereOutdoors =')
            i=G.index('const u32 gTilesetTiles_EvermereOutdoors[]');G=G[:i]+f'const u32 gTilesetTiles_{n}[] = INCGFX_U32("{d}/tiles.png", ".4bpp");\nconst u16 ALIGNED(4) gTilesetPalettes_{n}[][16] =\n{{\n'+''.join(f'    INCGFX_U16("{d}/palettes/{p:02d}.pal", ".gbapal"),\n' for p in range(16))+'};\n\n'+G[i:]
            i=M.index('const u16 gMetatiles_EvermereOutdoors[]');M=M[:i]+f'const u16 gMetatiles_{n}[] = INCBIN_U16("{d}/metatiles.bin");\nconst u16 gMetatileAttributes_{n}[] = INCBIN_U16("{d}/metatile_attributes.bin");\n'+M[i:]
    open(R+'src/data/tilesets/headers.h','w').write(H);open(R+'src/data/tilesets/graphics.h','w').write(G);open(R+'src/data/tilesets/metatiles.h','w').write(M)
    p='data/layouts/'+name;os.makedirs(R+p,exist_ok=True);k.d.astype('<u2').tofile(R+p+'/map.bin');np.array(border,'<u2').tofile(R+p+'/border.bin');f=R+'data/layouts/layouts.json';j=json.load(open(f));l=dict(next(x for x in j['layouts'] if x.get('id')=='LAYOUT_TIDEHAVEN'));l.update(id=lid,name=name+'_Layout',width=k.w,height=k.h,primary_tileset='gTileset_'+ns[0],secondary_tileset='gTileset_'+ns[1],border_filepath=p+'/border.bin',blockdata_filepath=p+'/map.bin')
    i=[i for i,x in enumerate(j['layouts']) if x.get('id')==lid]
    if i:j['layouts'][i[0]]=l
    else:j['layouts'].append(l)
    json.dump(j,open(f,'w'),indent=2)
def anim(name,path,tile,n,frames,speed,fr):            # one run of tiles that changes with time
    os.makedirs(R+os.path.dirname(path),exist_ok=True);z=np.array(fr,np.uint8).reshape(-1,64);(z[:,0::2]|z[:,1::2]<<4).astype(np.uint8).tofile(R+path)
    b=f"""// {name}: written by docs/build_scripts/mount
static const u16 sTilesetAnims_{name}[] = INCBIN_U16("{path}");

static void TilesetAnim_{name}(u16 timer)
{{
    if (timer % {speed} == 0)
        AppendTilesetAnimToBuffer(sTilesetAnims_{name} + (timer / {speed}) % {frames} * {n} * TILE_SIZE_4BPP / 2, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP({tile})), {n} * TILE_SIZE_4BPP);
}}

void InitTilesetAnim_{name}(void)
{{
    sPrimaryTilesetAnimCounter = 0;
    sPrimaryTilesetAnimCounterMax = {speed*frames};
    sPrimaryTilesetAnimCallback = TilesetAnim_{name};
}}

"""
    f=R+'src/tileset_anims.c';s=open(f).read();s=re.sub(r'// '+name+r': written.*?Callback = TilesetAnim_'+name+r';\n\}\n\n','',s,flags=re.S);s=s.replace('void InitTilesetAnim_General(void)\n',b+'void InitTilesetAnim_General(void)\n',1);open(f,'w').write(s)
    f=R+'include/tileset_anims.h';s=open(f).read()
    if f'InitTilesetAnim_{name}(' not in s:s=s.replace('void InitTilesetAnim_Willowmere(void);',f'void InitTilesetAnim_Willowmere(void);\nvoid InitTilesetAnim_{name}(void);',1);open(f,'w').write(s)
