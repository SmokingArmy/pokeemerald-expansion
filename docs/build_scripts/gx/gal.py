from parts import *
import math,random
from rooms import arch as ARCH
W,H=62,62;random.seed(4)
hsh=lambda x,y,k=0:random.Random(x*7919+y*104729+k*31).random()
# ---------- value noise ----------
def vn(seed,sx,sy,w,h):
    r=np.random.RandomState(seed);g=r.rand(int(h/sy)+3,int(w/sx)+3);Y,X=np.mgrid[0:h,0:w];Y=Y/sy;X=X/sx;a,b=Y.astype(int),X.astype(int);f=lambda t:t*t*(3-2*t);u,v=f(Y-a),f(X-b)
    return (g[a,b]*(1-u)+g[a+1,b]*u)*(1-v)+(g[a,b+1]*(1-u)+g[a+1,b+1]*u)*v
# ---------- layout: big wooded islands, narrow channels of space between ----------
def openm(m):
    q={(x,y) for x,y in m if (x+1,y) in m and (x,y+1) in m and (x+1,y+1) in m};return {(x+i,y+j) for x,y in q for i in(0,1) for j in(0,1)}
def isl(x0,y0,x1,y1,seed,extra=()):
    m=set();rn=random.Random(seed);n=(x1-x0)//3+2;top=[rn.choice((0,0,1,2)) for _ in range(n)];bot=[rn.choice((0,0,1,2)) for _ in range(n)];k=(y1-y0)//3+2;le=[rn.choice((0,0,1,2)) for _ in range(k)];ri=[rn.choice((0,0,1,2)) for _ in range(k)]
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            i,j=(x-x0)//3,(y-y0)//3;c=min(x-x0,x1-x)+min(y-y0,y1-y)
            if y>=y0+top[i] and y<=y1-bot[i] and x>=x0+le[j] and x<=x1-ri[j] and c>=3:m.add((x,y))
    for a,b,c,d in extra:m|={(x,y) for y in range(b,d+1) for x in range(a,c+1)}
    return openm(m)
ISL={'A':isl(3,48,41,60,2),'B':isl(1,21,20,45,5),'L':isl(23,21,39,45,7),'C':isl(42,21,60,45,9),'H':isl(46,49,59,60,11),'D':isl(2,2,19,17,13),'E':isl(22,2,60,17,17)}
UPS=[(isl(24,19,38,26,3,[(28,24,34,26)]),30,26),(isl(2,19,18,26,4,[(5,24,12,26)]),8,26),(isl(43,19,59,26,6,[(43,24,50,26)]),46,26)]
ISL['B']-={(x,y) for y in range(33,37) for x in range(9,13)}
UP=set().union(*[u for u,_,_ in UPS]);HIGH={'D','E'}
land=set().union(*ISL.values())
GX=20
PATH={'A':[(7,55),(11,56),(13,52),(18,51),(20,56),(26,57),(28,52),(33,51),(35,56),(38,55)],'A2':[(20,56),(16,57)],
'B':[(17,41),(13,42),(8,42),(5,39),(6,35),(4,31),(8,29),(8.5,28),(8.5,24),(5,23.4),(10,22.6),(14,23)],'B2':[(8,29),(14,29),(17,32),(15,36),(18,39),(17,41)],
'L':[(26,33),(28,37),(26,41),(31,42),(35,40),(33,36),(36,32),(32,29),(30.5,28)],'U':[(30.5,28),(30.5,24),(27,23.2),(33,23),(35,22)],
'C':[(56,41),(52,42),(47,42),(45,38),(50,35),(56,35),(56,31),(51,30),(46.5,29),(46.5,24),(50,22.6),(55,22)],'C2':[(45,38),(44,33)],
'H':[(49,55),(53,52),(56,54),(54,57)],'D':[(16,12),(12,14),(6,13),(5,9),(9,7),(12,9),(15,6)],
'E':[(25,10),(28,13),(33,11),(33,7),(38,5),(42,8),(41,12),(45,10.5),(50.5,10.5),(50.5,6)]}
def seg(p,q):
    n=int(max(abs(p[0]-q[0]),abs(p[1]-q[1]),1)*3)
    return [(p[0]+(q[0]-p[0])*k/n,p[1]+(q[1]-p[1])*k/n) for k in range(n+1)]
