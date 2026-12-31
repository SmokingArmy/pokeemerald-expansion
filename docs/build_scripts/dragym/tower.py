# ---- inside the black pagoda: one tall dark room, red decks, and an old dragon that lies between them
import json
LV=json.load(open('/home/claude/w/dragym/level.json'));DOORS={}
KK=C('181020');GO=[C(c) for c in('fff0a8','f0c048','c08828','704010')];RW=[C(c) for c in('c85040','a83830','882830','601c28')];VOID=C('201838')
JA=[C(c) for c in('d8f8c8','90e0a8','50b888','308868','1c5850','103838')]
def fl():                                                  # lacquered planks
    a=np.zeros((16,16,3),np.uint8);a[:]=RW[1];a[:,0]=RW[2];a[:,8]=RW[2];a[7,:8]=RW[2];a[15,8:]=RW[2];a[:,1]=RW[0];a[:,9]=RW[0];a[3,3:6]=RW[0];a[11,11:14]=RW[0];return a
FL=fl()
def deck(x0,y0,x1,y1):
    X0,Y0,X1,Y1=x0*16,y0*16,(x1+1)*16,(y1+1)*16
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):P.g[y*16:y*16+16,x*16:x*16+16]=FL
    P.ga[Y0:Y1,X0:X1]=1;LAND[Y0:Y1,X0:X1]=1
    def rim(i,c):P.g[Y0+i,X0+i:X1-i]=c;P.g[Y1-1-i,X0+i:X1-i]=c;P.g[Y0+i:Y1-i,X0+i]=c;P.g[Y0+i:Y1-i,X1-1-i]=c
    rim(0,KK);rim(1,GO[1]);rim(2,GO[2]);rim(3,KK);rim(4,RW[2])
    for x,y in((X0+2,Y0+2),(X1-7,Y0+2),(X0+2,Y1-7),(X1-7,Y1-7)):P.g[y:y+5,x:x+5]=GO[1];P.g[y,x:x+5]=GO[0];P.g[y:y+5,x]=GO[0];P.g[y+4,x:x+5]=GO[3];P.g[y+2,x+2]=GO[3]
    for j in range(22):                                    # beams under the floor, golden caps, and then the dark
        for x in range(X0,X1):
            u=(x-X0)%16;b=4<=u<12;c=None
            if j<6:c=KK if j==0 else RW[2] if j<3 else RW[3] if j<5 else KK
            elif b and j<17:c=KK if u in(4,11) or j==16 else GO[1] if j in(13,14) and u<8 else GO[2] if j in(13,14,15) else RW[2] if u<8 else RW[3]
            elif not b and j<9:c=KK
            if c is not None:P.g[Y1+j,x]=c;P.ga[Y1+j,x]=1;CLIFF[Y1+j,x]=1
    CLIFF[Y0:Y1,X0:X1]=0
for a,b_,c,d in LV['P']:deck(a*2,b_*2,c*2+1,d*2+1)
# ---- the two pillars that carry the tower
for X0 in(2,WW-30):
    for x in range(28):
        s=np.sin(x/27*np.pi);c=RW[3] if x<3 or x>23 else RW[0] if 7<=x<11 else RW[1] if x<16 else RW[2]
        P.g[:42*16,X0+x]=c if 0<x<27 else KK;P.ga[:42*16,X0+x]=1;CLIFF[:42*16,X0+x]=1
        for y in range(24,42*16,96):
            for j,q_ in enumerate((KK,GO[0],GO[1],GO[1],GO[2],KK,GO[1],GO[2],KK)):P.g[y+j,X0+x]=q_ if 0<x<27 and (q_ is KK or x<20) else KK if q_ is KK else GO[3]
