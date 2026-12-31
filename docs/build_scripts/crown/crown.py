# ---- Crownreach: an old fortress town on terraces, above the clouds
DY=3
_blb,_wy,_pt=blob,way,put
blob=lambda cx,cy,*a:_blb(cx,cy+DY,*a)
way=lambda L,w:_wy([(x,y+DY) for x,y in L],w)
put=lambda k,cx,by,**o:_pt(k,cx,by+DY*16,**o)
SW=[C(c) for c in('f0f0e8','d8d8d0','b8b8b0','888880','585850')]
land=blob(36,34,31,22,121,.05)|blob(46,38,26,17,122,.06)|blob(38,14,24,15,123,.07)|blob(20,30,15,15,124,.05)|blob(38,54,15,9,125,.05)|blob(53,22,13,12,126,.05);ground(land,fall=14);g0,ga0,c0=P.g.copy(),P.ga.copy(),CLIFF.copy();out=~LAND
for i,(cx,y,rx) in enumerate(((38,27.6,60),(38,14.6,60))):
    q=np.random.RandomState(400+i);ph=q.rand(3)*6.28;f=(y+DY)*16+16*np.sin(xx/110.+ph[0])+9*np.sin(xx/43.+ph[1])+np.abs(xx-38*16)*.09*(1 if i==0 else -.05)
    raised(land&(yy<f),24)
P.g[out]=g0[out];P.ga[out]=ga0[out];CLIFF[out]=c0[out]
road(way([(38,60),(38,40)],1.6)|blob(38,37.6,9,3.6,131,.03)|way([(38,38),(24,37),(17,35)],1.2)|way([(38,38),(52,38),(60,36)],1.2)|way([(38,38),(38,24)],1.5)|way([(38,22),(24,21.4),(16,22)],1.2)|way([(38,22),(52,21.6),(57,20.4)],1.2)|blob(38,21.6,6,2.4,132,.04)|way([(38,22),(38,12)],1.4)|way([(25,34),(25,38)],1.1)|way([(51,34),(51,38)],1.1))
def stairs(x0,y0,w,h):
    y0+=DY
    r=(slice(y0*16,(y0+h)*16),slice(x0*16,(x0+w)*16));t=(yy[r]-y0*16)%8;P.g[r]=np.array(SW)[np.where(t<2,0,np.where(t<5,1,np.where(t<7,2,3)))];P.ga[r]=1
    for x in((x0)*16,(x0+w)*16-1):P.g[r[0],x]=SW[4]
    CLIFF[r[0],x0*16-0:(x0+w)*16]=0;EDGE[y0*16-20:(y0+h)*16+20,x0*16-4:(x0+w)*16+4]=0;STAIR.append((x0,y0,w,h))
stairs(36,26,4,4);stairs(36,13,4,4)
# ---- the wall round the lower town, and its gate
def wall(x0,x1,y):                                         # cells; y is the row of its foot
    for x in range(x0,x1):
        X,Y=x*16,(y+DY)*16-16
        o=np.zeros((32,16,3),np.uint8);o[:]=C('b0b0a0');o[0:12]=SW[0];o[0]=SW[4];o[11]=SW[3];o[12]=SW[4];o[1:11,15]=SW[2];o[1:11,7]=SW[1]
        for r_,s_ in((13,0),(18,5),(23,0),(28,5)):o[r_+4 if r_+4<32 else 31]=C('989888');o[r_:r_+4,s_]=C('989888');o[r_:r_+4,(s_+9)%16]=C('989888')
        o[30:]=C('786858');P.o[Y:Y+16,X:X+16]=o[:16];P.oa[Y:Y+16,X:X+16]=1;P.q[Y+16:Y+32,X:X+16]=o[16:];P.qa[Y+16:Y+32,X:X+16]=1;P.col[y+DY,x]=1
def wx(y):
    y+=DY;v=[x for x in range(W) if P.ga[y*16:y*16+16,x*16:x*16+16].all() and not CLIFF[y*16+8,x*16+8]];return min(v),max(v)+1
a,b=wx(48);wall(a,36,48);wall(40,b,48)
ARCH=raw(1488,465,1568,511);ART=trim2(ARCH);put(ART,38*16,49*16,over=40,solid=0)
P.col[48+DY,35:41]=1;P.col[48+DY,37:39]=0
# ---- houses
DOORS={}
GYMK=even(trim2(raw(322,1962,429,2191)));PAG=even(trim2(raw(544,2036,626,2192)));CEN=even(trim2(raw(979,1806,1086,1922)));TEM=even(trim2(raw(206,2108,306,2192)));SHR=trim2(raw(464,1982,512,2048))
def sign(k):                                               # the temple shop: a MART board over the door
    a_,m=k[0].copy(),k[1].copy();h,w=m.shape;s_=raw(1232,1170,1258,1181);X=w//2-13;Y=h-30;a_[Y-1:Y+12,X-1:X+27]=C('282830');a_[Y:Y+11,X:X+26]=s_[0];return a_,m