P=np.array([c for v in PATH.values() for a,b in zip(v,v[1:]) for c in seg(a,b)])
def pd(x,y):return float(np.hypot(P[:,0]-x,P[:,1]-y).min())
PORT={'A0':(7,55),'A1':(38,55),'B0':(17,41),'B1':(14,23),'L0':(26,33),'U1':(35,22),'C0':(56,41),'C1':(55,22),'Cx':(44,33),'H0':(49,55),'D0':(16,12),'D1':(15,6),'E0':(25,10)}
SIGNA,SIGNE,GATE=(9,54),(29+GX,9),[(30+GX,5),(31+GX,5)]
def blank():return np.zeros((H*16,W*16,4),np.uint8)
L0=blank();L1=blank();L2=blank()
def put(im,a,x,y):
    h,w=a.shape[:2]
    if a.shape[2]==3:a=np.dstack([a,np.full((h,w),255,np.uint8)])
    y0,x0=max(0,-y),max(0,-x);y1,x1=min(h,im.shape[0]-y),min(w,im.shape[1]-x)
    if y1<=y0 or x1<=x0:return
    s=a[y0:y1,x0:x1];d=im[y+y0:y+y1,x+x0:x+x1];m=s[...,3]>0;d[m]=s[m]
# ---------- sky: ragged cloud edges that join cell to cell, laid over one big field so it never repeats ----------
SKYC=np.array([(0,0,32),(0,0,72),(8,24,72),(8,48,104),(8,72,144)],np.uint8)
PADX,PADY=8,8;SW,SH=W+2*PADX,H+2*PADY
Y_,X_=np.mgrid[0:SH+1,0:SW+1]
wx=(vn(1,9,9,SW+1,SH+1)-.5)*14;t_=(X_*.55+Y_-62+wx+6*np.sin(X_*.13))/15      # one galaxy arm running corner to corner
f=.62*np.exp(-t_**2)+.75*vn(2,8,5,SW+1,SH+1)+.38*vn(3,3.2,2.4,SW+1,SH+1)+.3*vn(5,1.3,1.1,SW+1,SH+1)-.13
LV=np.digitize(f,[.92,1.05,1.17,1.29])
for _ in range(9):          # neighbouring corners never jump more than one shade
    p=np.pad(LV,1,mode='edge');mn=np.min([p[1+a:p.shape[0]-1+a,1+b:p.shape[1]-1+b] for a in(-1,0,1) for b in(-1,0,1)],0);LV=np.minimum(LV,mn+1)
for _ in range(4):          # no lone specks: they would come out as mirrored blots
    for y in range(1,SH):
        for x in range(1,SW):
            nb=sorted(int(LV[y+b,x+a]) for a,b in((1,0),(-1,0),(0,1),(0,-1)))
            if sum(v>=LV[y,x] for v in nb)<2:LV[y,x]=nb[2]
            elif sum(v<=LV[y,x] for v in nb)<2:LV[y,x]=nb[1]
def wang(mask,v,_c={}):
    if (mask,v) in _c:return _c[mask,v]
    c=np.array(mask,float).reshape(2,2);cand=[(m,fy,fx) for fy in(0,1) for fx in(0,1) for m in[tuple(int(q) for q in c[::-1 if fy else 1,::-1 if fx else 1].ravel())]];m,fy,fx=min(cand);c=np.array(m,float).reshape(2,2)
    t=(np.arange(16)+.5)/16;Y,X=np.meshgrid(t,t,indexing='ij');g=(c[0,0]*(1-X)+c[0,1]*X)*(1-Y)+(c[1,0]*(1-X)+c[1,1]*X)*Y
    s=sum(m)*977+m[0]*13+m[1]*29+m[2]*53+v*7;n=.55*vn(s,4,4,16,16)+.45*vn(s+1,2,2,16,16)-.5;win=np.clip(np.minimum(np.minimum(X,1-X),np.minimum(Y,1-Y))*5,0,1)
    a=(g+n*1.25*win)>.5;_c[mask,v]=a[::-1 if fy else 1,::-1 if fx else 1];return _c[mask,v]
