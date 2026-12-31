# ---- Frostline Pass: up through the snow, over three cracks in the ice
low=blob(27,58,22,15,71,.05)|blob(27,40,21,17,72,.05)|blob(28,20,20,13,73,.05)|blob(28,7,13,9,74,.05);ground(low,fall=110)
top=blob(28,8.6,16,9.4,75,.05);raised(top,24)
road(way([(28,72),(28,66),(30,62),(30,58)],1.2)|way([(30,56.6),(29,53),(33,49),(34,45)],1.2)|way([(34,42),(31,38),(22,36),(17,31),(16.5,27)],1.2)|way([(16.5,24.6),(20,22),(28,21)],1.2)|way([(28,20),(28,12),(28,3)],1.2)|way([(22,36),(12,38)],1))
steps(27,17,2,3)
def crack(y,x0,x1):                                        # a gap of one cell, deep blue below
    m=(yy>=y*16+1)&(yy<y*16+15)&(xx>=x0*16)&(xx<x1*16)&P.ga&~CLIFF
    wob=(2*np.sin(xx*np.pi/16)+1.2*np.sin(xx*np.pi*3/16)).astype(int);t=yy-y*16
    m=(t>=1+np.clip(wob,0,3))&(t<=14+np.clip(wob,-3,0))&(xx>=x0*16)&(xx<x1*16)&(P.ga)&~CLIFF
    k=t-1-np.clip(wob,0,3);P.g[m]=C('183058');P.g[m&(k<6)]=C('5890c8');P.g[m&(k<3)]=C('98c8e8');P.g[m&(k<6)&(xx%16<2)]=C('78b0d8');P.g[m&(t>12)]=C('284878')
    for x in range(x0,x1):P.col[y,x]=1 if P.ga[y*16+8,x*16+8] else P.col[y,x]
CRK=(57,43,25)
for y in CRK:crack(y,0,56)
EXR=77                                                     # looks that are swapped in; nobody ever sees this row
for x in range(2,6):
    r=(slice(EXR*16,EXR*16+16),slice(x*16,x*16+16));P.g[r]=GT[r];P.ga[r]=1;LAND[r]=1
r=(slice(EXR*16,EXR*16+16),slice(3*16,4*16));Y_,X_=np.mgrid[0:16,0:16]
for cx,cy,rr in((4,6,5),(11,5,5),(8,10,6),(3,12,4),(13,12,4)):
    d=np.hypot(X_-cx,Y_-cy);v=P.g[r];v[d<rr]=C('d0e0f0');v[d<rr-1]=C('e8f0f8');v[(d<rr-1)&(X_+Y_<cx+cy)]=C('f8f8f8')
DOORS={}
# big soft drifts, so the snow is not one flat sheet
def drift(cx,cy,rx,ry,sd):
    m=blob(cx,cy,rx,ry,sd,.12)&P.ga&~CLIFF&~ROAD&LAND;m=Q(m)&P.ga&~CLIFF&~ROAD;e=m&~np.roll(m,-1,0);r=(P.g[...,2]>200)&m
    a=GT.copy();a[(GT==np.array(GR[1])).all(-1)]=C('d8e8f8');a[(GT==np.array(GR[2])).all(-1)]=C('c0d0e8');P.g[r]=a[r]
for i,q in enumerate(((12,62,5,2.4),(40,64,6,2.2),(20,67,4,1.6),(44,52,3,2),(14,52,4,2),(24,48,4,1.6),(40,39,4,1.8),(10,33,3,1.6),(24,30,5,1.4),(38,29,4,1.4),(38,22,5,1.6),(18,20,3,1.2),(18,8,4,2.2),(38,8,4,2.4),(24,15,3,1),(34,4,3,1.2))):drift(*q,200+i)
heath(blob(13,64,5,2,41),1);heath(blob(42,61,4,1.8,42),2);heath(blob(12,48.6,3,1.6,43),3);heath(blob(42,46.6,3.4,1.2,44),4);heath(blob(41,31,3.4,1.8,45),5);heath(blob(22,28.6,3,1,46),6);heath(blob(36,21.6,4,1.4,47),7);heath(blob(18,12,3.4,1.6,48),8);heath(blob(38,11,3,1.6,49),9)
OBST=[];TREES=(PINE,PINE,PINW,PINW)
def solid(x,y):P.col[y,x]=1
def rock_(x,y,i=0):                                         # a snowy rock that fills exactly one cell
    k=S_[i];put(k,x*16+8,y*16+16,solid=0);solid(x,y);OBST.append((x,y))
