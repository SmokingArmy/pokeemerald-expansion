import numpy as np,json,re
R='/home/claude/repo/'
A=R+'data/tilesets/primary/evermere_outdoors/';B=R+'data/tilesets/secondary/evermere_town/'
Ls=json.load(open(R+'data/layouts/layouts.json'));byid={l.get('id'):l for l in Ls['layouts']}
import re as _r
hdr=open(R+'src/data/tilesets/metatiles.h').read()
def mpath(ts):return R+_r.search(r'gMetatiles_'+ts.replace('gTileset_','')+r'\[\][^"]*"([^"]+)"',hdr).group(1)
from PIL import Image
prim='gTileset_EvermereOutdoors';P=np.fromfile(mpath(prim),'<u2').reshape(-1,12)
lays=[l for l in Ls['layouts'] if l.get('primary_tileset')==prim];secs={l['secondary_tileset'] for l in lays};S={s:np.fromfile(mpath(s),'<u2').reshape(-1,12) for s in secs}
def tl(ts):
    d=mpath(ts).rsplit('/',1)[0];t=np.array(Image.open(d+'/tiles.png'))&15;return t.reshape(t.shape[0]//8,8,-1,8).swapaxes(1,2).reshape(-1,8,8)
TP=tl(prim);TS={s:tl(s) for s in secs}
def tile(v,s):
    i=v&1023;t=TP[i] if i<512 else TS[s][i-512] if i-512<len(TS[s]) else np.zeros((8,8),int)
    if v>>10&1:t=t[:,::-1]
    if v>>11&1:t=t[::-1]
    return t
need={};walk=set()
for l in lays:
    d=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']);c=d>>10&3;s=l['secondary_tileset'];k=lambda i:(prim if i<512 else s,i)
    for y in range(l['height']):
        for x in range(l['width']):
            i=int(d[y,x])&1023
            if not c[y,x]:walk.add(k(i))
            elif y+1<l['height'] and not c[y+1,x]:need[k(i)]=s
n=0;sk=[]
for (ts,i),s in need.items():
    M=(P if ts==prim else S[ts]);r=M[i%512]
    if not (r[8:]&1023).any():continue
    if (ts,i) in walk:sk.append(i);continue
    for q in range(4):
        v=[int(r[q]),int(r[4+q]),int(r[8+q])];nz=[w for w in v if w&1023 or w]
        if not v[2]:continue
        if len(nz)==3:
            if ((tile(v[1],s)>0)|(tile(v[2],s)>0)).all():nz=nz[1:]
            else:sk.append((i,q));continue
        nz=nz+[0]*(3-len(nz));r[q],r[4+q],r[8+q]=nz
    n+=1
print('wall tiles moved behind the player:',n,'left alone',sk)
# ---- portal, centred on one tile and drawn under the player ----
E=S['gTileset_EvermereTown'];g=P[0][4:8].tolist();T=[E[704-512][8:].tolist(),E[705-512][8:].tolist(),E[712-512][8:].tolist(),E[713-512][8:].tolist()]
grid=[[T[0][0],T[0][1],T[1][0],T[1][1]],[T[0][2],T[0][3],T[1][2],T[1][3]],[T[2][0],T[2][1],T[3][0],T[3][1]],[T[2][2],T[2][3],T[3][2],T[3][3]]]
if json.load(open('/home/claude/w/fix6.json'))['p'] if __import__('os').path.exists('/home/claude/w/fix6.json') else None:ids=json.load(open('/home/claude/w/fix6.json'))['p']
else:
    used={i for l in lays if l['secondary_tileset']=='gTileset_EvermereTown' for i in (np.fromfile(R+l['blockdata_filepath'],'<u2')&1023).tolist()};ids=[512+i for i in range(512) if not E[i].any() and 512+i not in used][:6];json.dump(dict(p=ids),open('/home/claude/w/fix6.json','w'))
at=np.fromfile(B+'metatile_attributes.bin','<u2')
for r in(0,1):
    for k in(0,1,2):
        w=[0]*12;w[:4]=g
        for q in range(4):
            rr=r*2+q//2;c=k*2+q%2-1
            if 0<=c<4:w[4+q]=grid[rr][c]
        E[ids[r*3+k]-512]=w;at[ids[r*3+k]-512]&=0xFF00
P.tofile(mpath(prim));[S[s].tofile(mpath(s)) for s in secs];at.tofile(B+'metatile_attributes.bin');print('portal metatiles',ids)