def skycell(x,y,v=None):
    q=LV[y+PADY:y+PADY+2,x+PADX:x+PADX+2];b=q.min();m=tuple(int(k) for k in (q>b).ravel());lv=np.full((16,16),b)
    if any(m):lv=b+wang(m,int(hsh(x,y)*2) if v is None else v)
    return lv
def sky(x,y,v=None):return SKYC[skycell(x,y,v)]
# ---------- ground: dark cosmic moss under the trees, the old orange earth as the trail ----------
MR=np.array([(24,40,80),(32,48,88),(40,56,104),(48,72,120)],np.uint8)
lum=lambda a:a[...,:3].astype(int)@np.array([3,6,1])/10
gl=np.sort(np.unique(lum(G)));qs=[np.quantile(lum(G),q) for q in(.12,.4,.85)]
def moss(a):
    a=a.copy();b=isb(a[...,:3]) & ((a[...,3]>0) if a.shape[2]==4 else True);a[...,:3][b]=MR[np.digitize(lum(a)[b],qs)];return a
FLOOR=moss(G)
S_=0
strip=sb(S[173:192,27:59]);big=sb(S[88:129,8:40])
EC={k:edge(*v) for k,v in E.items()};IC={'NW':edge(5,5),'NE':edge(17,10),'SE':edge(42,17)};IC['SW']=IC['SE'][:,::-1]
for k in('S','SW','SE'):
    a=EC[k]
    for x in range(16):
        ys=np.where(a[:,x,3]>0)[0]
        if len(ys):
            for y in range(ys.max()+1):
                if a[y,x,3]==0 and y>ys.min():a[y,x]=(0,0,56,255)
            if 1<=x<=14 or k=='S' or (k=='SW' and x>2) or (k=='SE' and x<13):a[ys.max()+1:,x]=(0,0,16,255)
EC={k:moss(v) for k,v in EC.items()};IC={k:moss(v) for k,v in IC.items()}
blocked=set()
def draw(mask,high=False,over=False):
    if over:blocked.difference_update(mask)
    I=lambda x,y:(x,y) in mask
    for (x,y) in sorted(mask):
        if not I(x,y+1):
            run=0
            while I(x-run-1,y) and not I(x-run-1,y+1):run+=1
            put(L1,strip[:,(run%2)*16:(run%2)*16+16],x*16,y*16+16)
            if over:blocked.add((x,y+1))
            if high and run%2==0 and I(x+1,y) and not I(x+1,y+1) and ((x*7+y*3)%5<3):put(L1,big,x*16,y*16+13)
    for (x,y) in mask:
        n,s,e,w=I(x,y-1),I(x,y+1),I(x+1,y),I(x-1,y);k=('' if n else 'N')+('' if s else 'S')+('' if w else 'W')+('' if e else 'E')
        L1[y*16:y*16+16,x*16:x*16+16]=0
        if k:assert k in EC,(x,y,k);put(L1,EC[k],x*16,y*16);blocked.add((x,y))
        else:
            c=[c for c,(a,b) in dict(NW=(-1,-1),NE=(1,-1),SW=(-1,1),SE=(1,1)).items() if not I(x+a,y+b)];put(L0,FLOOR,x*16,y*16);land0.add((x,y))
            for q_ in c:
                CNR.add((x,y));t=IC[q_];g=np.dstack([FLOOR,np.full((16,16),255,np.uint8)]);m=(t!=g).any(2);d=L1[y*16:y*16+16,x*16:x*16+16];d[m]=t[m]
                blocked.add((x,y)) if over is None else 0
                hole.update({(x,y)} if (t[...,3]==0).any() else ())
