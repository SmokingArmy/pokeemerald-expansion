# ---- the black house: a museum of pieces that were cut out of other worlds
DOORS={'OPEN':(1,48)};CRY=[]
ST=[C(c) for c in('8890a0','5c6478','3c4256','262a3c','14162a')];NE=[C(c) for c in('b8fff8','40e0e0','187888')];MG=[C(c) for c in('ffc0f0','f048b0','801058')];AM=[C(c) for c in('fff0b0','f8b840','b06818')];KK=C('0c0c18')
FLR=[C(c) for c in('4c5470','404860','363c54','282c40')]
def tile_():
    a=np.zeros((16,16,3),np.uint8);a[:]=FLR[1];a[0]=FLR[0];a[:,0]=FLR[0];a[15]=FLR[3];a[:,15]=FLR[3]
    for k in range(3,9):a[k,11-k+1]=FLR[0]
    a[12:14,10:13]=FLR[2];return a
FT=tile_()
r_=lambda x,y,w=1,h=1:(slice(y*16,(y+h)*16),slice(x*16,(x+w)*16))
def floor(x0,y0,x1,y1):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):P.g[r_(x,y)]=FT;P.ga[r_(x,y)]=1;LAND[r_(x,y)]=1
def cell(x,y,a,o=0,solid=1):
    T,A=(P.o,P.oa) if o else (P.g,P.ga);T[r_(x,y)]=a;A[r_(x,y)]=1
    if not o:LAND[r_(x,y)]=1
    if solid:P.col[y,x]=1
def panel():
    o=np.zeros((32,16,3),np.uint8);o[:]=ST[2];o[0]=KK;o[1:3]=ST[1];o[3:9]=ST[3];o[9]=KK;o[11:28,1:15]=ST[1];o[12:27,2:14]=ST[2];o[12,2:14]=ST[0];o[20,2:14]=ST[3];o[:,15]=ST[4];o[28:31]=ST[3];o[29]=NE[2];o[31]=KK;return o
PN=panel()
def back(x0,x1,y):                                         # the wall you look at, two cells high
    for x in range(x0,x1+1):cell(x,y-1,PN[:16]);cell(x,y,PN[16:])
def lip(x0,y0,x1,y1):                                      # a bright edge where the floor ends
    X0,Y0,X1,Y1=x0*16,y0*16,(x1+1)*16,(y1+1)*16
    for i,c in((0,KK),(1,ST[2]),(2,ST[1]),(3,ST[4])):P.g[Y0:Y1,X0+i]=c;P.g[Y0:Y1,X1-1-i]=c
    for i,c in((0,KK),(1,ST[2]),(2,ST[1]),(3,ST[4])):P.g[Y1-1-i,X0:X1]=c
floor(12,42,20,47);floor(1,15,31,39);floor(9,3,23,12)
lip(12,42,20,47);lip(1,15,31,39);lip(9,3,23,12)
floor(15,40,17,42);floor(15,13,17,15);floor(16,39,16,39);floor(15,39,17,39);floor(15,12,17,12)
for x in(15*16,18*16-1):
    for a,b in((39*16+12,43*16),(12*16+12,15*16)):
        for i,c in((0,KK),(1,ST[2]),(2,ST[1]),(3,ST[4])):P.g[a:b,x+(i if x==240 else -i)]=c
back(12,14,41);back(18,20,41);back(1,14,14);back(18,31,14);back(9,15,2);back(17,23,2);back(16,16,2)
for x in range(12,21):                                     # the wall is in front of the floor below it
    if x in(15,16,17):continue
