# ---- the LEAGUE: a mountain top in autumn, a marble palace, and a great bowl that waits for the flame
import colorsys
DOORS={};CRY=[]
GR[:]=[C(c) for c in('f0d070','d8b050','b88838','886028')];GT=np.tile(np.array(GR)[(lambda q:(lambda z:([z.__setitem__(((y+b)%16,(x+a)%16),c) for x,y in [(q.randint(0,16),q.randint(0,16)) for _ in range(7)] for a,b,c in((0,0,2),(1,-1,2),(2,-2,0),(3,-2,0))],z)[1])(np.ones((16,16),int)))(np.random.RandomState(3))],(H+1,W+1,1))[:HH,:WW]
MB=[C(c) for c in('f8f0e0','e8dcc8','d0c0a8','a89880','685848')];KK=C('201828');AU=[C(c) for c in('fff0a8','f0c048','c08828','704010')]
LS[:]=[C(c) for c in('f0e0c8','d8c0a0','b89878','907058','684c40','483430')]
pv=np.zeros((16,16,3),np.uint8);pv[:]=MB[1];pv[0]=MB[0];pv[:,0]=MB[0];pv[7]=MB[2];pv[8]=MB[0];pv[15]=MB[2];pv[:8,15]=MB[2];pv[8:,7]=MB[2];pv[8:,8]=MB[0];PT=np.tile(pv,(H+1,W+1,1))[:HH,:WW]
def road(m):
    m=Q(m)&P.ga&~CLIFF;ROAD[:]|=m;P.g[m]=PT[m];e=m&~nd.binary_erosion(m,iterations=2);P.g[e]=MB[3];e=m&~nd.binary_erosion(m,iterations=1);P.g[e]=MB[4]
