"""Gatehouse between Route 102 and Dresco City, outside. Run once on a clean tree (git checkout the touched files first)."""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/clean']
import mapr,numpy as np,json,shutil,os,re
from PIL import Image,ImageDraw
from scipy.cluster.vq import kmeans2
R='/home/claude/repo/'
C=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
dm=mapr.Map('LAYOUT_DRESCO_CITY');D=np.array(dm.render().convert('RGB'));X0,Y0=800,864      # tile 50,54
F={'G':["01110","11000","10011","11001","01110"],'A':["01110","11011","11111","11011","11011"],'T':["11111","00100","00100","00100","00100"],'E':["11111","11000","11110","11000","11111"]}
def house():
    a=D[Y0:Y0+128,X0:X0+64].copy();i=Image.fromarray(a);d=ImageDraw.Draw(i)
    pave=a[112:124,34:36] if 0 else D[Y0+113:Y0+124,X0+64:X0+96]
    # ground where the planters stood
    i.paste(Image.fromarray(D[Y0+114:Y0+118,X0+64:X0+80]),(16,114));i.paste(Image.fromarray(D[Y0+114:Y0+118,X0+64:X0+80]),(32,114));i.paste(Image.fromarray(D[Y0+114:Y0+118,X0+76:X0+80]),(12,114));i.paste(Image.fromarray(D[Y0+114:Y0+118,X0+64:X0+68]),(48,114))
    # second floor: the sign
    d.rectangle((13,79,50,92),fill=C('304048'));d.rectangle((14,80,49,91),fill=C('304048'));d.line((14,80,49,80),fill=C('50a8f8'));d.line((14,91,49,91),fill=C('505860'))
    x=17
    for ch in 'GATE':
        for yy,r in enumerate(F[ch]):
            for xx,v in enumerate(r):
                if v=='1':d.rectangle((x+xx,83+yy,x+xx,83+yy),fill=C('e0e8e8'))
        x+=6
    d.polygon([(43,82),(47,85),(43,88)],fill=C('50a8f8'))
    # ground floor: glass doors, two tiles wide, with an awning
    d.rectangle((11,97,52,113),fill=C('687888'));d.rectangle((15,96,48,113),fill=C('304048'));d.rectangle((16,99,47,113),fill=C('c8d8e0'))
    for x0,x1 in((18,24),(25,31),(32,38),(39,45)):d.rectangle((x0,101,x1,113),fill=C('50a8f8'));d.rectangle((x0,101,x1,104),fill=C('b8c8e0'));d.line(((x1-1,103,x0+1,108) if x0<32 else (x0+1,103,x1-1,108)),fill=C('e0e8e8'))
    d.line((32,99,32,113),fill=C('304048'));d.line((31,99,31,113),fill=C('304048'));d.rectangle((29,106,29,109),fill=C('e0e8e8'));d.rectangle((34,106,34,109),fill=C('e0e8e8'));I2=np.array(i);I2[99:114,32:63]=I2[99:114,1:32][:,::-1];i=Image.fromarray(I2);d=ImageDraw.Draw(i)
    for x in range(13,51):
        c=C('50a8f8') if (x-13)//4%2==0 else C('e0e8e8');d.line((x,95,x,98),fill=c);d.point((x,99),fill=C('687888') if c==C('50a8f8') else C('a0a0a8'))
    d.line((13,94,50,94),fill=C('304048'));d.rectangle((3,97,10,112),fill=C('c8d8e0'));d.rectangle((53,97,60,112),fill=C('c8d8e0'))
    for y in(99,103,107,111):d.line((3,y,10,y),fill=C('a8b8c8'));d.line((53,y,60,y),fill=C('a8b8c8'))
    d.line((2,97,2,113),fill=C('304048'));d.line((61,97,61,113),fill=C('304048'));d.line((2,113,15,113),fill=C('304048'));d.line((48,113,61,113),fill=C('304048'))
    return np.array(i)