MRT=sign(TEM)
def house(n,k,x,by,dx,two=1,over=None):
    h,w=k[1].shape;put(k,x*16,by*16,over=over if over is not None else max(0,h-36)//8*8,foot=w-10,sw=w+4);DOORS[n]=(dx,by-1+DY)
    if two:DOORS[n+'2']=(dx+1,by-1+DY)
house('GYM',GYMK,38,12,37);house('PAGODA',PAG,57,19,56);house('CENTER',CEN,25,34,24);house('MART',MRT,51,34,50);house('HA',TEM,16,20,15);house('HB',TEM,61,35,60)
STAT=trim2(raw(152,1982,184,2032));COL=trim2(raw(864,894,896,960));TREE=trim2(raw(881,802,959,882))
def cherry(k):                                             # the round tree of the sheet, in blossom
    a_,m=k[0].copy().astype(int),k[1];l=(a_*(.3,.59,.11)).sum(2);gr=m&(a_[...,1]>=a_[...,0]);o=a_.copy()
    PK=[C(c) for c in('703050','a04870','c87098','e098b8','f0b8d0','f8d8e0')];v=np.digitize(l,(58,88,112,134,158))
    for i in range(6):o[gr&(v==i)]=PK[i]
    h,w=m.shape;m=m.copy();low=np.arange(h)[:,None]>h-14;m[gr&low]=0
    for y in range(h-16,h-2):                              # a short trunk instead of the bush below it
        for x in range(w//2-6-(y>h-6)*2,w//2+6+(y>h-6)*2):
            if not m[y,x] or y>=h-13:d=x-w//2;o[y,x]=C('382018') if d in(-6-(y>h-6)*2,5+(y>h-6)*2) or y==h-3 else C('a07040') if d<-1 else C('704828');m[y,x]=1
    return o.astype(np.uint8),m
CHER=cherry(TREE)
def thing(k,x,by,w=1,over=None):
    put(k,x*16,by*16,over=(over if over is not None else max(0,(k[1].shape[0]-18)//8*8)),solid=0)
    for a in range(w):P.col[by-1+DY,int(x-w/2)+a]=1
for x,y in((34.5,31),(41.5,31),(34.5,18),(41.5,18),(34.5,52),(42.5,52)):thing(STAT,x,y)
# the bell: a frame of old beams; the bell itself swings (src/summit.c)
def frame():
    h,w=56,64;a_=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);WD=[C(c) for c in('c89860','a07040','704828','382018')]
    for x in(4,52):m[8:56,x:x+8]=1;a_[8:56,x:x+8]=WD[1];a_[8:56,x]=WD[3];a_[8:56,x+7]=WD[3];a_[8:56,x+1:x+3]=WD[0];a_[8:56,x+5:x+7]=WD[2]
    m[2:12,0:64]=1;a_[2:12]=WD[1];a_[2]=WD[3];a_[11]=WD[3];a_[3:5]=WD[0];a_[9:11]=WD[2];a_[2:12,0]=WD[3];a_[2:12,63]=WD[3]
    for x in(2,50):m[52:56,x:x+12]=1;a_[52:56,x:x+12]=SW[2];a_[55,x:x+12]=SW[4];a_[52,x:x+12]=SW[0]
    return a_,m
BELL=(16,33);put(frame(),BELL[0]*16,BELL[1]*16+16,over=40,solid=0);P.col[BELL[1]+DY,BELL[0]-2:BELL[0]+2]=1;P.col[BELL[1]+DY,BELL[0]+1]=1
def solid(x,y):P.col[y,x]=1
def rock_(x,y,i=0):_pt(S_[i],x*16+8,y*16+16,solid=0);solid(x,y)
q=np.random.RandomState(31);RC=ROAD.reshape(H,16,W,16).any((1,3));CC=CLIFF.reshape(H,16,W,16).any((1,3))|EDGE.reshape(H,16,W,16).any((1,3));GA=P.ga.reshape(H,16,W,16).all((1,3));QA=(P.qa|P.oa).reshape(H,16,W,16).any((1,3));done=[]
cand=[(x,y) for y in range(4,61) for x in range(2,74)];q.shuffle(cand)
for x,y in cand:
    if not(GA[y,x] and GA[y,min(W-1,x+1)]) or CC[max(0,y-1):y+2,x-1:x+3].any() or RC[y-3:y+2,x-1:x+3].any() or QA[y-3:y+2,x-1:x+3].any() or P.col[y,x] or P.col[y,x+1]:continue
    if any(abs(y-DOORS[n][1])<=2 and abs(x-DOORS[n][0])<4 for n in DOORS) or q.rand()<.25:continue
    if any(abs(x-a)<3 and abs(y-b)<5 for a,b in done) or any(abs(x-a)<4 and abs(y-b)<2 for a,b in done):continue
    done.append((x,y))
for x,y in sorted(done,key=lambda v:v[1]):
    if (x*7+y*3)%9==0:rock_(x,y,0)
    else:k=(PINE,CHER)[(x*3+y*5)%2];_pt(k,x*16+8,y*16+16,over=(k[1].shape[0]-20)//8*8,solid=0);solid(x,y)
