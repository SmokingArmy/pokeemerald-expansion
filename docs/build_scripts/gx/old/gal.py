from parts import *
import math,random
SEED=12
from rooms import arch as ARCH
W,H=60,57;random.seed(4)
R=lambda *rs:{(x,y) for a,b,c,d in rs for y in range(b,d+1) for x in range(a,c+1)}
ISL={
'A':R((25,46,33,51),(24,47,35,50),(28,45,32,51)),
'B':R((4,24,18,29),(2,26,20,28),(5,29,11,40),(3,32,12,36),(6,37,17,41),(14,29,19,39),(8,40,14,43),(16,31,20,36)),
'L':R((23,26,38,35),(25,26,34,37),(22,29,39,33),(27,36,32,39)),
'C':R((42,21,54,28),(40,23,56,27),(48,28,54,41),(46,33,55,40),(41,37,52,41),(43,41,50,45),(39,38,44,41)),
'H':R((51,49,55,53),(50,50,56,52)),
'D':R((4,5,14,14),(2,7,16,11),(6,14,12,17),(9,3,13,6)),
'E':R((23,3,38,12),(20,5,40,10),(26,2,35,14),(33,11,37,13)),
}
UPS=[(R((26,19,35,26),(27,18,33,26),(25,21,36,25)),30,26),(R((4,20,15,25),(6,19,13,26),(3,22,16,24)),8,26),(R((41,20,51,24),(43,18,49,25),(40,21,52,23)),46,25)]
UP=set().union(*[u for u,_,_ in UPS])
ISL['B']-=R((12,31,13,35));  # hole in the ring
HIGH={'D','E'}
land=set().union(*ISL.values())
PATH={'A':[(27,49),(30,48),(33,47)],
'B':[(17,38),(15,39),(9,39),(8,36),(8,31),(8,28),(8,24),(10,22),(13,22)],'B2':[(8,29),(16,28),(17,33),(17,38)],
'L':[(24,31),(28,33),(29,36),(33,33),(36,30),(31,29),(31,28)],'U':[(31,27),(31,24),(28,22),(33,21)],
'C':[(53,39),(50,38),(44,39),(45,43),(48,44)],'C2':[(50,38),(51,31),(51,28),(47,27),(47,22),(43,21)],
'H':[(52,52),(54,51)],'D':[(14,10),(10,8),(6,10),(9,13),(9,16)],'E':[(22,8),(24,10),(31,10),(31,7),(31,6)]}
near={}
def seg(p,q):
    n=max(abs(p[0]-q[0]),abs(p[1]-q[1]),1)*3
    return [(p[0]+(q[0]-p[0])*k/n,p[1]+(q[1]-p[1])*k/n) for k in range(n+1)]
P=[c for v in PATH.values() for a,b in zip(v,v[1:]) for c in seg(a,b)]
def pd(x,y):return min(math.hypot(x-a,y-b) for a,b in P)
PORT={'A0':(27,49),'A1':(33,47),'B0':(17,38),'B1':(13,22),'L0':(24,31),'U1':(33,21),'C0':(53,39),'C1':(43,21),'Cx':(48,44),'H0':(52,52),'D0':(14,10),'D1':(9,16),'E0':(22,8)}
# ---------- images ----------
def blank():return np.zeros((H*16,W*16,4),np.uint8)
L0=blank();L0[...,3]=255;L1=blank();L2=blank()
def put(im,a,x,y):
    h,w=a.shape[:2]
    if a.shape[2]==3:a=np.dstack([a,np.full((h,w),255,np.uint8)])
    y0,x0=max(0,-y),max(0,-x);y1,x1=min(h,im.shape[0]-y),min(w,im.shape[1]-x)
    if y1<=y0 or x1<=x0:return
    s=a[y0:y1,x0:x1];d=im[y+y0:y+y1,x+x0:x+x1];m=s[...,3]>0;d[m]=s[m]
