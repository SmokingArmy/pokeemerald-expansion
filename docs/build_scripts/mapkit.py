"""Adds art to a map that already exists: finds free tiles and blocks, quantizes to a palette, stacks art on ground."""
import sys,re,os,json;sys.path[:0]=['/home/claude/w','/home/claude/w/harvest']
import mapr,numpy as np
from PIL import Image,ImageDraw
from scipy.cluster.vq import kmeans2
R='/home/claude/repo/';W3=np.array([1.4,2,1.4])
EN={}
for i,l in enumerate(re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)):EN.setdefault(l,i)
CL=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
T_TOP=([0x7005,0x7006,0x7007,0x7008],[0x7406,0x7405,0x7408,0x7407]);T_MID=([0x700d,0x700e,0x700f,0x7010],[0x740e,0x740d,0x7410,0x740f]);T_BOT=([0x7011,0x7012,0x7013,0x7014],[0x7412,0x7411,0x7414,0x7413]);OL=[0,0x7080,0,0x7081];OR=[0x7480,0,0x7481,0];LAWN=[0x7001,0x7002,0x7003,0x7004]
def fitpal(arts,n=15,seeds=20):                        # arts: list of (rgb, mask, weight)
    X=[]
    for a,m,w in arts:u,c=np.unique(a[m].astype(float),axis=0,return_counts=True);X.append(np.repeat(u,np.ceil(np.sqrt(c/c.sum()*4000)*w).astype(int),0))
    X=np.concatenate(X)*np.sqrt(W3);b=None
    for sd in range(seeds):
        np.random.seed(sd);c,l=kmeans2(X,n,minit='++',seed=sd,iter=80);e=((X-c[l])**2).sum(1).mean()
        if b is None or e<b[0]:b=(e,c)
    print('palette fit',round(b[0]**.5,1));return np.r_[[[0,0,0]],np.round(b[1]/np.sqrt(W3)/8).clip(0,31)*8,np.zeros((15-n,3))]
