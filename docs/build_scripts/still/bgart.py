"""battle background: ash, basalt, a sea that stands still, the great ring far away"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w']
import numpy as np
from PIL import Image
import arenas,env
C=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
WW,HH=512,112;a=np.zeros((HH,WW,3),np.uint8);Y,X=np.mgrid[0:HH,0:WW];xx=X%256;per=lambda x:x*2*np.pi/256
SK=[C(c) for c in('102430','18323e','28505c','6c5850','c08048','f0b060')];ed=(0,14,26,35,41,45)
for i,y0 in enumerate(ed):a[Y>=y0]=SK[i];a[(Y>=y0-3)&(Y<y0)&((X+Y)%2==0)]=SK[i]
sun=np.hypot(xx-196,(Y-49))<13;a[sun&(Y<49)]=C('f8e0a0')
a[Y>=49]=C('18323e')
for k,y0 in enumerate((49,51,54,58)):f=y0+.8*np.sin(per(X)*(9-k)+k);a[(Y>f-.5)&(Y<f+.5)]=C('28505c');a[(np.abs(Y-f)<.6)&(np.abs(xx-196)<18-k*3)]=C('f0b060')
KK=C('14162a')
r=np.hypot(xx-118,Y-27);q=(r<21)&(r>15);a[q]=C('3c4256');a[(r<20)&(r>18.6)]=C('5c6478');a[(r<18)&(r>17)]=C('40e0e0');a[(r<4.5)]=C('a0f8e8');a[(r<2.5)]=C('f8f8f8')
for s in(-1,1):a[(np.abs((xx-118)*s-(8+(52-Y)*.45))<2)&(Y>42)&(Y<52)]=C('3c4256')
rs=np.random.RandomState(6)                                # basalt columns at the edge of the land
hts=[int(6+5*np.sin(k*1.3)+rs.randint(0,4)) for k in range(32)]
for k in range(64):
    h=hts[k%32]*( .55 if 9<k%32<21 else 1.15);x0=k*8
    m=(X>=x0)&(X<x0+8)&(Y>=62-h)&(Y<66);a[m]=C('3a3a48');a[m&(X-x0<2)]=C('6c6c78');a[m&((X-x0>=2)&(X-x0<4))]=C('50505e');a[m&(X-x0==7)]=C('181822');a[m&(Y<62-h+1.5)]=C('b0a898')
G=[C(c) for c in('98988c','7c8078','686c68','40464a')];a[Y>=64]=G[1];a[(Y>=64)&(Y<65)]=G[0]
pt=np.zeros((16,32),int)
for _ in range(9):x,y=rs.randint(0,28),rs.randint(0,16);pt[y,x:x+3]=2
for _ in range(7):x,y=rs.randint(0,31),rs.randint(0,16);pt[y,x]=1
pp=np.tile(pt,(7,16));a[(Y>65)&(pp==1)]=G[0];a[(Y>65)&(pp==2)]=G[2]
S=[C(c) for c in('70748a','585c6c','444858','262a3c')]
for cx,cy,rx,ry in((176,73,62,11),(62,108,72,15)):
    for o in(-WW,0,WW):
        for k,c in((0,3),(1,0),(3,1)):a[np.hypot((X-cx-o)/(rx-k*1.8),(Y-cy)/(ry-k*.8))<1]=S[c]
        q=np.hypot((X-cx-o)/(rx-5),(Y-cy)/(ry-2.4))<1;a[q&((Y-cy)%5==0)]=S[2];a[q&((X+((Y-cy)//5%2)*8)%16==0)]=S[2]
arenas.save(a,'stillworld',extra={});Image.fromarray(env.rd('stillworld')[:112,:240]).resize((960,448),0).save('/tmp/fr/c.png')
