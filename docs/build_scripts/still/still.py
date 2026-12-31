# ---- Stillworld: a planet that has stopped turning. A colony that was left behind, and a machine that drinks the light
DY=0;DOORS={}
ST=[C(c) for c in('8890a0','5c6478','3c4256','262a3c','14162a')];NE=[C(c) for c in('b8fff8','40e0e0','187888')];MG=[C(c) for c in('ffc0f0','f048b0','801058')];AM=[C(c) for c in('fff0b0','f8b840','b06818')]
land=blob(30,63,23,11,221,.07)|blob(30,46,20,13,222,.05)|blob(30,22,24,19,223,.06)|blob(15,58,11,10,224,.08)|blob(47,56,10,10,225,.08);ground(land,fall=40);g0,ga0,c0=P.g.copy(),P.ga.copy(),CLIFF.copy();out=~LAND
raised(land&(yy<12.6*16+10*np.sin(xx/61.+1)-np.abs(xx-30*16)*.05),24)
P.g[out]=g0[out];P.ga[out]=ga0[out];CLIFF[out]=c0[out]
road(way([(30.5,73),(30.5,8)],1.5)|blob(30.5,20.6,11,6.6,231,.03)|blob(30.5,11.4,5,1.6,233,.03)|way([(30,57),(14,57),(13,61)],1.2)|way([(30,57),(46,57),(47,61)],1.2)|blob(30.5,69,4.5,2.6,232,.04))
steps(28,12,5,3)
for x in(28*16,33*16-1):P.g[12*16:15*16,x]=ST[4]
def cell(x,y,a,o=0,solid=1):
    r=(slice(y*16,y*16+16),slice(x*16,x*16+16));T,A=(P.o,P.oa) if o else (P.q,P.qa);T[r]=a;A[r]=1
    if solid:P.col[y,x]=1
def wall(x0,x1,y):                                         # steel panels with a line of light in them; y: row of the foot
    for x in range(x0,x1):
        o=np.zeros((32,16,3),np.uint8);o[:]=ST[1];o[0]=ST[4];o[1:3]=ST[0];o[3:9]=ST[2];o[9]=ST[4];o[10:30]=ST[2];o[10:30,2:14]=ST[1];o[12:28,4:12]=ST[2];o[12,4:12]=ST[3];o[12:28,4]=ST[3];o[:,15]=ST[3];o[9,:]=ST[4];o[5]=NE[1];o[6]=NE[2];o[4]=NE[0] if 0 else NE[1];o[30:]=ST[4];o[29]=ST[3]
        cell(x,y-1,o[:16],1,0);cell(x,y,o[16:])
def edge(y):
    v=[x for x in range(W) if P.ga[y*16:y*16+16,x*16:x*16+16].all() and not CLIFF[y*16+8,x*16+8]];return min(v),max(v)+1
def post(x,y,c=NE):                                        # a lit post at both sides of a passage
    a=np.zeros((40,16,3),np.uint8);m=np.zeros((40,16),bool);m[2:40,2:14]=1;a[2:40,2:14]=ST[2];a[2:40,2]=ST[4];a[2:40,13]=ST[4];a[2]=ST[4];a[3:5,3:13]=ST[0];a[5:38,3:5]=ST[1];a[8:30,7:9]=c[1];a[8:30,6]=c[2];a[8:30,9]=c[2];a[8:12,7:9]=c[0];a[38:40,2:14]=ST[4];P.put((a,m),x*16+8,y*16+16,over=24,solid=0);P.col[y,x]=1
a,b=edge(47);wall(a,28,47);wall(33,b,47);post(28,47);post(32,47)
a,b=edge(29);wall(a,28,29);wall(33,b,29);post(28,29,MG);post(32,29,MG)
a,b=edge(40);wall(a,35,40);a,b=edge(35);wall(25,b,35)
def bars(X,Y):                                             # what closes the second passage
    for k in range(3):
        for j,c in((3,MG[2]),(4,MG[1]),(5,MG[0]),(6,MG[1]),(7,MG[2]),(10,MG[2]),(11,MG[1]),(12,MG[0]),(13,MG[1]),(14,MG[2])):P.q[Y*16+j,(X+k)*16:(X+k+1)*16]=c;P.qa[Y*16+j,(X+k)*16:(X+k+1)*16]=1
        P.col[Y,X+k]=1
