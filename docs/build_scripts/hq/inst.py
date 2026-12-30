import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/rd','/home/claude/w/hq']
from hq import IM
from totile import *
import totile as TT
_s=open('/home/claude/w/gx/inst.py').read();exec(_s[_s.index('def convertL'):_s.index('for y in range(0,H*16,8):')])
L=[np.array(v) for v in(IM.b,IM.o,IM.t)]
for a in L:a[a[...,3]==0]=0
H,W=L[0].shape[:2]
for y in range(0,H,8):
    for x in range(0,W,8):
        q=(slice(y,y+8),slice(x,x+8))
        if (L[1][q][...,3]>0).all():L[0][q]=0
T,pal,e,_,_=convertL({i:L[i] for i in range(3)},seeds=60)
# ---- animation: 8 frames of the middle layer; cells that change get their own tiles, first in the tileset
import subprocess,pickle
FRM=[L[1]]
for k in range(1,8):
    subprocess.run([sys.executable,'-c','import sys;sys.path.insert(0,"/home/claude/w/hq");from hq import IM;import numpy as np;np.save("/tmp/fr/hqf.npy",np.array(IM.o))'],env=dict(os.environ,FR=str(k)),check=True)
    a=np.load('/tmp/fr/hqf.npy');a[a[...,3]==0]=0;FRM.append(a)
