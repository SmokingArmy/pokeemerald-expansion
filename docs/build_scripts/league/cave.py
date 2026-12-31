# ---- Victory Road: the old halls under the mountain. It is dark, and you carry the flame
DOORS={"OPEN":(1,63)};CRY=[]
SD=[C(c) for c in('e8d0a0','c8a878','a88058','886040','604030','382420')];KK=C('201418');AU=[C(c) for c in('fff0a8','f0c048','c08828','704010')]
r_=lambda x,y,w=1,h=1:(slice(y*16,(y+h)*16),slice(x*16,(x+w)*16))
ROOMS_=[(17,54,27,61),(21,46,23,54),(5,41,38,46),(10,31,12,41),(32,32,34,41),(21,35,23,41),(18,32,26,35),
 (4,23,16,31),(28,23,40,32),(16,27,28,29),(19,25,25,30),(8,15,10,23),(34,15,36,23),(4,9,40,14),(17,5,27,14),
 (1,34,6,38),(5,36,11,38),(38,35,42,39),(33,36,39,38),(21,17,23,25),(20,17,24,20)]
M=np.zeros((H,W),bool)
for x0,y0,x1,y1 in ROOMS_:M[y0:y1+1,x0:x1+1]=1
def ftile(k):                                              # worn slabs
    a=np.zeros((16,16,3),np.uint8);a[:]=SD[1];a[0]=SD[0];a[:,0]=SD[0];a[15]=SD[3];a[:,15]=SD[3];a[14,1:15]=SD[2];a[1:15,14]=SD[2]
    if k==1:
        for i,j in((3,4),(4,5),(5,5),(6,6),(7,6),(8,7)):a[i,j]=SD[3]
    if k==2:a[4:12,4]=SD[2];a[4:12,11]=SD[2];a[4,4:12]=SD[2];a[11,4:12]=SD[2];a[7:9,7:9]=SD[2]
    if k==3:a[8]=SD[3];a[9,1:15]=SD[0];a[1:8,8]=SD[3];a[10:15,4]=SD[3]
    return a
FL=[ftile(k) for k in range(4)];q=np.random.RandomState(5)
def floor(x,y,k):P.g[r_(x,y)]=FL[k];P.ga[r_(x,y)]=1;LAND[r_(x,y)]=1
for y in range(H):
    for x in range(W):
        if M[y,x]:floor(x,y,int(q.choice([0,0,0,0,1,3])))
def face():                                                # carved wall: a frieze, big blocks, a dark foot
    a=np.zeros((32,16,3),np.uint8);a[:]=SD[2];a[0]=KK;a[1:3]=SD[0];a[3]=SD[3];a[4:10]=SD[3];a[10]=SD[4];a[11]=SD[1]
    for x in range(16):
        k=x%8;a[5+(0 if k in(0,1,2,3) else 3),x]=AU[1] if k<4 else AU[1];
        if k in(0,4):a[5:9,x]=AU[2]
    for y in(18,25):a[y]=SD[4];a[y+1]=SD[1]
    a[12:18,7]=SD[4];a[19:25,15]=SD[4];a[19:25,0]=SD[1];a[26:30,7]=SD[4];a[12:18,8]=SD[1];a[30]=SD[4];a[31]=KK;return a
FC=face()
def rk(x,y):                                               # the mountain itself, seen from above
    a=np.zeros((16,16,3),np.uint8);a[:]=C('2c1c20');z=np.random.RandomState((x%2)*7+(y%2)*13+3)
    for _ in range(3):i,j=z.randint(1,13),z.randint(1,13);a[i:i+2,j:j+3]=C('38262a')
    return a
near=nd.binary_dilation(M,np.ones((3,3)),iterations=3)
for y in range(H):
    for x in range(W):
        if M[y,x] or not near[y,x]:continue
        up=y+1<H and M[y+1,x];up2=y+2<H and M[y+2,x] and not M[y+1,x]
        P.ga[r_(x,y)]=1;LAND[r_(x,y)]=1;P.col[y,x]=1
        if up:P.g[r_(x,y)]=FC[16:]
        elif up2:P.g[r_(x,y)]=FC[:16]
        else:P.g[r_(x,y)]=rk(x,y)
WALLF=lambda x,y:0<=y<H-2 and not M[y,x] and (M[y+1,x] or M[y+2,x])
for y in range(H):                                         # rims where floor or wall meets the rock
    for x in range(W):
        if not P.ga[y*16,x*16]:continue
        me=M[y,x] or WALLF(x,y);r=r_(x,y)
        if me:
            for dx,c in((-1,0),(1,15)):
                X=x+dx
                if not(0<=X<W and (M[y,X] or WALLF(X,y))):P.g[r][:,c]=KK;P.g[r][:,1 if c==0 else 14]=SD[4]
            if M[y,x] and not(y+1<H and (M[y+1,x] or WALLF(x,y+1))):P.g[r][15]=KK;P.g[r][14]=SD[4];P.g[r][13]=SD[0]
# ---- a carpet of tiles from the tile sheet leads the way
def mosaic(x0,y0,x1,y1):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if M[y,x]:floor(x,y,2)
    a,b,c,d=x0*16,y0*16,(x1+1)*16,(y1+1)*16
