"""The place where the jungle ends: islands over a sea of clouds. Builds three pictures: ground (with holes for the sky), what hangs over people, and what blocks"""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/mount']
from mapr import *
from scipy import ndimage as nd
from PIL import ImageDraw
_b=np.array(Image.open('/mnt/user-data/uploads/a034d183-image.png'))
C=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
def B(x0,y0,x1,y1,thr=200,sc=1.4933):
    q=_b[int(y0*sc):int(y1*sc),int(x0*sc):int(x1*sc)];m=q[...,3]>thr;l,n=nd.label(m,np.ones((3,3)));s=np.bincount(l.ravel());s[0]=0;m=m&(s[l]>=12);y,x=np.nonzero(m);s=(slice(y.min(),y.max()+1),slice(x.min(),x.max()+1));return q[s][...,:3]//8*8,m[s]
V=Map('LAYOUT_VERDANT_EXPANSE')
def lay(x0,y0,x1,y1):                                    # things of the first jungle map, without the ground
    o=np.zeros(((y1-y0)*16,(x1-x0)*16,4),np.uint8)
    for y in range(y0,y1):
        for x in range(x0,x1):
            i=int(V.d[y,x]&1023);t=V.P if i<512 else V.S;k=i&511 if i>=512 else i
            for q,v in enumerate(t.meta[k*12:k*12+12]):
                if q<4:continue
                v=int(v);ti=v&1023;p=v>>12;T_=V.P.tiles if ti<512 else V.S.tiles;j=ti&511
                if j>=len(T_):continue
                c=T_[j];c=c[:,::-1] if v&1024 else c;c=c[::-1] if v&2048 else c;pl=np.array((V.P if p<6 else V.S).pals[p],np.uint8)
                yy,xx=(y-y0)*16+(q%4)//2*8,(x-x0)*16+(q%4)%2*8;b=o[yy:yy+8,xx:xx+8];b[c>0,:3]=pl[c[c>0]];b[c>0,3]=255
    return o[...,:3],o[...,3]>0
def trim(a):
    q,m=a;y,x=np.nonzero(m);s=(slice(y.min(),y.max()+1),slice(x.min(),x.max()+1));return q[s],m[s]
