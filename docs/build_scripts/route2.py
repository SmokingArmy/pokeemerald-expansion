import sys;sys.path.insert(0,'/home/claude/w')
from mapr import *
import collections,random,math
random.seed(5)
W,H=70,40
T=Map('LAYOUT_LITTLEROOT_TOWN');RT=Map('LAYOUT_ROUTE101')
cnt=collections.Counter(np.concatenate([T.d.ravel(),RT.d.ravel()]).tolist())
best={}
for v,c in cnt.items():
    i=v&1023
    if i not in best or cnt[best[i]]<c:best[i]=v
IM={i:T.metat(i).astype(np.int16) for i in range(1024)}
key=collections.defaultdict(list)
for i in range(1024):
    if len(np.unique(IM[i].reshape(-1,3),axis=0))>1:key[IM[i].tobytes()].append(i)
G=IM[0]
WT=dict(gggg=0,WWWW=97,gggW=88,ggWg=90,Wggg=106,gWgg=104,ggWW=89,WWgg=105,gWgW=96,WgWg=98,WgWW=93,gWWW=92,WWWg=101,WWgW=100)
PT=dict(gggg=0,PPPP=17,gggP=8,ggPg=10,gPgg=24,Pggg=26,ggPP=9,PPgg=25,gPgP=16,PgPg=18,gPPP=12,PgPP=13,PPgP=20,PPPg=21)
base=np.zeros((H,W),int)
def verts(f): return np.array([[bool(f(x,y)) for x in range(W+1)] for y in range(H+1)])
def fix(v,val=True):  # remove diagonal saddles
    for _ in range(6):
        ch=False
        for y in range(H):
            for x in range(W):
                a,b,c,d=v[y,x],v[y,x+1],v[y+1,x],v[y+1,x+1]
                if a==d and b==c and a!=b: v[y,x]=v[y,x+1]=v[y+1,x]=v[y+1,x+1]=True;ch=True
        if not ch:break
    return v
def lay(v,tab,ch):
    v=fix(v)
    for y in range(H):
        for x in range(W):
            k=''.join(ch if q else 'g' for q in(v[y,x],v[y,x+1],v[y+1,x],v[y+1,x+1]))
            if k!='gggg':
                if base[y,x] and (x,y) in keep: continue
                if base[y,x]:print('lay overlap',x,y,base[y,x],k)
                base[y,x]=tab[k]
def rects(R): return lambda x,y:any(a<=x<=c and b<=y<=d for a,b,c,d in R)

def cliff(hi):
    I=lambda x,y:(x,y) in hi or (y<0 and (x,0) in hi) or (x>=W and (W-1,y) in hi)
    for (x,y) in hi:
        n,s,e,w=I(x,y-1),I(x,y+1),I(x+1,y),I(x-1,y);t=0
        if not s:t=80 if not w else 82 if not e else 81
        elif not n:t=64 if not w else 66 if not e else 65
        elif not w:t=72
        elif not e:t=74
        elif not I(x-1,y+1):t=227
        elif not I(x+1,y+1):t=327
        elif not I(x-1,y-1):t=407
        elif not I(x+1,y-1):t=316
        if t:
            if base[y,x]:print('cliff overlap',x,y,base[y,x])
            base[y,x]=t
def cells(*R):return {(x,y) for a,b,c,d in R for y in range(b,d+1) for x in range(a,c+1) if 0<=x<W and 0<=y<H}
keep=set()
def stairs(x,y):
    for k,t in enumerate((116,117,118)):
        assert base[y,x+k]==81,(x+k,y,base[y,x+k]);base[y,x+k]=t;keep.add((x+k,y))
def put(x,y,rows,k=True):
    for j,r in enumerate(rows):
        for i,q in enumerate(r):
            if q is not None:
                base[y+j,x+i]=q
                if k:keep.add((x+i,y+j))
# ---- land and water ----
LAND=[(20,-3,40,17.6),(33,-3,68.5,24.6),(-3,27.4,51,38.6),(-3,19.6,9.6,37),(14,19.6,32,32),(38,35,51,43),(2,1.6,13.6,13.4),(12,15,15.6,18.4),(63,-3,75,12)]
def n(x,y):return .75+.75*math.sin(x*.61+y*.35)*math.cos(y*.53-x*.21)
def land(x,y):
    k=n(x,y)
    return any(a+(k if a>0 else 0)<=x<=c-k and b+(k if b>0 else 0)<=y<=d-(k if d<40 else 0) for a,b,c,d in LAND)