bars(29,29)
for y in(47,29,40,35):                                     # nobody squeezes in behind a wall
    for x in range(W):
        if P.col[y,x] and not(29<=x<=31 and y in(47,29)):P.col[y-1,x]=1
r_=lambda x,y:(slice(y*16,y*16+16),slice(x*16,x*16+16))
for k in range(3):P.g[r_(1+k,75)]=P.g[r_(29+k,29)];P.ga[r_(1+k,75)]=1;LAND[r_(1+k,75)]=1   # and what it looks like open (nobody sees this corner)
def box(x,y,on):                                           # the power box
    a=np.zeros((24,16,3),np.uint8);m=np.zeros((24,16),bool);m[0:24,1:15]=1;a[0:24,1:15]=ST[1];a[0]=ST[4];a[23,1:15]=ST[4];a[:,1]=ST[4];a[:,14]=ST[4];a[1:3,2:14]=ST[0];a[5:12,4:12]=ST[4];q=AM if on else [ST[3]]*3
    for i in range(3):a[6+2*i,5:11-i]=q[1];a[6+2*i,5]=q[0]
    a[14:21,6:10]=ST[3];a[14:18,7:9]=C('d84040') if on else C('50b060');return a,m
P.put(box(0,0,1),42*16+8,33*16,over=8,solid=0);P.col[32,42]=1
# ---- the colony
def old(k,f=.8,t=(150,130,120)):                           # years without anybody
    a=k[0].astype(float);g=(a*(.3,.59,.11)).sum(2,keepdims=True);a=(a*.55+g*.45)*f+np.array(t)*.1;return (a.clip(0,255)).astype(int)//8*8*1,k[1]
O8=lambda k,*a:(lambda r:(r[0].astype(np.uint8),r[1]))(old(k,*a))
def dark(k):                                               # nobody is at home: the windows are out
    a,m=k[0].copy().astype(int),k[1];b=(a[...,2]>a[...,0]+45)&(a[...,2]>150);a[b]=C('282c40');return a.astype(np.uint8),m
