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
o=np.frombuffer(subprocess.run(['git','-C',R,'show','HEAD:data/layouts/Route102/map.bin'],capture_output=True).stdout,'<u2').reshape(20,50)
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
RT.render(big&1023).save('r2.png')
big.astype('<u2').tofile(R+'data/layouts/Route102/map.bin')
np.array([97|(1<<10)|(1<<12)]*4,'<u2').tofile(R+'data/layouts/Route102/border.bin')
p=R+'data/layouts/layouts.json';j=json.load(open(p))
for l in j['layouts']:
    if l.get('id')=='LAYOUT_ROUTE102':l.update(width=W+PX,height=H+PY,primary_tileset='gTileset_EvermereOutdoors',secondary_tileset='gTileset_EvermereTown')
json.dump(j,open(p,'w'),indent=2)
p=R+'data/maps/Route102/map.json';m=json.load(open(p))
pos={'Route102_EventScript_LittleBoy':(41,33),'Route102_EventScript_Calvin':(36,34),'Route102_EventScript_Rick':(23,32),'Route102_EventScript_Tiana':(26,28),'Route102_EventScript_Boy':(47,20),'Common_EventScript_FindItem':(33,32),'Route102_EventScript_Allen':(12,32)}
bt=[(19,34),(20,34)]
for e in m['object_events']:
    if e['script']=='BerryTreeScript':e['x'],e['y']=bt.pop(0)
    else:e['x'],e['y']=pos[e['script']]
    if (e['x'],e['y']) not in S:print('UNREACHABLE',e['script'],e['x'],e['y'],out[e['y'],e['x']])
for b,(x,y) in zip(m['bg_events'],((2,30),(47,31))):b['x'],b['y']=x,y;assert out[y,x]==639,(x,y,out[y,x])
for e in m['object_events']+m['bg_events']:e['x']+=PX
T_=lambda x,y,sc:dict(type='trigger',x=x,y=y,elevation=0,var='VAR_TEMP_7',var_value='0',script=sc)
m['coord_events']=[T_(x+PX,39,'Multiverse102_ToOldale') for x in range(W) if (x,39) in S]+[T_(PX,y,'Multiverse102_ToPetalburg') for y in new]
m['connections']=None;json.dump(m,open(p,'w'),indent=2)
p=R+'data/maps/PetalburgCity/map.json';m=json.load(open(p))
m['connections']=[c for c in m['connections'] if c['map']!='MAP_ROUTE102']
m['coord_events']=[c for c in m['coord_events'] if 'Multiverse' not in c.get('script','')]+[T_(D.shape[1]-1,y,'MultiversePetalburg_ToRoute102') for y in(16,17,18,19)]
json.dump(m,open(p,'w'),indent=2)
def scr(mp,lab,dest,x,y):
    p=R+'data/maps/%s/scripts.inc'%mp;t=open(p).read()
    if lab in t:t=t[:t.index('\n'+lab)]
    open(p,'w').write(t.rstrip()+'\n\n%s::\n\tlockall\n\twarp %s, %d, %d\n\twaitstate\n\treleaseall\n\tend\n'%(lab,dest,x,y))
scr('Route102','Multiverse102_ToOldale','MAP_OLDALE_TOWN',24,2)
t=open(R+'data/maps/Route102/scripts.inc').read()
open(R+'data/maps/Route102/scripts.inc','w').write(t+'\nMultiverse102_ToPetalburg::\n\tlockall\n\twarp MAP_PETALBURG_CITY, 28, 17\n\twaitstate\n\treleaseall\n\tend\n')
scr('PetalburgCity','MultiversePetalburg_ToRoute102','MAP_ROUTE102',8,33)
print([(e['script'],e['x'],e['y']) for e in m['object_events'] if e['x']>24][:5])
p=R+'data/maps/OldaleTown/scripts.inc';t=open(p).read()
t=t.replace('    msgbox MultiverseOldale_TextClosed, MSGBOX_DEFAULT\n    closemessage\n    applymovement LOCALID_PLAYER, MultiverseOldale_StepBack\n    waitmovement LOCALID_PLAYER\n','    warp MAP_ROUTE102, 51, 38\n    waitstate\n');open(p,'w').write(t)
