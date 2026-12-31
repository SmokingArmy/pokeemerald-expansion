"""Windward Highlands and Aerie Town: a high ridge, and a valley far below that moves slower than you do"""
import sys,os;sys.path[:0]=['/home/claude/w','/home/claude/w/tunnel']
import numpy as np
from PIL import Image
from scipy import ndimage as nd
src=open('/home/claude/w/sky/isl.py').read();MODE=os.environ.get('MODE','route')
W,H=(84,56) if MODE=='route' else (90,48);OX=OY=0
i=src.index('V=Map(');j=src.index('class Pic:');k=src.index('P=Pic();')
exec(src[:i].replace('from mapr import *','import numpy as np,os\nfrom PIL import Image'));exec(src[src.index('def trim'):src.index('RV=')]);exec(src[j:k])
P=Pic();P.q=np.zeros_like(P.g);P.qa=np.zeros_like(P.ga);yy,xx=np.mgrid[0:H*16,0:W*16];HH,WW=H*16,W*16
sh=lambda x0,y0,x1,y1,k:B(x0,y0+k*1607/3,x1,y1+k*1607/3)
# ---- ground
GR=[C(c) for c in('d8d078','b8c060','a0b050','88983f'[:6]+'')] ;GR[3]=C('889840')
def period(n,fn):Y,X=np.mgrid[0:n,0:n];return fn(Y,X)
def grass():
    q=np.random.RandomState(11);n=16;z=np.zeros((n,n),int)+1                  # short blades, all bent by the west wind
    for i in range(6):
        x,y=q.randint(0,n),q.randint(0,n)
        for a,b,c in((0,0,2),(1,-1,2),(2,-2,2),(3,-2,0)):z[(y+b)%n,(x+a)%n]=c
    for i in range(2):x,y=q.randint(0,n),q.randint(0,n);z[y,x]=3
    return np.array(GR)[z]
GT=np.tile(grass(),(H+1,W+1,1))[:HH,:WW]
def path():
    q=np.random.RandomState(6);n=16;z=np.zeros((n,n),int);
    for i in range(4):
        x,y=q.randint(0,n),q.randint(0,n);w=q.randint(2,5);z[y,[(x+k)%n for k in range(w)]]=1
    for i in range(3):x,y=q.randint(0,n),q.randint(0,n);z[y,x]=2;z[(y+1)%n,x]=1
    return np.array([C('e0d0a8'),C('d0b890'),C('f0e8d0')])[z]
PT=np.tile(path(),(H+1,W+1,1))[:HH,:WW]
def blob(cx,cy,rx,ry,sd,am=.1):
    cx,cy,rx,ry=cx*16,cy*16,rx*16,ry*16;t=np.arctan2((yy-cy)/ry,(xx-cx)/rx);r=np.hypot((xx-cx)/rx,(yy-cy)/ry);q=np.random.RandomState(sd);ph=q.rand(6)*6.28
    return r<1+am*(np.sin(2*t+ph[0])*.5+np.sin(3*t+ph[1])*.6+np.sin(5*t+ph[2])*.35+np.sin(8*t+ph[3])*.18)
def curve(L):                                              # corners become bends
    for _ in range(3):
        o=[L[0]]
        for a,b in zip(L,L[1:]):o+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        L=o+[L[-1]]
    return L
def way(L,w=1.5):                                          # a road through points
    m=np.zeros((HH,WW),bool);L=curve(L)
    for (x0,y0),(x1,y1) in zip(L,L[1:]):
        n=int(max(abs(x1-x0),abs(y1-y0))*6)+1;q_=np.random.RandomState(int(x0*7+y0*13)%999)
        for i in range(n+1):
            t=i/n;x,y=(x0+(x1-x0)*t)*16,(y0+(y1-y0)*t)*16;r=w*16+1.6*np.sin(x*.21+y*.17);a,b,c,d=int(max(0,y-r)),int(y+r)+1,int(max(0,x-r)),int(x+r)+1;m[a:b,c:d]|=np.hypot(yy[a:b,c:d]-y,xx[a:b,c:d]-x)<r
    return m
