"""Neon City: tiles, map, people"""
from city import *
from pads import *
import collections,totile as TT
L,HU=compose();H8,W8=VH//8,VW//8
nk={tuple(int(q) for q in v):i+1 for i,v in enumerate(NP)}
L=[a.copy() for a in L]
for hi in(1,2):                                         # what is covered needs no tile
    for y in range(0,VH,8):
        for x in range(0,VW,8):
            if (L[hi][y:y+8,x:x+8,3]>0).all():
                for lo in range(hi):L[lo][y:y+8,x:x+8]=0
for y in range(0,VH,16):                                # plain sky behind anything that sticks out of the city
    for x in range(0,VW,16):
        q=(slice(y,y+16),slice(x,x+16))
        if (L[1][q][...,3].any() or L[2][q][...,3].any()) and not DECK[q].any():
            k=L[0][q][...,3]>0;L[0][q][k,:3]=C('000020')
        elif DECK[q].any() and not DECK[q].all():
            k=(L[0][q][...,3]>0)&~np.repeat(np.repeat(DECK[q].reshape(2,8,2,8).all((1,3)),8,0),8,1);L[0][q][k,:3]=C('000020')
ent=[np.zeros((H8,W8),int) for _ in range(3)];tl=[];idx={};rest=[a.copy() for a in L]
def key(t):ks=[f(t).tobytes() for f in F];k=min(ks);return k,ks.index(k)
for l,a in enumerate(L):
    for y in range(H8):
        for x in range(W8):
            c=a[y*8:y*8+8,x*8:x*8+8];o=c[...,3]>0
            if not o.any():rest[l][y*8:y*8+8,x*8:x*8+8]=0;continue
            cs=[tuple(int(v) for v in p) for p in c[o][:,:3]]
            if all(p in nk for p in cs):
                t=np.zeros((8,8),np.uint8);t[o]=[nk[p] for p in cs];k,f=key(t)
                if k not in idx:idx[k]=len(tl);tl.append(F[f](t).copy())
                ent[l][y,x]=(idx[k]+1)|f<<16|int(HU[l][y,x])<<20;rest[l][y*8:y*8+8,x*8:x*8+8]=0
print('neon tiles',len(tl))
gray=np.array([t.max()<=10 for t in tl])                # no neon in it: any hue will do
for l in range(3):
    m=ent[l]>0;v=ent[l][m];q=gray[(v&0xffff)-1];v[q]&=0xFFFFF;ent[l][m]=v
import builtins
T2,pal2,e2,_,_=convertL({i:v for i,v in enumerate(rest)},seeds=60,K=9)
base=len(tl);tl+=list(T2)
for l in range(3):
    m=e2[l]>0;v=e2[l][m];ent[l][m]=((v&1023)+base)|((v>>10&3)<<16)|(((v>>12)+4)<<20)
pal=np.zeros((13,16,3),int)
for h in range(4):pal[h,1:11]=GREY>>3;pal[h,11:16]=RAMPS[h]>>3
pal[4:13]=pal2[:9]
# a handful of one-off tiles that differ from a common one by a few dots share it
tl=np.array(tl);cnt=collections.Counter();grp={}
for l in range(3):
    for v in ent[l].ravel():
        if v:cnt[(int(v)&0xffff)-1]+=1;grp.setdefault((int(v)&0xffff)-1,set()).add(int(v)>>20)
LIM=985;N=len(tl);var=np.stack([F[f](t) if 0 else F[f](t) for t in tl for f in range(4)]).reshape(N,4,64);cand=[]
isn=np.arange(N)<base;P3=pal.astype(float)*np.sqrt(np.array([2,4,1.5]))
for i in range(N):
    if cnt[i]>2:continue
    p=min(grp[i]);d=np.full((N,4),1e9);same=np.nonzero(isn==isn[i])[0] if isn[i] else np.array([j for j in range(N) if j!=i and not isn[j] and grp.get(j)==grp[i]],int)
    if not len(same):continue
    a=P3[p][tl[i].ravel()];b=P3[p][var[same]];e=((a-b)**2).sum(-1);e+=((tl[i].ravel()==0)!=(var[same]==0))*200;d[same]=e.sum(-1);d[i]=1e9;j,f=np.unravel_index(d.argmin(),d.shape);cand.append((d[j,f]*cnt[i],i,j,f))
