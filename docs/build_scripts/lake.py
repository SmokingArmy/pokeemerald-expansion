import sys;sys.path.insert(0,'/home/claude/w')
from mapr import *
import collections,random,math
random.seed(11)
W,H=42,38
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
def fix(v):  # remove diagonal saddles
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
                assert base[y,x]==0,(x,y,base[y,x],'overlap');base[y,x]=tab[k]
def rects(R): return lambda x,y:any(a<=x<=c and b<=y<=d for a,b,c,d in R)
# ---- cliffs (raised grove, north-east) ----
hi=set()
def block(a,b,c,d):
    for y in range(b,d+1):
        for x in range(a,c+1):hi.add((x,y))
block(24,5,37,9);block(26,4,36,4);block(28,3,33,3);block(25,10,37,10);block(26,11,35,11);block(27,12,33,12)
def cliff():
    for (x,y) in hi:
        n,s,e,w=[q in hi for q in((x,y-1),(x,y+1),(x+1,y),(x-1,y))]
        t=0
        if not s:t=80 if not w else 82 if not e else 81
        elif not n:t=64 if not w else 66 if not e else 65
        elif not w:t=72
        elif not e:t=74
        elif (x-1,y+1) not in hi:t=227
        elif (x+1,y+1) not in hi:t=327
        elif (x-1,y-1) not in hi:t=407
        elif (x+1,y-1) not in hi:t=316
        base[y,x]=t
cliff()
SX=29
keep=set()
for k,t in enumerate((116,117,118)):base[12,SX-1+k]=t;keep.add((SX-1+k,12))
# ---- water: lake in the west narrowing to a river, pond end in the east ----
def water(x,y):
    c=25.6+0.9*math.sin(x*0.33+0.6);h=2.1+0.35*math.sin(x*0.9)
    river=abs(y-c)<h and 9<=x<=33
    lake=((x-10.5)/6.0)**2+((y-23.2)/5.3)**2<1
    pond=((x-32.6)/4.2)**2+((y-26.0)/3.1)**2<1
    return river or lake or pond
wv=verts(water)
BX=19
for y in range(20,33):                    # straight banks where the bridge meets them
    for x in range(BX-1,BX+5): wv[y,x]=23<=y<=28
lay(wv,WT,'W')
wat=base==97
# ---- houses go first so that paths can run up to the doors ----
def put(x,y,rows,k=True):
    for j,r in enumerate(rows):
        for i,q in enumerate(r):
            if q is not None:
                base[y+j,x+i]=q
                if k:keep.add((x+i,y+j))
house=lambda b:[[b+8*j+i for i in range(4)] for j in range(5)]
put(10,8,house(640));put(33,13,house(644))
put(4,9,house(644)) if 0 else None
# ---- paths ----
B0=22;B1=28
for y in range(B0,B1+1):
    for k in range(3):keep.add((BX+k,y))
paths=rects([(20,28,21,32),(19,31,20,34),(18,33,19,38),(20,17,21,22),(11,15,15,16),(14,16,21,17),(11,13,12,16),(20,18,26,19),(25,19,35,20),(34,18,35,20),(29,13,30,19)])
lay(verts(paths),PT,'P')
# ---- bridge (3 wide, town pattern) ----
for y in range(B0,B1+1):
    r=(604,605,606) if y==B0 else (612,605,614) if y==B1 else (620,902,622)
    for k in range(3):base[y,BX+k]=r[k]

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
# details before trees so trees avoid them
def fence(x0,x1,y):
    put(x0,y,[[132]*(x1-x0+1)])
def lamp(x,y):put(x,y,[[607],[615],[623]])
one(14,13,639);one(23,21,639);one(31,15,639)
lamp(18,18);lamp(23,29);lamp(26,14);lamp(9,13)
fence(16,20,14)
F=[(16,12,4),(17,12,4),(18,12,3),(19,12,3),(16,13,6),(17,13,6),(18,13,5),(19,13,5),
   (32,14,792),(32,16,794),(32,17,795),(37,14,792),(37,15,794),(38,16,795),(38,17,792),(37,20,795),
   (28,6,6),(29,6,4),(33,6,4),(34,6,6),(28,9,4),(34,9,5),(27,8,5),(35,8,4),
   (24,30,3),(25,30,5),(24,31,5),(16,30,4),(17,29,6),(15,29,6),(7,14,4),(6,13,6),(7,12,5),(27,21,6),(28,21,4)]
for x,y,i in F:
    if free(x,y):one(x,y,i)
put(31,6,[[704,705],[712,713]]) if 0 else put(30,5,[[704,705],[712,713]])
for x,y in((8,12),(20,12),(36,14),(24,16),(32,20),(14,31)): 
    if free(x,y):one(x,y,2)
for x,y in((27,10),(35,10),(38,21),(13,28),(26,28),(5,30)):
    if free(x,y):one(x,y,319)
# rocks in the water
def rock(x,y):
    if (base[y:y+2,x:x+2]==97).all():put(x,y,[[112,113],[120,121]])
rock(7,20);rock(33,25)
for x,y in((11,25),(13,21),(9,26),(27,25),(16,26),(35,24),(6,23)):
    if base[y,x]==97:one(x,y,94)
# tall grass meadow south of the river
blob=lambda x,y,cx,cy,rx,ry:((x-cx)/rx)**2+((y-cy)/ry)**2<1
grass=lambda x,y:blob(x,y,28.5,32.4,3.6,2.2) or blob(x,y,32,33.4,3.4,2.0) or blob(x,y,12,33,2.7,1.7) or blob(x,y,9.4,34,2.2,1.3)
for y in range(H):
    for x in range(W):
        if free(x,y) and grass(x,y):one(x,y,1)
# forest: hand-set accents first, then a dense staggered wall
for x,y in((25,5),(35,5),(26,1),(8,8)): pass
for x,y in((25,6),(35,6),(15,8),(22,12),(7,16),(22,24-10),(30,28),(10,29),(36,29)): tryput(x,y,TREE)
for x,y in((26,8),(36,9),(32,4),(29,4),(24,19),(23,17),(17,20),(38,19),(6,27),(24,33),(16,33),(22,30),(39,24),(9,7)): tryput(x,y,PINE)
def wall(x,y):
    l=4.6+1.3*math.sin(y*0.5)+(1.2 if y<9 else 0)-(1.6 if 17<=y<=27 else 0)
    r=W-3.6+0.9*math.sin(y*0.45+1)
    top=5.0+1.7*math.sin(x*0.42+1.0) if x<22 else 1.6
    bot=H-3.0+1.2*math.sin(x*0.55+0.5)
    return x+.5<l or x+.5>r or y+1<top or y+1.2>bot
road=lambda x,y:16<=x<=20 and y>28
for y in range(-2,H,2):
    for x in range(-1-((y//2)%2),W,2):
        if wall(x,y) and not road(x,y) and (random.random()<.93 or x<4 or x>W-5 or y<1): tryput(x,y,TREE,True)
for y in range(0,H-1):
    for x in range(W):
        if wall(x,y) and not road(x,y) and free(x,y) and random.random()<.35: tryput(x,y,PINE)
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