land0=set();hole=set();CNR=set()
for n,m in ISL.items():draw(m,n in HIGH)
stair=set()
for u,_,_ in UPS:draw(u,over=True)
SH_=set()
for u,_,_ in UPS:
    for x,y in u:
        if (x,y+1) not in u and (x,y+1) in land0 and (x,y+2) in land0:SH_|={(x,y+1),(x,y+2)}
allland=land|UP
# cells of sky, including behind the rims
for y in range(H):
    for x in range(W):
        if (x,y) not in land0:put(L0,sky(x,y,0 if (x,y) in allland or L1[y*16:y*16+16,x*16:x*16+16,3].any() else None),x*16,y*16)
for x,y in hole:put(L0,FLOOR,x*16,y*16)
RIM0=set(blocked)
for u,sx,sy in UPS:put(L1,cell(22,16,2,2),sx*16,sy*16);stair|={(sx+i,sy+j) for i in(0,1) for j in(0,1)}
blocked-=stair
interior=allland-blocked
occ=set(stair)|{(a+i,b+k) for _,a,b in UPS for i in(0,1) for k in(-1,2)};props=[]
def free(cs):return all(c in interior and c not in occ for c in cs)
def add(a,x,y,solid,can=(),oy=0,ox=0):
    for c in solid:occ.add(c);blocked.add(c)
    props.append((y*16+a.shape[0],a,x*16+ox,y*16+oy,set(solid),set(can)))
def one(a,x,y,ox=0,oy=0):
    if free([(x,y)]):add(a,x,y,[(x,y)],ox=ox,oy=oy);return True
occ|=set(PORT.values())|set(GATE)
ax,ay=29+GX,3;add(np.array(ARCH),ax,ay,[(ax+i,ay+j) for i in range(4) for j in(0,1)]+[(ax,ay+2),(ax+3,ay+2)],oy=2)
pave=[(x+GX,y) for x,y in [(x,y) for y in range(6,12) for x in(30,31)]+[(x,y) for x in range(26,30) for y in(10,11)]+[(x,y) for x in range(28,34) for y in(6,7)]]
PV=cell(34,16);pv=set(pave)
for x,y in pave:
    put(L1,PV,x*16,y*16);d=L1[y*16:y*16+16,x*16:x*16+16];c=(80,200,232,255)
    if (x-1,y) not in pv:d[:,0]=c
    if (x+1,y) not in pv:d[:,15]=c
    if (x,y+1) not in pv:d[15,:]=c
    if (x,y-1) not in pv and y>6:d[0,:]=c
    occ.add((x,y))
add(LAMP,28+GX,7,[(28+GX,9)],[(28+GX,7)]);add(LAMP,33+GX,8,[(33+GX,10)],[(33+GX,8),(33+GX,9)]);one(SIGN,*SIGNE);one(SIGN,*SIGNA)
CL=[]                       # little glades
def two(a,x,y):
    c=[(x+i,y+j) for i in(0,1) for j in(0,1)]
    if free(c) and min(pd(*q) for q in c)>1.04:add(a,x,y,c);return True
BOULD=sb(S[135:167,7:39])
for i,(x,y) in enumerate(((9,52),(16,53),(23,54),(30,54),(36,52),(19,39),(10,39),(3,36),(9,30),(12,23),(29,34),(29,39),(37,38),(33,33),(29,22),(37,23),(53,39),(48,39),(47,33),(53,33),(53,27),(57,23),(52,54),(51,57),(13,11),(8,11),(7,5),(27,8),(35,9),(39,7),(44,7),(54,8),(14,33),(43,30))):two(CRY if i%3 else BOULD,x,y)
# tall grass glades: some beside the trail, some it has to cross
MUST=set()
GK=GRASS.copy();gk=np.array([[tuple(v) in brown for v in r] for r in GK]);GRS=rgba(GK,~gk)
gl2=lum(GK);grass=set()
u=np.unique(gl2[~gk]);GC=[(8,80,120),(40,144,176),(128,224,232)]
for j in range(16):
    for i in range(16):
        if not gk[j,i]:GRS[j,i,:3]=GC[min(2,int(np.searchsorted(u,gl2[j,i])*3/len(u)))]