cand.sort();gone={};keep=set();need=N-LIM
for c,i,j,f in cand:
    if len(gone)>=need:break
    if i in keep or j in gone or i in gone:continue
    gone[i]=(j,f);keep.add(j)
print('tiles',N,'shared',len(gone),'worst',round([c for c in cand if c[1] in gone][-1][0]) if gone else 0)
new={};TT2=[]
for i in range(N):
    if i not in gone:new[i]=len(TT2)+1;TT2.append(tl[i])
for l in range(3):
    for y in range(H8):
        for x in range(W8):
            v=int(ent[l][y,x])
            if v:
                i=(v&0xffff)-1;f=v>>16&3
                if i in gone:j,g_=gone[i];f^=g_;i=j
                ent[l][y,x]=new[i]|f<<10|(v>>20)<<12
# ---- where people can walk
walk=np.zeros((CH,CW),bool)
for y in range(CH):
    for x in range(CW):walk[y,x]=DECK[y*16:y*16+16,x*16:x*16+16].mean()>.93 and not SOL[y,x]
for x,y,n in BR_H:walk[y:y+2,x:x+n]=1
for n,(x,y) in DOORS.items():pass
walk[63,:28]=walk[63,37:]=0;st=[(32,60)];seen={(32,60)}
while st:
    x,y=st.pop()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        q=(x+a,y+b)
        if 0<=q[0]<CW and 0<=q[1]<CH and walk[q[1],q[0]] and q not in seen:seen.add(q);st.append(q)
print('walkable',walk.sum(),'reached',len(seen),'doors',{n:(x,y,(x,y+1) in seen) for n,(x,y) in DOORS.items()},'stalls blocked',[s for s in STALLS if (s[0],s[1]+2) not in seen and (s[0],s[1]+1) not in seen])
OPEN=[DOORS[n] for n in('CENTER','MART','ARCADE')];seen|=set(OPEN)
M=M3();g=np.zeros((CH,CW),int);sky=~np.array([[(DECK[y*16:y*16+16,x*16:x*16+16].any()) for x in range(CW)] for y in range(CH)])
for y in range(CH):
    for x in range(CW):
        b='MB_NORMAL'
        if sky[y,x] and not (L[1][y*16:y*16+16,x*16:x*16+16,3].any() or L[2][y*16:y*16+16,x*16:x*16+16,3].any()):b='MB_SPACE_SKY'
        elif y==CH-1 and 28<=x<=36:b='MB_SOUTH_ARROW_WARP'
        elif any((x,y)==(sx,sy+1) for sx,sy in STALLS):b='MB_COUNTER'
        elif (x,y) in OPEN:b='MB_NON_ANIMATED_DOOR'
        g[y,x]=M.add([int(ent[l][y*2+j,x*2+i]) for l in(0,1,2) for j in(0,1) for i in(0,1)],b)