wv=verts(lambda x,y:not land(x,y))
B1,B2=43,24
def bank(bx,a,b):
    for y in range(a-3,b+4):
        for x in range(bx-1,bx+5):wv[y,x]=a<=y<=b
bank(B1,24,27);bank(B2,18,24)
wv[:,1]=wv[:,0];wv[H,:]=wv[H-1,:]
lay(wv,WT,'W')
# ---- ledges ----
M1=cells((23,0,34,11),(35,0,63,16),(22,0,22,9),(64,0,64,14))-cells((35,15,37,16),(61,16,63,16))
M2=cells((41,0,58,8),(39,0,40,6),(59,0,60,6))
M3=cells((44,0,55,2),(42,0,43,1))
M15=cells((41,9,59,11),(38,0,61,10),(36,0,37,7),(62,0,62,8))
A2=cells((25,0,32,4),(33,0,33,3),(24,0,24,3))
L=[M1,M15,M2,A2,cells((17,23,21,28),(16,24,16,27)),cells((2,22,6,26)),cells((5,5,10,9),(6,4,9,4)),cells((30,30,36,32),(31,33,35,33))]
for h in L:cliff(h)
stairs(29,11);stairs(54,16);stairs(49,8);stairs(49,11);stairs(18,28);stairs(3,26);stairs(7,9);stairs(32,33)
for bx,a,b in((B1,23,27),(B2,17,24)):
    for y in range(a,b+1):
        r=(604,605,606) if y==a else (612,605,614) if y==b else (620,902,622)
        for k in range(3):base[y,bx+k]=r[k];keep.add((bx+k,y))
# ---- paths (Oldale road south, west road to Petalburg, beach + mountain trail) ----
P=[(44,28,45,40),(38,34,45,35),(26,35,39,36),(15,33,27,34),(14,33,16,35),(-1,32,15,33),(44,20,45,24),
   (40,20,50,21),(42,19,53,21),(50,19,56,20),(55,17,56,20),(55,13,56,16),(50,13,56,14),(50,9,51,14),(25,26,26,34),(25,14,26,17),(25,13,31,14),(30,12,31,14)]
lay(verts(rects(P)),PT,'P')
# ---- sprites: composed in pixels, then matched back to real metatiles ----
TREE=[(0,0,33),(1,0,34),(-1,1,40),(0,1,41),(1,1,42),(2,1,43),(0,2,49),(1,2,50)]
PINE=[(0,0,56),(0,1,57)]
def basepx():return {}
sprites=[]
free=lambda x,y:base[y,x]==0
def cellpx(x,y,sp):
    p=IM[base[y,x]].copy()
    core=any((sx+a,sy+b)==(x,y) and i not in(40,43) for sx,sy,S in sp for a,b,i in S)
    for sx,sy,S in sorted(sp,key=lambda s:(s[1],s[0])):
        for a,b,i in S:
            if sx+a==x and sy+b==y and not(core and i in(40,43)):
                m=(IM[i]!=G).any(-1);p[m]=IM[i][m]
    return p
def match(x,y,sp):
    q=key.get(cellpx(x,y,sp).tobytes());
    return max(q,key=lambda i:cnt.get(best.get(i,-1),0)) if q else None
occ={}
def tryput(x,y,S,edge=False):
    cells=[(x+a,y+b) for a,b,i in S]
    core=[(x+a,y+b) for a,b,i in S if i not in(40,43)]
    for c in core:
        if c in NO:return False
        if not(0<=c[0]<W and 0<=c[1]<H):
            if edge:continue
            return False
        if not free(*c):return False
    n=sprites+[(x,y,S)]
    for c in cells:
        if 0<=c[0]<W and 0<=c[1]<H:
            near=[s for s in n if abs(s[0]-c[0])<4 and abs(s[1]-c[1])<4]
            if match(*c,near) is None:return False
    sprites.append((x,y,S));return True
