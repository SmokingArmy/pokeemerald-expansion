"""battle background of the Dragon Gym: red decks in the dark, lanterns, the old dragon behind"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w']
import numpy as np
from PIL import Image
import arenas,env
C=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
WW,HH=512,112;a=np.zeros((HH,WW,3),np.uint8);Y,X=np.mgrid[0:HH,0:WW]
KK=C('181020');GO=[C(c) for c in('fff0a8','f0c048','c08828','704010')];RW=[C(c) for c in('c85040','a83830','882830','601c28')];JA=[C(c) for c in('90e0a8','50b888','308868','1c5850','103838')]
a[:]=C('201838');a[(Y>30)&((X+Y)%2==0)]=C('30244e');a[Y>46]=C('30244e')
q=np.random.RandomState(4)
for _ in range(30):
    x,y=q.randint(0,256),q.randint(2,54)
    for o in(0,256):a[y,x+o]=C('c07838')
xx=X%256
for px,w in((14,22),(120,15),(232,22)):                    # pillars
    d=xx-px;m=(d>=0)&(d<w)&(Y<60);t=d/w;a[m]=RW[3];a[m&(t>.12)&(t<.8)]=RW[2];a[m&(t>.2)&(t<.6)]=RW[1];a[m&(t>.28)&(t<.42)]=RW[0];a[m&((d==0)|(d==w-1))]=KK
    for b in(6,40):a[m&(Y>=b)&(Y<b+4)]=GO[1];a[m&(Y==b)]=GO[0];a[m&(Y==b+4)]=KK;a[m&(Y==b-1)]=KK;a[m&(Y==b+3)]=GO[2]
yc=lambda x:33+13*np.sin(x*2*np.pi/256*2+.6)               # the old dragon winds round them
for x in range(WW):
    c=yc(x);sl=np.cos(x*2*np.pi/256*2+.6);h=10.5*np.sqrt(1+(.62*sl)**2)
    if any(px-1<=x%256<px+w+1 for px,w in((120,15),)):continue
    for y in range(int(c-h),int(c+h)+1):
        t=(y-c)/h
        if not 0<=y<58 or abs(t)>1:continue
        r=int((t+1)*4);k=1 if t<-.25 else 2 if t<.45 else 3;u=(x+(4 if r%2 else 0))%8
        if u<1 or (r*2.6-(t+1)*10.4)%2.6<.5 and u<5:k=min(4,k+1)
        if abs(t+.45)<.12:k=0
        a[y,x]=JA[4] if abs(t)>.93 else JA[k] if not(t<-.78 and x%8<4) else GO[1]
for o in(0,256):                                           # lanterns
    for lx,ly in((66,8),(190,14)):
        for j in range(12):
            w=[3,5,6,6,6,6,6,6,6,5,3,2][j]
            for i in range(-w,w):a[ly+j,lx+o+i]=KK if i in(-w,w-1) else GO[2] if j in(0,10) else GO[0] if abs(i+.5)<2 else C('f8a858') if j%3 else C('f87848')
        a[:ly,lx+o]=GO[3]
a[Y>=58]=RW[1]
for y,c in((56,KK),(57,GO[0]),(58,GO[1]),(59,GO[2]),(60,KK),(61,RW[2])):a[y]=c
for bx in(0,256):
    for k in range(-15,16):
        for y in range(62,HH):
            x=int(bx+128+k*(15+(y-64)*.5))
            if bx<=x<bx+256:a[y,x]=RW[2];(a.__setitem__((y,x+1),RW[0]) if x+1<bx+256 else 0)
for cx,cy,rx,ry in((176,73,62,11),(62,108,72,15)):
    for o in(-WW,0,WW):
        for k,c in((0,KK),(1,GO[0]),(2,GO[1]),(3,GO[2]),(4,KK),(5,JA[3])):a[np.hypot((X-cx-o)/(rx-k*1.6),(Y-cy)/(ry-k*.8))<1]=c
        a[np.hypot((X-cx-o)/(rx*.62),(Y-cy)/(ry*.6))<1]=GO[1];a[np.hypot((X-cx-o)/(rx*.62-2),(Y-cy)/(ry*.6-1))<1]=JA[2]
arenas.save(a,'dragon_gym',extra={});Image.fromarray(env.rd('dragon_gym')[:112,:240]).resize((960,448),0).save('/tmp/fr/c.png')