w_=np.pad(~gk,1);nb=w_[:-2,1:-1]|w_[2:,1:-1]|w_[1:-1,:-2]|w_[1:-1,2:];GRS[gk&nb]=(16,56,104,255)
for must,cx,cy,rx,ry in((0,17,53,3.4,2.6),(1,27,54.5,1.9,3.2),(0,5.2,34,3.4,3.4),(0,15.5,33.5,3.4,3.4),(0,10,42,3.6,2.4),(1,33.8,38,2.4,2.3),(0,27.5,40,3.2,2.8),(1,51,35.6,2.3,2.2),(0,48,41,3.8,2.8),(0,27,23.4,2.6,1.9),(0,5.5,23.6,2.6,1.9),(0,51,22.8,3.4,2.4),(0,6,11,3.2,3.4),(1,11.4,8.4,1.9,2.2),(0,34,9,2.9,3.4),(1,41.6,9.8,2.2,2.0),(0,56,32,2.8,3.0),(0,53,54,3,2.6)):
    for y in range(H):
        for x in range(W):
            if free([(x,y)]) and (x,y) not in CNR and ((x-cx)/rx)**2+((y-cy)/ry)**2<1+.25*math.sin(x*2.1+y*1.3) and (must or pd(x,y)>.95):
                grass.add((x,y))
                if must:MUST.add((x,y))
