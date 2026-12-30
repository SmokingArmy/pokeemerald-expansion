# Bellin gets a house of its own instead of Evermere's red one
import sys;sys.argv=['x'];sys.path[:0]=['/home/claude/w','/home/claude/w/clean']
import mapr,numpy as np,re
from PIL import Image
from scipy.cluster.vq import kmeans2
from art import sheet2,box
R='/home/claude/repo/';m=mapr.Map('LAYOUT_OLDALE_TOWN');S=m.S;S.pals[10][8:]=[(0,0,0)]*8;M=np.asarray(S.meta).reshape(-1,12).copy();T=np.asarray(S.tiles).copy()
T=np.concatenate([T,np.zeros((512-len(T),8,8),T.dtype)]) if len(T)<512 else T
a,k=sheet2(1920,1394);a=a[:80,::-1];k=k[:80,::-1]
a,k=box(a,k,34,70,(88,56,32),(168,96,40),(216,128,64),(248,248,248))
pal=np.array(S.pals[10],float);px=a[k].astype(float);best=None
for sd in range(20):                                   # eight new colours beside the seven the palette has
    np.random.seed(sd);c=kmeans2(px,8,minit='++',seed=sd,iter=1)[0]
    for _ in range(40):
        q=np.r_[pal[1:8],c];l=((px[:,None]-q[None])**2).sum(2).argmin(1)
        for i in range(8):
            if (l==7+i).any():c[i]=px[l==7+i].mean(0)
    q=np.r_[pal[1:8],np.round(c/8)*8];e=((px[:,None]-q[None])**2).sum(2).min(1).mean()
    if best is None or e<best[0]:best=(e,q)
print('err',best[0]**.5);pal[1:]=best[1];z=np.where(k,((a.astype(float)[:,:,None]-pal[None,None,1:])**2).sum(3).argmin(2)+1,0).astype(np.uint8)
used={int(e)&1023 for r in M for e in r}|{int(e)&1023 for r in np.asarray(m.P.meta).reshape(-1,12) for e in r};free=[t for t in range(513,1024) if t not in used and not T[t-512].any()];print('free tiles',len(free));seen={}
def tile(q):
    if not q.any():return 0
    for f,v in((0,q),(1024,q[:,::-1]),(2048,q[::-1]),(3072,q[::-1,::-1])):
        if v.tobytes() in seen:return seen[v.tobytes()]|f|10<<12
    t=free.pop(0);T[t-512]=q;seen[q.tobytes()]=t;return t|10<<12
ids=[]
for y in range(5):
    for x in range(4):
        i=int(m.d[22+y,36+x])&1023;assert i>=512 and i not in ids;ids.append(i);old=M[i-512].copy()
        M[i-512]=[0x7001,0x7002,0x7003,0x7004]+[tile(z[y*16+j*8:y*16+j*8+8,x*16+h*8:x*16+h*8+8]) for j in(0,1) for h in(0,1)]+[0]*4
assert sum((int(v)&1023) in ids for v in m.d.ravel())==20
print('tiles',len(seen))
M.astype('<u2').tofile(R+S.paths[0]);n=len(T);o=np.zeros((n//16*8,128),np.uint8)
for i,t in enumerate(T):o[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
im=Image.fromarray(o,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);d=R+'data/tilesets/secondary/bellin_town/';im.save(d+'tiles.png',bits=4)
open(d+'palettes/10.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in pal));print([tuple(int(v) for v in c) for c in pal])
