from lib2 import *
import math,pickle
Hx=lambda s:[int(s[i:i+2],16)//8*8 for i in(0,2,4)]
# slots: 1 line 2 dark 3 mid 4 light 5 shine | 6 void 7 white | 8 9 10 energy dark/mid/bright | 11 12 13 crystal dark/mid/light | 14 15 own
class C:
    def __init__(s,n,m):
        a=ld(n)[0] if isinstance(n,str) else n;s.src=a;s.z=np.zeros((64,64),int)
        for k,v in m.items():s.z[a==k]=v
        miss=set(np.unique(a))-set(m)-{0};assert not miss,(n,miss)
    def px(s,v,*pts):
        for x,y in pts:
            if 0<=x<64 and 0<=y<64:s.z[y,x]=v
    def mask(s,pts):
        k=8;i=Image.new('L',(64*k,64*k));ImageDraw.Draw(i).polygon([((x+.5)*k,(y+.5)*k) for x,y in pts],fill=255);return np.array(i.resize((64,64),Image.BOX))>110
    def shard(s,a,b,w,c=(11,12,13),line=1,back=False,at=.45,edge=None):
        """a facetted splinter from a to b, w wide; light on the left/top facet"""
        ax,ay=a;bx,by=b;L=math.hypot(bx-ax,by-ay);nx,ny=-(by-ay)/L,(bx-ax)/L
        if nx+ny*1.2>0:nx,ny=-nx,-ny                       # n points to the light
        mx,my=ax+(bx-ax)*at,ay+(by-ay)*at;p=(mx+nx*w/2,my+ny*w/2);q=(mx-nx*w/2,my-ny*w/2)
        m=s.mask([a,p,b,q]);l=s.mask([a,p,b,(mx,my)])&m;yy,xx=np.mgrid[:64,:64];t=((xx-ax)*(bx-ax)+(yy-ay)*(by-ay))/L/L
        o=np.zeros((64,64),int);o[m]=c[0];o[l]=c[1];o[l&(t>at)]=c[2]
        if edge:o[m&~nd.binary_erosion(m,nd.generate_binary_structure(2,1))&~l]=edge
        s.lay(o,line,back)
    def lay(s,o,line=1,back=False):
        m=o>0
        if line:o=np.where(~m&nd.binary_dilation(m,nd.generate_binary_structure(2,1)),line,o)
        k=(o>0)&((s.z==0) if back else True);s.z[k]=o[k]
    def cut(s,box,test=None):
        x0,y0,x1,y1=box;s.z[y0:y1+1,x0:x1+1]=0
    def move(s,sel,dx,dy,back=False):
        o=np.where(sel,s.z,0);s.z[sel]=0;t=np.zeros_like(o);yy,xx=np.nonzero(o)
        for y,x in zip(yy,xx):
            if 0<=y+dy<64 and 0<=x+dx<64:t[y+dy,x+dx]=o[y,x]
        k=(t>0)&((s.z==0) if back else True);s.z[k]=t[k]
    def orb(s,x,y,r,c,line=1,back=False):
        yy,xx=np.mgrid[:64,:64];d=np.hypot(xx-x,yy-y);o=np.zeros((64,64),int)
        for k,v in enumerate(c):o[d<=r*(1-k/len(c))+.2]=v
        s.lay(o,line,back)
    def ring(s,x,y,rx,ry,c,gap=(),back=True,only=None,th=1.0,line=0):
        yy,xx=np.mgrid[:64,:64];o=np.zeros((64,64),int)
        for i in range(1440):
            a=i*math.pi/720;g=i/4
            if any(p<=g<=q for p,q in gap):continue
            for t in np.arange(0,th,.5):
                X,Y=round(x+(rx-t)*math.cos(a)),round(y+(ry-t)*math.sin(a))
                if 0<=X<64 and 0<=Y<64:o[Y,X]=c[int(((math.cos(a+2.3)+1)/2)*(len(c)-.01))]
        if only=='front':o[yy<y]=0
        if only=='behind':o[yy>=y]=0
        s.lay(o,line,back)
    def crack(s,pts,v=9,hot=None):
        i=Image.new('L',(64,64));ImageDraw.Draw(i).line(pts,fill=1);m=(np.array(i)>0)&(s.z>0);s.z[m]=v
        if hot:
            for x,y in hot:s.z[y,x]=10
import builtins;R=builtins.__dict__.setdefault('CFR',{})
def save(n,c,p):
    # no loose single pixels, nothing outside, 15 colours
    R[n]=(c.z.copy(),np.array([Hx(k) for k in p]));assert len(p)==15
yy,xx=np.mgrid[:64,:64]
N4=nd.generate_binary_structure(2,1)
def reline(c,box):
    x0,y0,x1,y1=box;m=c.z>0;e=m&~nd.binary_erosion(np.pad(m,1),N4)[1:-1,1:-1]&(xx>=x0)&(xx<=x1)&(yy>=y0)&(yy<=y1);c.z[e]=1
    l,n=nd.label(c.z>0,np.ones((3,3)));s=np.bincount(l.ravel());c.z[(l>0)&(s[l]<7)]=0
def round_(c,cx,cy,rx,ry,sel):
    d=(xx-cx)/rx*.55+(yy-cy)/ry*.8;r=((xx-cx)/rx)**2+((yy-cy)/ry)**2
    c.z[sel&(c.z==4)&(d>.62)]=3;c.z[sel&(c.z==4)&(d<-.38)&(r<1.05)]=5
def eyes(c,L):
    for x,y in L:
        for j,r in enumerate(('.666.','68996','69aa6','69a76','.666.') if 0 else ('.6666','68976','699a6','69aa6','.666.')):
            for i,v in enumerate(r):
                if v!='.':c.z[y+j,x+i]=int(v,16)
def cres(c,x,y,ang,R,th,span,cols=(11,12,13),line=1,back=False,twist=0,hot=None):
    """tapered crescent: (x,y) middle of its outer edge, ang = way it bulges (deg, 0 right, 90 down), R radius, span half-angle; twist leans the tips"""
    k=8;a=math.radians(ang);cx,cy=x-R*math.cos(a),y-R*math.sin(a);O=[];I=[]
    for t in np.linspace(-1,1,41):
        q=a+math.radians(span)*t;w=th*max(0,1-abs(t)**2.2)**.8;r=R+twist*t;O.append((cx+r*math.cos(q),cy+r*math.sin(q)));I.append((cx+(r-w)*math.cos(q),cy+(r-w)*math.sin(q)))
    m=c.mask(O+I[::-1]);d=np.hypot(xx-cx,yy-cy);ph=np.angle(np.exp(1j*(np.arctan2(yy-cy,xx-cx)-a)))/math.radians(span);dep=(R+twist*ph-d)/th
    lit=np.cos(np.arctan2(yy-cy,xx-cx)+2.25);o=np.zeros((64,64),int);o[m]=cols[1];o[m&(dep>.62-.1*lit)]=cols[0];o[m&(dep<.38+.22*lit)&(lit>-.35)]=cols[2]
    if hot:o[m&(dep<.2)&(lit>.75)]=hot
    c.lay(o,line,back)
