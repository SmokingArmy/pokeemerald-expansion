import sys;sys.path.insert(0,'/home/claude/w/lit')
from ren import *
import collections
dirs,T,M,P,b,att=load('Meridian');H,W=b.shape
AT=np.concatenate([T[0],T[1]]);AM=np.concatenate([M[0][:512*12],M[1][:512*12]]).reshape(-1,12)
PAL=np.array([P[0][p] if p<6 else P[1][p] for p in range(16)],int)
def tile(v):
    g=AT[v&1023]
    if v&1024:g=g[:,::-1]
    if v&2048:g=g[::-1]
    return g
# ground layer as (pal,idx)
gp=np.zeros((H*16,W*16),int);gi=np.zeros((H*16,W*16),int);GT=np.zeros((H*2,W*2),int)
for y in range(H):
    for x in range(W):
        for i in range(4):
            v=int(AM[b[y,x],i]);Y=y*2+i//2;X=x*2+i%2;GT[Y,X]=v;gp[Y*8:Y*8+8,X*8:X*8+8]=v>>12;gi[Y*8:Y*8+8,X*8:X*8+8]=tile(v)
if __name__=='__main__':
    print(collections.Counter((GT>>12).ravel()).most_common())
    lw=int(AM[3,0]);print('lawn tiles',[hex(int(v)) for v in AM[3]]);print(tile(lw));p=lw>>12;print(PAL[p].tolist())
    im=PAL[gp,gi].astype(np.uint8);Image.fromarray(im).save('/tmp/z.png')
raw=np.fromfile('/home/claude/repo/data/layouts/Meridian/map.bin','<u2').reshape(H,W)
def reach(r,start=(30,30)):
    col=(r>>10)&3;S={start};q=[start]
    while q:
        x,y=q.pop()
        for a,c in((1,0),(-1,0),(0,1),(0,-1)):
            n=(x+a,y+c)
            if 0<=n[0]<W and 0<=n[1]<H and n not in S and col[n[1],n[0]]==0:S.add(n);q.append(n)
    return S
