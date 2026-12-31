"""The mirror world: ankle-deep water that shows the sky, crusts of salt on it, tracks in the salt; and the lost station"""
import sys,os;sys.path[:0]=['/home/claude/w','/home/claude/w/tunnel']
import numpy as np
from PIL import Image
from scipy import ndimage as nd
src=open('/home/claude/w/sky/isl.py').read();MODE=os.environ.get('MODE','plain')
W,H=(40,100) if MODE=='plain' else (46,38);OX=OY=0
i=src.index('V=Map(');j=src.index('class Pic:');k=src.index('P=Pic();')
exec(src[:i].replace('from mapr import *','import numpy as np,os\nfrom PIL import Image'));exec(src[src.index('def trim'):src.index('RV=')]);exec(src[j:k])
P=Pic();yy,xx=np.mgrid[0:H*16,0:W*16]
def blob(cx,cy,rx,ry,sd,am=.12):
    t=np.arctan2((yy-cy)/ry,(xx-cx)/rx);r=np.hypot((xx-cx)/rx,(yy-cy)/ry);q=np.random.RandomState(sd);ph=q.rand(6)*6.28
    return r<1+am*(np.sin(2*t+ph[0])*.5+np.sin(3*t+ph[1])*.6+np.sin(5*t+ph[2])*.35+np.sin(8*t+ph[3])*.18)
# ---- salt: six-sided plates with a white seam, 64x64 that fits itself
def salt():
    q=np.random.RandomState(5);n=64;pts=[]
    for r in range(4):
        for c in range(4):pts.append((c*16+(r%2)*8+q.randint(-3,4),r*16+q.randint(-3,4)))
    Y,X=np.mgrid[0:n,0:n];D=[]
    for x,y in pts:dx=(X-x+n/2)%n-n/2;dy=(Y-y+n/2)%n-n/2;D.append(np.hypot(dx,dy))
    D=np.array(D);o=np.sort(D,0);i=D.argmin(0);seam=np.zeros((n,n),bool)
    for a,b in((0,1),(1,0)):seam|=i!=np.roll(i,(-a,-b),(0,1))
    z=np.zeros((n,n,3),np.uint8);z[:]=C('e0d8f0');z[np.roll(seam,(1,1),(0,1))]=C('d0c0e8');z[seam]=C('f8f8f8')
    for _ in range(26):y,x=q.randint(0,n,2);z[y,x]=C('f8f8f8')
    return z
