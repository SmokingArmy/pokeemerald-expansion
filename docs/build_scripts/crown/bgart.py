"""battle background: terraces above a sea of evening clouds, a pagoda far away"""
import sys,os;sys.path[:0]=['/home/claude/w/bg','/home/claude/w'];os.environ['MODE']='x'
src=open('/home/claude/w/crown/pics.py').read();exec(src[:src.index("exec(open('/home/claude/w/crown/%s.py'%MODE)")])
import numpy as np
from PIL import Image
import arenas,env
C_=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
w_,h_=512,112;a=np.zeros((h_,w_,3),np.uint8);Y,X=np.mgrid[0:h_,0:w_];per=lambda x:x*2*np.pi/256
SK=[C_(c) for c in('a890d0','b8a0d8','ccb0dc','e4c0d8','f4d0cc')]
for y in range(60):a[y]=np.where(((X[y]+y)%2)[:,None],SK[min(4,int(y/11+.4))],SK[min(4,int(y/11))])
def bank(y0,cs,sd,r0):
    for lv in range(3):
        q=np.random.RandomState(sd)
        for k in range(int(256/r0*1.7)):
            cx=q.randint(0,256);r=r0*(.6+.6*q.rand());cy=y0+q.randint(-2,3);dx=(X-cx+128)%256-128
            a[(np.hypot(dx+lv*r*.12,(Y-cy+lv*r*.16)*1.15)<r*(1-lv*.24))&(Y<62)]=C_(cs[lv])
        if lv==0:a[(Y>y0+3)&(Y<62)]=C_(cs[0])
bank(40,('d8b8dc','e8c8dc','f4dcdc'),4,8)
PG=trim2(raw(544,2036,626,2192));A,M=PG
for o in(0,256):                                           # half as big, a long way off
    for j in range(0,A.shape[0],3):
        for i in range(0,A.shape[1],3):
            yy_,xx_=2+j//3,118+o+i//3
            if M[j,i] and 0<=yy_<60:a[yy_,xx_]=(A[j,i]*.55+C_('d8b8dc')*.45).astype(int)//8*8
bank(55,('ecc8d8','f8d8d0','f8f0e0'),9,9)
G=[C_(c) for c in('c0d080','98b860','80a050','688840')];hh=58+1.4*np.sin(per(X)*2)+np.sin(per(X)*5);a[Y>hh]=G[1];a[(Y>hh)&(Y<hh+1.6)]=G[0]
q=np.random.RandomState(5);pt=np.zeros((16,32),int)
for _ in range(14):x,y=q.randint(0,29),q.randint(0,16);pt[y,x:x+2]=2
for _ in range(5):x,y=q.randint(0,31),q.randint(0,16);pt[y,x]=1
pp=np.tile(pt,(8,16))[:h_];mm=Y>66;a[mm&(pp==1)]=G[0];a[mm&(pp==2)]=G[2]
S=[C_(c) for c in('e0e0d0','c8c8b8','a0a090','686858')]
for cx,cy,rx,ry in((176,72,64,11),(62,107,73,15)):
    for o in(-w_,0,w_):
        for k,c in((0,3),(1,0),(3,1)):a[np.hypot((X-cx-o)/(rx-k*1.8),(Y-cy)/(ry-k*.8))<1]=S[c]
        r=np.hypot((X-cx-o)/(rx-5),(Y-cy)/(ry-2.4))<1;a[r&((Y-cy)%4==0)]=S[2];a[r&((X+((Y-cy)//4%2)*8)%16==0)&((Y-cy)%4!=0)]=S[2]
arenas.save(a,'summit',extra={});Image.fromarray(env.rd('summit')[:112,:240]).resize((960,448),0).save('/tmp/fr/c.png')