def bake():
    for y in range(H):
        for x in range(W):
            near=[s for s in sprites if abs(s[0]-x)<4 and abs(s[1]-y)<4]
            if any((s[0]+a,s[1]+b)==(x,y) for s in near for a,b,i in s[2]): out[y,x]=match(x,y,near)
one=lambda x,y,i:put(x,y,[[i]])
NO=cells((0,0,1,39),(0,38,69,39),(29,9,31,13),(54,14,56,19),(49,6,51,13),(18,26,20,31),(3,24,5,31),(7,7,9,12),(32,31,34,35),(43,20,45,39),(24,13,26,31))

one=lambda x,y,i:put(x,y,[[i]])
def opt(L,i):
    for x,y in L:
        if free(x,y):one(x,y,i)
def lamp(x,y):
    if all(free(x,y+k) for k in range(3)):put(x,y,[[607],[615],[623]])
put(50,4,[[704,705],[712,713]])
one(47,31,639);one(2,30,639);one(52,22,639) if free(52,22) else None;one(58,14,639)
lamp(41,30);lamp(12,29);lamp(47,17);lamp(28,30)
def rock(x,y):
    if (base[y:y+2,x:x+2]==97).all():put(x,y,[[112,113],[120,121]])
for q in((4,1),(14,7),(1,8),(61,28),(66,31),(56,33),(58,36),(18,36),(28,36),(52,30),(64,24),(12,23)):rock(*q)
for x,y in((3,14),(13,4),(16,11),(10,16),(18,15),(67,17),(68,21),(54,28),(60,31),(63,35),(53,37),(24,37),(33,37),(37,37),(13,37),(8,37),(11,27),(35,26),(39,26),(55,26),(65,28),(17,18),(30,22),(34,24)):
    if base[y,x]==97:one(x,y,94)
F=[(48,5,4),(49,6,6),(52,5,4),(53,6,6),(47,6,5),(54,4,3),(45,34,5),(47,33,4),(48,33,6),(40,32,3),(41,34,5),(19,23,3),(20,23,5),(19,24,5),(20,24,3),(27,28,4),(28,28,6),(23,30,4),(22,31,6),(11,31,4),(12,35,5),(7,30,6),(8,30,4),(5,35,5),(33,31,4),(34,31,5),(32,31,6),(51,18,6),(52,18,4),(41,18,5),(57,11,6),(58,11,4),(60,20,4),(61,19,6),(7,6,4),(8,6,6)]
for x,y,i in F:opt([(x,y)],i)
opt([(46,18),(39,20),(24,31),(9,31),(37,31),(4,30),(33,15),(60,12),(47,36)],2)
opt([(58,19),(22,15),(62,18),(9,35),(41,12),(52,11),(38,30),(21,34),(43,4)],319)
blob=lambda x,y,cx,cy,rx,ry:((x-cx)/rx)**2+((y-cy)/ry)**2<1+.22*math.sin(x*1.7+y*2.3)
gr=[(29.2,8.0,5.5,2.2),(42.5,13.8,5.0,1.7),(30.5,15.6,2.8,1.4),(19.5,25,2.9,1.8),(4,23.7,1.8,1.4),(34,35.0,3.4,1.0),(19,36,3.4,1.0),(60,20.6,2.6,1.4),(6,36,3,1.0),(44,5.6,2.0,1.4),(56,5.4,1.8,1.4)]
for y in range(H):
    for x in range(W):
        if free(x,y) and (x,y)!=(22,25) and any(blob(x,y,*g) for g in gr):one(x,y,1)
# forest
for x,y in((36,18),(38,18),(36,20),(38,20),(58,16),(60,16),(58,16),(47,29),(48,31),(39,29),(28,26),(16,30),(18,30),(10,29),(9,34),(29,34),(22,34),(6,28),(40,37),(47,37),(40,35),(47,35),(36,12),(61,11),(24,8),(34,14)):tryput(x,y,TREE)
for x,y in((30,27),(21,29),(13,31),(39,31),(20,32),(22,13),(33,13),(59,10),(46,11),(57,17),(63,17),(37,16),(1,28),(8,34),(46,5),(55,5),(24,34),(4,10),(11,7),(23,5),(35,8),(48,18),(37,22),(53,22),(8,21),(30,31),(35,31)):tryput(x,y,PINE)
def wall(x,y):
    top=(3.0+1.4*math.sin(x*.5) if x<38 or x>61 else 1.2)
    return (y+1<top and x>=20) or (x>62.5+1.0*math.sin(y*.8)) 