SALT=np.tile(salt(),(H//4+1,W//4+1,1))[:H*16,:W*16]
CR=np.zeros((H*16,W*16),bool)
def crust(m):
    global CR;CR|=m
def finish_crust():
    m=nd.binary_opening(CR,iterations=2);P.g[m]=SALT[m];P.ga|=m
    up=m&~np.roll(m,1,0);e=m&~nd.binary_erosion(m,iterations=2);P.g[e]=C('f8f8f8')
    for d,h in((1,'c0a8e0'),(2,'c0a8e0'),(3,'9080c8')):                    # its thickness, and its shadow in the water
        s=np.roll(m,d,0)&~m&~P.ga;s[:d]=0;P.g[s]=C(h);P.ga|=s
    return m
# ---- tracks
INK,INK2=C('a890d0'),C('8870b8')
def boot(x,y,d,left):
    """one print, 5 long, going up/right/left"""
    b=np.array([[0,1,1,0],[1,1,1,1],[1,1,1,1],[0,1,1,1],[0,0,0,0],[0,1,1,0],[0,1,1,0]]);b=b if not left else b[:,::-1]
    if d=='E':b=np.rot90(b,-1)
    if d=='W':b=np.rot90(b,1)
    if d=='S':b=b[::-1]
    h,w=b.shape
    for j in range(h):
        for i in range(w):
            if b[j,i] and CR[y+j,x+i]:P.g[y+j,x+i]=INK2
def paw(x,y):
    for i,j in((1,0),(1,1),(4,0),(4,1),(-1,2),(6,2),(1,3),(2,3),(3,3),(4,3),(1,4),(2,4),(3,4),(4,4),(2,5),(3,5)):
        if CR[y+j,x+i]:P.g[y+j,x+i]=INK2 if j<3 else INK
def claw(x,y,d):
    b=np.array([[1,0,0,1,0,0,1],[1,1,0,1,0,1,1],[0,1,1,1,1,1,0],[0,0,1,1,1,0,0],[0,0,0,1,0,0,0],[0,0,0,1,0,0,0]]);b=np.rot90(b,{'N':0,'E':-1,'W':1,'S':2}[d])
    for j in range(b.shape[0]):
        for i in range(b.shape[1]):
            if b[j,i] and CR[y+j,x+i]:P.g[y+j,x+i]=INK2
V_=dict(N=(0,-1),S=(0,1),E=(1,0),W=(-1,0))
def trail(kind,x,y,d,n):
    """from a cell on, n steps of 8 pixels"""
    dx,dy=V_[d];px,py=-dy,dx;x,y=int(x*16+8),int(y*16+8)
    for i in range(n if kind=='F' or kind=='W' else n):
        s=1 if i%2 else -1;cx,cy=x+dx*8*i,y+dy*8*i
        if kind=='F':                                    # one person, and a dog beside
            boot(int(cx+px*s*4-2),int(cy+py*s*4-3),d,s<0)
            if i%2==0:paw(int(cx+px*14-3),int(cy+py*14-3))
        elif kind=='G':                                  # many boots, all in step
            for o in(-13,-4,5,14):
                if i%2==0:boot(int(cx+px*o-2),int(cy+py*o-3),d,o in(-13,5))
        else:
            if i%2==0:claw(int(cx+px*(4 if i%4 else -4)-3),int(cy+py*(4 if i%4 else -4)-3),d)
def tin(cx,by):
    a=np.zeros((11,10,3),np.uint8);m=np.zeros((11,10),bool)
    m[1:11,1:9]=1;m[0,2:8]=1;m[10,1]=m[10,8]=0
    a[:]=C('b8b0c8');a[2:4]=C('f8f8f8');a[4:9]=C('e05048');a[4:9,2:4]=C('f89080');a[6,3:7]=C('f8e8d0');a[9:]=C('8878a8');a[0]=C('584878');a[1,2:8]=C('403058');a[:,8]=C('584878');a[1:,1]=np.where((a[1:,1]==C('b8b0c8')).all(-1)[:,None],C('d8d0e8'),a[1:,1])
    P.put((a,m),cx,by,solid=0)
ROOMS=[(7,8,33,26),(7,40,33,58),(7,72,33,90)]              # x0,y0,x1,y1 of the ground you can walk before you have gone too far
BEH_FOOT=None
if MODE=='plain':
    def room(k,out,go):
        x0,y0,x1,y1=ROOMS[k];cx,cy=20*16,(y0+9)*16;c=lambda x,y,rx,ry,s,am=.12:crust(blob(x*16,y*16,rx*16,ry*16,s,am))
        c(20,y0+9.5,6.2,4.6,1);c(20,y0+16.4,3.4,2.6,2)
        for d,(x,y,rx,ry) in dict(E=(28.8,y0+9.2,2.6,1.7),W=(11.2,y0+9.4,2.6,1.7),N=(20.2,y0+1.8,2.3,1.8)).items():c(x,y,rx,ry,ord(d)%9)
        for i,(x,y,rx,ry,s) in enumerate(((11,y0+2.6,1.8,1.1,11),(29.4,y0+3,1.5,1,12),(30,y0+15,2,1.2,13),(10.6,y0+15.4,1.6,1.1,14))):
            if i!=(3,1,0)[k]:c(x,y,rx,ry,s)
    for k in range(3):room(k,None,None)
    finish_crust()
    def signs(k,E=None,N=None,W=None):
        y0=ROOMS[k][1]
        for d,t in(('E',E),('N',N),('W',W)):
            if not t:continue
            if d=='E':trail(t,20.5,y0+9,'E',10);trail(t,26.4,y0+9,'E',10)
            if d=='W':trail(t,19.5,y0+9,'W',11);trail(t,13.6,y0+9,'W',10)
            if d=='N':trail(t,20,y0+8,'N',9);trail(t,20,y0+3,'N',6)
    # the arrival is at the bottom of the lowest room; the way leads up the sheet
    signs(2,E='F',N='G',W='W');signs(1,N='F',E='W',W='G');signs(0,W='F',N='W',E='G')
    trail('F',20,ROOMS[1][1]+17,'N',9);trail('F',20,ROOMS[0][1]+17,'N',9)
    tin(22.6*16,(ROOMS[2][1]+8)*16);tin(17.3*16,(ROOMS[1][1]+7)*16);tin(22.6*16,(ROOMS[0][1]+12)*16)
    TENT=B(311,1418,343,1470);P.g[(np.abs(xx-26.5*16)<16)&(yy>=(ROOMS[0][1]+8)*16-4)&(yy<(ROOMS[0][1]+8)*16+4)&CR]=C('c0a8e0');P.put(TENT,26.5*16,(ROOMS[0][1]+8)*16,over=20,foot=26)
else:exec(open('/home/claude/w/mirror/station.py').read())
P.land[:]=1
if __name__=='__main__':
    g=np.zeros((H*16,W*16,3),np.uint8);t=np.linspace(0,1,H*16)[:,None,None];g[:]=(np.array((240,170,190))*(1-t)+np.array((110,100,200))*t).astype(np.uint8);g[P.ga]=P.g[P.ga];g[P.oa]=P.o[P.oa];Image.fromarray(g).save('/tmp/fr/mir_%s.png'%MODE)