# ---- the dragon, piece by piece: u runs along the back, v across it
def paint(X0,Y0,uv,wid,head=None):
    """uv(px,py) -> u, v, and which way v points"""
    for j in range(32):
        for i in range(32):
            u,v,nx,ny=uv(i+.5,j+.5);w=wid(u)
            if u<0 or abs(v)>w or w<=0:continue
            t=v/w;nz=np.sqrt(max(0,1-t*t));l=(nx*t*-.45+ny*t*-.62)+nz*.72                # light from the upper left
            ro=int((v+17.5)//5);su=(u+(4 if ro%2 else 0))%8;sv=(v+17.5)%5-2.5;k=2 if l>.6 else 3 if l>.2 else 4
            ds=np.hypot((su-3.2)*.86,sv*1.25)                                               # scales, tips to the tail
            if ds>3.05:k+=1
            elif ds<1.5 and su>3:k-=1
            if abs(v)<4.2:k=1 if abs(v)<2.6-((u%8)/8)*2.2 else 2 if k<3 else k               # a pale ridge, good to walk on
            c=JA[int(min(4,max(0,k)))]
            if w-abs(v)<1.6:c=JA[5]
            elif w-abs(v)<4 and u%8<4:c=GO[1] if l>.35 else GO[2]                           # little golden fins
            P.g[Y0+j,X0+i]=c
def box(X0,Y0):P.g[Y0:Y0+32,X0:X0+32]=VOID;P.ga[Y0:Y0+32,X0:X0+32]=1;LAND[Y0:Y0+32,X0:X0+32]=1
D4=((0,-1),(1,0),(0,1),(-1,0))                             # north east south west
def straight(d):
    dx,dy=D4[d];px,py=-dy,dx                               # across
    return lambda x,y:((x-16)*dx+(y-16)*dy+16,(x-16)*px+(y-16)*py,px,py)
def corner(a,b):                                           # open towards a and b
    cx,cy=16+16*(D4[a][0]+D4[b][0]),16+16*(D4[a][1]+D4[b][1])
    def f(x,y):
        r=np.hypot(x-cx,y-cy)+1e-6;nx,ny=(x-cx)/r,(y-cy)/r;t=np.degrees(np.arctan2(abs(y-cy),abs(x-cx)))
        return t/90*32,r-16,nx,ny
    return f
EY=42;PIECE={};slots=[(x*2,EY+r*2) for r in range(4) for x in range(1,12)]
def new(name):x,y=slots.pop(0);PIECE[name]=(x,y);box(x*16,y*16);return x*16,y*16
bw=lambda u:13.2
paint(*new('NS'),straight(2),bw);paint(*new('EW'),straight(1),bw)
for a,b_,n in((0,1,'NE'),(1,2,'ES'),(2,3,'SW'),(0,3,'NW')):paint(*new(n),corner(a,b_),bw)
def headw(u):return 13.2 if u<3 else 13.2-(u-3)*.35 if u<8 else 11.4+(u-8)*.55 if u<12 else 13.6-(u-12)*.42 if u<18 else 11.1-(u-18)*.75 if u<21.5 else 8.5 if u<27 else 8.5-(u-27)**2*.42
for d,n in enumerate('NESW'):
    X0,Y0=new('H'+n);uv=straight(d);paint(X0,Y0,uv,headw)
    for j in range(32):
        for i in range(32):
            u,v,nx,ny=uv(i+.5,j+.5);a=abs(v);c=None;lit=nx*np.sign(v)*-.45+ny*np.sign(v)*-.62>-.1
            if a<headw(u)-1.6 and u>9:                     # a smooth face, a bright bridge of the nose
                c=JA[1] if a<2.2 else JA[2] if a<6 and lit or a<4 else JA[3]
                if 12<u<14 and a<9:c=JA[3]
            mz=5.4-(u-4)*.32                               # the golden mane behind it
            if u<11 and a<11.5 and (a*1.0+u*.9)%5<3.1 and u>1+a*.35:c=GO[1] if lit else GO[2]
            if u<11 and a<11.5 and (a+u*.9)%5>=4.2 and u>1+a*.35:c=GO[3]
            hv=6.6+(16-u)*.52                              # horns, swept back
            if 0<u<16 and abs(a-hv)<2.3-(16-u)*.05:c=KK if abs(a-hv)>1.25-(16-u)*.04 else C('f8f8e8') if lit else C('d8d0b0')
            e=np.hypot((u-18.3)*.9-(a-7.4)*.35,(a-7.4)*1.15)  # eyes
            if e<2.9:c=KK if e>1.9 or abs(a-7.6)<.7 else C('f8e060')
            if 26<u<28.4 and 3<a<5.6:c=KK
            if c is not None and 0<=u:P.g[Y0+j,X0+i]=c
def tailw(u):return -1 if u<3 else 13.2*min(1,((u-3)/29))**.62
for d,n in enumerate('NESW'):                              # the body goes on towards d
    X0,Y0=new('T'+n);uv=straight(d);paint(X0,Y0,uv,tailw)
    for j in range(32):
        for i in range(32):
            u,v,nx,ny=uv(i+.5,j+.5)
            if 0<u<11 and abs(v)<4.5-abs(u-6)*.75+1.2*np.sin(u*1.7+v):P.g[Y0+j,X0+i]=KK if abs(v)>3.4-abs(u-6)*.7 else GO[0] if v<0 else GO[1]
# ---- drums: a colour for every bed
DC=[[C(c) for c in q] for q in(('f87860','c83030','801828'),('88c8f8','3878d0','203880'),('f8e070','d89820','805010'),('90e8b0','30a070','145848'))]
def drum(X,Y,k):                                           # base cell and the drum itself above it
    T=P.g[Y:Y+16,X:X+16];y,x=np.mgrid[0:16,0:16]
    for s in(-1,1):m=(np.abs((x-7.5)*s-(2+(y)*.32))<1.5)&(y<14);T[m]=GO[3];T[m&(x%2==0)]=GO[2]
    T[12:14,2:14]=KK;T[12,3:13]=GO[2]
    y,x=np.mgrid[-14:8,0:16];r=np.hypot((x-7.5)/7.9,(y+3.5)/9.6);S=P.o[Y-14:Y+8,X:X+16];SA=P.oa[Y-14:Y+8,X:X+16]
    for q_,c in((1,KK),(.9,DC[k][1]),(.68,KK),(.6,C('f8f0d8')),(.42,DC[k][1]),(.26,DC[k][0])):S[r<q_]=c
    SA[r<1]=1;S[(r<.9)&(r>=.68)&(x+y<2)]=DC[k][0];S[(r<.9)&(r>=.68)&(x+y>9)]=DC[k][2]
    n=(r<.9)&(r>=.68)&((np.degrees(np.arctan2(y+3.5,x-7.5))%45)<11);S[n]=GO[0]
    P.col[Y//16,X//16]=1
DRUM=[]
for i,D_ in enumerate(LV['D']):
    a,b_,c,d=LV['P'][i];a,b_,c,d=a*2,b_*2,c*2+1,d*2+1;n=len(D_)
    for j,k in enumerate(D_):
        x=(a+c+1)//2 if n==1 else (a+1 if j==0 else c-1);y=(b_+d+1)//2
        if i==0:x,y=(12,33)
        DRUM.append((x,y,k));drum(x*16,y*16,k)
# ---- the LEADER's carpet: a golden dragon that bites its tail
a,b_,c,d=[v*2 for v in LV['P'][-1]];X=(a+c+2)*8;Y=(b_)*16+34
yy2,xx2=np.mgrid[0:HH,0:WW];r=np.hypot((xx2-X+.5)/46,(yy2-Y)/25);t=np.arctan2(yy2-Y,(xx2-X+.5)*.55)
for q_,cc in((1,KK),(.96,GO[1]),(.9,KK),(.87,JA[4])):P.g[r<q_]=cc
w_=.07+.05*((t+np.pi)/(2*np.pi));z=np.abs(r-.6)<w_;P.g[z]=GO[1];P.g[z&(r<.6)]=GO[0];P.g[(np.abs(r-.6)<w_+.05)&~z&(r<.87)]=JA[5]
P.g[r<.3]=GO[2];P.g[r<.25]=JA[3];P.g[r<.13]=GO[0]
def lantern(cx,by):                                        # on a pole
    x0=cx-8;P.g[by-6:by,cx-4:cx+4]=KK;P.g[by-5:by-1,cx-3:cx+3]=GO[2]
    for y in range(by-34,by-5):P.o[y,cx-1:cx+1]=GO[3];P.oa[y,cx-1:cx+1]=1
    for y in range(18):
        w=[3,5,6,7,7,7,7,7,7,7,7,7,6,5,3,2,1,1][y];Y_=by-40+y
        P.o[Y_,cx-w:cx+w]=KK;P.oa[Y_,cx-w:cx+w]=1
        if w>2:P.o[Y_,cx-w+1:cx+w-1]=GO[2] if y in(0,1,13,14) else GO[1] if y%4==0 else C('f87848') if y%4!=2 else C('f8a858');P.o[Y_,cx-1:cx+1]=GO[0]
    P.col[(by-1)//16,(cx-1)//16]=1
for x in(a*16+16-8,(c+2)*16-8):lantern(x,(b_+1)*16)
# the mat at the door
a,b_,c,d=[v*2 for v in LV['P'][0]];Y=(d+2)*16;mx=(a+c+1)//2
P.g[Y-13:Y-1,mx*16-14:mx*16+30]=KK;P.g[Y-12:Y-2,mx*16-13:mx*16+29]=GO[1];P.g[Y-10:Y-2,mx*16-11:mx*16+27]=JA[3];P.g[Y-10,mx*16-11:mx*16+27]=JA[2];MAT=[(mx-1,d+1),(mx,d+1),(mx+1,d+1)]
