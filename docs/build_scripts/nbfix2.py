import os
from nbfix import *
from PIL import Image as I
col=d>>10&3;h,w=d.shape
# --- pads: one whole pad per step, side by side ---
tp=ps[1].replace('metatiles.bin','tiles.png');im=I.open(tp);pal=im.getpalette();a=np.array(im);H8=a.shape[0]//8
T=[t for t in a.reshape(H8,8,16,8).swapaxes(1,2).reshape(-1,8,8)]
im1=I.open(ps[0].replace('metatiles.bin','tiles.png'));a1=np.array(im1);T1=a1.reshape(-1,8,16,8).swapaxes(1,2).reshape(-1,8,8)
def tile(v):
    i=v&1023;t=T1[i] if i<512 else T[i-512]
    if v>>10&1:t=t[:,::-1]
    if v>>11&1:t=t[::-1]
    return t
def pj(p):
    ls=open(p).read().split('\n')[3:19];return np.array([list(map(int,q.split())) for q in ls])
P9=pj(os.path.dirname(ps[1])+'/palettes/09.pal') if __import__('os').path.exists(os.path.dirname(ps[1])+'/palettes/09.pal') else None
A,B=g(int(d[23,54]&1023)),g(int(d[23,55]&1023))
pad=np.zeros((16,16),int)
for q,v in((0,A[5]),(1,B[4]),(2,A[7]),(3,B[6])):pad[q//2*8:q//2*8+8,q%2*8:q%2*8+8]=tile(int(v))
rgb=P9[pad%16];blue=(rgb[...,2]-rgb[...,0]>60)|((rgb[...,2]>80)&(rgb[...,0]<30))
print('\n'.join(''.join('#' if v else '.' for v in r) for r in blue))
# keep everything inside the ring
keep=np.zeros((16,16),bool)
for y in range(16):
    xs=np.where(blue[y])[0]
    if len(xs):keep[y,xs.min():xs.max()+1]=1
pad=np.where(keep,pad%16,0)
free=[i for i in range(1,len(T)) if not T[i].any()][:4]
while len(free)<4:T.append(np.zeros((8,8),a.dtype));free.append(len(T)-1)
for q in range(4):T[free[q]]=pad[q//2*8:q//2*8+8,q%2*8:q%2*8+8].astype(a.dtype)
while len(T)%16:T.append(np.zeros((8,8),a.dtype))
o=I.fromarray(np.array(T).reshape(-1,16,8,8).swapaxes(1,2).reshape(-1,128).astype(np.uint8),'P');o.putpalette(pal);o.save(tp,bits=4) if a.max()<16 else o.save(tp)
G=lambda x,y:g(int(d[y,x]&1023))
def fl(x,y,q):return [int(G(x,y)[k+q]) for k in(0,4,8)]
own=lambda x,y:[fl(x,y,q) for q in range(4)]
BASE={(30,41):[fl(30,40,2),fl(30,40,3)]*2,(31,41):[fl(31,40,2),fl(31,40,3)]*2,
(40,25):[fl(40,24,0),fl(40,24,1),fl(30,50,2),fl(30,50,3)],(41,25):[fl(41,24,0),fl(41,24,1),fl(31,50,2),fl(31,50,3)],
(54,23):[fl(54,23,0),fl(57,26,0),fl(54,24,2),fl(54,24,3)],(55,23):[fl(57,26,0),fl(55,23,1),fl(55,24,2),fl(55,24,3)],
(65,15):[fl(65,14,2),fl(65,14,3)]*2,(66,15):[fl(66,14,2),fl(66,14,3)]*2}
for (x,y),t in BASE.items():
    r=[0]*12
    for q in range(4):
        nz=[v for v in t[q] if v];r[q]=nz[-1];r[4+q]=(512+free[q])|9<<12
    g(int(d[y,x]&1023))[:]=r
# --- front rails go in front of the player ---
RAIL={0x316,0x317,0x1bb,0x1bc,0x2d0,0x30e};cand={};nn=set()
for y in range(h-1):
    for x in range(w):
        if col[y,x]:continue
        r=G(x,y)
        for q in(2,3):
            v=int(r[4+q])
            if v&1023 in RAIL and not r[8+q]:nn.add(int(d[y,x]&1023))
            elif col[y+1,x] and r[q] and v:cand.setdefault((v&1023),[]).append((x,y,q))
print('other bottom tiles with an edge',{hex(k):v[:4] for k,v in cand.items()})
for i in nn:
    r=g(i)
    for q in(2,3):
        if int(r[4+q])&1023 in RAIL:r[8+q]=r[4+q];r[4+q]=0
print('rail metatiles',len(nn),'cells',[(x,y) for y in range(h) for x in range(w) if int(d[y,x]&1023) in nn and not col[y,x]])
for p,m in zip(ps,MT):m.tofile(p)
