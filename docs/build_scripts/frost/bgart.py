"""battle background: snow, far mountains, laden pines"""
import sys,os;sys.path[:0]=['/home/claude/w/bg','/home/claude/w'];os.environ['MODE']='north'
exec(open('/home/claude/w/frost/pics.py').read().split("if __name__")[0]);PN,PW=PINE,PINW
import numpy as np
from PIL import Image
import arenas,env
C_=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
w_,h_=512,112;a=np.zeros((h_,w_,3),np.uint8);Y,X=np.mgrid[0:h_,0:w_];per=lambda x:x*2*np.pi/256
SK=[C_(c) for c in('90b0d8','a0c0e0','b0d0e8','c8e0f0','d8e8f8')]
for y in range(60):a[y]=np.where(((X[y]+y)%2)[:,None],SK[min(4,int(y/11+.4))],SK[min(4,int(y/11))])
def ridge(base,amp,seed,c0,c1,c2):
    q=np.random.RandomState(seed);pk=sorted(q.randint(0,256,6));t=np.full(256,99.)
    for p in pk:
        hgt=amp*(.6+.5*q.rand());d=np.abs((np.arange(256)-p+128)%256-128);t=np.minimum(t,base-hgt+d*.62)
    t=np.r_[t,t]+np.where(X[0]%4<2,0,1)
    m=(Y>t)&(Y<62);a[m]=c0;sd=(np.r_[np.gradient(t)]>0)
    a[m&sd[None,:].repeat(h_,0)]=c1;a[m&(Y<t+6+2*np.sin(X*.8))]=c2
ridge(50,34,3,C_('a8b8d8'),C_('90a4c8'),C_('f0f8f8'));ridge(56,22,8,C_('8898c0'),C_('7084b0'),C_('e0f0f8'))
G=[C_(c) for c in('f8f8f8','e8f0f8','d0e0f0','b0c8e0')];hh=55+1.6*np.sin(per(X)*2)+np.sin(per(X)*5);m=Y>hh;a[m]=G[1];a[(Y>hh)&(Y<hh+1.6)]=G[0]
for k,x,by in((PN,20,63),(PW,58,60),(PN,120,61),(PW,206,62),(PN,236,64)):
    for o in(-256,0,256,512):
        A,M=k;h,w=M.shape
        for j in range(h):
            for i in range(w):
                yy_,xx_=by-h+j,x+o-w//2+i
                if M[j,i] and 0<=yy_<h_ and 0<=xx_<w_:a[yy_,xx_]=A[j,i]
q=np.random.RandomState(5);pt=np.zeros((16,32),int)
for _ in range(12):x,y=q.randint(0,28),q.randint(0,16);pt[y,x:x+2+y//6]=2
for _ in range(6):x,y=q.randint(0,30),q.randint(0,16);pt[y,x:x+2]=1
pp=np.tile(pt,(8,16))[:h_];mm=(Y>66)
a[mm&(pp==1)]=G[0];a[mm&(pp==2)]=G[2]
for cx,cy,rx,ry in((176,72,64,11),(62,107,73,15)):
    for o in(-w_,0,w_):
        for k,c in((0,'88a8d0'),(1,'b8e0f0'),(3,'a8d4ec')):a[np.hypot((X-cx-o)/(rx-k*1.8),(Y-cy)/(ry-k*.8))<1]=C_(c)
        a[(np.hypot((X-cx-o)/(rx-9),(Y-cy)/(ry-4))<1)&((X+Y*3)%46<5)]=C_('d0ecf8')
arenas.save(a,'frostline',extra={});Image.fromarray(env.rd('frostline')[:112,:240]).resize((960,448),0).save('/tmp/fr/c.png')