class Kit:
    def __init__(s,layout,old,reserve_tiles=(),reserve_blocks=(),drop=()):
        s.lay=mapr.LAY[layout];s.m=mapr.Map(layout)
        if not os.path.exists(old):np.asarray(s.m.d).astype('<u2').tofile(old)
        s.OLD=np.fromfile(old,'<u2').reshape(s.m.h,s.m.w).astype(int);s.d=s.OLD.copy();s.P,s.S=s.m.P,s.m.S
        s.PM=np.asarray(s.P.meta).reshape(-1,12);s.PA=np.asarray(s.P.attr)
        base=old+'.set.npz'
        if not os.path.exists(base):np.savez(base,m=np.asarray(s.S.meta),a=np.asarray(s.S.attr),t=np.asarray(s.S.tiles))
        z=np.load(base);s.SM=z['m'].reshape(-1,12).copy();s.SA=z['a'].copy();s.T=z['t'].copy();n=len(s.SM)
        if n<512:s.SM=np.vstack([s.SM,np.zeros((512-n,12),s.SM.dtype)]);s.SA=np.r_[s.SA,np.zeros(512-n,s.SA.dtype)]
        if len(s.T)<512:s.T=np.concatenate([s.T,np.zeros((512-len(s.T),8,8),s.T.dtype)])
        use={int(v)&1023 for r in np.vstack([s.SM,s.PM]) for v in r}|set(reserve_tiles);s.free=[t for t in range(513,1024) if t not in use];s.fb=[i for i in range(513,1024) if not s.SM[i-512].any() and i not in reserve_blocks]
        s.pal={k:np.array((s.P if k<6 else s.S).pals[k],float) for k in range(13)};s.used_p={int(v)>>12 for r in np.vstack([s.SM,s.PM]) for v in r if int(v)&1023}
        s.seen={}
        for t in range(1,1024):
            if t>511 and t in s.free:continue
            q=np.asarray(s.P.tiles)[t] if t<512 else s.T[t-512]
            if q.any():s.seen.setdefault(q.astype(np.uint8).tobytes(),t)
        s.IDX={}
        for i in range(1024):
            if any(s.ent(i)) or i==0:s.IDX.setdefault((tuple(s.ent(i)),s.att(i)),i)
        print(layout,'free tiles',len(s.free),'blocks',len(s.fb),'palettes unused',[k for k in range(13) if k not in s.used_p])
    def ent(s,i):return [int(v) for v in(s.PM[i] if i<512 else s.SM[i-512])]
    def att(s,i):return int(s.PA[i] if i<512 else s.SA[i-512])
    def tile(s,q,m,p,ban=(),own=False):
        if not m.any():return 0
        e=((q.astype(float)[:,:,None]-s.pal[p][None,None,1:])**2*W3).sum(3)
        for b in ban:e[:,:,b-1]=1e9
        z=np.where(m,e.argmin(2)+1,0).astype(np.uint8)
        if not own:
            for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
                if v.tobytes() in s.seen:return s.seen[v.tobytes()]|f|p<<12
        t=s.free.pop(0);s.T[t-512]=z;s.seen.setdefault(z.tobytes(),t);return t|p<<12
    def block(s,e,a):
        k=(tuple(int(v) for v in e),a)
        if k not in s.IDX:i=s.fb.pop(0);s.SM[i-512]=e;s.SA[i-512]=a;s.IDX[k]=i
        return s.IDX[k]
    def put(s,x,y,i,c=0,e=3):s.d[y,x]=i|c<<10|e<<12
    def add(s,art,x,y,p,dx=0,dy=0,over=0,solid=True,beh=None,ban=(),top=False,base=None):
        a,m=art;h,w=m.shape;H,W=-(-(h+dy)//16),-(-(w+dx)//16);A=np.zeros((H*16,W*16,3),np.uint8);M=np.zeros((H*16,W*16),bool);A[dy:dy+h,dx:dx+w]=a;M[dy:dy+h,dx:dx+w]=m
        for ty in range(H):
            for tx in range(W):
                q=(slice(ty*16,ty*16+16),slice(tx*16,tx*16+16))
                if not M[q].any() or not(0<=y+ty<s.m.h and 0<=x+tx<s.m.w):continue
                v=int(s.d[y+ty,x+tx]);e=s.ent(v&1023) if base is None else list(base);col=v>>10&3
                if not any(e[:4]):e=e[4:8]+[0]*4+e[8:]
                for i in range(4):
                    r=(slice(i//2*8,i//2*8+8),slice(i%2*8,i%2*8+8));t=s.tile(A[q][r],M[q][r],p,ban)
                    if not t:continue
                    if ty<over or top:e[8+i]=t
                    elif M[q][r].all():e[i]=t;e[4+i]=0
                    elif not e[4+i]:e[4+i]=t
                    else:e[8+i]=t
                if solid and ty>=over:col=1
                s.d[y+ty,x+tx]=s.block(e,s.att(v&1023) if beh is None else EN[beh])|col<<10|v&0xF000
    def render(s,path):
        m=s.m;m.d=s.d;m.S.meta=s.SM.ravel();m.S.tiles=s.T
        for k in range(6,13):m.S.pals[k]=[tuple(int(v) for v in c) for c in s.pal[k]]
        m.cache={};i=m.render(s.d).convert('RGB');i.save(path);return i
    def save_set(s,folder,newpals):
        q=R+folder;n=len(s.T);a=np.zeros(((n+15)//16*8,128),np.uint8)
        for i,t in enumerate(s.T):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
        im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(q+'/tiles.png',bits=4);s.SM.astype('<u2').tofile(q+'/metatiles.bin');s.SA.astype('<u2').tofile(q+'/metatile_attributes.bin')
        for k in newpals:open(q+f'/palettes/{k:02d}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in s.pal[k]))
        s.d.astype('<u2').tofile(R+s.lay['blockdata_filepath'])
