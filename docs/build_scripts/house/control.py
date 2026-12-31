# ---- the room from the dream
DOORS={};CRY=[]
BL=[C(c) for c in('080c20','101840','182860','203c88','2858b0','3890e0','48d0f8','b8f8ff')];VI=[C(c) for c in('382070','6838c0','a870f0','e0c0ff')]
r_=lambda x,y,w=1,h=1:(slice(y*16,(y+h)*16),slice(x*16,(x+w)*16))
yy2,xx2=np.mgrid[0:HH,0:WW]
def ft(k=0):                                               # dark glass; the light of the room lies on it
    a=np.zeros((16,16,3),np.uint8);a[:]=BL[1+k];a[15]=BL[0+k];a[:,15]=BL[0+k];Y,X=np.mgrid[0:16,0:16];a[((X+Y)%16<2)&(Y<13)&(X<13)]=BL[2+k];a[0,:15]=BL[2+k];return a
for y in range(6,16):
    for x in range(0,17):P.g[r_(x,y)]=ft()
P.ga[96:256]=1;LAND[96:256]=1
# back wall
W0=P.g[:6*16];W0[:]=BL[1];P.ga[:96]=1;LAND[:96]=1
for x in range(0,WW,32):W0[:,x]=BL[0];W0[:,x+1]=BL[2]
W0[0:4]=BL[0];W0[88:92]=BL[2];W0[92:96]=BL[0];W0[90]=BL[6]
for x in range(8,WW,32):W0[40:56,x+12:x+16]=BL[0];W0[42:54,x+13:x+15]=BL[6]
def rr(x0,y0,x1,y1,c,cut=6):
    m=(xx2>=x0)&(xx2<x1)&(yy2>=y0)&(yy2<y1)
    for sx,sy in((x0,y0),(x1-1,y0),(x0,y1-1),(x1-1,y1-1)):m&=(np.abs(xx2-sx)+np.abs(yy2-sy))>=cut
    P.g[m]=c
rr(40,4,232,92,BL[0],8);rr(42,6,230,90,BL[3],8);rr(44,8,228,88,BL[2],7);rr(47,10,225,86,VI[1],7);rr(49,12,223,84,BL[0],6);rr(50,13,222,83,BL[5],5);rr(53,14,219,82,BL[0],3)
P.g[16:80,56:216]=BL[1]
q=np.random.RandomState(3);n=q.randint(0,3,(16,16));P.g[16:80,56:216]=np.array([BL[1],BL[1],BL[2]])[np.tile(n,(4,10))]
for x in(60,204):P.g[10:12,x:x+10]=VI[3]
for x in(44,226):P.g[30:66,x:x+2]=BL[6]
# light strips over the screen's wall, and what they throw on the floor
for y,w in((13*16+4,3),):pass
# the bright carpet of the dream
def carpet(x0,y0,x1,y1):
    X0,Y0,X1,Y1=x0*16,y0*16,x1*16,y1*16;P.g[Y0:Y1,X0:X1]=BL[3]
    for y in range(Y0,Y1,16):
        for x in range(X0,X1,16):P.g[y:y+16,x:x+16]=ft(2);P.g[y+2:y+8,x+2:x+8]=BL[4]
    for i,c in((0,BL[0]),(1,BL[6]),(2,BL[7]),(3,BL[6]),(4,BL[2])):P.g[Y0+i,X0+i:X1-i]=c;P.g[Y1-1-i,X0+i:X1-i]=c;P.g[Y0+i:Y1-i,X0+i]=c;P.g[Y0+i:Y1-i,X1-1-i]=c
carpet(4,9,13,13)
# tanks of light on both sides
def tank(x,by):
    h,w=72,40;a=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);Y,X=np.mgrid[0:h,0:w];d=np.abs(X-19.5);b=(d<19)&(Y>=58)&(Y<71)|(d<17)&(Y>=70);m|=b;a[b]=BL[2];a[b&(Y<60)]=BL[5];a[b&(Y>=64)&(Y<66)]=BL[6];a[b&(Y>68)]=BL[0]
    g=(d<16)&(Y>=10)&(Y<58);m|=g;a[g]=BL[4];a[g&(X<10)]=BL[5];a[g&(X>30)]=BL[3];s=(X+Y*.6)%22;a[g&(s<3)]=BL[6];a[g&(s>=3)&(s<4)]=BL[7];a[g&(d>14)]=BL[6];a[g&((X*7+Y*5)%61==0)]=BL[7]
    t=(d<19)&(Y>=2)&(Y<11);m|=t;a[t]=BL[2];a[t&(Y<4)]=BL[4];a[t&(Y==8)]=BL[6];e=m&~nd.binary_erosion(m,border_value=0);a[e]=BL[0];P.put((a,m),x,by,over=40,solid=0)
for by in(9,12,15):
    for x in(24,248):tank(x,by*16);
P.col[6:15,0:3]=1;P.col[6:15,14:17]=1
P.col[:6]=1
# three levers
def lever(x,y,on):
    a=np.zeros((24,16,3),np.uint8);m=np.zeros((24,16),bool);m[8:24,1:15]=1;a[8:24,1:15]=BL[2];a[8:10,1:15]=BL[4];a[12:16,3:13]=BL[0];a[13:15,4:12]=VI[2] if on else BL[3];a[20,1:15]=BL[6]
    for i in range(8):xx_2=10+i//3 if on else 5-i//3;m[8-i,xx_2:xx_2+2]=1;a[8-i,xx_2:xx_2+2]=C('a8b0c8')
    X=12 if on else 2;m[0:4,X:X+4]=1;a[0:4,X:X+4]=C('f04870') if on else C('50c890');a[1,X+1]=C('ffd0d8');e=m&~nd.binary_erosion(m,border_value=0);a[e]=BL[0];return a,m
LEV=[(3,8),(8,7),(13,8)]
for i,(x,y) in enumerate(LEV):P.put(lever(x,y,1),x*16+8,y*16+16,over=8,solid=0);P.col[y,x]=1
for k,(x,y) in enumerate(((3,8),(8,7))):                  # and how they look switched off, far outside
    X=1+k*2;P.g[r_(X,23,1,2)]=P.g[r_(4,14,1,1)].repeat(1,0) if 0 else np.concatenate([ft(),ft()],0);P.ga[r_(X,23,1,2)]=1;LAND[r_(X,23,1,2)]=1
    P.put(lever(0,0,0),X*16+8,25*16,over=8,solid=0);P.col[24,X]=1
P.col[6,3:14]=0
mx=8;Y=15*16;P.g[Y+2:Y+14,mx*16-10:mx*16+26]=BL[0];P.g[Y+3:Y+13,mx*16-9:mx*16+25]=BL[5];P.g[Y+5:Y+11,mx*16-7:mx*16+23]=BL[2];MAT=[(7,15),(8,15),(9,15)]
P.col[15]=1;P.col[15,7:10]=0
# one row more than anybody sees, so the void has a place
