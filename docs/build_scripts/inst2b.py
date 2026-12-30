from route2 import *
import json
RT.render(out.astype('<u2')).save('r2.png')
def reach(st):
    seen={st};q=[st]
    while q:
        x,y=q.pop()
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            p=(x+a,y+b)
            if 0<=p[0]<W and 0<=p[1]<H and p not in seen and not(int(blk[p[1],p[0]])>>10)&3 and int(blk[p[1],p[0]])>>12 !=1:seen.add(p);q.append(p)
    return seen
WS=[v for v in WT.values() if v]
for y in range(H):
    for x in range(W):
        if int(out[y,x]) in WS:blk[y,x]=int(out[y,x])|(1<<12)
import re
names=re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)
at=T.P.attr.copy()
for i in WS:at[i]=(int(at[i])&0xFF00)|names.index('MB_POND_WATER')
at.astype('<u2').tofile(R+T.P.paths[1])
S=reach((44,39))
print('water elev',int(blk[20,40])>>12,int(blk[2,2])>>12)
o=np.fromfile(R+'data/layouts/Route102/map.bin','<u2')
import subprocess
o=np.frombuffer(subprocess.run(['git','-C',R,'show','3f765d33c:data/layouts/Route102/map.bin'],capture_output=True).stdout,'<u2').reshape(20,50)
oldrow=[y for y in range(20) if not(o[y,0]>>10)&3];new=[y for y in range(H) if (0,y) in S];road=[y for y in range(H) if out[y,0]==17]
print('old west rows',oldrow,'new',new,'road',road,'south',[x for x in range(W) if (x,39) in S])
l=LAY['LAYOUT_PETALBURG_CITY'];D=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']);print('petal h',l['height'],'east open',[y for y in range(l['height']) if not(D[y,-1]>>10)&3],'97 elev',int(best[97])>>12)
for n,p in dict(west=(0,32),portal=(50,6),G=(19,25),H=(4,23),plateau=(29,7),ledge=(33,31)).items():print(n,p in S)
PX,PY=7,5
assert all(int(v)not in(1,2) for v in out[:,0]),out[:,0]
big=np.pad(blk,((0,PY),(PX,0)),mode='edge');
for tx,ty in((47,39),(47,41),(54,40),(54,42),(45+1,43),(1,22),(3,26),(5,29)):
    C=[(tx+a,ty+b,i) for a,b,i in TREE]
    if all(0<=x<W+PX and 0<=y<H+PY and (int(big[y,x])&1023)==0 for x,y,i in C):
        for x,y,i in C:big[y,x]=i|(3<<12)|(0 if i in(40,43) else 1<<10)
    else:print('skip tree',tx,ty)
for x,y in((20,41),(33,43),(8,42),(64,41),(69,39),(40,41)):
    if (int(big[y,x])&1023)==97:big[y,x]=94|(1<<10)|(1<<12)
def pine(x,y):
    if all((int(big[y+k,x])&1023)==0 and not any((int(big[min(H+PY-1,y+k+b),min(W+PX-1,max(0,x+a))])&1023) in WS for a in(-1,1) for b in(0,)) for k in(0,1)):
        for k,t in((0,56),(1,57)):big[y+k,x]=t|(3<<12)|(1<<10)
random.seed(8)
for x in range(0,9):
    for y in list(range(21,29,2))+[35]:
        if random.random()<.72:pine(x,y+(x%2))
for x in list(range(45,50))+list(range(53,58)):
    for y in(35,37,39,41,43):
        if y+x%2+1<H+PY and random.random()<.75 and (x,y)not in((54,35),(54,36)):pine(x,y+x%2)
for x in range(W+PX):
    for y in range(19,H+PY):
        if (x<10 or y>39) and (int(big[y,x])&1023)==0 and random.random()<.13 and not any((int(big[y,min(W+PX-1,max(0,x+a))])&1023) in WS for a in(-1,1)):big[y,x]=random.choice((3,4,5,6))|(3<<12)
RT.render(big&1023).save('r2.png')
big.astype('<u2').tofile(R+'data/layouts/Route102/map.bin')
m=json.load(open(R+'data/maps/Route102/map.json'))
for e in m['object_events']:
    if (e['x']-PX,e['y']) not in S:print('UNREACHABLE',e['script'],e['x'],e['y'])
print('reach',len(S))
