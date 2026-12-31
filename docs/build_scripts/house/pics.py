"""Windward Highlands and Aerie Town: a high ridge, and a valley far below that moves slower than you do"""
import sys,os;sys.path[:0]=['/home/claude/w','/home/claude/w/tunnel']
import numpy as np
from PIL import Image
from scipy import ndimage as nd
src=open('/home/claude/w/sky/isl.py').read();MODE=os.environ.get('MODE','route')
W,H=dict(house=(33,50),control=(17,26))[MODE];OX=OY=0
i=src.index('V=Map(');j=src.index('class Pic:');k=src.index('P=Pic();')
exec(src[:i].replace('from mapr import *','import numpy as np,os\nfrom PIL import Image'));exec(src[src.index('def trim'):src.index('RV=')]);exec(src[j:k])
P=Pic();P.q=np.zeros_like(P.g);P.qa=np.zeros_like(P.ga);yy,xx=np.mgrid[0:H*16,0:W*16];HH,WW=H*16,W*16
sh=lambda x0,y0,x1,y1,k:B(x0,y0+k*1607/3,x1,y1+k*1607/3)
# ---- ground
GR=[C(c) for c in('98988c','7c8078','686c68','40464a')]
def period(n,fn):Y,X=np.mgrid[0:n,0:n];return fn(Y,X)
def grass(cr=None):
    q=np.random.RandomState(5);n=16;z=np.zeros((n,n),int)+1                  # ash
    for i in range(6):x,y=q.randint(0,n),q.randint(0,n);z[y,x]=0;z[y,(x+1)%n]=0
    for i in range(4):x,y=q.randint(0,n),q.randint(0,n);z[y,x]=2
    if cr is not None:                                     # a crack, inside one piece
        q=np.random.RandomState(cr);x,y=q.randint(1,5),q.randint(3,12)
        for k in range(q.randint(8,11)):z[y,x]=2;z[min(15,y+1),x]=0 if k%3 else z[min(15,y+1),x];x+=1;y=min(14,max(1,y+q.randint(-1,2)))
    return np.array(GR)[z]
GT=np.tile(grass(),(H+1,W+1,1))[:HH,:WW]
def path():                                                # old stone slabs
    z=np.zeros((16,16),int);z[:,:]=0
    for y,x0,x1 in((7,0,16),(15,0,16)):z[y,x0:x1]=1
    z[0:8,5]=1;z[0:8,13]=1;z[8:16,1]=1;z[8:16,9]=1;z[0,:]=np.where(z[0]==1,1,2);z[8,:]=np.where(z[8]==1,1,2);z[4,9]=1;z[11,5:7]=2;z[12,13]=1
    return np.array([C('585c6c'),C('444858'),C('70748a')])[z]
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
LS=[C(c) for c in('b0a898','6c6c78','50505e','3a3a48','282834','181822')]    # limestone, in layers
_q=np.random.RandomState(8);nz=lambda sg:(lambda v:(v-v.min())/(v.max()-v.min()))(np.tile(nd.gaussian_filter1d(_q.rand(64),sg,mode='wrap'),2))
_nx=nz(1.0);_nb=nz(5);_nd=nz(9);_b2=np.gradient(np.r_[_nb,_nb,_nb])[128:256];_b2=_b2/np.abs(_b2).max()      # big ribs: lit from the left
def rock(y,x,dep,deep,slope=0):
    """one spot of a cliff: dep = pixels under the edge"""
    k=x%64;lay=(dep+int(3*_nb[k]*2))%14;v=1.55+_b2[k]*1.25+(_nx[k]-.5)*.9+(.95 if slope<-.25 else -.35 if slope>.25 else 0)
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
    """basalt: six-sided columns, broken at different heights; repeats every 64 px"""
    k=x%64;c=k//8;u=k%8;h=(c*5)%7;v=1 if u in(1,2) else 2 if u in(3,4) else 3 if u in(5,6) else 4
    if u==0:v=5
    if (y+h*5)%32 in(0,1) and u:v=max(1,v-1) if (y+h*5)%32==0 else 4
    if deep and row>1:v+=1
    if not deep:v+=(0,0,0,0,0,1,1,1,1,2,2,2)[min(11,row)]
    return LS[int(min(5,v))]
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
    m=Q(m)&P.ga&~CLIFF;ROAD[:]|=m;P.g[m]=PT[m];e=m&~nd.binary_erosion(m,iterations=1);P.g[e]=C('343844');o=nd.binary_dilation(m,iterations=1)&~m&P.ga&~CLIFF;P.g[o]=GR[3]