land=blob(24,24,21,19,301,.05)|blob(24,40,8,8,302,.04);ground(land,fall=60);g0,ga0,c0=P.g.copy(),P.ga.copy(),CLIFF.copy();out=~LAND
raised(land&(yy<15.4*16+7*np.sin(xx/53.+1)-np.abs(xx-24.5*16)*.03),24)
P.g[out]=g0[out];P.ga[out]=ga0[out];CLIFF[out]=c0[out]
road(way([(24.5,47),(24.5,12)],2.1)|blob(24.5,27,8.6,6.4,303,.02)|way([(24.5,27),(9,27),(8,24)],1.3)|way([(24.5,27),(40,27),(41,24)],1.3)|blob(24.5,12.2,6,2,304,.02)|blob(24.5,39,4.6,2.4,305,.02))
steps(22,15,5,3)
B_=lambda x0,y0,x1,y1:trim2(raw(x0,y0,x1,y1))
def thing(k,x,by,w=1,over=None,sw=None):
    put(k,x*16,by*16,over=(over if over is not None else max(0,(k[1].shape[0]-18)//8*8)),solid=0,sw=sw)
    for a in range(w):P.col[by-1,int(x-w/2)+a]=1
def warm(k):                                               # pale blue roofs become ivory: no snow up here
    a,m=k;l=(a.astype(int)*(.3,.59,.11)).sum(2);b=(a[...,2].astype(int)>=a[...,0]+8)&~((a[...,2]>200)&(a[...,0]<170));z=np.digitize(l,(70,110,150,190,215));R_=np.array([C(c) for c in('302838','6c5c58','a08c78','c8b498','e8d8b8','f8f0d8')],np.uint8)[z];a=a.copy();a[b]=R_[b];return a,m
PAL=trim2(raw(17,2064,175,2222));a_,m_=PAL;PAL=warm((a_,m_))
def nosh(k):                                               # the grey shadow of the sheet is left away
    a,m=k;s=(a==np.array(C('485058'))).all(2)|(a==np.array(C('404850'))).all(2)|((np.abs(a.astype(int)-np.array((72,80,88))).sum(2)<20)&(np.arange(a.shape[0])>110)[:,None]);l,n=nd.label(s);c=np.bincount(l.ravel());c[0]=0;return a,m&~(s&(c[l]>200))
PAL=trim2(nosh(PAL))
hh_=PAL[1].shape[0];put(even(PAL),24.5*16,12*16,over=(hh_-40)//8*8,solid=0,sw=0)
for x in range(19,30):
    for y in range(8,12):P.col[y,x]=1
DOORS['HALL']=(24,10);P.col[11,23:26]=0
RT=B_(1456,0,1503,52);OT=B_(1504,0,1551,52)
def auto(k):                                               # the sheet's shadow is dark blue-grey; ours comes from the ground
    a,m=k;l=a.astype(int);g=(np.abs(l[...,0]-l[...,2])<26)&(l.sum(2)<300)&(np.arange(a.shape[0])>a.shape[0]*.62)[:,None]&(l[...,2]>=l[...,0]);return trim2((a,m&~g))
RT,OT=auto(RT),auto(OT)
def solid(x,y):P.col[y,x]=1
STAT=B_(152,1982,184,2032);COL=B_(864,963,896,1024)
for x in(17.5,31.5):
    for y in(22,34):pass
for x in(20.5,28.5):thing(STAT,x,19);thing(STAT,x,42)
def flag(x,by,c):                                          # a banner on a golden pole
    a=np.zeros((56,16,3),np.uint8);m=np.zeros((56,16),bool);m[2:56,2:5]=1;a[2:56,2]=AU[0];a[2:56,3]=AU[1];a[2:56,4]=AU[2];m[0:4,1:6]=1;a[0:4,1:6]=AU[1];m[5:38,5:15]=1;a[5:38,5:15]=c[1];a[5:38,5:7]=c[0];a[5:38,13:15]=c[2]
    for i in range(5):m[38+i,5+i:15-i]=0 if i>4 else 1;a[38+i,5+i:15-i]=c[2]
    m[38:43,:5]|=False;Y,X=np.mgrid[0:56,0:16];r=np.hypot(X-9.5,Y-19);a[(r<4)&m]=AU[0];a[(r<2.4)&m]=c[1];a[(r<1)&m]=AU[0];e=m&~nd.binary_erosion(m,border_value=0);a[e]=KK;P.put((a,m),x*16+8,by*16,over=40,solid=0);P.col[by-1,x]=1
FC_=[[C(c) for c in q] for q in(('f08868','d04838','902828'),('88b8f0','3878c8','204888'),('f8e080','e0a830','985818'),('98e0a0','38a060','186040'))]
for i,(x,y) in enumerate(((19,36),(29,36),(19,32),(29,32),(16,29),(32,29),(16,24),(32,24))):flag(x,y,FC_[(i//2)%4])
def bowl():                                                # bronze, on eight-cornered steps of marble
    h,w=64,80;a=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);Y,X=np.mgrid[0:h,0:w];d=np.abs(X-39.5)
    for k,(cy,rx,ry,t) in enumerate(((46,39,15,5),(40,29,11,5),(34,19,7.5,4))):
        def oc(cy_):u=np.abs(Y-cy_)/ry;v=d/rx;return (u<1)&(v<1)&(u+v<1.45)
        s=oc(cy+t);m|=s;a[s]=MB[3];a[s&(d%8<1)]=MB[4];p=oc(cy);m|=p;a[p]=MB[1];q=p&~(oc(cy)&(np.abs(Y-cy)/ry<.88)&(d/rx<.95)&(np.abs(Y-cy)/ry/.88+d/rx/.95<1.45));a[q]=MB[0];e=(s|p)&~nd.binary_erosion(s|p,border_value=0);a[e]=MB[4]
    q=(d<4+(np.abs(Y-28)/2.))&(Y>=22)&(Y<37);m|=q;a[q]=AU[2];a[q&(X<37)]=AU[1];a[q&(d>3+(np.abs(Y-28)/2.))]=KK
    q=(np.hypot((X-39.5)/24,(Y-12)/13)<1)&(Y>=12);m|=q;a[q]=AU[2];a[q&(X-39.5<-4-(Y-12)*.4)]=AU[1];a[q&(X-39.5<-14)]=AU[0];a[q&(X-39.5>12)]=AU[3];a[q&(Y>=15)&(Y<18)]=AU[3];a[q&(Y==16)&(X%5<3)]=AU[0]
    q=np.hypot((X-39.5)/25,(Y-11)/7)<1;m|=q;a[q]=AU[1];a[q&(Y<8)]=AU[0];q=np.hypot((X-39.5)/21,(Y-11)/4.6)<1;a[q]=C('382028');a[q&(Y>12)]=C('583030')
    e=m&~nd.binary_erosion(m,border_value=0);a[e&(Y<38)]=KK;return a,m
BOWL=(24,28);put(even(bowl()),24*16+8,29*16+8,over=24,solid=0,sw=0)
for x in range(22,27):
    for y in(27,28,29):P.col[y,x]=1
P.col[27,22]=P.col[27,26]=0;P.col[29,22]=P.col[29,26]=1
STALL=[B_(494,958,562,1024)]
def stall(x,by):
    k=STALL[0];put(k,x*16,by*16,over=40,solid=0)
    for a in range(-2,2):P.col[by-1,int(x)+a]=1;P.col[by-2,int(x)+a]=1
stall(10,33);stall(39,33)
BEN=B_(1410,973,1424,1000)
q=np.random.RandomState(17);RC=ROAD.reshape(H,16,W,16).any((1,3));CC=CLIFF.reshape(H,16,W,16).any((1,3))|EDGE.reshape(H,16,W,16).any((1,3));GA=P.ga.reshape(H,16,W,16).all((1,3));QA=(P.qa|P.oa).reshape(H,16,W,16).any((1,3));done=[]
FERN=(lambda k:(np.array([C(c) for c in('704018','a85820','d88830','f0b850','f8e090')],np.uint8)[np.digitize((k[0].astype(int)*(.3,.59,.11)).sum(2),(70,105,135,165))],k[1]))(FERN)
heath(blob(8,20,3.4,2.2,51),1);heath(blob(41,20,3.4,2.2,52),1);heath(blob(8,37,3,2,53),1);heath(blob(40,37,3,2,54),1);QA=(P.qa|P.oa).reshape(H,16,W,16).any((1,3))
cand=[(x,y) for y in range(5,45) for x in range(2,46)];q.shuffle(cand)
for x,y in cand:
    if not(GA[y,x] and GA[y,min(W-1,x+1)]) or CC[max(0,y-1):y+2,x-1:x+3].any() or RC[y-1:y+2,x-1:x+3].any() or QA[max(0,y-3):y+3,max(0,x-1):x+3].any() or P.col[y,x] or P.col[y,x+1]:continue
    if any(abs(x-a)<4 and abs(y-b)<4 for a,b in done):continue
    done.append((x,y))
for x,y in sorted(done,key=lambda v:v[1]):
    k=(RT,OT)[(x+y)%2];put(k,x*16+8,y*16+16,over=(k[1].shape[0]-20)//8*8,solid=0);solid(x,y)
q=np.random.RandomState(2);QA=(P.qa|P.oa).reshape(H,16,W,16).any((1,3))
LF=[C(c) for c in('e05030','f08838','b83020')]              # fallen leaves
lf=np.zeros((3,16,16),int)
for k in range(3):
    for _ in range(3+k):i,j=q.randint(2,13),q.randint(2,13);c=q.randint(1,4);lf[k,i,j:j+2]=c;lf[k,i+1,j+1]=c
for y in range(H):
    for x in range(W):
        r=r_=(slice(y*16,y*16+16),slice(x*16,x*16+16))
        if P.ga[r].all() and not QA[y,x] and not CLIFF[r].any() and (P.g[r]==GT[r]).all() and q.rand()<.35:
            z=lf[q.randint(0,3)]
            for c in(1,2,3):P.g[r][z==c]=LF[c-1]
