"""battle background of the Flying Gym: a marble deck over the clouds, winged decks in the distance"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w']
import numpy as np
from PIL import Image
import arenas,env
C=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
WW,HH=512,112;a=np.zeros((HH,WW,3),np.uint8);Y,X=np.mgrid[0:HH,0:WW]
SK=[C(c) for c in('5898d8','70a8e0','88b8e8','a0c8f0','b8d8f8')]
for y in range(60):a[y]=np.where((X[y]+y)[:,None]%2,SK[min(4,int(y/11+.4))],SK[min(4,int(y/11))])
def bank(y0,cs,sd,r0):
    q=np.random.RandomState(sd)
    for lv in range(3):
        q=np.random.RandomState(sd)
        for k in range(int(256/r0*1.7)):
            cx=q.randint(0,256);r=r0*(.6+.6*q.rand());cy=y0+q.randint(-2,3);dx=(X-cx+128)%256-128
            a[(np.hypot(dx+lv*r*.12,(Y-cy+lv*r*.16)*1.15)<r*(1-lv*.24))&(Y<62)]=C(cs[lv])
        a[(Y>y0+3)&(Y<62)&(lv==0)]=C(cs[0])
bank(40,('a0c8f0','b8d8f8','d0e8f8'),4,8)
GO=[C(c) for c in('fff0a8','f0c048','c08828','784818')];MB=[C(c) for c in('f8f8f8','e8ecf4','d0d8e8','a8b4d0','7080a8')];KK=C('302848')
def ship(cx,cy,w):
    for o in(0,256):
        for j in range(13):
            ins=0 if j<4 else int((j-4)**1.7*.5);x0,x1=cx+o-w+ins,cx+o+w-ins
            for x in range(x0,x1):a[cy+j,x%WW]=KK if j in(0,12) or x in(x0,x1-1) else GO[0] if j==1 else GO[2] if j==2 else GO[1] if (x-cx-o)%8==0 else MB[2] if j<8 else MB[3]
        for s in(-1,1):
            for f,L in enumerate((13,10,7)):
                for i in range(L):
                    x=(cx+o+s*(w+i))%WW;y=cy+3+f*3-i//2;a[y,x]=GO[0];a[y+1,x]=GO[1] if i<L-2 else GO[2];a[y+2,x]=GO[3]
ship(50,16,17);ship(212,26,12);ship(130,9,9)
bank(56,('b8d8f8','d8ecf8','f8f8f8'),9,9)
a[Y>=60]=MB[1]
for y,c in((58,KK),(59,GO[0]),(60,GO[1]),(61,GO[2]),(62,KK),(63,MB[3])):a[y]=c
y=66.;s=4.
while y<HH:a[int(y)]=MB[2];(a.__setitem__(int(y)+1,MB[0]) if y+1<HH else 0);y+=s;s*=1.42
for bx in(0,256):
    for k in range(-14,15):
        for y in range(64,HH):
            x=int(bx+128+k*(16+ (y-64)*.5));
            if bx<=x<bx+256:a[y,x]=MB[2]
BL=[C(c) for c in('90c8f0','4890d8','2860a8')]
for cx,cy,rx,ry in((176,73,62,11),(62,108,72,15)):
    for o in(-WW,0,WW):
        for k,c in((0,KK),(1,GO[0]),(2,GO[1]),(3,GO[2]),(4,KK),(5,BL[1])):a[np.hypot((X-cx-o)/(rx-k*1.6),(Y-cy)/(ry-k*.8))<1]=c
        a[np.hypot((X-cx-o)/(rx*.62),(Y-cy)/(ry*.6))<1]=GO[1];a[np.hypot((X-cx-o)/(rx*.62-2),(Y-cy)/(ry*.6-1))<1]=BL[2]
arenas.save(a,'sky_gym',extra={});Image.fromarray(env.rd('sky_gym')[:112,:240]).resize((960,448),0).save('/tmp/fr/c.png')