def steps(x,y,w,h):
    """stairs in a cliff, cells"""
    X0,Y0,X1,Y1=int(x*16),int(y*16),int((x+w)*16),int((y+h)*16)
    for Y in range(Y0,Y1):
        k=(Y-Y0)%8;P.g[Y,X0:X1]=LS[0] if k<2 else LS[1] if k<5 else LS[2] if k<7 else LS[4]
    P.g[Y0:Y1,[X0,X0+1,X1-2,X1-1]]=LS[4];P.g[Y0:Y1,[X0+2,X1-3]]=LS[1];P.ga[Y0:Y1,X0:X1]=1;CLIFF[Y0:Y1,X0:X1]=0;STAIR.append((x,y,w,h))
STAIR=[]
# ---- things
def raw(x0,y0,x1,y1,t=200):q=_b[y0:y1,x0:x1];return q[...,:3]//8*8,q[...,3]>t
def trim2(k):
    a,m=k;y,x=np.nonzero(m);r=(slice(y.min(),y.max()+1),slice(x.min(),x.max()+1));return a[r].copy(),m[r].copy()
def over_(k,o,dx=0,dy=0):                                  # snow on top of a thing
    a,m=k[0].copy(),k[1].copy();h,w=o[1].shape
    for y in range(h):
        for x in range(w):
            Y,X=y+dy,x+dx
            if o[1][y,x] and 0<=Y<m.shape[0] and 0<=X<m.shape[1]:a[Y,X]=o[0][y,x];m[Y,X]=1
    return a,m
FERN=raw(272,335,288,351)
def heath(m,sd):                                           # frosty ferns: here the wild ones hide
    for y in range(H):
        for x in range(W):
            r=(slice(y*16,y*16+16),slice(x*16,x*16+16))
            if m[r].mean()>.55 and P.ga[r].all() and not CLIFF[r].any() and not ROAD[r].any() and not EDGE[r].any() and (GT[r]==P.g[r]).all():
                P.q[r][FERN[1]]=FERN[0][FERN[1]];P.qa[r]|=FERN[1];HEATH[y,x]=1
HEATH=np.zeros((H,W),bool)
def shadow(cx,by,w,h=5):m=(np.abs(xx-cx)<w/2)&(np.abs(yy-by+1)<h)&(np.hypot((xx-cx)/(w/2),(yy-by+1)/h)<1)&P.ga;P.q[m]=C('4c5254');P.qa|=m
def put(k,cx,by,over=0,foot=None,solid=1,sw=None):
    w=k[1].shape[1];by=int(by)//8*8;cx=int(cx-w/2)//8*8+w/2
    if sw!=0:shadow(cx,by,sw or w*.95)
    g,ga=P.g,P.ga;P.g,P.ga=P.q,P.qa;P.put(k,cx,by,over=over,foot=foot,solid=solid);P.g,P.ga=g,ga
def even(k,frm=0):                                         # right half = left half turned over: costs half the tiles
    a,m=k;h,w=m.shape;n=(w+15)//16*16;A=np.zeros((h,n,3),np.uint8);M=np.zeros((h,n),bool);o=(n-w)//2;A[:,o:o+w]=a;M[:,o:o+w]=m;A[frm:,n//2:]=A[frm:,:n//2][:,::-1];M[frm:,n//2:]=M[frm:,:n//2][:,::-1];return A,M
S_=[trim2(raw(352,656,384,688)),trim2(raw(384,656,416,688)),trim2(raw(352,590,368,608)),trim2(raw(352,608,368,624))]
_p=lambda k:raw(16+64*k,60,80+64*k,136)
PINE=trim2(_p(3));PINW=trim2(_p(2));PINE2=trim2(_p(1))#                                 # the cloud-crowned tree of the tile sheet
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
exec(open('/home/claude/w/house/%s.py'%MODE).read())
# ---- what can be walked on
CRUSH=(CLIFF.reshape(H,16,W,16).mean((1,3))>.12)
EC=EDGE.reshape(H,16,W,16).any((1,3))
if __name__=='__main__':
    g=np.zeros((HH,WW,3),np.uint8);g[:]=(120,168,192);g[P.ga]=P.g[P.ga];g[P.qa]=P.q[P.qa];g[P.oa]=P.o[P.oa];Image.fromarray(g).save('/tmp/fr/wi_%s.png'%MODE)