M.m.append([0]*12);M.b.append(0);
# the engine holds 1024 blocks: the closest look-alikes share one
def blockpic(w):
    o=np.zeros((2,16,16,3));o[0,...]=0
    for q,v in enumerate(w):
        if not v:continue
        t=F[v>>10&3](TT2[(v&1023)-1]);r=(slice(q%4//2*8,q%4//2*8+8),slice(q%2*8,q%2*8+8));m=t>0;c=(pal[v>>12]*8)[t]
        o[0][r][m]=c[m]
        if q>=8:o[1][r][m]=c[m]
    return o.reshape(-1)*np.tile(np.sqrt([2,4,1.5]),512)
pics=np.array([blockpic(w) for w in M.m]).astype(np.float32);cn=np.bincount(g.ravel(),minlength=len(M.m));beh_=np.array(M.b);over=len(M.m)-1018;pr=[]
for a in range(len(M.m)):
    if cn[a]>2 or cn[a]==0:continue
    d=((pics-pics[a])**2).sum(1);d[a]=1e12;d[beh_!=beh_[a]]=1e12;b_=int(d.argmin());pr.append((d[b_]*cn[a],a,b_))
pr.sort();dead={};live=set()
for d,a,b_ in pr:
    if len(dead)>=over:break
    if a in live or b_ in dead:continue
    dead[a]=b_;live.add(b_)
    w=np.argwhere(g==a)[0];print('  block at',tuple(w[::-1]),'uses',tuple(np.argwhere(g==b_)[0][::-1]) if (g==b_).any() else '-',int(d)) if d>30000 else None
o_=[i for i in range(len(M.m)) if i not in dead];mp={a:i for i,a in enumerate(o_)};g=np.array([[mp[dead.get(v,v)] for v in r] for r in g]);M.m=[M.m[i] for i in o_];M.b=[M.b[i] for i in o_]
M.m.append([0]*12);M.b.append(0);
c_=collections.Counter(g.ravel());print('used once',sum(v==1 for v in c_.values()));u_=collections.Counter()
for y in range(CH):
    for x in range(CW):
        if c_[g[y,x]]==1:u_[x//6*6,y//6*6]+=1
print(u_.most_common(40));print('metatiles',len(M.m),'tiles',len(TT2));assert len(M.m)<1024
blk=g|(3<<12)
for y in range(CH):
    for x in range(CW):
        if (x,y) not in seen:blk[y,x]=g[y,x]|1<<10|(3<<12)
NMS=('NeonCity','NeonCityLights');install(NMS,('primary/neon_city','secondary/neon_city_lights'),TT2,pal,M)
sk=[g[y,x]|1<<10 for y,x in((1,1),(2,5),(1,9),(3,12))]
P='NeonCity_'
import random;random.seed(4)
def who(g_,x,y,s,mt='MOVEMENT_TYPE_LOOK_AROUND',r=1):o=O('OBJ_EVENT_GFX_'+g_,x,y,P+s,mt=mt);o.update(movement_range_x=r,movement_range_y=r);return o
W='MOVEMENT_TYPE_WANDER_AROUND';LR='MOVEMENT_TYPE_WALK_LEFT_AND_RIGHT';UD='MOVEMENT_TYPE_WALK_UP_AND_DOWN';FD,FU,FL_,FR='MOVEMENT_TYPE_FACE_DOWN','MOVEMENT_TYPE_FACE_UP','MOVEMENT_TYPE_FACE_LEFT','MOVEMENT_TYPE_FACE_RIGHT'
PE=[]
def ad(*a,**k):PE.append(who(*a,**k))
# night market: sellers behind their counters, customers in front
for x,gfx,s in((8,'COOK','Noodles'),(11,'WOMAN_1','Stones'),(14,'MANIAC','Junk'),(17,'MAN_4','Berries'),(20,'GIRL_1','Glow')):ad(gfx,x,35,s,FD)
for x,gfx in((8,'FAT_MAN'),(14,'BOY_1'),(17,'GIRL_3'),(20,'LITTLE_BOY')):ad(gfx,x,37,'Shopper'+str(1+x%3),FU)
ad('MAN_3',11,39,'Walker1',LR,3);ad('GIRL_2',16,38,'Walker2',LR,3);ad('NINJA_BOY',22,38,'Runner',W,2)
ad('BOY_2',10,30,'Karaoke',FU);ad('GIRL_1',12,31,'Walker3',LR,3);ad('BLACK_BELT',17,30,'Cosmic',FU);ad('MAN_1',20,31,'Walker1',LR,2);ad('GIRL_3',4,38,'Walker2',UD,3)
ad('MAN_4',9,46,'Eater',FU);ad('WOMAN_1',17,46,'Walker3',LR,2)
# plaza
ad('GIRL_2',30,41,'Plaza1',FR);ad('BOY_1',31,41,'Plaza2',FL_);ad('SCIENTIST_1',35,37,'Hologram',FL_);ad('LITTLE_BOY',34,40,'Runner',W,2);ad('WOMAN_1',28,38,'Walker3',UD,2)
# boulevard
ad('MAN_3',31,24,'Walker1',UD,4);ad('GIRL_1',33,28,'Walker2',UD,3);ad('FAT_MAN',30,30,'Plaza2',W,2);ad('MAN_1',33,45,'Walker1',UD,3);ad('GIRL_3',31,48,'Walker3',UD,3)
# arcade street and arena
ad('BOY_2',42,29,'Arcade',FU);ad('LITTLE_BOY',44,30,'Arcade2',W,1);ad('BOY_1',50,29,'Racer',FL_);ad('NINJA_BOY',49,29,'Racer2',FR);ad('GIRL_2',55,29,'Walker2',LR,3);ad('BLACK_BELT',42,38,'Arena',FD);ad('MAN_4',44,38,'Arena2',FL_);ad('SAILOR',48,38,'Courier',FD);ad('MAN_1',53,39,'Walker1',LR,3);ad('SCIENTIST_2',60,35,'Tech',UD,3);ad('GIRL_1',48,46,'Music',FU);ad('MAN_3',56,46,'Walker3',LR,2)
# gym steps
ad('BLACK_BELT',30,15,'Gym',FD);ad('GIRL_2',38,16,'GymFan',FL_);ad('BOY_1',21,15,'Hotel',W,2);ad('MAN_4',44,16,'Walker1',LR,3)
# race platform and garden
ad('MULTIVERSE_RACER',59,17,'RaceMarshal',FL_);ad('GIRL_3',7,14,'Garden',FU)
# arrivals: food row and travellers
for x,gfx,s in((15,'COOK','Noodles'),(18,'GIRL_1','Glow'),(41,'WOMAN_1','Stones'),(47,'MANIAC','Junk')):ad(gfx,x,57,s,FD)
for x in(21,24,44,50):pass
ad('SAILOR',31,56,'Welcome',FD);ad('FAT_MAN',19,54,'Walker2',LR,3);ad('GIRL_2',25,55,'Walker3',LR,3);ad('BOY_2',41,54,'Walker1',LR,3);ad('MAN_1',49,55,'Plaza2',LR,2);ad('LITTLE_BOY',35,55,'Runner',W,2)
bad=[(o['graphics_id'],o['x'],o['y']) for o in PE if (o['x'],o['y']) not in seen and (o['x'],o['y']) not in STALLS];print('people',len(PE),'in walls',bad);assert len(PE)<=62
SG=[S(x,y,P+s) for (x,y),s in zip(SIGNS,())]
names=dict(GYM='Gym',HOTEL='HotelDoor',KARAOKE='KaraokeDoor',COSMIC='CosmicDoor',APT='Apartment',NOODLE='NoodleDoor',CLUB='ClubDoor',ARCADE='ArcadeDoor',RACE='RaceDoor',ARENA='ArenaDoor',DELIVERY='DeliveryDoor',TECH='TechDoor',MUSIC='MusicDoor',CENTER='CenterDoor',MART='MartDoor',LAB='LabDoor',RACEHUT='RaceDoor')
SG=[S(x,y,P+names[n]) for n,(x,y) in DOORS.items() if (x,y) not in OPEN]+[S(x,y,P+'Vending') for x,y in VENDS]+[S(x,y,P+'Sign') for x,y in SIGNS]+[S(x,38,P+'Planet') for x in(31,32,33)]
addmap('NeonCity','LAYOUT_NEON_CITY','MAP_NEON_CITY',blk,sk[0],NMS,'NebulaneBase',map_type='MAP_TYPE_CITY',weather='WEATHER_NONE',music='MUS_LILYCOVE',region_map_section='MAPSEC_NEON_CITY',show_map_name=True,allow_running=True,allow_cycling=True,allow_escaping=False,object_events=PE,bg_events=SG,warp_events=[W_(x,CH-1,'MAP_NEON_CITY_PORT',max(0,min(4,x-30))) for x in(30,31,32,33,34,28,29,35,36)]+[W_(*DOORS['CENTER'],'MAP_NEON_CITY_POKEMON_CENTER',0),W_(*DOORS['MART'],'MAP_NEON_CITY_MART',0),W_(*DOORS['ARCADE'],'MAP_NEON_CITY_ARCADE',0)])
np.array(sk,'<u2').tofile(R+'data/layouts/NeonCity/border.bin')

import mapr,importlib;importlib.reload(mapr);im_=mapr.Map('LAYOUT_NEON_CITY').render();im_.save('/tmp/fr/city_game.png')
d=np.abs(np.array(im_).astype(int)-np.array(recol(*compose())).astype(int)).sum(2);print('differs from the drawing by',d.mean().round(2));Image.fromarray((d.clip(0,255)).astype(np.uint8)).save('/tmp/fr/diff.png')