# woods: everything that is not trail or glade
UND={(x,y+1) for u,_,_ in UPS for x,y in u if (x,y+1) not in u}
RIM={c for c in blocked if c in allland and c not in UND and ((c[0],c[1]+1) in allland or c in land and hsh(c[0]//2,c[1],12)<.8) and c not in occ and not any(c in u and (c[0],c[1]+1) not in u for u,_,_ in UPS)}
KEEP=set(PORT.values())|{(28+GX,8),(28+GX,7),(28+GX,9),(33+GX,8),(33+GX,9),(33+GX,10),SIGNE,SIGNA};TC=set()
def level(c):return next((i for i,(u,_,_) in enumerate(UPS) if c in u),-1)
def tree(x,y,ok):
    core=[(x+i,y+j) for i in(0,1) for j in(1,2)];top=[(x,y),(x+1,y)]
    if not all(c in allland for c in core) or len({level(c) for c in core})>1:return False
    if any(c in occ or c in grass or c in stair or c in UND or (c in blocked and c not in RIM) for c in core):return False
    if any(c in stair or c in KEEP or c in GATE for c in core+top) or any(c in occ and c not in TC and c not in PORT.values() for c in top):return False
    if min(pd(a,b) for a,b in core)<ok:return False
    for c in core:TC.add(c);occ.add(c);blocked.add(c)
    props.append((y*16+43,TREE,x*16,y*16+3,set(core),set(top)));return True
order=[(x,y) for y in range(-1,H) for x in range(W)]
for x,y in order:
    if y%2==0 and (x+(y//2)%2)%2==0:tree(x,y,1.12)
for x,y in order:tree(x,y,1.12)
# close the canopy: overlapping trees wherever two or more bare cells are left
def fill(x,y,need):
    core=[(x+i,y+j) for i in(0,1) for j in(1,2)];top=[(x,y),(x+1,y)]
    if not all(c in allland for c in core) or len({level(c) for c in core})>1:return
    if any((c in occ and c not in TC) or c in grass or c in UND or (c in blocked and c not in RIM and c not in TC) for c in core):return
    if any(c in KEEP or c in GATE or c in stair for c in core+top) or any(c in occ and c not in TC for c in top):return
    new=[c for c in core if c not in TC]
    if len(new)<need or min(pd(*c) for c in new)<1.12:return
    for c in core:TC.add(c);occ.add(c);blocked.add(c)
    props.append((y*16+43,TREE,x*16,y*16+3,set(core),set(top)))
for need in(3,2,1):
    for x,y in order:fill(x,y,need)
# undergrowth in every gap that is left
CAN=set().union(*[p[5] for p in props])                       # cells a crown or lamp head hangs over
NOFL=CAN|{(x,y+1) for x,y in UND}|{(x,y-1) for x,y in occ if (x,y) in TC and (x,y-1) not in TC and (x,y-1) in CAN}
grass-=CAN
NT=lambda x,y:any((x+a,y+b) in TC for a in(-1,0,1) for b in(-1,0,1))
FERN=obj(0,0,16,16)
for x,y in sorted(interior,key=lambda c:hsh(*c,5)):
    if (x,y) in occ or (x,y) in grass or (x,y) in hole or (x,y) in NOFL or (x,y) in CNR:continue
    d=pd(x,y);r=hsh(x,y,6)
    if d>1.25:one(FLO,x,y) if r<.6 else one(ROCKU,x,y) if r<.72 else 0
    elif d>1.02 and r<.3:one(FLO,x,y)
grass={c for c in grass if c not in occ}
# trail with ragged edges
STC={(a+i,b+j) for _,a,b in UPS for i in(0,1,2) for j in(0,1,2)}
def ontrail(x,y):
    if (x,y) in STC:return True
    q=[(x-1,y-1),(x,y-1),(x-1,y),(x,y)]
    return not(x>27+GX and y<18) and pd(x-.5,y-.5)<1.02 and all(c in land0 and c not in RIM0 for c in q) and not any(c in MUST for c in q)
TR0=set()
_on={(x,y) for x in range(W) for y in range(H) if ontrail(x,y)};_left=set(_on)
while _left:               # drop little orphan patches of trail
    q=[_left.pop()];cc=set(q)
    while q:
        x,y=q.pop()
        for c in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if c in _left:_left.remove(c);cc.add(c);q.append(c)
    if len(cc)<9 and not cc&set(PORT.values()):_on-=cc
ontrail=lambda x,y:(x,y) in _on
for x,y in land0-RIM0:
    c=[int(ontrail(x+i,y+j)) for j in(0,1) for i in(0,1)]
    if any(c):
        a=FLOOR.copy();m=wang(tuple(c),int(hsh(x,y,3)*3)) if not all(c) else np.ones((16,16),bool);a[m]=G[m];put(L0,a,x*16,y*16);TR0.add((x,y))
DK=np.array([(8,16,48),(16,24,56),(16,32,72),(24,40,80)],np.uint8);DM={tuple(a):tuple(b) for a,b in zip(MR,DK)}
for x,y in SH_:
    if (x,y) in UP or (x,y) not in land0:continue
    d=L0[y*16:y*16+16,x*16:x*16+16]
    for j in range(16 if (x,y-1) in UP else 7):
        for i in range(16):
            v=tuple(d[j,i,:3]);d[j,i,:3]=DM.get(v) or tuple(int(q*.62)//8*8 for q in v)
for x,y in grass:put(L1,GRS,x*16,y*16)
for x,y in PORT.values():put(L1,GLY,x*16,y*16)
pix=blank()
for _,a,px,py,so,ca in sorted(props,key=lambda p:p[0]):put(pix,a,px,py)
solid=set(blocked);walk={c for c in allland if c not in solid}|set(GATE)
nearw=lambda x,y:any((x+a,y+b) in walk for a in(-1,0,1) for b in(-1,0,1,2))
for y in range(H):
    for x in range(W):
        s=pix[y*16:y*16+16,x*16:x*16+16]
        if s[...,3].any():put(L2 if ((x,y) in walk and (x,y) not in GATE) or not nearw(x,y) else L1,s,x*16,y*16)
# drifting rocks, only in open space
BS=[sb(S[56:129,8:40]),sb(S[56:129,43:75]),sb(S[56:103,78:110])]
rk=[(x,y) for y in range(H-5) for x in range(W-2)];random.shuffle(rk);done=[]
for x,y in rk:
    i=random.choice((0,1,1,2));a=BS[i];hh=a.shape[0]//16+1
    if any(math.hypot(x-p,y-q)<6 for p,q in done) or any((x+p,y+q) in allland for p in(0,1) for q in range(hh)):continue
    if L1[max(0,y*16-4):(y+hh)*16,max(0,x*16-2):x*16+34,3].any() or L2[y*16:(y+hh)*16,x*16:x*16+32,3].any():continue
    put(L1,a,x*16,y*16);done.append((x,y))
print('drifting rocks',len(done))
STAR=[np.zeros((8,8,4),np.uint8) for _ in range(3)]
STAR[0][3,3]=(80,200,232,255)
for d,c in(((3,3),(184,204,216,255)),((2,3),(56,160,216,255)),((4,3),(56,160,216,255)),((3,2),(56,160,216,255)),((3,4),(56,160,216,255))):STAR[1][d]=c
STAR[2][5,5]=(40,88,168,255)
def stars(L,x,y):         # at most one per cell, thicker along the galaxy arm
    q=skycell(x,y)
    if q.min()!=q.max() or q.max()>2:return
    if hsh(x,y,8)<(.2,.34,.4)[q.max()]:
        r=hsh(x,y,9);put(L,STAR[0 if r<.4 else 1 if r<.52 else 2],x*16+8*int(hsh(x,y,10)*2),y*16+8*int(hsh(x,y,11)*2))
for y in range(H):
    for x in range(W):
        if (x,y) not in allland and not L1[y*16:y*16+16,x*16:x*16+16,3].any() and not L2[y*16:y*16+16,x*16:x*16+16,3].any():stars(L1,x,y)
def flat():
    o=L0.copy()
    for l in(L1,L2):m=l[...,3]>0;o[m]=l[m]
    return Image.fromarray(o[...,:3])
if __name__=='__main__':
    im=flat();im.save('gal.png')
    lk={'A1':'B0','B1':'L0','U1':'C0','C1':'D0','Cx':'H0','D1':'E0'};lk.update({v:k for k,v in lk.items()});inv={v:k for k,v in PORT.items()};seen={PORT['A0']};q_=[PORT['A0']]
    while q_:
        c=q_.pop();n=[(c[0]+a,c[1]+b) for a,b in((1,0),(-1,0),(0,1),(0,-1))]
        if inv.get(c) in lk:n.append(PORT[lk[inv[c]]])
        for d in n:
            if d in walk and d not in seen:seen.add(d);q_.append(d)
    print('missing',[k for k,v in PORT.items() if v not in seen],'gate',all(g in seen for g in GATE),'walk',len(walk),'cut off',len(walk-seen),'trees',sum(p[1] is TREE for p in props),'metatiles~',len({b''.join(l[y*16:y*16+16,x*16:x*16+16].tobytes() for l in(L0,L1,L2)) for y in range(H) for x in range(W)}))
    from collections import Counter
    cat={}
    for y in range(H):
        for x in range(W):
            k='sky' if (x,y) not in allland and not L1[y*16:y*16+16,x*16:x*16+16,3].any() and not L2[y*16:y*16+16,x*16:x*16+16,3].any() else 'offland' if (x,y) not in allland else 'rim' if (x,y) not in land0 else 'tree' if (x,y) in TC else 'walk' if (x,y) in walk else 'prop'
            cat.setdefault(k,set()).add(b''.join(l[y*16:y*16+16,x*16:x*16+16].tobytes() for l in(L0,L1,L2)))
    print({k:len(v) for k,v in cat.items()})
    can={L[y:y+8,x:x+8][::a,::b].tobytes() for a in(1,) for b in(1,) for L in(L0,L1,L2) for y in range(0,H*16,8) for x in range(0,W*16,8)};print('tiles<',len(can))
    from PIL import ImageDraw
    ov=im.copy();D=ImageDraw.Draw(ov,'RGBA')
    for x,y in walk:D.rectangle((x*16+5,y*16+5,x*16+10,y*16+10),fill=(255,255,0,200) if (x,y) in seen else (255,0,0,255))
    ov.save('ov.png');im.resize((W*32,H*32),0).save('/tmp/g.png')