H=house()
def enc(q,m,pals):                                     # one 8x8 tile: nearest palette
    q=q.astype(float);best=None;w=np.array([1.4,2,1.4])
    for k,p in pals.items():
        P=np.array(p,float)[1:];e=((q[:,:,None]-P[None,None])**2*w).sum(3);z=np.where(m,e.argmin(2)+1,0);s=(e.min(2)*m).sum()
        if best is None or s<best[0]:best=(s,k,z)
    return best
class Sec:                                             # edits one secondary tileset in place
    def __init__(s,map_,dir_,usedmeta,wipe=False):
        s.m=map_;s.dir=R+dir_;i=Image.open(s.dir+'tiles.png');s.im=i;a=np.array(i);s.T=a.reshape(a.shape[0]//8,8,16,8).swapaxes(1,2).reshape(-1,8,8).copy()
        if len(s.T)<512:s.T=np.concatenate([s.T,np.zeros((512-len(s.T),8,8),s.T.dtype)])
        s.M=np.fromfile(s.dir+'metatiles.bin','<u2').reshape(-1,12);s.A=np.fromfile(s.dir+'metatile_attributes.bin','<u2');P=map_.P.meta.reshape(-1,12)
        if wipe:
            for k in range(512):
                if k+512 not in usedmeta:s.M[k]=0;s.A[k]=0
        use=set()
        for k in usedmeta:
            for v in (s.M[k-512] if k>=512 else P[k]):use.add(int(v)&1023)
        if not wipe:
            for r in s.M:
                for v in r:use.add(int(v)&1023)
        s.freeT=[t for t in range(513,1024) if t not in use];s.freeM=[k for k in range(1,512) if k+512 not in usedmeta and not s.M[k].any()];s.seen={}
    def merge(s,m,g,need):                              # make room: fold secondary tiles that look the same as another one, closest first
        P=m.P.meta.reshape(-1,12);use={}
        for k in set((g&1023).ravel()):
            for v in (s.M[k-512] if k>=512 else P[k]):
                if int(v)&1023:use.setdefault(int(v)&1023,set()).add(int(v)>>12)
        pals=[np.array((m.P if k<6 else m.S).pals[k],float) for k in range(13)];img={}
        px=lambda t:(m.P.tiles[t] if t<512 else s.T[t-512])
        def ren(t,p):
            z=px(t);o=pals[p][z];o[z==0]=(-60,-60,-60);return o
        T=[(t,p) for t in use for p in use[t]];A=np.stack([ren(*q) for q in T]);V=[A,A[:,:,::-1],A[:,::-1],A[:,::-1,::-1]];c=[]
        prim=set(int(v)&1023 for k in range(512) for v in P[k])
        for i,(t,p) in enumerate(T):
            if t<513 or len(use[t])>1 or t in prim:continue
            for f,B in enumerate(V):
                e=((B-A[i])**2).reshape(len(T),-1).mean(1)**.5;e[[j for j,q in enumerate(T) if q[0]==t]]=1e9;j=int(e.argmin());c.append((e[j],i,j,f))
        c.sort();gone={};kept=set()
        for e,i,j,f in c:
            t,p=T[i];u,r=T[j]
            if t in gone or t in kept or u in gone:continue
            gone[t]=(u,r,f*1024);kept.add(u)
            if len(gone)>=need:break
        print('folded',len(gone),'worst difference',round(float(e),2))
        for M_ in(s.M,):
            for q in np.ndindex(M_.shape):
                v=int(M_[q])
                if v&1023 in gone:u,r,f=gone[v&1023];M_[q]=u|r<<12|((v&3072)^f)
        s.freeT+=sorted(gone)
    def tile(s,z):
        for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
            if v.tobytes() in s.seen:return s.seen[v.tobytes()]|f
        t=s.freeT.pop(0);s.T[t-512]=z;s.seen[z.tobytes()]=t;return t
    def meta(s,base,lay,atr):
        k=s.freeM.pop(0);n=np.zeros(12,'<u2');n[:]=base
        for l,v in lay.items():n[l*4:l*4+4]=v
        s.M[k]=n;s.A[k]=atr;return k+512
    def save(s):
        o=Image.fromarray(s.T.reshape(-1,16,8,8).swapaxes(1,2).reshape(-1,128).astype(np.uint8),'P');o.putpalette(s.im.getpalette());o.save(s.dir+'tiles.png',bits=4);s.M.astype('<u2').tofile(s.dir+'metatiles.bin');s.A.astype('<u2').tofile(s.dir+'metatile_attributes.bin')
MB={}
for i,l in enumerate(re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)):MB.setdefault(l,i)
DOOR=MB['MB_NON_ANIMATED_DOOR'];print('door behaviour',hex(DOOR))
L=json.load(open(R+'data/layouts/layouts.json'))['layouts'];lay=lambda l:next(x for x in L if x.get('id')==l)
def dresco():
    g=dm.d.copy();g_=g.copy();g_[59:62,50:54]=g[63,49];S=Sec(dm,'data/tilesets/secondary/dresco_city_blocks/',set((g_&1023).ravel()),wipe=True);S.merge(dm,g_,int(os.environ.get("ND","16")));print('free',len(S.freeT));OM=lambda i:(dm.P.meta if i<512 else dm.S.meta).reshape(-1,12)[i%512].copy();pals={k:(dm.P if k<6 else dm.S).pals[k] for k in range(13)};err=0
    for ty in range(5,8):
        for tx in range(4):
            q=H[ty*16:ty*16+16,tx*16:tx*16+16];o=D[Y0+ty*16:Y0+ty*16+16,X0+tx*16:X0+tx*16+16]
            if (q==o).all():continue
            v=[];n=OM(int(g[54+ty,50+tx])&1023)
            for k in range(4):
                sl=(slice(k//2*8,k//2*8+8),slice(k%2*8,k%2*8+8))
                if (q[sl]==o[sl]).all():continue
                e,p,z=enc(q[sl],np.ones((8,8),bool),pals);err+=e;n[k]=S.tile(z)|p<<12;n[k+4]=n[k+8]=0
            door=ty==6 and tx in(1,2);old=int(g[54+ty,50+tx]);oa=(S.A[(old&1023)-512] if (old&1023)>=512 else dm.P.attr[old&1023])
            k=S.meta(n,{},(DOOR|(int(oa)&0xF000)) if door else int(oa));g[54+ty,50+tx]=k|(0 if door else old&0x0C00)|(old&0xF000 if not door else 3<<12)
    for x in(50,53):g[60,x]=(int(g[60,x])&0xF3FF)|0x400
    S.save();g.astype('<u2').tofile(R+lay('LAYOUT_DRESCO_CITY')['blockdata_filepath']);print('dresco err',(err/768)**.5,'tiles left',len(S.freeT))
def route():
    rm=mapr.Map('LAYOUT_ROUTE102');g=rm.d.copy();N='data/tilesets/secondary/evermere_route/';shutil.rmtree(R+N,ignore_errors=True);shutil.copytree(R+'data/tilesets/secondary/evermere_town',R+N)
    S=Sec(rm,N,set((g&1023).ravel()),wipe=True);a=np.concatenate([H[:24+26],H[24+52:]]);a=a[8:];a=a[:112];top=12 if 0 else 0
    # building is 106 high in the city; its roof is 26 lower here so it fits five tiles: rows 27-31
    b=np.concatenate([H[8:36],H[62:114]]);m=np.ones(b.shape[:2],bool);m[:28+4,62:]=0;m[32:,:1]=0;m[32:,62:]=0;assert b.shape[0]==80,b.shape
    rd=D[992:1024,896:912]
    px=np.concatenate([b[m],rd.reshape(-1,3)]).astype(float);np.random.seed(1)
    f=[(b[y:y+8,x:x+8],m[y:y+8,x:x+8]) for y in range(0,80,8) for x in range(0,64,8)];f+=[(rd[y:y+8,x:x+8],np.ones((8,8),bool)) for y in range(0,32,8) for x in(0,8)]
    lab=np.array([0 if (q[...,2].astype(int)>=q[...,0]).mean()>.8 else 1 for q,_ in f]);
    for it in range(10):
        ps=[]
        for k in(0,1):
            z=np.concatenate([q[w] for (q,w),l in zip(f,lab) if l==k]).astype(float);c,_=kmeans2(z,15,minit='++',seed=3,iter=40);ps.append(np.r_[[[0,0,0]],np.round(c/8).clip(0,31)*8])
        lab=np.array([enc(q,w,{0:ps[0],1:ps[1]})[1] for q,w in f])
    for k,p in zip((9,10),ps):open(R+N+f'palettes/{k:02d}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in p))
    pals={9:ps[0],10:ps[1]};err=0;GR=rm.P.meta.reshape(-1,12)[0]
    def cell(q,w,base,atr,x,y,col):
        nonlocal err
        v=[]
        for k in range(4):
            Q,W=q[k//2*8:k//2*8+8,k%2*8:k%2*8+8],w[k//2*8:k//2*8+8,k%2*8:k%2*8+8]
            if not W.any():v.append(0);continue
            e,p,z=enc(Q,W,pals);err+=e;v.append(S.tile(z)|p<<12)
        n=base.copy()
        if atr==DOOR or w.all():n[:]=0;n[:4]=v
        else:n[8:12]=v
        k=S.meta(n,{},atr);g[y,x]=k|col<<10|3<<12
    met=lambda i:(rm.P.meta if i<512 else rm.S.meta).reshape(-1,12)[i%512].copy()
    for ty in range(5):
        for tx in range(4):
            x,y=18+tx,27+ty;old=int(g[y,x])&1023;bs=met(old) if ty==0 else GR.copy();door=ty==4 and tx in(1,2);cell(b[ty*16:ty*16+16,tx*16:tx*16+16],m[ty*16:ty*16+16,tx*16:tx*16+16],bs,DOOR if door else 0,x,y,0 if door else 1)
    # roadworks across the old road
    for y in(32,33):
        q=D[(y-32)*16+992:(y-32)*16+1008,896:912];z=q.astype(int);w=~((z.max(2)-z.min(2)<10)&(z.max(2)>70)&(z.max(2)<150))
        cell(q,w,met(int(g[y,10])&1023),0,10,y,1)
    sg=int(g[30,9]);g[30,9]=0|3<<12;g[31,17]=sg;S.save();print('route err',(err/4000)**.5,'tiles left',len(S.freeT),'metas',len(S.freeM));g.astype('<u2').tofile(R+lay('LAYOUT_ROUTE102')['blockdata_filepath'])
    # register the tileset
    def ed(p,f_):
        s=open(R+p,newline='').read();t=f_(s);assert t!=s,p;open(R+p,'w',newline='').write(t)
    if 'EvermereRoute' not in mapr.H:
        def dup(s,pat):
            b_=re.search(pat,s,re.S)[0];return s.replace(b_,b_+b_.replace('EvermereTown','EvermereRoute').replace('evermere_town','evermere_route'),1)
        ed('src/data/tilesets/headers.h',lambda s:dup(s,r'const struct Tileset gTileset_EvermereTown =.*?\};\r?\n'));ed('src/data/tilesets/graphics.h',lambda s:dup(s,r'const u32 gTilesetTiles_EvermereTown\[\].*?\};\r?\n'));ed('src/data/tilesets/metatiles.h',lambda s:dup(s,r'const u16 gMetatiles_EvermereTown\[\].*?\n.*?\n'))
        ed('src/field_door.c',lambda s:re.sub(r'(    \{ \.metatileNum = 703, \.tileset = &gTileset_EvermereTown,.*?\},[^\n]*\n)',lambda m:m[1]+m[1].replace('EvermereTown','EvermereRoute'),s,1,re.S).replace('extern const struct Tileset gTileset_EvermereTown;\n','extern const struct Tileset gTileset_EvermereTown;\nextern const struct Tileset gTileset_EvermereRoute;\n',1))
        ed('data/layouts/layouts.json',lambda s:re.sub(r'("id": "LAYOUT_ROUTE102",.*?"secondary_tileset": ")gTileset_EvermereTown',r'\1gTileset_EvermereRoute',s,1,re.S))
if __name__=='__main__':
    if '-i' in sys.argv:dresco();route()
    Image.fromarray(H).resize((512,1024),0).save('/tmp/fr/h.png')
