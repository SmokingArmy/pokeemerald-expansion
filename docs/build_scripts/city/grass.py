"""Round the ends of the tall grass on the Evermere routes: 15 edge versions of the one grass block"""
import sys;sys.path.insert(0,'/home/claude/w')
from mapr import *
import json,re,os
EN=re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)
M=Map('LAYOUT_ROUTE102');P=M.P;meta=P.meta.reshape(-1,12).copy();attr=P.attr.copy();tiles=P.tiles.copy()
g=meta[1];print('grass block',[hex(v) for v in g]);lawn_id=int(Map('LAYOUT_EVERMERE_LAKESIDE').d[21,30]&1023);lw=meta[lawn_id];print('lawn',lawn_id,[hex(v) for v in lw])
def px(v):
    t=(P.tiles if (v&1023)<512 else M.S.tiles)[(v&1023)%512]
    if v&1024:t=t[:,::-1]
    if v&2048:t=t[::-1]
    return t
lay=[k for k in range(3) if any(int(v)&1023 for v in g[k*4:k*4+4])];print('layers',lay)
full=np.zeros((16,16,3),int);idx=np.zeros((16,16),int);pals=set()
top=max(lay)
for q in range(4):
    v=int(g[top*4+q]);t=px(v);idx[q//2*8:q//2*8+8,q%2*8:q%2*8+8]=t;pals.add(v>>12)
pal=pals.pop();assert not pals;PP=lambda p:(P if p<6 else M.S).pals[p];colors=np.array(PP(pal));print('palette',pal,[tuple(c) for c in colors])
lawnc={tuple(c) for v in lw for c in np.array(PP(int(v)>>12))[np.unique(px(int(v)))] if int(v)&1023}
isl=np.array([[idx[y,x]==0 or tuple(colors[idx[y,x]]) in lawnc for x in range(16)] for y in range(16)])
lum=colors.sum(1);cand=sorted({int(v) for v in idx[~isl]},key=lambda i:lum[i]);DK=cand[0];print('dark',DK,colors[DK])
# lawn under the grass: the lawn block uses the same palette, so its pixels go straight into the new tiles
lidx=np.zeros((16,16),int)
for q in range(4):lidx[q//2*8:q//2*8+8,q%2*8:q%2*8+8]=px(int(lw[4+q]));assert int(lw[4+q])>>12==pal
wob=[0,1,1,0,0,1,2,1,0,0,1,1,2,1,0,0]
def shape(n,e,s,w):                                  # True where grass stays
    m=np.ones((16,16),bool);Y,X=np.mgrid[0:16,0:16]
    if not w:
        for y in range(16):m[y,:1+wob[y]]=0
    if not e:
        for y in range(16):m[y,16-1-wob[(y+5)%16]:]=0
    if not s:
        for x in range(16):m[16-1-wob[(x+3)%16]:,x]=0
    R_=7.5
    for a,b,cx,cy,c in((n,w,R_,R_,(X<R_)&(Y<R_)),(n,e,15-R_,R_,(X>15-R_)&(Y<R_)),(s,w,R_,15-R_,(X<R_)&(Y>15-R_)),(s,e,15-R_,15-R_,(X>15-R_)&(Y>15-R_))):
        if not a and not b:m&=~(c&(np.hypot(X-cx,Y-cy)>R_-.2))
    return m
def block(n,e,s,w):
    m=shape(n,e,s,w);z=idx.copy();z[~m]=lidx[~m];g_=m&~isl
    pad=np.pad(m,1,constant_values=True)
    edge=g_&~(pad[1:-1,:-2]&pad[1:-1,2:]&pad[2:,1:-1]);z[edge]=DK;return z
used=set()
for mm in(P.meta,M.S.meta):used|={int(v)&1023 for v in mm}
for l in LAY.values():
    if l['primary_tileset']=='gTileset_EvermereOutdoors' and l['secondary_tileset']!='gTileset_EvermereTown':print('other pair',l['id'])
free=[i for i in range(1,512) if not tiles[i].any() and i not in used];fm=[i for i in range(1,512) if not meta[i].any() and not attr[i]]
usedm=set();
for l in LAY.values():
    if l['primary_tileset']=='gTileset_EvermereOutdoors':
        usedm|={int(v)&1023 for v in np.fromfile(R+l['blockdata_filepath'],'<u2')}|{int(v)&1023 for v in np.fromfile(R+l['border_filepath'],'<u2')}
fm=[i for i in fm if i not in usedm];print('free tiles',len(free),'free blocks',len(fm))
known={};F=[(0,lambda t:t),(1024,lambda t:t[:,::-1]),(2048,lambda t:t[::-1]),(3072,lambda t:t[::-1,::-1])]
for i in range(512):
    if i in free:continue
    for f,h in F:known.setdefault(h(tiles[i]).astype(np.uint8).tobytes(),i|f)
G={15:1};G0=meta[1].copy()
for k in range(15):
    n,e,s_,w=k&1,k>>1&1,k>>2&1,k>>3&1;z=block(n,e,s_,w);b=meta[1].copy()
    for q in range(4):
        t=z[q//2*8:q//2*8+8,q%2*8:q%2*8+8].astype(np.uint8);h=t.tobytes()
        if h not in known:
            i=free.pop(0);tiles[i]=t
            for f,hh in F:known.setdefault(hh(t).tobytes(),i|f)
        b[4+q]=known[h]|pal<<12
    i=fm.pop(0);meta[i]=b;attr[i]=attr[1];G[k]=i
print(G,'tiles left',len(free))
im=Image.open(R+P.dir+'tiles.png');a=np.array(im);A=tiles.reshape(-1,16,8,8).swapaxes(1,2).reshape(-1,128).astype(np.uint8)
if im.mode=='P':o=Image.fromarray(A,'P');o.putpalette(im.getpalette());o.save(R+P.dir+'tiles.png',bits=4)
else:raise SystemExit(im.mode)
meta.astype('<u2').tofile(R+P.paths[0]);attr.astype('<u2').tofile(R+P.paths[1])
for l in LAY.values():
    if l['primary_tileset']!='gTileset_EvermereOutdoors':continue
    p=R+l['blockdata_filepath'];d=np.fromfile(p,'<u2').reshape(l['height'],l['width']);t=(d&1023)==1;ids=d&1023
    allm=np.concatenate((meta,M.S.meta.reshape(-1,meta.shape[1])));gr={int(v)&1023 for v in G0[4:8]}
    under=np.array([[len([1 for v in allm[i] if (int(v)&1023) in gr])>=2 for i in r] for r in ids])
    if not t.any():continue
    q=np.pad(t|under,1,mode='edge');print('over grass',int((under&~t).sum()));o=d.copy()
    for y,x in np.argwhere(t):
        k=int(q[y,x+1])|int(q[y+1,x+2])<<1|int(q[y+2,x+1])<<2|int(q[y+1,x])<<3;o[y,x]=(int(d[y,x])&0xFC00)|G[k]
    o.tofile(p);print(l['id'],t.sum())