RV=np.array(V.render().convert('RGB'))
MODE=os.environ.get('MODE','isl');W,H=(64,60) if MODE=='isl' else (58,35);OX,OY=(0,0) if MODE=='isl' else (7,7)
class Pic:
    def __init__(s):s.g=np.zeros((H*16,W*16,3),np.uint8);s.ga=np.zeros((H*16,W*16),bool);s.o=np.zeros_like(s.g);s.oa=np.zeros_like(s.ga);s.col=np.zeros((H,W),bool);s.land=np.zeros((H*16,W*16),bool)
    def put(s,art,cx,by,over=0,solid=1,foot=None):
        """by: bottom pixel row. over: rows from the top that hang above people"""
        a,m=art;h,w=m.shape;by=int(by)//8*8;x,y=int(cx-w/2)//8*8,by-h;cx=x+w/2
        for j in range(h):
            for (T,A_) in(((s.o,s.oa) if j<over else (s.g,s.ga)),):
                if 0<=y+j<H*16 and x<W*16 and x+w>0:
                    x0,x1=max(0,x),min(W*16,x+w);mm=m[j,x0-x:x1-x];T[y+j,x0:x1][mm]=a[j,x0-x:x1-x][mm];A_[y+j,x0:x1]|=mm
        if solid:
            f=foot or (w*.8);y0=(by-1)//16;y1=int((y+over+10)//16)
            for yy in range(min(y0,y1 if h-over>26 else y0),y0+1):
                for xx in range(int((cx-f/2)//16),int((cx+f/2-1)//16)+1):
                    if 0<=yy<H and 0<=xx<W:s.col[yy,xx]=1
P=Pic();rng=np.random.RandomState(7)
# ---- grass like in the jungle below
gt=RV[8*16:10*16,22*16:24*16]
u=np.zeros((32,32));best=None
for y in range(3,48):
    for x in range(6,36):
        q=RV[y*16:y*16+16,x*16:x*16+16]
        if len(np.unique(q.reshape(-1,3),axis=0))<=4 and q[...,1].mean()>q[...,0].mean()+40:best=(x,y) if best is None else best
print('grass at',best);gx,gy=best;GT=RV[gy*16:gy*16+16,gx*16:gx*16+16];GRASS=np.tile(GT,(H,W,1))
def blob(cx,cy,rx,ry,sd,am=.12):
    yy,xx=np.mgrid[0:H*16,0:W*16];t=np.arctan2((yy-cy)/ry,(xx-cx)/rx);r=np.hypot((xx-cx)/rx,(yy-cy)/ry);q=np.random.RandomState(sd);ph=q.rand(6)*6.28
    return r<1+am*(np.sin(2*t+ph[0])*.5+np.sin(3*t+ph[1])*.6+np.sin(5*t+ph[2])*.35+np.sin(8*t+ph[3])*.18)
ROCK=[C(c) for c in('e0b888','c89868','a87850','845840','604038','402c30')]
_q=np.random.RandomState(3);_n=nd.gaussian_filter1d(_q.rand(32),1.3,mode='wrap');_n=(_n-_n.min())/(_n.max()-_n.min());RT=np.array([[(_n[x]-.5)*2.2+(.8 if (y+int(3*np.sin(x*np.pi/8)))%16 in(0,1) else -.4 if (y+int(3*np.sin(x*np.pi/8)))%16==2 else 0) for x in range(32)] for y in range(32)])
def island(mask,deep,sd,mirror=None):
    """grass on top; brown rock hangs below it and comes to points"""
    q=np.random.RandomState(sd);P.land|=mask;h,w=mask.shape
    xs=np.nonzero(mask.any(0))[0];x0,x1=xs[0],xs[-1]
    n=nd.gaussian_filter1d(q.rand(w),5);n=(n-n.min())/(n.max()-n.min());n2=nd.gaussian_filter1d(q.rand(w),1.6);n2=(n2-n2.min())/(n2.max()-n2.min())
    bot=np.array([np.nonzero(mask[:,x])[0].max() if mask[:,x].any() else -1 for x in range(w)]);D=np.zeros(w,int)
    for x in range(x0,x1+1):
        u=(x-x0+.5)/(x1-x0+1);D[x]=int(8+deep*np.sin(np.pi*u)**.8*(.45+.55*n[x])+6*n2[x])
    if mirror is not None:D[mirror:]=D[:mirror][::-1][:w-mirror] if mirror*2>=w else np.r_[D[:mirror][::-1],np.zeros(w-2*mirror,int)]
    slope=np.gradient(nd.gaussian_filter1d(D.astype(float),2))
    for x in range(x0,x1+1):
        for k in range(D[x]):
            y=bot[x]+1+k
            if y>=h or mask[y,x]:break
            f=min(2,int(3*k/max(1,D[x])));v=1.9+.65*f+(0 if abs(slope[x])<.45 else .9 if slope[x]<0 else .45)
            v+=RT[y%32,x%32]
            if k<3:v=5
            if k>=D[x]-2:v=5
            P.g[y,x]=ROCK[int(np.clip(round(v),0,5))];P.ga[y,x]=1
    P.g[mask]=GRASS[mask];P.ga|=mask
    # lip: a light line and a dark one, blades hanging down
    e=mask&~nd.binary_erosion(mask,iterations=1,border_value=1);e2=mask&~nd.binary_erosion(mask,iterations=3,border_value=1)&~e
    P.g[e2]=C('b8e888');P.g[e]=C('306840')
    for x in range(x0,x1+1):
        if bot[x]<0:continue
        for k in range(1,2+int(3*n2[x])+(x%5==0)*2):
            if bot[x]+k<h:P.g[bot[x]+k,x]=C('489850') if k<3 else C('306840');P.ga[bot[x]+k,x]=1
def path(*segs):
    m=Image.new('L',(W*16,H*16));d=ImageDraw.Draw(m)
    for pts,r in segs:
      d.line(pts,fill=255,width=r*2,joint='curve')
      for x,y in pts:d.ellipse((x-r,y-r,x+r,y+r),fill=255)
    m=nd.gaussian_filter(np.array(m).astype(float),3);n=nd.gaussian_filter(rng.rand(H*16,W*16),4);n=(n-n.mean())/n.std();k=(m+n*14>120)&P.land;k&=~(P.land&~nd.binary_erosion(P.land,iterations=5,border_value=1))
    P.g[k]=C('d8c088');e=k&~nd.binary_erosion(k,iterations=1,border_value=1);e2=k&~nd.binary_erosion(k,iterations=3,border_value=1)&~e;P.g[e]=C('c89868');P.g[e2]=C('d0b078');t=k&nd.binary_erosion(k,iterations=4)&(rng.rand(H*16,W*16)<.012);P.g[t]=C('c0a068')
# ---- the edge of the jungle and the islands
yy,xx=np.mgrid[0:H*16,0:W*16]
def sym(m,c):m=m.copy();n=min(c,m.shape[1]-c);m[:,c:c+n]=m[:,c-n:c][:,::-1];m[:,c+n:]=0;return m
def flip(c):                                             # the right half is the left half, turned over
    for a in(P.g,P.ga,P.land):n=min(c,a.shape[1]-c);a[:,c:c+n]=a[:,c-n:c][:,::-1]
def stamp(rx,ry,dp,sd,places,am):
    global P;S=Pic();keep=P;P=S;cx0,cy0=(20*16,20*16);island(sym(blob(cx0,cy0,rx,ry,sd,am),cx0),dp,sd);flip(cx0);P=keep;y,x=np.nonzero(S.ga);y0,x0=y.min()//8*8,x.min()//8*8;y1,x1=-(-(y.max()+1)//8)*8,-(-(x.max()+1)//8)*8
    for cx,cy,fl in places:
        X,Y=int(cx*16-(x1-x0)/2)//8*8,int(cy*16-(cy0-y0))//8*8;sl=(slice(y0,y1),slice(x0,x1));f=lambda a:a[sl][:,::-1] if fl else a[sl];m=f(S.ga);T=(slice(Y,Y+y1-y0),slice(X,X+x1-x0));P.g[T][m]=f(S.g)[m];P.ga[T]|=m;P.land[T]|=f(S.land)
if MODE=='isl':
    stamp(92,54,40,3,[(11.5,17,0),(52.5,17,1),(11.5,39,1),(52.5,39,0)],.10)

    stamp(30,18,20,10,[(32,8,0),(20.5,52,0),(43.5,52,0),(16.5,28,0),(47.5,28,0),(22,9,0),(42,11,0),(3.5,28,0),(60.5,28,0),(32,56,0)],.08)
    island(sym(blob(520,33.5*16,136,84,12,.09),520),48,6,520);flip(520)
else:
    X_=xx-OX*16;edge=(12.4+OY)*16+14*np.sin(X_/40.8*1.0+1)+8*np.sin(X_/20.4)+70*np.exp(-((X_-22*16)/84.)**2);island(sym(yy<edge,29*16),40,1,29*16);flip(29*16)
# ---- paths
c=16
if MODE=='isl':path(([(32.5*c,38.4*c),(32.5*c,35.5*c)],14))
else:
    z=lambda *q:[((x+OX)*c,(y+OY)*c) for x,y in q]
    path((z((22,-9),(22,8),(22,15.6)),14),(z((12,8.6),(32,8.6)),10),(z((18,6.6),(18,8.6)),8))
exec(open('/home/claude/w/sky/things.py').read())
def show(p,box=None,z=1):
    s=np.zeros((H*16,W*16,3),np.uint8);s[:]=(104,168,224);s[P.ga]=P.g[P.ga];s[P.oa]=P.o[P.oa];i=Image.fromarray(s)
    if box:i=i.crop([v*16 for v in box])
    i.resize((int(i.width*z),int(i.height*z)),0).save(p)
if __name__=='__main__':show('/tmp/fr/sk.png')