def tr(x,y,i,w=1):                                          # a tree that stands on w cells from x on
    k=TREES[i];put(k,x*16+8*w,y*16+16,over=(k[1].shape[0]-20)//8*8,solid=0)
    for a in range(w):solid(x+a,y)
def hedge(y,gap,sd):                                        # trees and rocks side by side: nothing rolls through but at the gap
    q=np.random.RandomState(sd);xs=[x for x in range(W) if P.ga[y*16+8,x*16+8] and P.ga[y*16+20,x*16+8] and not CLIFF[y*16+8,x*16+8]];x=min(xs)
    while x<=max(xs):
        if x in gap:x+=1;continue
        if all(x+k<=max(xs) and x+k not in gap for k in range(3)):
            tr(x+1,y,q.randint(2)*2,1);[solid(x+k,y) for k in range(3)];x+=3
        else:rock_(x,y,0);x+=1
hedge(45,(34,),5);hedge(27,(16,),6)
for y_,g_ in((44,34),(26,16)):                              # nobody walks behind the trees, along the crack
    for x in range(W):
        if x!=g_ and P.ga[y_*16+8,x*16+8]:solid(x,y_)
BALLS=((30,61),(22,50),(40,34));STOP=((35,50),(30,34),(31,29),(15,30))
for x,y in STOP:rock_(x,y,0)
HEAPS=((33,62),(19,52),(43,35))                           # fresh snow to roll a new ball from
for x,y in HEAPS:
    r=(slice(y*16,y*16+16),slice(x*16,x*16+16));P.qa[r]|=True;P.q[r]=P.g[EXR*16:EXR*16+16,3*16:4*16];solid(x,y)
HUT=trim2(over_(raw(548,1388,620,1482),raw(20,1692,90,1790)))
def hut(x,by,dx):put(HUT,x*16,by*16,over=(HUT[1].shape[0]-40)//8*8,foot=62,sw=74);DOORS['HUT']=(dx,by-1)
hut(11,37,10)
LANE=np.zeros((H,W),bool)
for a,b,c,d in((28,55,32,66),(18,49,36,53),(33,43,35,52),(28,33,44,36),(30,28,32,36),(14,29,33,31),(15,24,17,32),(6,33,15,40),(26,16,30,24),(24,66,32,74),(26,0,31,20)):LANE[b:d+1,a:c+1]=1
q=np.random.RandomState(12);RC=ROAD.reshape(H,16,W,16).any((1,3));CC=CLIFF.reshape(H,16,W,16).any((1,3))|EDGE.reshape(H,16,W,16).any((1,3));GA=P.ga.reshape(H,16,W,16).all((1,3));done=[];DR=(P.g.astype(int)==np.array(C('d8e8f8'))).all(-1).reshape(H,16,W,16).mean((1,3))
cand=[(x,y) for y in range(3,73) for x in range(2,54)];q.shuffle(cand)
for x,y in cand:
    if not(GA[y,x] and GA[y,x+1]) or LANE[y,x] or LANE[y,x+1] or CC[max(0,y-1):y+2,x-1:x+3].any() or RC[y-3:y+2,x-1:x+3].any() or HEATH[y-1:y+1,x:x+2].any() or P.col[y,x] or P.col[y,x+1] or np.ptp(DR[y-3:y+1,x-1:x+2])>.35:continue
    if any(abs(y-c)<=1 or c<y<=c+3 for c in CRK) or any(abs(x-a)<3 and abs(y-b)<3 for a,b in done):continue
    side=min(x-6,48-x)/21;
    if q.rand()<1-.35*side:done.append((x,y))
for x,y in sorted(done,key=lambda v:v[1]):
    if (x*7+y*3)%9==0:rock_(x,y,0)
    elif (x*5+y)%13==0:rock_(x,y,1)
    else:tr(x,y,(x*3+y*5)%4,1)