HUT=O8(dark(even(trim2(raw(264,1809,359,1919)))));OFF=O8(dark(even(trim2(raw(2105,2046,2199,2190)))),.82);HAL=O8(even(trim2(raw(1296,1809,1424,1919))),.72)
def house(n,k,x,by,dx,over=None):
    h,w=k[1].shape;put(k,x*16,by*16,over=over if over is not None else max(0,h-36)//8*8,foot=w-10,sw=w+4)
    if n:DOORS[n]=(dx,by-1)
house('HUT',HUT,13,61,13);house('OFFICE',OFF,47,61,47);house(None,HAL,40,55,0);house(None,HUT,18,55,0)
def thing(k,x,by,w=1,over=None,h=1):
    put(k,x*16,by*16,over=(over if over is not None else max(0,(k[1].shape[0]-18)//8*8)),solid=0)
    for a in range(w):
        for j in range(h):P.col[by-1-j,int(x-w/2+.01)+a]=1
LOC=O8(even(trim2(raw(1648,844,1708,976))),.78);DOZ=O8(trim2(raw(1713,860,1792,930)),.8);DT=trim2(raw(1028,146,1068,190));DP=trim2(raw(1080,146,1129,205));LMP=O8(trim2(raw(592,960,608,1008)),.9);LM2=O8(trim2(raw(610,960,633,1008)),.9)
DP=(DP[0],DP[1]);CR1=trim2(raw(1072,609,1088,625));CR2=trim2(raw(1088,614,1105,641))
def amber(k):a=k[0].astype(int);l=(a*(.3,.59,.11)).sum(2);z=np.digitize(l,(70,105,140,175,210));return np.array([C(c) for c in('08484c','107078','20a0a0','50d0c8','a0f0e0','f0fff8')],np.uint8)[z],k[1]
CR1,CR2=amber(CR1),amber(CR2)
FERN=(lambda k:(np.array([C(c) for c in('584020','886028','b88838','e0b858','f0e0a0')],np.uint8)[np.digitize((k[0].astype(int)*(.3,.59,.11)).sum(2),(70,105,135,165))],k[1]))(FERN)
RL=raw(1108,896,1220,926)                                  # rails, once
def rails(x0,x1,y):
    p=RL[0][:,16:32],RL[1][:,16:32]
    for x in range(x0,x1):
        Y=y*16+1
        for j in range(30):
            for i in range(16):
                if p[1][j,i] and P.ga[Y+j,x*16+i]:P.q[Y+j,x*16+i]=p[0][j,i]//8*8;P.qa[Y+j,x*16+i]=1
RV=raw(1074,887,1102,975)
def railv(x,y0,y1):
    for y in range(y0*16,y1*16):
        for i in range(28):
            j=(y%16)+16
            if RV[1][j,i] and P.ga[y,x*16+2+i]:P.q[y,x*16+2+i]=RV[0][j,i]//8*8;P.qa[y,x*16+2+i]=1
railv(22,51,56);railv(22,59,72)
thing(LOC,23,68,4,over=88,h=6)
for x,y in((26,66),(35,70),(27,59),(34,59)):thing(LMP if x%2 else LM2,x+.5,y)
# ---- the collector
CX,CY=30*16+8,20*16
def collector():
    h,w=112,112;a=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);Y,X=np.mgrid[0:h,0:w];r=np.hypot(X-55.5,Y-48.5);t=np.degrees(np.arctan2(Y-48.5,X-55.5))%360
    for s in(-1,1):                                        # two arms hold the ring
        d=np.abs((X-55.5)*s-(18+(110-Y)*.42));q=(d<6)&(Y>60)&(Y<110)&(r>38);m|=q;a[q]=ST[1];a[q&(d>4.6)]=ST[4];a[q&((X-55.5)*s-(18+(110-Y)*.42)<-2)]=ST[2];a[q&(Y%12<2)]=ST[3]
    b=(np.abs(X-55.5)<34-(Y<98)*4)&(Y>=92)&(Y<111);m|=b;a[b]=ST[1];a[b&(Y<95)]=ST[0];a[b&(Y>=95)&(Y<97)]=NE[1];a[b&(Y>104)]=ST[2];e=b&~nd.binary_erosion(b);a[e]=ST[4]
    for x in range(26,86,10):a[(Y>=99)&(Y<103)&(np.abs(X-x)<2)&b]=AM[1]
    q=(r<47)&(r>35);m|=q;v=((X-55.5)*-.5+(Y-48.5)*-.8)/r;a[q]=ST[2];a[q&(v>.1)]=ST[1];a[q&(v>.65)]=ST[0];a[q&((r>45.4)|(r<36.4))]=ST[4];a[q&(np.abs(r-41)<2.2)]=ST[4];a[q&(np.abs(r-41)<1.2)]=NE[2];a[q&(t%45<4)]=ST[3];a[q&((t+3)%45<2)]=ST[4]
    return a,m
put(even(collector()),CX,CY+3*16+8,over=88,solid=0,sw=84)
for x in range(27,34):
    for y in(21,22,):P.col[y,x]=1
# ---- the house of the one who built it: black steel, one round door like the gate, no window
def fort():
    w,h=320,128;a=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);Y,X=np.mgrid[0:h,0:w];d=np.abs(X-159.5);top=np.where(d<44,0,np.where(d<92,22,np.where(d<140,44,62)));m=Y>=top
    a[:]=ST[2];roof=(Y<top+18);a[roof]=ST[3];a[(Y==top+18)|(Y==top+19)]=ST[4];a[(Y>=top)&(Y<top+2)]=ST[0];a[(Y>=top+20)&(Y<top+22)]=ST[1]
    a[(Y>top+22)&(X%32<2)]=ST[3];a[(Y>top+22)&(X%32==2)]=ST[1];a[(Y>top+22)&((Y-top)%22==0)]=ST[3];a[(Y>top+7)&(Y<top+10)&(X%32>=6)&(X%32<26)]=ST[4]
    for x0 in(43.5,91.5,139.5):a[(np.abs(d-x0)<2)&m]=ST[4]
    a[(Y==80)&(d>40)]=MG[1];a[((Y==79)|(Y==81))&(d>40)]=MG[2]
    r=np.hypot(X-159.5,Y-96);q=(r<34)|((d<34)&(Y>=96));a[q]=ST[1];a[q&((r>32)&(Y<96)|(d>32)&(Y>=96))]=ST[4];a[(r<27)|(d<27)&(Y>=96)]=ST[4];z=((r<25)|(d<25)&(Y>=96));a[z]=ST[3];a[z&(d<1)]=ST[4]
    a[z&(np.abs(r-15)<1.6)]=MG[1];a[z&(np.abs(r-15)<.6)]=MG[0];a[z&(r<6)]=MG[2];a[z&(r<4)]=MG[1];a[(np.abs(d-30)<1.2)&(Y>=88)]=MG[1]
    a[126:]=ST[4];a[m&~nd.binary_erosion(m,border_value=1)]=ST[4]
    for k in range(5):                                     # what it is listening with
        pass
    return a,m
put(even(fort()),CX,11*16,over=80,solid=0,sw=330)
P.col[8:11,20:41]=1;P.col[4:8,22:39]=1
for y in(9,10):P.col[y,30]=1
DOORX=(30,10)
# ---- crystals, dead wood, stones
def solid(x,y):P.col[y,x]=1
def rock_(x,y,i=0):put(S_[i],x*16+8,y*16+16,solid=0);solid(x,y)
CRY=[]
def crystal(x,y,big):
    k=CR2 if big else CR1;put(k,x*16+8,y*16+16,over=8 if big else 0,solid=0);solid(x,y);CRY.append((x*16+8,y*16+(0 if big else 6)))
q=np.random.RandomState(31);RC=ROAD.reshape(H,16,W,16).any((1,3));CC=CLIFF.reshape(H,16,W,16).any((1,3))|EDGE.reshape(H,16,W,16).any((1,3));GA=P.ga.reshape(H,16,W,16).all((1,3));QA=(P.qa|P.oa).reshape(H,16,W,16).any((1,3));done=[]
for h_ in((10,65,3.4,2),(45,66,4,2),(12,23,3.6,2.2),(48,24,3.4,2.4),(17,44,3,1)):heath(blob(*h_,int(h_[0])),1)
QA=(P.qa|P.oa).reshape(H,16,W,16).any((1,3))
cand=[(x,y) for y in range(4,73) for x in range(2,57) if not 29<y<47];q.shuffle(cand)
for x,y in cand:
    if not(GA[y,x] and GA[y,x+1]) or CC[max(0,y-1):y+2,x-1:x+3].any() or RC[y-2:y+2,x-1:x+3].any() or QA[y-3:y+2,x-1:x+3].any() or P.col[y,x] or P.col[y,x+1]:continue
    if any(abs(x-a)<3 and abs(y-b)<4 for a,b in done) or any(abs(x-a)<4 and abs(y-b)<2 for a,b in done):continue
    done.append((x,y))
for x,y in sorted(done,key=lambda v:v[1]):
    n=(x*7+y*3)%9
    if y<29 or n in(0,4):crystal(x,y,n%2==0) if n!=7 else rock_(x,y,1)
    elif n==1:rock_(x,y,1)
    elif n in(2,6,8):put(DT,x*16+8,y*16+16,over=24,solid=0);solid(x,y)
    else:put(DP,x*16+8,y*16+16,over=40,solid=0);solid(x,y)

q=np.random.RandomState(12);VA=[grass(k) for k in(3,8,21)];QA=(P.qa|P.oa).reshape(H,16,W,16).any((1,3))
for y in range(H):
    for x in range(W):
        r=r_(x,y)
        if P.ga[r].all() and not QA[y,x] and not CLIFF[r].any() and (P.g[r]==GT[r]).all() and q.rand()<.3:P.g[r]=VA[q.randint(0,3)]