mosaic(21,42,23,60);mosaic(6,43,37,44);mosaic(21,9,23,14);mosaic(6,11,38,12)
def thing(k,x,by,w=1,over=None):
    put(k,x*16,by*16,over=(over if over is not None else max(0,(k[1].shape[0]-18)//8*8)),solid=0,sw=0)
    for a in range(w):P.col[by-1,int(x-w/2)+a]=1
B_=lambda x0,y0,x1,y1:trim2(raw(x0,y0,x1,y1))
COLS=[B_(864,896,896,956),B_(911,964,942,1010),B_(944,964,975,1010),B_(864,963,896,1024),B_(977,963,1008,1024)];TOR=B_(1008,1006,1024,1056)
def cold(k):                                               # the torch without its fire
    a,m=k[0].copy(),k[1].copy();f=(np.arange(a.shape[0])<13)[:,None]&m;h=a.astype(int);fire=f&(h[...,0]>200)&(h[...,2]<120)&(np.arange(a.shape[0])<11)[:,None];m[fire]=0;m[:10]=0
    return a,m
for i,(x,y) in enumerate(((19,58),(25,58),(6,45),(13,45),(30,45),(37,45),(6,29),(14,29),(6,26),(14,26),(30,26),(38,26),(30,30),(38,30),(6,13),(13,13),(31,13),(38,13),(18,11),(26,11))):thing(COLS[(x*3+y)%5] if i not in(18,19) else COLS[3],x+.5,y+1)
# the lake under the mountain
WAT=[C(c) for c in('183048','204060','306888','70b0c8')]
pool=blob(34.5,28.6,3.4,2,77,.08);pool=Q(pool);P.g[nd.binary_dilation(pool,iterations=2)&~pool&P.ga]=SD[4];P.g[pool]=WAT[1];P.g[pool&((yy%16)<2)&((xx+yy//16*21)%32<13)]=WAT[2];P.g[pool&((yy%16)==8)&((xx+yy//16*13)%32<6)]=WAT[3];P.g[pool&~np.roll(pool,3,0)]=WAT[0]
for y in range(H):
    for x in range(W):
        if pool[r_(x,y)].mean()>.2:P.col[y,x]=1
# rubble: here the wild ones hide
def rubble(x0,y0,x1,y1):
    z=np.random.RandomState(4);n=np.zeros((16,16),int)
    for _ in range(9):i,j=z.randint(1,13),z.randint(1,12);n[i:i+2,j:j+3]=1;n[i,j:j+2]=2;n[i+2,j:j+3]=3
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if M[y,x] and not P.col[y,x]:
                r=r_(x,y);w=n[:,::-1] if (x+y)%2 else n
                for k,c in((1,SD[2]),(2,SD[0]),(3,SD[4])):P.g[r][w==k]=c
                HEATH[y,x]=1
rubble(5,24,12,25);rubble(8,28,12,30);rubble(29,24,36,25);rubble(2,35,5,37);rubble(39,36,41,38);rubble(6,10,16,10);rubble(28,13,30,14);rubble(24,33,26,34)
# ---- the flames: the eternal one, and seven that are out
FIRE=(22,56);BRZ=[(8,42),(36,42),(5,27),(39,26),(7,10),(36,10),(22,7)]
thing(TOR,FIRE[0]+.5,FIRE[1]+1)
for x,y in BRZ:thing(cold(TOR),x+.5,y+1)
def spare(X,Y,pic=None,floor_=0):P.g[r_(X,Y)]=FL[floor_];P.ga[r_(X,Y)]=1;LAND[r_(X,Y)]=1;P.col[Y,X]=0
for X,k in((0,0),(1,2)):                                   # burning, on both kinds of floor
    spare(X,59,0,k);spare(X,60,0,k);P.put(TOR,X*16+8,61*16,over=(TOR[1].shape[0]-18)//8*8,solid=0);P.col[60,X]=1
for x,y in BRZ:
    for j in(0,1):P.g[r_(x,y-j)]=FL[0]
P.g[r_(FIRE[0],FIRE[1])]=FL[2]
# ---- the last door: two wings of gold
def door(open_):
    h,w=48,48;a=np.zeros((h,w,3),np.uint8);Y,X=np.mgrid[0:h,0:w];a[:]=SD[2];a[:3]=SD[0];d=np.abs(X-23.5);a[d>21]=SD[3];a[(d>21)&(d<22)]=KK;z=(d<21)&(Y>6);a[(d<22)&(Y>5)]=KK;a[z]=AU[2];a[z&(d<1)]=KK;a[z&(np.abs(d-19.5)<.6)]=AU[0];a[z&(Y==7)]=AU[0]
    r=np.hypot(X-23.5,Y-26);q_=z&(r<14);a[q_&(r>12.5)]=AU[0];a[q_&(r<=12.5)]=AU[3];a[q_&(r<=11.5)]=AU[1]
    t=np.arctan2(Y-26,X-23.5);st=r<4+5.5*np.clip(np.cos(t*4),0,1)**2;a[q_&st]=AU[0];a[q_&(r<3)]=C('f05030');a[q_&(d<.6)]=KK
    for y_ in(12,40):a[z&(Y>=y_)&(Y<y_+2)]=AU[3]
    if open_:a[z&(d<14)]=C('f8e8b8');a[z&(d<14)&(Y>36)]=C('f8d088');a[z&(d<14)&(Y<14)]=C('fff8e0');a[z&(np.abs(d-14)<.7)]=KK
    return a
P.g[2*16:5*16,21*16:24*16]=door(0);P.ga[2*16:5*16,21*16:24*16]=1
for k in range(3):
    for j in range(3):spare(k,61+j)
P.g[61*16:64*16,0:48]=door(1)
for x in(21,22,23):P.col[2:5,x]=1
mx=22;Y=61*16;P.g[Y+2:Y+14,mx*16-10:mx*16+26]=KK;P.g[Y+3:Y+13,mx*16-9:mx*16+25]=AU[2];P.g[Y+5:Y+11,mx*16-7:mx*16+23]=C('983028');P.g[Y+5,mx*16-7:mx*16+23]=C('c84838');MAT=[(21,61),(22,61),(23,61)]