LS=[C(c) for c in('f8f0d8','e8d8b8','d0bc98','b09c80','887868','605450')]    # limestone, in layers
_q=np.random.RandomState(8);nz=lambda sg:(lambda v:(v-v.min())/(v.max()-v.min()))(nd.gaussian_filter1d(_q.rand(128),sg,mode='wrap'))
_nx=nz(1.0);_nb=nz(5);_nd=nz(9);_b2=np.gradient(np.r_[_nb,_nb,_nb])[128:256];_b2=_b2/np.abs(_b2).max()      # big ribs: lit from the left
def rock(y,x,dep,deep,slope=0):
    """one spot of a cliff: dep = pixels under the edge"""
    k=x%128;lay=(dep+int(3*_nb[k]*2))%14;v=1.55+_b2[k]*1.25+(_nx[k]-.5)*.9+(.95 if slope<-.25 else -.35 if slope>.25 else 0)
    if lay==0:v+=1.5
    elif lay in(1,2):v-=.8
    if (k*7+dep//14*37)%43<2 and 2<lay<11:v+=1.5
    if dep<3:v=.2
    if deep:v+=max(0,(dep-deep*.3)/deep*2.6)
    return LS[int(min(5,max(0,v+((x+y)%2)*.35)))]
LAND=np.zeros((HH,WW),bool)
def Q(m):
    """any shape -> made of 8x8 pieces: full, half, or cut at 45 degrees"""
    v=np.zeros((H*2+1,W*2+1),bool);a=nd.uniform_filter(m.astype(float),7,mode='nearest')
    for r in range(H*2+1):
        for c in range(W*2+1):v[r,c]=a[min(HH-1,r*8),min(WW-1,c*8)]>.5
    v&=~((nd.convolve(v.astype(int),np.array([[0,1,0],[1,0,1],[0,1,0]]),mode='nearest'))<2)
    Y,X=np.mgrid[0:8,0:8]+.5;Y/=8;X/=8;o=np.zeros((HH,WW),bool)
    for r in range(H*2):
        for c in range(W*2):
            tl,tr,bl,br=[float(k) for k in(v[r,c],v[r,c+1],v[r+1,c],v[r+1,c+1])];k=tl+tr+bl+br
            if k==0:continue
            if k==4:o[r*8:r*8+8,c*8:c*8+8]=1;continue
            o[r*8:r*8+8,c*8:c*8+8]=(tl*(1-X)+tr*X)*(1-Y)+(bl*(1-X)+br*X)*Y>=.5
    return o
def rock(y,x,row,deep):
    """chalk: repeats every 64x16; row = rows of tiles under the edge"""
    k=x%64;v=1.55+_b2[k]*1.2+(_nx[k]-.5)*.8;l=(y+int(3*_nb[k]))%16
    if l==0:v+=1.5
    elif l in(1,2):v-=.8
    if (k*7+(y//16%2)*0)%43<2 and 3<l<13:v+=1.4
    if deep:v+=(0,0,0,0,0,0,.55,.55,.55,.55,.55,1.1)[min(11,row)]
    return LS[int(min(5,max(0,v+((x+y)%2)*.35)))]
def ground(m,deep=0,fall=None):
    """a piece of land; its lower edge falls away: 'deep' px of rock (towards other land) or down to the valley"""
    global LAND
    m=Q(m);P.g[m]=GT[m];P.ga|=m;n=deep or fall
    low=m&~np.roll(m,-1,0);f=np.zeros_like(m)
    bt={}
    for y,x in zip(*np.nonzero(low)):
        lim=n if deep else int(n*(.62+.36*_nd[x%128])+3*_nx[x%128])
        f[y+1:min(HH,y+1+lim),x]=1
        bt[x]=max(bt.get(x,0),y)
    f&=~m
    if not deep:f&=~LAND
    if not deep:f=Q(f|m)&~m&~LAND
    ys=np.where(low,yy,-1);ed=np.maximum.accumulate(ys,0)
    for y,x in zip(*np.nonzero(f)):
        e=ed[y,x]
        if e<0:e=y
        P.g[y,x]=LS[0] if y-e<=2 else LS[3] if y-e==3 else rock(y,x,y//8-e//8,0 if deep else 1)
    if not deep:
        b=f&~np.roll(f|m,-4,0);f&=~(b&((xx+yy)%2==1))
    P.ga|=f;CLIFF[f]=1;CLIFF[m]=0
    if deep:
        w=nd.binary_dilation(f,iterations=1)&P.ga&~f&~m;P.g[w]=GR[3]
    for d in(0,1):
        u=m&~np.roll(m,-1-d,0);P.g[u]=GR[0]
    LAND|=m
    side=m&~(np.roll(m,1,1)&np.roll(m,-1,1))|(m&~np.roll(m,1,0));P.g[side]=GR[3]
    return m
CLIFF=np.zeros((HH,WW),bool);HIGH=np.zeros((HH,WW),bool)
def raised(m,h=22):
    """higher ground on top of the land; you cannot step over its edge"""
    m=ground(m,deep=h);HIGH[:]|=m;e=m&~nd.binary_erosion(m,iterations=1);global EDGE;EDGE|=e
EDGE=np.zeros((HH,WW),bool);ROAD=np.zeros((HH,WW),bool)
def road(m):
    m=Q(m)&P.ga&~CLIFF;ROAD[:]|=m;P.g[m]=PT[m];e=m&~nd.binary_erosion(m,iterations=1);P.g[e]=C('c0a880');o=nd.binary_dilation(m,iterations=1)&~m&P.ga&~CLIFF;P.g[o]=GR[3]
def steps(x,y,w,h):
    """stairs in a cliff, cells"""
    X0,Y0,X1,Y1=int(x*16),int(y*16),int((x+w)*16),int((y+h)*16)
    for Y in range(Y0,Y1):
        k=(Y-Y0)%8;P.g[Y,X0:X1]=LS[0] if k<2 else LS[1] if k<5 else LS[2] if k<7 else LS[4]
    P.g[Y0:Y1,[X0,X0+1,X1-2,X1-1]]=LS[4];P.g[Y0:Y1,[X0+2,X1-3]]=LS[1];P.ga[Y0:Y1,X0:X1]=1;CLIFF[Y0:Y1,X0:X1]=0;STAIR.append((x,y,w,h))
STAIR=[]
# ---- things
HEA=[sh(944,472,972,489,0),sh(973,472,983,489,0)]
def heath(m,sd):                                           # heather: whole pieces of 16x16, they blend by themselves
    q=np.random.RandomState(9);n=16;z=np.zeros((n,n),int)
    for i in range(22):x,y=q.randint(0,n),q.randint(0,n);z[y,x]=1;z[(y-1)%n,x]=2;z[(y-1)%n,(x+1)%n]=2;z[(y-2)%n,x]=3
    for y in range(H):
        for x in range(W):
            r=(slice(y*16,y*16+16),slice(x*16,x*16+16))
            if m[r].mean()>.55 and P.ga[r].all() and not CLIFF[r].any() and not ROAD[r].any() and not EDGE[r].any() and (GT[r]==P.g[r]).all():
                z_=z[:,::-1] if (x*7+y*5)%3 else z
                for k,c in((1,'586838'),(2,'a068b8'),(3,'d098e0')):P.q[r][z_==k]=C(c);P.qa[r]|=z_==k
                HEATH[y,x]=1
HEATH=np.zeros((H,W),bool)
def shadow(cx,by,w,h=5):m=(np.abs(xx-cx)<w/2)&(np.abs(yy-by+1)<h)&(np.hypot((xx-cx)/(w/2),(yy-by+1)/h)<1)&P.ga;P.q[m]=C('788838');P.qa|=m
def put(k,cx,by,over=0,foot=None,solid=1,sw=None):
    w=k[1].shape[1];by=int(by)//8*8;cx=int(cx-w/2)//8*8+w/2
    if sw!=0:shadow(cx,by,sw or w*.95)
    g,ga=P.g,P.ga;P.g,P.ga=P.q,P.qa;P.put(k,cx,by,over=over,foot=foot,solid=solid);P.g,P.ga=g,ga
def even(k,frm=0):                                         # right half = left half turned over: costs half the tiles
    a,m=k;h,w=m.shape;n=(w+15)//16*16;A=np.zeros((h,n,3),np.uint8);M=np.zeros((h,n),bool);o=(n-w)//2;A[:,o:o+w]=a;M[:,o:o+w]=m;A[frm:,n//2:]=A[frm:,:n//2][:,::-1];M[frm:,n//2:]=M[frm:,:n//2][:,::-1];return A,M
S_=[sh(579,420,599,440,0),sh(600.5,420,620,440,0),sh(621,420,642,440,0)]
def pine():                                                # a tree the wind has combed to the east
    a=np.zeros((44,48,3),np.uint8);m=np.zeros((44,48),bool);Y,X=np.mgrid[0:44,0:48];G=[C(c) for c in('b8c868','80a048','587838','385028','283820')]
    for y in range(18,43):
        x=int(12+(42-y)*.34);w=3 if y>30 else 2;m[y,x:x+w]=1;a[y,x:x+w]=C('705038');a[y,x]=C('a07850');a[y,x+w-1]=C('403020')
    for cx,cy,rx,ry in((22,20,13,7),(30,13,14,7),(20,11,9,6),(35,20,10,5)):
        d=np.hypot((X-cx)/rx,(Y-cy-(X-cx)*-.18)/ry)<1;m|=d
        v=((Y-cy+(X-cx)*.18)/ry+1)*1.7+((X*3+Y*5)%7==0)*1;
        for q in range(4):a[d&(v>=q)]=G[q]
    b=m&~nd.binary_erosion(m);b[34:]=0;a[b&(Y>8)]=G[4];return a,m
PINE=pine()
def boulder(i,x,y):put(S_[i],x*16,y*16,foot=16)
def turbine():
    h=84;a=np.zeros((h,28,3),np.uint8);m=np.zeros((h,28),bool);Y,X=np.mgrid[0:h,0:28];w=2+(Y/h)*3.6;d=np.abs(X-13.5);t=(d<w)&(Y>8);m|=t;a[t]=C('e8e8f0');a[t&(X-13.5>w*.25)]=C('b8c0d0');a[t&(X-13.5>w*.7)]=C('8890a8');a[t&(X-13.5<-w*.6)]=C('f8f8f8')
    k=(Y>=5)&(Y<13)&(d<6);m|=k;a[k]=C('e8e8f0');a[k&(Y<7)]=C('f8f8f8');a[k&(Y>=11)]=C('8890a8')
    b=(Y>=h-9)&(d<11);m|=b;a[b]=C('b0a898');a[b&(Y<h-7)]=C('e0d8c8');a[b&(Y>h-3)]=C('706860');dr=(Y>=h-24)&(Y<h-9)&(d<3);a[dr]=C('5870a0');a[dr&(Y<h-22)]=C('404868')
    r=(Y>30)&(Y<35)&t;a[r]=C('e06050');e=m&~nd.binary_erosion(m);a[e]=C('606880');return a,m
TURB=turbine();HUB=[]
def mill(x,y):put(TURB,x*16,y*16,over=56,foot=16,sw=26);cx=int(x*16-14)//8*8+14;HUB.append((cx,int(y*16)//8*8-84+9))
def fence(x0,y,n,gap=()):
    for i in range(n):
        if i in gap:continue
        a=np.zeros((16,16,3),np.uint8);m=np.zeros((16,16),bool)
        for x in(2,11):m[2:16,x:x+3]=1;a[2:16,x:x+3]=C('a87850');a[2:16,x]=C('e0b888');a[14:16,x:x+3]=C('604038')
        for y_ in(5,10):m[y_:y_+2,:]=1;a[y_]=C('e0b888');a[y_+1]=C('a87850')
        P.put((a,m),(x0+i)*16+8,(y+1)*16,solid=0);P.col[y,x0+i]=1
WOOD=[C(c) for c in('e8c890','c89860','a07040','704828','482c18')];ROPE=[C(c) for c in('f0e0b8','b08850','604028')]
BR=np.zeros((H,W),bool)
def bridge(x0,y0,x1,y1):
    """planks on ropes, two cells wide; cells, end not included"""
    flat=(x1-x0)>(y1-y0);X0,Y0,X1,Y1=x0*16,y0*16,x1*16,y1*16;L=(X1-X0) if flat else (Y1-Y0)
    for i in range(L):
        k=i%8;c=WOOD[4] if k==7 else WOOD[0] if k==0 else WOOD[2] if (i//8)%2==1 else WOOD[1]
        if flat:P.g[Y0+3:Y1-1,X0+i]=c;P.g[Y1-1:Y1+2,X0+i]=WOOD[4] if k!=7 else WOOD[3];P.ga[Y0+3:Y1+2,X0+i]=1
        else:P.g[Y0+i,X0+3:X1-3]=c;P.ga[Y0+i,X0+3:X1-3]=1
        s_=1 if 4<=i%16<12 else 0
        if flat:
            for y,o in((Y0-5+s_,0),(Y1-9+s_,1)):
                T,A_=(P.o,P.oa) if o else (P.g,P.ga)
                T[y,X0+i]=ROPE[0];T[y+1,X0+i]=ROPE[1];T[y+2,X0+i]=ROPE[2];A_[y:y+3,X0+i]=1
                if i%16==4:T[y+3:y+9,X0+i]=ROPE[1];A_[y+3:y+9,X0+i]=1
        else:
            for x in(X0,X1-3):P.g[Y0+i,x:x+3]=ROPE;P.ga[Y0+i,x:x+3]=1
    for (x,y) in ([(X0-2,Y0),(X1-3,Y0),(X0-2,Y1-4),(X1-3,Y1-4)] if flat else [(X0-1,Y0+6),(X1-4,Y0+6),(X0-1,Y1),(X1-4,Y1)]):
        if x+5>WW or x<0:continue
        o=flat and y>Y0;T,A_=(P.o,P.oa) if o else (P.g,P.ga);T[y-11:y+3,x:x+5]=WOOD[2];T[y-11:y+3,x]=WOOD[0];T[y-11:y+3,x+4]=WOOD[4];T[y-12:y-10,x:x+5]=WOOD[0];A_[y-12:y+3,x:x+5]=1
    BR[y0:y1,x0:x1]=1;CLIFF[Y0:Y1,X0:X1]=0;EDGE[max(0,Y0-2):Y1+2,X0-20:X1+20]=0
exec(open('/home/claude/w/wind/%s.py'%MODE).read())
# ---- what can be walked on
CRUSH=(CLIFF.reshape(H,16,W,16).mean((1,3))>.12)
EC=EDGE.reshape(H,16,W,16).any((1,3))
if __name__=='__main__':
    g=np.zeros((HH,WW,3),np.uint8);g[:]=(120,168,192);g[P.ga]=P.g[P.ga];g[P.qa]=P.q[P.qa];g[P.oa]=P.o[P.oa];Image.fromarray(g).save('/tmp/fr/wi_%s.png'%MODE)