# nebula: posterised cloud, tiles every 16x9 cells
PW,PH=480,304;cols=np.array([(0,0,32),(0,16,88),(8,32,80),(8,56,112),(8,72,144),(40,88,168)],np.uint8)
yy,xx=np.mgrid[0:PH//2,0:PW//2];rs=np.random.RandomState(SEED);f=np.zeros((PH//2,PW//2))
for k in range(1,20):
    for _ in range(3):
        a,b=rs.randint(-k,k+1),rs.randint(-k,k+1);f+=np.cos(2*math.pi*(a*xx/(PW/2)+b*yy/(PH/2))+rs.rand()*7)/(1+(a*a+b*b)**.85)
f=(f-f.min())/(f.max()-f.min());q=np.digitize(f,[.6,.69,.76,.83,.9]);neb=cols[q].repeat(2,0).repeat(2,1)
for y in range(0,H*16,PH):
    for x in range(0,W*16,PW):put(L0,neb,x,y)
q8=q.repeat(2,0).repeat(2,1)
STAR=[np.zeros((8,8,4),np.uint8) for _ in range(3)]
STAR[0][3,3]=(80,200,232,255)
for d,c in(((3,3),(184,204,216,255)),((2,3),(56,160,216,255)),((4,3),(56,160,216,255)),((3,2),(56,160,216,255)),((3,4),(56,160,216,255))):STAR[1][d]=c
STAR[2][5,5]=(40,88,168,255)
# ---------- islands ----------
S_=lambda a:np.where((a[...,3:]==0),np.array([0,0,0,0],np.uint8),a)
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
SHC={}
def shadow(px):return tuple(int(v*.62)//8*8 for v in px)
blocked=set(land and set());blocked=set()
CRY[:20,:4,3]=0
def draw(mask,imgE,high=False,over=None):
    if over:blocked.difference_update(mask)
    I=lambda x,y:(x,y) in mask
    # hanging rock first
    for (x,y) in sorted(mask):
        if not I(x,y+1):
            run=0
            while I(x-run-1,y) and not I(x-run-1,y+1):run+=1
            s=strip[:,(run%2)*16:(run%2)*16+16]
            put(L1,s,x*16,y*16+16);blocked.add((x,y+1)) if over else None
            if high and run%2==0 and I(x+1,y) and not I(x+1,y+1) and ((x*7+y*3)%5<3):put(L1,big,x*16,y*16+13)
    for (x,y) in mask:
        n,s,e,w=I(x,y-1),I(x,y+1),I(x+1,y),I(x-1,y)
        k=('' if n else 'N')+('' if s else 'S')+('' if w else 'W')+('' if e else 'E')
        L1[y*16:y*16+16,x*16:x*16+16]=0
        if k:
            assert k in EC,(x,y,k);put(L1,EC[k],x*16,y*16);blocked.add((x,y)) if not over or 1 else 0
        else:
            c=[c for c,(a,b) in dict(NW=(-1,-1),NE=(1,-1),SW=(-1,1),SE=(1,1)).items() if not I(x+a,y+b)]
            if c:
                put(L1,G,x*16,y*16)
                for q_ in c:
                    t=IC[q_];g=np.dstack([G,np.full((16,16),255,np.uint8)]);m=(t!=g).any(2);d=L1[y*16:y*16+16,x*16:x*16+16];d[m]=t[m]
            else:put(L0,G,x*16,y*16)
for n,m in ISL.items():draw(m,None,n in HIGH)
# upper terrace casts a shadow on the lower island, then sits on top
for (x,y) in UP:
    if (x,y+1) not in UP:
        for yy_ in((y+1)*16,(y+2)*16):
            for py in range(yy_,yy_+(16 if yy_==(y+1)*16 else 7)):
                for px in range(x*16,x*16+16):
                    for im in(L0,):
                        if L0[py,px,0]>L0[py,px,2]+20:L0[py,px,:3]=shadow(L0[py,px,:3])
stair=set()
for u,STX,STY in UPS:
    draw(u,None,over=True)
for u,STX,STY in UPS:
    put(L1,cell(22,16,2,2),STX*16,STY*16);stair|={(STX+i,STY+j) for i in(0,1) for j in(0,1)}
blocked-=stair
allland=(land|UP)
interior=allland-blocked
occ={c for c in stair}|{(a+i,b+k) for _,a,b in UPS for i in(0,1) for k in(-1,2)}
props=[]        # (sort y, image, px, py, solid cells, canopy cells)
def free(cs,r=0):return all(c in interior and c not in occ for c in cs)
def add(a,x,y,solid,can=(),oy=0,ox=0):
    for c in solid:occ.add(c);blocked.add(c)
    props.append((y*16+a.shape[0],a,x*16+ox,y*16+oy,set(solid),set(can)))
def one(a,x,y,ox=0,oy=0):
    if free([(x,y)]):add(a,x,y,[(x,y)],ox=ox,oy=oy);return True
for n,(x,y) in PORT.items():occ.add((x,y))
occ|={(30,5),(31,5)}
# arch, lamps, sign at the Nebulane gate
ax,ay=29,3;arch=np.array(ARCH);add(arch,ax,ay,[(ax+i,ay+j) for i in range(4) for j in(0,1)]+[(ax,ay+2),(ax+3,ay+2)],oy=2)
pave=[(x,y) for y in range(6,12) for x in(30,31)]+[(x,y) for x in range(25,30) for y in(10,11)]+[(x,y) for x in range(28,34) for y in(6,7)]
PV=cell(34,16);pv=set(pave)
for x,y in pave:
    if (x,y) in occ and y<6:continue
    put(L1,PV,x*16,y*16);d=L1[y*16:y*16+16,x*16:x*16+16];c=(80,200,232,255)
    if (x-1,y) not in pv:d[:,0]=c
    if (x+1,y) not in pv:d[:,15]=c
    if (x,y+1) not in pv:d[15,:]=c
    if (x,y-1) not in pv and y>6:d[0,:]=c
    occ.add((x,y))
add(LAMP,28,7,[(28,9)],[(28,7)]);add(LAMP,33,8,[(33,10)],[(33,8),(33,9)]);one(SIGN,29,9)
one(SIGN,29,47)
# crystals flank the portals / mark landmarks
def crystal(x,y):
    c=[(x+i,y+j) for i in(0,1) for j in(0,1)]
    if free(c):add(CRY,x,y,c);return True
BOULD=sb(S[135:167,7:39])
def boulder(x,y):
    c=[(x+i,y+j) for i in(0,1) for j in(0,1)]
    if free(c):add(BOULD,x,y,c);return True
for x,y in((30,49),(33,19),(27,20),(53,50),(41,22),(5,9),(9,11),(23,6),(35,8),(12,20),(53,26),(34,30),(48,32),(44,42),(15,37),(6,33),(29,38-1)):crystal(x,y)
for x,y in((15,29),(9,38),(5,35),(26,33),(36,31),(49,40),(53,33),(41,39),(48,19),(12,8),(5,22),(24,10),(37,8),(10,41)):boulder(x,y)
# tall grass in soft patches lying across the paths
grass=set()
for cx,cy,rx,ry in((8,35.5,2.6,3.2),(16,31.5,1.7,3.2),(10.5,26,2.8,1.6),(33.5,33,3.4,1.5),(51,33.5,2.2,3.0),(48.5,24.8,3.0,1.8),(46,40,2.8,1.6),(11.5,11,2.4,2.2),(6.5,13,1.8,1.6),(25.6,8.4,1.7,1.2),(29.5,22.6,2.4,1.5),(9.5,24,2.4,.9)):
    for y in range(H):
        for x in range(W):
            if (x,y) in interior and (x,y) not in occ and ((x-cx)/rx)**2+((y-cy)/ry)**2<1+.25*math.sin(x*2.1+y*1.3):grass.add((x,y))
# trees: woods wherever the trail isn't
def tree(x,y,ok=1.35):
    core=[(x+i,y+j) for i in(0,1) for j in(1,2)];top=[(x,y),(x+1,y)]
    if not all(c in allland for c in core):return False
    if any(c in occ and c not in TC for c in core) or any(c in grass for c in core) or any(c in stair for c in core+top):return False
    if any(c in blocked and c not in TC and c not in RIM for c in core):return False
    if min(pd(a+.0,b+.0) for a,b in core)<ok:return False
    if any(c in PORT.values() or c in {(28,8),(28,7),(28,9),(33,8),(33,9),(33,10),(29,9)} for c in top+core):return False
    for c in core:TC.add(c);occ.add(c);blocked.add(c)
    props.append((y*16+43,TREE,x*16,y*16+3,set(core),set(top)));return True
TC=set();allm=list(ISL.values())+[u for u,_,_ in UPS]
UND={(x,y+1) for m in allm[-3:] for x,y in m if (x,y+1) not in m}
RIM={c for c in blocked if (c[0],c[1]+1) in allland and c not in UND and not any(c in m and (c[0],c[1]+1) not in m for m in allm[-3:])}
if 1:
    order=[(x,y) for y in range(H) for x in range(W)];
    for x,y in order:
        if (x+(y//2)%2)%2 or y%2:continue
        v=math.sin(x*.7+y*.31)+math.sin(y*.9-x*.23)
        if v>-1.45:tree(x,y)
    for x,y in order:
        if random.random()<.45:tree(x,y,1.35)
# flowers hug the woods and the trail edge; a few stones
for x,y in sorted(interior,key=lambda c:random.random()):
    if (x,y) in occ or (x,y) in grass:continue
    d=pd(x,y);nt=any((x+a,y+b) in TC for a in(-1,0,1) for b in(-1,0,1))
    if d>1.15 and random.random()<(.55 if nt else .3):one(FLO,x,y)
    elif d>1.0 and random.random()<.10:one(ROCKB if random.random()<.5 else ROCKU,x,y)
for x,y in grass:
    if (x,y) not in occ:put(L0,GRASS,x*16,y*16);L1[y*16:y*16+16,x*16:x*16+16]=0
grass={c for c in grass if c not in occ}
# portals
def ring(x,y):put(L1,GLY,x*16,y*16)
for n,(x,y) in PORT.items():ring(x,y)
# paint props back to front, split between "behind the player" and "over the player"
pix=blank()
for _,a,px,py,so,ca in sorted(props,key=lambda p:p[0]):
    put(pix,a,px,py)
solid=set(blocked)
walk={c for c in allland if c not in solid}
walk|={(30,5),(31,5)}
for y in range(H):
    for x in range(W):
        s=pix[y*16:y*16+16,x*16:x*16+16]
        if not s[...,3].any():continue
        if (x,y) in walk:put(L2,s,x*16,y*16) if (x,y) not in((30,5),(31,5)) else put(L1,s,x*16,y*16)
        else:put(L1,s,x*16,y*16)
# drifting rocks
BS=[sb(S[56:129,8:40]),sb(S[56:129,43:75]),sb(S[56:103,78:110])]
for i,x,y in((1,18,14),(0,42,8),(2,46,12),(1,50,5),(2,55,9),(0,19,46),(2,14,48),(1,7,49),(2,3,46),(1,36,43),(2,38,48),(0,45,49),(2,21,20),(1,56,14),(2,37,16),(0,57,34),(2,53,45),(1,1,16),(2,20,41),(2,24,42)):
    a=BS[i];c=[(x+p,y+q) for p in range(-0,2) for q in range(a.shape[0]//16+1)]
    if not L1[y*16:y*16+a.shape[0],x*16:x*16+32,3].any():put(L1,a,x*16,y*16)
    else:print('rock hits',x,y)
# stars in open space
for y in range(H*2):
    for x in range(W*2):
        a=L1[y*8:y*8+8,x*8:x*8+8]
        if not a[...,3].any() and (x//2,y//2) not in allland and q8[(y*8)%PH:(y*8)%PH+8,(x*8)%PW:(x*8)%PW+8].max()<=1 and random.random()<.05:put(L1,STAR[random.choice((0,0,0,1,2,2))],x*8,y*8)
def flat():
    o=L0.copy()
    for l in(L1,L2):m=l[...,3]>0;o[m]=l[m]
    return Image.fromarray(o[...,:3])
if __name__=='__main__':
    im=flat();im.save('gal.png');u=lambda L:len({L[y:y+8,x:x+8].tobytes() for y in range(0,H*16,8) for x in range(0,W*16,8)});print('unique',u(L0),u(L1),u(L2))
    comp=set();seen={PORT['A0']};q_=[PORT['A0']];lk={'A1':'B0','B1':'L0','U1':'C0','C1':'D0','Cx':'H0','D1':'E0'};lk.update({v:k for k,v in lk.items()});inv={v:k for k,v in PORT.items()}
    while q_:
        c=q_.pop();n=[(c[0]+a,c[1]+b) for a,b in((1,0),(-1,0),(0,1),(0,-1))]
        if inv.get(c) in lk:n.append(PORT[lk[inv[c]]])
        for d in n:
            if d in walk and d not in seen:seen.add(d);q_.append(d)
    print('reached',[k for k,v in PORT.items() if v in seen],'arch',(30,5) in seen,'walkable',len(walk),'cut off',len(walk-seen),'trees',sum(p[1] is TREE for p in props))
    from PIL import ImageDraw
    ov=im.copy();D=ImageDraw.Draw(ov,'RGBA')
    for y in range(H):
        for x in range(W):
            if (x,y) in walk:D.rectangle((x*16+5,y*16+5,x*16+10,y*16+10),fill=(255,255,0,200) if (x,y) in seen else (255,0,0,255))
    ov.save('ov.png')
