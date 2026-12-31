"""battle background: the room from the dream"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w']
import numpy as np
from PIL import Image
import arenas,env
C=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
B=[C(c) for c in('080c20','101840','182860','203c88','2858b0','3890e0','48d0f8','b8f8ff')];V=[C(c) for c in('382070','6838c0','a870f0')]
WW,HH=512,112;a=np.zeros((HH,WW,3),np.uint8);Y,X=np.mgrid[0:HH,0:WW];x=X%256;d=np.abs(x-119.5);a[:]=B[1]
a[(x%32==0)&(Y<62)]=B[0];a[(x%32==1)&(Y<62)]=B[2]
for y,w in((1,86),(7,74)):a[(Y>=y)&(Y<y+3)&(d<w)]=B[6];a[(Y==y+1)&(d<w-2)]=B[7]
def rr(w,y0,y1,c,k):
    m=(d<w)&(Y>=y0)&(Y<y1);m&=~((w-d)+np.minimum(Y-y0,y1-1-Y)<k);a[m]=c
rr(74,13,60,B[0],7);rr(72,14,59,B[3],7);rr(70,16,57,V[1],6);rr(67,18,55,B[0],5);rr(66,19,54,B[5],5)
q=np.random.RandomState(4).randint(0,3,(40,48));st=np.array([B[3],B[4],B[4]])[q[Y%40,(x//1)%48]];m=(d<64)&(Y>=21)&(Y<52);a[m]=st[m]
# his shadow on the screen
u=x-119.5;h=((np.abs(u)<9)&(Y>=23)&(Y<31))|(np.hypot(u/17,(Y-31.5)/2.6)<1)|((np.abs(u)<7.5)&(Y>=31)&(Y<41))|(np.hypot(u/30,(Y-54)/14)<1);a[h&m]=B[1];a[m&(np.abs(Y-35.5)<1)&(np.abs(np.abs(u)-3.8)<2)]=B[7]
for cx in(18,221):                                         # tanks of light
    t=np.abs(x-cx);b=(t<17)&(Y>=12)&(Y<62);a[b]=B[4];a[b&(x<cx-7)]=B[5];a[b&(x>cx+9)]=B[3];s=(x+Y*.6)%22;a[b&(s<3)]=B[6];a[b&(s>=3)&(s<4)]=B[7];a[b&(t>14.6)]=B[6]
    for y0,y1 in((9,14),(58,64)):k=(t<20)&(Y>=y0)&(Y<y1);a[k]=B[2];a[k&(Y==y0)]=B[4];a[k&(Y==y1-1)]=B[0];a[k&(Y==y0+2)]=B[6]
a[(Y>=60)&(Y<62)&(d<80)]=B[2];a[Y==62]=B[6];a[Y==63]=B[0]
F=Y>=64;a[F]=B[1]
for y in(66,70,76,84,94,107):a[Y==y]=B[2]
z=(x-119.5)/(1+(Y-60)*.045);a[F&(np.abs((z+240)%24)<.55)&(np.abs(z)<50)]=B[2]

for cx,cy,rx,ry in((176,73,62,11),(62,108,72,15)):
    for o in(-WW,0,WW):
        for k,c in((0,B[0]),(1,B[6]),(3,B[3]),(8,B[2])):a[np.hypot((X-cx-o)/(rx-k*1.8),(Y-cy)/(ry-k*.8))<1]=c
        e=np.hypot((X-cx-o)/(rx-5),(Y-cy)/(ry-2.4))<1;a[e&((X+Y*2)%28<2)]=B[4]
arenas.save(a,'still_control',extra={});Image.fromarray(env.rd('still_control')[:112,:240]).resize((960,448),0).save('/tmp/fr/a.png')
