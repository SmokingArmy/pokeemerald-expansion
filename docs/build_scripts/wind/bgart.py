"""battle background of the highlands: chalk cliffs, turbines, the valley in a haze"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w']
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import arenas,env
C=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
WW,HH=512,112;a=np.zeros((HH,WW,3),np.uint8);Y,X=np.mgrid[0:HH,0:WW];per=lambda x:x*2*np.pi/256
SK=[C(c) for c in('68a8e0','80b8e8','98c8f0','b8d8f0','d8e8f0')]
for y in range(60):
    for x in range(WW):a[y,x]=SK[min(4,int(y/11+((x+y)%2)*.4))]
for cx,cy,s in((38,12,1),(120,20,.8),(206,9,1.1)):
    for o in(0,256):
        for dx,dy,r in((-14,2,5),(-5,-2,8),(7,-1,7),(17,2,5)):
            d=np.hypot(X-cx-o-dx*s,(Y-cy-dy*s)*1.4);a[(d<r*s)&(Y<cy+3)]=C('f8f8f8')
h1=40+4*np.sin(per(X)*2+1)+2*np.sin(per(X)*5);a[Y>h1]=C('98b8c0')
h2=46+3*np.sin(per(X)*3+2)+1.5*np.sin(per(X)*7);a[Y>h2]=C('88b0a0')
f=((X//9+Y//4*3)%5);m=(Y>h2+2);a[m&(f==0)]=C('98c0a0');a[m&(f==2)]=C('a8c0a0')
LS=[C(c) for c in('f8f0d8','e8d8b8','d0bc98','b09c80')]
for o in(0,256):                                           # a white cliff on either side
    for x0,x1,top in((-26,40,34),(214,282,30)):
        e=np.minimum(X-o-x0,x1-(X-o));t=top+np.where(e<14,(14-e)*.55,0)+1.4*np.sin(X*.31);m=(e>0)&(Y>t)&(Y<62);v=((X*5//7+Y//7)%4);a[m]=LS[1];a[m&(v==0)]=LS[2];a[m&((Y-t.astype(int))%8==7)]=LS[2];a[m&(Y<t+4)]=C('b8c060');a[m&(Y<t+1.6)]=C('d8d078');a[m&(X-o>x1-9)]=LS[3]
def turb(cx,by,h,r,ph):
    for o in(0,256):
        a[by-h:by,cx+o-1:cx+o+1]=C('e8e8f0');a[by-h:by,cx+o+1]=C('a8b0c8')
        for k in range(3):
            t=ph+k*2*np.pi/3
            for i in np.arange(1,r,.5):
                x=int(cx+o+np.cos(t)*i);y=int(by-h+np.sin(t)*i)
                if 0<=y<HH and 0<=x<WW:a[y,x]=C('f8f8f8') if i<r-3 else C('e06050')
turb(66,56,34,14,.5);turb(176,54,28,12,1.3);turb(20,34,24,11,2.2)
G=[C(c) for c in('d8d078','b8c060','a0b050','889840')];hh=58+2*np.sin(per(X)*2)+np.sin(per(X)*6);m=Y>hh;a[m]=G[1];q=np.random.RandomState(5)
pt=np.zeros((16,32),int)
for _ in range(16):x,y=q.randint(0,30),q.randint(0,16);pt[y,x:x+2+y//8]=2 if q.rand()<.65 else 1
for _ in range(4):x,y=q.randint(0,32),q.randint(1,16);pt[y,x]=3;pt[y-1,x]=4
pp=np.tile(pt,(HH//16+1,WW//32))[:HH];mm=m&(Y>62)
for k,c in((1,G[0]),(2,G[2]),(3,C('a068b8')),(4,C('d098e0'))):a[mm&(pp==k)]=c
a[(Y>hh)&(Y<hh+1.4)]=G[0]
for cx,cy,rx,ry in((176,67,66,13),(60,106,74,15)):
    for o in(-WW,0,WW):
        d=np.hypot((X-cx-o)/rx,(Y-cy)/ry)+.015*np.sin(X*.37);a[d<1]=C('e0d0a8');a[(d<1)&(d>.93)]=C('c0a880');a[(d<.9)&((X*3+Y*7)%23==0)]=C('d0b890');a[(d<.9)&((X*5+Y*11)%41==0)]=C('f0e8d0')
arenas.save(a,'highlands',extra={});Image.fromarray(env.rd('highlands')[:112,:240]).resize((960,448),0).save('/tmp/fr/c.png')