FRM=np.stack(FRM);cells=[(y,x) for y in range(0,H,8) for x in range(0,W,8) if any((FRM[k,y:y+8,x:x+8]!=FRM[0,y:y+8,x:x+8]).any() for k in range(1,8))]
cells.sort(key=lambda c:(c[1]<250,c));NP=sum(c[1]>=250 for c in cells);n=len(cells);print('animated cells',n,'portal',NP)
A=np.zeros((8,n,8,8),np.uint8);wst=0
for i,(y,x) in enumerate(cells):
    f=FRM[:,y:y+8,x:x+8];px=(f[...,:3].astype(int)>>3);op=f[...,3]>0;assert (op==op[0]).all()
    best=None
    for p in range(13):
        D=(((px[...,None,:]-pal[p][None,None,None,1:])*TT.W2)**2).sum(-1);c=(D.min(-1)*op).sum()
        if best is None or c<best[0]:best=(c,p,np.where(op,D.argmin(-1)+1,0),np.sqrt((D.min(-1)*op).max()))
    A[:,i]=best[2];wst=max(wst,best[3]);e[1][y//8,x//8]=(5000+i)|(best[1]<<20)   # marked, renumbered below
print('anim worst colour',wst)
use={};T2=[A[0,i] for i in range(n)]
for l in range(3):
    for y in range(e[l].shape[0]):
        for x in range(e[l].shape[1]):
            v=int(e[l][y,x])
            if not v:continue
            if v&0xfffff>=5000 and (v>>20 or v>=5000) and (y*8,x*8) in cells and l==1:
                e[l][y,x]=((v&0xfffff)-5000+1)|((v>>20)<<12);continue
            t=v&1023
            if t not in use:use[t]=len(T2)+1;T2.append(T[t-1])
            e[l][y,x]=(v&~1023)|use[t]
T=T2;print('tiles total',len(T));assert len(T)<1020
d_=R+'data/tilesets/primary/nebulane_hq/anim';os.makedirs(d_,exist_ok=True)
(A[...,0::2]|(A[...,1::2]<<4)).astype(np.uint8).tofile(d_+'/frames.bin');open('/tmp/fr/hqn','w').write(f'{n} {NP}')
class M3(Meta):
    def add(s,x,y,b='MB_NORMAL',u=None):
        w=[int(e[l][y*2+j,x*2+i]) for l in(0,1,2) for j in(0,1) for i in(0,1)];k=(tuple(w),b,u)
        if k not in s.k:s.k[k]=len(s.m);s.m.append(w);s.b.append(EN.index(b))
        return s.k[k]
M=M3();warp={(x,17):'MB_SOUTH_ARROW_WARP' for x in(12,13,14)};w,h=W//16,H//16
g=np.array([[M.add(x,y,warp.get((x,y),'MB_NORMAL'),(x,y) if (x,y) in warp else None) for x in range(w)] for y in range(h)])
b=g|(3<<12)
def solid(x0,y0,x1,y1):b[y0:y1+1,x0:x1+1]=g[y0:y1+1,x0:x1+1]|(1<<10)
for r in((0,0,26,4),(0,5,7,5),(8,5,10,5),(16,5,18,5),(19,5,26,5),(19,6,20,6),(23,6,24,6),(11,10,15,11),(0,9,8,17),(21,13,23,14),(19,14,20,14),(24,15,26,17),(19,16,20,16),(24,9,26,11),(0,7,1,7),(10,14,10,17),(17,14,18,16),(17,12,17,12)):solid(*r)
M.m.append([0]*12);M.b.append(0);blank=(len(M.m)-1)|1<<10
print('metatiles',len(M.m));N=('NebulaneHQ','NebulaneHQLab')
install(N,('primary/nebulane_hq','secondary/nebulane_hq_lab'),T,pal,M)
W_=lambda x,y,d,i:dict(x=x,y=y,elevation=0,dest_map=d,dest_warp_id=str(i))
S=lambda x,y,s:dict(type='sign',x=x,y=y,elevation=0,player_facing_dir='BG_EVENT_PLAYER_FACING_ANY',script=s)
def O(g,x,y,s,mt='MOVEMENT_TYPE_FACE_UP',f='0'):return dict(graphics_id=g,x=x,y=y,elevation=3,movement_type=mt,movement_range_x=0,movement_range_y=0,trainer_type='TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id='0',script=s,flag=f)
P='NebulaneHQ_'
bg=[S(x,5,P+n) for x,n in((1,'Crystal'),(2,'Crystal'),(3,'Plant'),(4,'Plant'),(5,'Star'),(6,'Star'),(24,'Books'),(25,'Books'),(26,'Books'),(16,'Monitor'),(17,'Monitor'),(18,'Monitor'))]+[S(8,y,P+'Reactor') for y in range(13,18)]+[S(20,16,P+'Robot'),S(19,16,P+'Robot'),S(24,15,P+'Desk'),S(24,16,P+'Desk'),S(12,11,P+'Table'),S(13,11,P+'Table'),S(14,11,P+'Table'),S(25,15,P+'Desk')]+[S(x,11,P+'Server') for x in(24,25,26)]+[S(24,y,P+'Server') for y in(9,10)]+[S(10,y,P+'Cells') for y in(14,15,16,17)]+[S(x,y,P+'Pod') for x in(17,18) for y in(14,15,16)]+[S(0,7,P+'Crates'),S(1,7,P+'Crates')]
PORY=O('OBJ_EVENT_GFX_SPECIES(PORYGON)',20,11,P+'Porygon',mt='MOVEMENT_TYPE_WANDER_AROUND');PORY.update(movement_range_x=2,movement_range_y=1)
addmap('NebulaneBase_HQ','LAYOUT_NEBULANE_BASE_HQ','MAP_NEBULANE_BASE_HQ',b,blank,N,'NebulaneBase',map_type='MAP_TYPE_INDOOR',weather='WEATHER_NONE',music='MUS_ABANDONED_SHIP',allow_running=True,allow_cycling=False,allow_escaping=False,
 warp_events=[W_(x,17,'MAP_NEBULANE_BASE',4) for x in(13,12,14)],coord_events=[dict(type='trigger',x=x,y=6,elevation=0,var='VAR_NEBULANE_HQ_STATE',var_value='1',script=P+'Portal') for x in(21,22)],
 bg_events=bg,object_events=[O('OBJ_EVENT_GFX_MULTIVERSE_PROFESSOR',13,6,P+'Professor'),O('OBJ_EVENT_GFX_SCIENTIST_1',9,6,P+'Tech1'),O('OBJ_EVENT_GFX_SCIENTIST_2',17,6,P+'Tech2'),PORY])
import subprocess;print(subprocess.run('grep -c SCIENTIST_2 /home/claude/repo/include/constants/event_objects.h',shell=True,capture_output=True,text=True).stdout)
