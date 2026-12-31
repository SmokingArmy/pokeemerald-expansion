"""battle background of the mirror world: the sky, once above and once below"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w']
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import arenas,env
C=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
WW,HH,HZ=512,112,46;a=np.zeros((HH,WW,3),np.uint8);Y,X=np.mgrid[0:HH,0:WW]
UP=[C(c) for c in('5850b0','7060c0','9870c8','c080c0','e898b0','f8b0a0','f8c8a0','f8e0b8')]
def shade(t):return t
for y in range(HZ):
    for x in range(WW):v=y/HZ*7.4+((x+y)%2)*.38;a[y,x]=UP[min(7,int(v))]
q=np.random.RandomState(3)
for _ in range(24):x=q.randint(0,256);y=q.randint(0,18);a[y,[x,x+256]]=C('f8f8f8')
def cloud(cx,cy,rx,ry,c):
    dx=(X-cx+128)%256-128;m=(np.hypot(dx/rx,(Y-cy)/ry)<1)&(Y<HZ);a[m]=C(c)
for cx,cy,rx,ry,c in((40,33,44,2.4,'f8e0b8'),(66,36,30,1.8,'f8f0d8'),(150,27,38,2,'f8b0a0'),(210,38,40,2,'f8f0d8'),(110,41,50,1.6,'f8f0d8'),(236,21,24,1.6,'e898b0')):cloud(cx,cy,rx,ry,c)
def planet(cx,cy,r):
    u=((X-cx)*np.cos(.3)-(Y-cy)*np.sin(.3));v=((X-cx)*np.sin(.3)+(Y-cy)*np.cos(.3));rr=np.hypot(u,v*3.6);R1=(rr<r*1.85)&(rr>r*1.35);d=np.hypot(X-cx,Y-cy)<r
    a[R1&(v<0)]=C('f8e0b8');l=((X-cx)*-.5+(Y-cy)*-.5)/r
    for lo,h in((-9,'9870c8'),(-.35,'c080c0'),(.05,'e898b0'),(.35,'f8c8a0')):a[d&(l+((X+Y)%2)*.12>lo)]=C(h)
    a[R1&(v>=0)]=C('f8f0d8')
for o in(0,256):planet(96+o,16,11)
for y in range(HZ,HH):                                     # the same sky upside down, a shade deeper, with ripples
    s=HZ-1-int((y-HZ)*(HZ-1)/(HH-HZ-1))
    row=a[s].astype(int);sh=int(round(np.sin(y*1.7)*(y-HZ)/22));row=np.roll(row,sh,0);k=.86;a[y]=(np.clip(row*.84+np.array((14,-6,22)),0,248)//8*8).astype(np.uint8)
    if (y-HZ) in(6,13,22,33,46,58):
        for x0 in range((y*37)%64,WW,64):
            w=10+(y-HZ)//4;a[y,x0:x0+w]=C('f8e0d8')
a[HZ]=C('f8f0d8');a[HZ-1]=C('f8f0d8')
def salt(cx,cy,rx,ry):
    for o in(-WW,0,WW):
        d=np.hypot((X-cx-o)/rx,(Y-cy)/ry)+.012*np.sin(X*.33);d2=np.hypot((X-cx-o)/rx,(Y-cy-4)/ry)+.012*np.sin(X*.33)
        a[(d2<1)&(d>=1)]=C('9080c8');a[(np.hypot((X-cx-o)/rx,(Y-cy-2)/ry)+.012*np.sin(X*.33)<1)&(d>=1)]=C('c0a8e0');m=d<1;a[m]=C('e0d8f0');u=(X-cx-o)/rx;v=(Y-cy)/ry
        r=np.random.RandomState(4);P_=[(cx+o+(i*17+(j_%2)*8+r.randint(-3,4)),cy+j_*6.5+r.randint(-1,2)) for i in range(-6,7) for j_ in range(-4,5)];D=np.stack([np.hypot(X-px,(Y-py)*2.3) for px,py in P_]);cell=D.argmin(0);e=m&((cell!=np.roll(cell,1,1))|(cell!=np.roll(cell,1,0)));a[e]=C('d0c0e8');a[np.roll(e,-1,0)&m&~e]=C('f8f8f8');a[m&(d>.955)]=C('f8f8f8')
salt(176,67,66,13);salt(60,106,74,15)
arenas.save(a,'mirror',extra={})
Image.fromarray(env.rd('mirror')[:112,:240]).resize((960,448),0).save('/tmp/fr/c.png')