# two lines of light that lead the way
def line(x,y0,y1):P.g[y0*16:y1*16,x*16+7]=NE[2];P.g[y0*16:y1*16,x*16+8]=NE[1];P.g[y0*16:y1*16,x*16+9]=NE[2]
for x in(13,19):line(x,16,39);line(x,43,47)
for x in(11,21):line(x,4,12)
def hline(x0,x1,y):P.g[y*16+7,x0*16+8:x1*16+8]=NE[2];P.g[y*16+8,x0*16+8:x1*16+8]=NE[1];P.g[y*16+9,x0*16+8:x1*16+8]=NE[2]
for y in(16,38):hline(13,15,y);hline(17,19,y)
hline(13,15,43);hline(17,19,43);hline(11,15,11);hline(17,21,11)
# the mat
mx=16;Y=47*16;P.g[Y+2:Y+14,mx*16-10:mx*16+26]=KK;P.g[Y+3:Y+13,mx*16-9:mx*16+25]=MG[2];P.g[Y+5:Y+11,mx*16-7:mx*16+23]=ST[3];P.g[Y+5,mx*16-7:mx*16+23]=MG[1];MAT=[(15,47),(16,47),(17,47)]
# ---- the pieces
import mapr
PIECES=[('SNOW','LAYOUT_NORTHVEIL',9,13,3,18,'E',4),('NEON','LAYOUT_NEON_CITY',3,10,3,30,'E',4),('EVER','LAYOUT_LITTLEROOT_TOWN',15,18,22,18,'W',5),('BEACH','LAYOUT_TIDEHAVEN',12,34,22,30,'W',1)]
def split(V,i):                                            # what lies on the ground, what hangs over people
    i=int(i);t=V.P if i<512 else V.S;k=i&511;g=np.zeros((16,16,3),np.uint8);g[:]=V.P.pals[0][0];o=np.zeros_like(g);m=np.zeros((16,16),bool)
    for q,v in enumerate(t.meta[k*12:k*12+12]):
        v=int(v);ti=v&1023;T=V.P.tiles if ti<512 else V.S.tiles;ti&=511
        if ti>=len(T):continue
        c=T[ti];c=c[:,::-1] if v&1024 else c;c=c[::-1] if v&2048 else c;pl=np.array((V.P if v>>12<6 else V.S).pals[v>>12],np.uint8);s=(slice((q%4)//2*8,(q%4)//2*8+8),slice(q%2*8,q%2*8+8))
        if q<8:g[s][c>0]=pl[c[c>0]]
        else:o[s][c>0]=pl[c[c>0]];m[s]|=c>0
    return g//8*8,o//8*8,m
OPEN=[]
for n,lay_,sx,sy,x0,y0,side,row in PIECES:
    V=mapr.Map(lay_)
    for j in range(7):
        for i in range(8):
            v=int(V.d[sy+j,sx+i]);g_,o_,m_=split(V,v&1023);rr=r_(x0+i,y0+j);P.g[rr]=g_;P.ga[rr]=1;P.o[rr][m_]=o_[m_];P.oa[rr]|=m_;P.col[y0+j,x0+i]=(v>>10&3)!=0
    for i in range(-1,9):                                  # the frame, and the glass in it
        for j in(-1,7):
            a=np.zeros((16,16,3),np.uint8);a[:]=FT;a[2:14]=ST[2];a[2]=ST[0];a[3]=ST[1];a[13]=ST[4];a[12]=ST[3];a[7]=NE[1];a[8]=NE[2];a[14]=ST[4]
            if i in(-1,8):a[2:14,2:14]=ST[1];a[2,2:14]=ST[0];a[2:14,2]=ST[0];a[13,2:14]=ST[4];a[2:14,13]=ST[4];a[5:11,5:11]=NE[2];a[6:10,6:10]=NE[1];a[7:9,7:9]=NE[0];a[:,0:2]=FT[:,0:2];a[:,14:]=FT[:,14:]
            cell(x0+i,y0+j,a)
    for j in range(7):
        for i in(-1,8):
            if (i==8)==(side=='E') and j==row:
                P.g[r_(x0+i,y0+j)]=FT;a=P.g[r_(x0+i,y0+j)];a[:,7]=NE[1];a[:,8]=NE[2];P.col[y0+j,x0+i]=0;OPEN.append((x0+i,y0+j));continue
            a=np.zeros((16,16,3),np.uint8);a[:]=FT;a[:,3:13]=ST[2];a[:,3]=ST[0];a[:,4]=ST[1];a[:,12]=ST[4];a[:,11]=ST[3];a[:,7]=NE[1];a[:,8]=NE[2]
            if j%3==1:a[6:9,4:12]=ST[1]
            cell(x0+i,y0+j,a)
# ---- anchors: they hold a piece
def anchor(on):
    a=np.zeros((24,16,3),np.uint8);m=np.zeros((24,16),bool);Y,X=np.mgrid[0:24,0:16];d=np.abs(X-7.5);q=(Y>=9)&(d<5)|(Y>=19)&(d<7);m|=q;a[q]=ST[1];a[q&(X<5)]=ST[0];a[q&(X>10)]=ST[3];a[(Y==23)&q]=ST[4];a[(Y==19)&q]=ST[4];a[(Y>=12)&(Y<17)&(d<2)]=ST[4]
    r=np.hypot(X-7.5,Y-5.5);o=r<6;m|=o;c=MG if on else [ST[1],ST[2],ST[3]];a[o]=c[2];a[r<4.6]=c[1];a[r<2.6]=c[0];e=m&~nd.binary_erosion(m,border_value=0);a[e]=KK;return a,m
ANCH={'SNOW':(8,22),'NEON':(7,34),'EVER':(25,23),'BEACH':(25,31)}
for n,(x,y) in ANCH.items():P.put(anchor(1),x*16+8,y*16+16,over=8,solid=0);P.col[y,x]=1
# plaques in front of the pieces
def plaque(x,y):
    a=np.zeros((16,16,3),np.uint8);m=np.zeros((16,16),bool);m[2:12,1:15]=1;m[12:16,6:10]=1;a[2:12,1:15]=AM[1];a[2,1:15]=AM[0];a[11,1:15]=AM[2];a[4:10,3:13]=KK
    for y_ in(5,7):a[y_,4:12]=AM[1]
    a[8,4:9]=AM[2];a[12:16,6:10]=ST[3];P.put((a,m),x*16+8,y*16+16,solid=0);P.col[y,x]=1
PLQ={'SNOW':(12,21),'NEON':(12,33),'EVER':(20,22),'BEACH':(20,30)}
for n,(x,y) in PLQ.items():plaque(x,y)
# ---- the room of the field: a round plate, two horns, cables
yy2,xx2=np.mgrid[0:HH,0:WW];r=np.hypot((xx2-16*16-7.5)/50,(yy2-7*16-8)/30)
for q_,c in((1,KK),(.96,ST[1]),(.9,ST[3]),(.8,MG[2]),(.77,ST[2]),(.5,ST[3]),(.46,MG[1]),(.42,ST[4])):P.g[r<q_]=c
t=np.degrees(np.arctan2(yy2-7*16-8,xx2-16*16-7.5))%30;P.g[(r<.74)&(r>.53)&(t<3)]=ST[3]
def horn(cx,s):
    a=np.zeros((56,32,3),np.uint8);m=np.zeros((56,32),bool);Y,X=np.mgrid[0:56,0:32];X=X if s>0 else 31-X;c=8+((Y-6)/50.)**2*0+np.clip(14-Y,0,14)*.9;w=np.clip(2.2+Y*.09,0,7);q=np.abs(X-c)<w;m|=q;a[q]=ST[1];a[q&(X-c<-w*.35)]=ST[0];a[q&(X-c>w*.4)]=ST[3];a[q&(Y%11==0)]=ST[4];a[q&(Y%11==1)]=NE[2]
    b=(Y>46)&(np.abs(X-8)<8);m|=b;a[b]=ST[2];a[b&(Y==47)]=ST[0];tp=np.hypot(X-20.6,Y-3.5)<3.4;m|=tp;a[tp]=MG[1];a[np.hypot(X-20.6,Y-3.5)<1.6]=MG[0];e=m&~nd.binary_erosion(m,border_value=0);a[e]=KK;P.put((a,m),cx,9*16+8,over=40,solid=0)
horn(12*16+16,1);horn(20*16,-1)
for x in(12,13,19,20):P.col[8,x]=1;P.col[9,x]=0
P.col[8,13]=0;P.col[8,19]=0
P.col[8,12]=P.col[8,20]=1
def cable(L,c):
    for (a,b),(c1,d) in zip(L,L[1:]):
        n=max(abs(c1-a),abs(d-b))
        for i in range(n+1):
            x,y=a+(c1-a)*i//max(1,n),b+(d-b)*i//max(1,n);P.g[y:y+3,x:x+3]=KK;P.g[y+1,x+1]=c
cable([(10*16,3*16+2),(10*16,8*16),(12*16+4,8*16+10)],NE[1]);cable([(22*16+8,3*16+2),(22*16+8,8*16),(20*16+8,8*16+10)],NE[1])
def con(x,y,w=2):                                          # a desk with a screen
    a=np.zeros((28,w*16,3),np.uint8);m=np.ones((28,w*16),bool);a[:]=ST[2];a[0:14]=ST[3];a[1:12,2:-2]=KK;a[2:11,3:-3]=C('102838')
    for k in range(3,w*16-4,3):a[9-(k*7%6),k:k+2]=NE[1]
    a[4,3:-3]=NE[2];a[14:18]=ST[0];a[15:17,2:-2]=ST[1];a[15,3:-3:4]=AM[1];a[16,5:-3:4]=NE[1];a[18:27]=ST[2];a[18]=ST[4];a[27]=KK;a[:,0]=KK;a[:,-1]=KK;a[0]=KK;P.put((a,m),(x+w/2)*16,(y+1)*16,over=8,solid=0);P.col[y,x:x+w]=1
con(10,3);con(21,3);con(12,43);con(14,3,1);con(18,3,1)
def healer(x,y):                                           # an old machine that still means well
    a=np.zeros((32,32,3),np.uint8);m=np.zeros((32,32),bool);Y,X=np.mgrid[0:32,0:32];q=(Y>3)&(X>1)&(X<30);m|=q;a[q]=C('b8c0c8');a[q&(X<5)]=C('e8f0f0');a[q&(X>26)]=C('788090');a[(Y>6)&(Y<17)&(X>6)&(X<25)]=C('204838');a[(Y>7)&(Y<16)&(X>7)&(X<24)]=C('308860');a[(np.abs(X-15.5)<1.1)&(np.abs(Y-11.5)<4)|(np.abs(Y-11.5)<1.1)&(np.abs(X-15.5)<4)]=C('d8f8d8');a[(Y==19)&q]=C('586070')
    for k in range(3):a[22:26,7+k*7:11+k*7]=C('d84848');a[23:24,7+k*7:9+k*7]=C('f8b0a0')
    e=m&~nd.binary_erosion(m,border_value=0);a[e]=KK;P.put((a,m),(x+1)*16,(y+1)*16,over=16,solid=0);P.col[y,x:x+2]=1
healer(18,43)
# ---- barrier, door; and what they look like open, in a corner nobody sees
def bars(X,Y):
    for k in range(3):
        for j,c in((3,MG[2]),(4,MG[1]),(5,MG[0]),(6,MG[1]),(7,MG[2]),(10,MG[2]),(11,MG[1]),(12,MG[0]),(13,MG[1]),(14,MG[2])):P.g[Y*16+j,(X+k)*16+(3 if k==0 else 0):(X+k+1)*16-(3 if k==2 else 0)]=c
        P.col[Y,X+k]=1
def spare(i,x,y):X=i%4;Y=46+i//4;P.g[r_(X,Y)]=P.g[r_(x,y)];P.ga[r_(X,Y)]=1;LAND[r_(X,Y)]=1;P.col[Y,X]=0
for k in range(3):spare(k,15+k,14)
bars(15,14)
def rdoor(open_):                                          # the round door to the last room; 48x40, its foot at the floor
    h,w=40,48;a=np.zeros((h,w,3),np.uint8);Y,X=np.mgrid[0:h,0:w];a[:]=np.concatenate([PN,PN,PN],1)[-32:][np.clip(Y-8,0,31),X];r=np.hypot(X-23.5,Y-20);q=(r<21)|((np.abs(X-23.5)<21)&(Y>=20));a[q]=ST[1];z=(r<18)|((np.abs(X-23.5)<18)&(Y>=20));a[q&((r>19.6)&(Y<20))]=KK;a[z]=KK;z=(r<16.5)|((np.abs(X-23.5)<16.5)&(Y>=20))
    if open_:a[z]=C('101c40');a[z&(Y>28)]=C('204080');a[z&(Y>34)]=C('3890e0');a[z&(np.abs(X-23.5)>14)]=KK
    else:a[z]=ST[3];a[z&(np.abs(X-23.5)<1)]=KK;a[z&(np.abs(r-10)<1.4)]=MG[1];a[z&(r<4)]=MG[2];a[z&(r<2.5)]=MG[1]
    return a
a=rdoor(1);P.g[2*16+8-24:3*16,15*16:18*16][-32:]=a[-32:]
for k in range(3):spare(4+k,15+k,1);spare(8+k,15+k,2)
P.g[1*16:3*16,15*16:18*16]=rdoor(0)[-32:]
for x in(15,16,17):P.col[1:3,x]=1
P.col[2,16]=1
spare(3,16,25);P.g[r_(3,46)]=FT                            # the bare floor