for y in range(-2,H,2):
    for x in range(19-((y//2)%2),W,2):
        if wall(x,y):tryput(x,y,TREE,True)
for y in range(H-1):
    for x in range(W):
        if wall(x,y) and free(x,y) and random.random()<.3:tryput(x,y,PINE)
# woods close in on everything that is not trail, clearing, grass or a landmark
NP=[(41,33),(36,34),(23,32),(26,28),(47,20),(33,32),(12,32),(19,34),(20,34),(2,30),(47,31)]
import numpy as _n
S0=[(x,y) for y in range(H) for x in range(W) if base[y,x] in PT.values() and base[y,x]] + [(x,y) for x,y in keep if base[y,x] in(116,117,118,604,605,606,612,613,614)]+NP
S1=[(x,y) for y in range(H) for x in range(W) if base[y,x]==1]
A0=_n.array(S0);A1=_n.array(S1)
def dist(x,y):return min(_n.hypot(A0[:,0]-x,A0[:,1]-y).min(),_n.hypot(A1[:,0]-x,A1[:,1]-y).min()+.55)
DF=_n.array([[dist(x,y) for x in range(W)] for y in range(H)])
SHORE=lambda x,y:any(0<=x+a<W and 0<=y+c<H and base[y+c,x+a] in WT.values() and base[y+c,x+a] for a in(-1,0,1) for c in(-1,0,1))
def deep(x,y,S,m):
    return all((not(0<=x+a<W and 0<=y+c<H)) or DF[y+c,x+a]>m for a,c,i in S if i not in(40,43))
GL=[(48.5,34.5,2.2),(33,31,3),(50.5,5.5,4.2),(7.5,7,2.4),(56,13,1.6)]      # open glades around landmarks
gl=lambda x,y:any(math.hypot(x-a,y-c)<r for a,c,r in GL)
for off in(0,1):
    for y in range(off,H-2):
        for x in range(W-1):
            if (x+(y//2))%2==off%2 and not gl(x+.5,y+1) and deep(x,y,TREE,1.6):tryput(x,y,TREE)
for y in range(H-2):
    for x in range(W-1):
        if not gl(x+.5,y+1) and deep(x,y,TREE,1.45):tryput(x,y,TREE)
for y in range(H-1):
    for x in range(W):
        if free(x,y) and not gl(x,y) and deep(x,y,PINE,1.3) and random.random()<.75:tryput(x,y,PINE)
taken={(sx+a,sy+c) for sx,sy,S in sprites for a,c,i in S}
fl=[(3,5),(4,6),(3,4),(5,6)]
for y in range(H):
    for x in range(W):
        if base[y,x]==0 and (x,y) not in taken and (x,y) not in NP and (x,y) not in NO and not SHORE(x,y):
            nt=any((x+a,y+c) in taken for a in(-1,0,1) for c in(-1,0,1));v=math.sin(x*.9+y*.4)+math.cos(y*.8-x*.3)
            if DF[y,x]>.9 and v>.75 and random.random()<.6:one(x,y,fl[int(abs(x//5+y//4))%4][random.randrange(2)])
            elif nt and DF[y,x]>1.4 and random.random()<.3:one(x,y,random.choice((2,2,319)))
out=base.copy();bake()
# ---- collision / elevation from how the same tiles are used in the real maps ----
treecore={(sx+a,sy+b) for sx,sy,S in sprites for a,b,i in S if i not in(40,43)}
blk=np.zeros((H,W),np.uint16)
for y in range(H):
    for x in range(W):
        i=int(out[y,x]);v=best.get(i)
        if (x,y) in treecore:f=(1<<10)|(3<<12)
        elif base[y,x]==0:f=3<<12
        elif 640<=i<680:f=1<<10
        elif 792<=i<=795:f=3<<12
        elif v is not None:f=v&0xFC00
        else:f=(1<<10)|(3<<12);print('default',i)
        blk[y,x]=i|f
