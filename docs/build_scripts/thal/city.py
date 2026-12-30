"""Thalassa, 64 x 60: the sunken city. Sea floor that shimmers, the deep between the quarters, currents across it, domes with air inside"""
from art import *
from kit import _a,_b
import pickle,os
W,H=64,60;PX,PY=W*16,H*16
yy,xx=np.mgrid[:PY,:PX].astype(float);tx,ty=xx/16,yy/16
rs=np.random.RandomState(11)
def noise(s,seed,amp=1):r=np.random.RandomState(seed).rand(PY//s+3,PX//s+3);z=nd.zoom(r,s,order=3)[:PY,:PX];return (z-z.mean())*amp
N1=noise(40,1)+noise(17,2)*.5;N2=noise(14,5)+noise(6,6)*.5
T=lambda a:np.tile(a,(PY//a.shape[0]+1,PX//a.shape[1]+1,1))[:PY,:PX]
def box(x0,y0,x1,y1,r=0):i=Image.new('L',(PX,PY));ImageDraw.Draw(i).rounded_rectangle((x0*16,y0*16,x1*16-1,y1*16-1),r*16,fill=1);return np.array(i)>0
def ell(cx,cy,rx,ry):return ((tx-cx)/rx)**2+((ty-cy)/ry)**2
# ---- the deep: a long trench, a side arm in the east, and all around the city
tr=np.abs(ty-(27.6+1.1*np.sin(tx/7.5)+.5*np.sin(tx/3.1+1)))-(2.15+.35*N1);arm=np.abs(tx-(49.6+.7*np.sin(ty/4.)))-(1.75+.3*N1)
arm[ty<28]=9;edge=np.minimum(np.minimum(tx-2.2,61.8-tx),np.minimum(ty-2.4,57.4-ty))+N1*1.5
DEEP=(tr<0)|(arm<0)|(edge<0)
LANES=[('N',7,24,31),('S',22,24,31),('N',41,24,31),('S',58,24,31),('E',37,47,53),('W',46,47,53)]    # way, first cell, from, to; two cells wide
lane=np.zeros((H,W),'<U1')
for w_,a,b0,b1 in LANES:
    if w_ in'NS':lane[b0:b1,a:a+2]=w_
    else:lane[a:a+2,b0:b1]=w_
def soften(m,wob,sg=5.5,seed=3):                            # cells of 16 pixels with round corners and a rim that repeats every 32 pixels: few different tiles
    c=m.reshape(H,16,W,16).mean((1,3))>.5
    for _ in range(3):                                       # no single teeth
        p=np.pad(c,1,mode='edge');n=p[:-2,1:-1].astype(int)+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:];c=np.where(n>=3,True,np.where(n<=1,False,c))
    r=np.random.RandomState(seed).rand(8,8);z=np.tile(r,(3,3));z=nd.zoom(z,4,order=3)[32:64,32:64];z=np.tile(z-z.mean(),(PY//32+1,PX//32+1))[:PY,:PX]
    return nd.gaussian_filter(np.kron(c,np.ones((16,16))),sg,truncate=2.6,mode='nearest')+z*wob>.5
DEEP=soften(DEEP,.22)
# ---- marble: streets and squares, worn away at the rims
ROAD=box(30,32,34,56)|(ell(32,39.5,6.6,4.6)<1)|box(17,43,47,45.6,.6)|box(18.5,38,21,45)|box(41.6,38,44.4,45)|box(27,17.6,37,23.4,.8)|box(30.5,14,33.5,24)|box(12,19,52,21.6,.6)|(ell(32,52.5,4.6,3)<1)
ROAD&=~nd.binary_dilation(DEEP,iterations=9)
hole=np.zeros((H,W),bool)
for x_,y_ in((28,38),(35,41),(31,34),(24,44),(40,45),(29,52),(34,54),(17,20),(23,19),(29,22),(35,18),(41,21),(47,19),(33,20),(19,41),(44,40)):hole[y_,x_]=1
ROAD&=~np.kron(hole,np.ones((16,16),bool));ROAD=soften(ROAD,.55,4.2,8)
def holes():pass
def marble():
    a=np.zeros((32,32,3),np.uint8);a[:]=C('a8c8d0')
    for y in range(32):
        for x in range(32):
            o=(y//16%2)*8;c=(x+o)%16;r=y%16
            if c==15 or r==15:a[y,x]=C('6890a8')
            elif c==0 or r==0:a[y,x]=C('c8e0e0')
            elif ((x+o)//16+y//16)%2:a[y,x]=C('98bcc8')
    for x,y in((5,4),(6,5),(7,5),(8,6),(20,22),(21,21),(22,21),(26,9),(12,27),(13,26)):a[y,x]=C('80a8b8')
    return a
G=np.zeros((PY,PX,3),np.uint8);STILL=np.zeros((PY,PX),bool);CA=[floor(f) for f in range(8)];G[:]=T(CA[0])
def setg(m,c):G[m]=C(c) if isinstance(c,str) else c[m];STILL[m]=1
setg(ROAD,T(marble()));rim=ROAD&~nd.binary_erosion(ROAD,iterations=1);setg(rim,'5880a0');below=np.roll(ROAD,2,0)&~ROAD&~DEEP;setg(below,'306890')
# the deep and its walls
dist=nd.distance_transform_edt(DEEP);up=np.zeros((PY,PX))                    # up: how far below a rim that lies north
run=np.zeros(PX)
for y in range(PY):run=np.where(DEEP[y],run+1,0);up[y]=run
edge_=np.where(up>0,up,99)
setg(DEEP,'142860');setg(DEEP&(np.tile(nd.zoom(np.tile(np.random.RandomState(4).rand(4,4),(3,3)),8,order=3)[32:64,32:64],(PY//32+1,PX//32+1))[:PY,:PX]>.74),'183070');setg(DEEP&(dist<3),'204080')
wl=DEEP&(edge_<=19)&(ty>3);bands=((3,'78c0d0'),(4,'285878'),(12,'306c90'),(16,'285880'),(19,'204070'));last=0
for b_,c in bands:setg(wl&(edge_>last)&(edge_<=b_),c);last=b_
gr=wl&(edge_>5)&(edge_<18);setg(gr&((xx+2*np.sin(yy/3)).astype(int)%8==0),'204870');setg(gr&((xx+2*np.sin(yy/3)).astype(int)%8==1)&(edge_<11),'4888a8')
rimo=nd.binary_dilation(DEEP,iterations=2)&~DEEP;setg(rimo,'78c0d0');setg(nd.binary_dilation(DEEP,iterations=1)&~DEEP,'285878')
k=Kit('WillowmereFields','WillowmereVillage',());k.map(W,H,[0,0,0,0])
P_G,P_W,P_T,P_D1,P_D2,P_C,P_R,P_X,P_Y,P_Z,P_F=range(11)
cells=lambda a:a.reshape(H*2,8,W*2,8,-1).swapaxes(1,2)
cg=cells(G);cs=cells(STILL[...,None])[...,0];lan=np.kron(lane!='',np.ones((2,2),bool))
RAW=np.unique(np.concatenate([w.reshape(-1,3) for w in CA]),axis=0)
full=np.ones((8,8),bool);al=cs.all((2,3))
k.colors(P_G,[(np.concatenate([cg[j,i] for j in range(H*2) for i in range(W*2) if al[j,i] and not lan[j,i]])[None].reshape(1,-1,3),np.ones((1,int((al&~lan).sum())*64),bool))],fix=[C('142860'),C('183070'),C('204080')],n=15)
WX=np.concatenate([cg[j,i][cs[j,i]] for j in range(H*2) for i in range(W*2) if cs[j,i].any() and not al[j,i]])
k.colors(P_W,[(WX[None],np.ones((1,len(WX)),bool))],fix=[tuple(int(v) for v in c) for c in RAW],n=15)
FLc=[C(c) for c in('183870','3870b8','68b0e0','a0e0f8','28549c','e8f8f8')]
q_=np.zeros((16,3));q_[1:7]=FLc;k.pal[P_F]=q_;k.used[P_F]=6
ANI=16+4+4+12*1;RUN0=k.reserve(16+4+4+12+4)                       # floor 16, current up 4, current right 4, clam 12, weed 4
FR=[]
for f in range(8):
    r=[k.enc(CA[f][a*8:a*8+8,c*8:c*8+8],full,P_W) for a in range(4) for c in range(4)]
    u=flow(f);h_=np.rot90(u,-1)
    r+=[k.enc(u[a*8:a*8+8,c*8:c*8+8],full,P_F) for a in(0,1) for c in(0,1)]+[k.enc(h_[a*8:a*8+8,c*8:c*8+8],full,P_F) for a in(0,1) for c in(0,1)];FR.append(r)
k.tolc=float(os.environ.get('TG','22'))
for y in range(H*2):
    for x in range(W*2):
        if lan[y,x]:
            w_=lane[y//2,x//2];q=(y%2)*2+x%2
            if w_=='N':e=RUN0+16+q
            if w_=='S':e=(RUN0+16+(1-y%2)*2+x%2)|2048
            if w_=='E':e=RUN0+20+q
            if w_=='W':e=(RUN0+20+(y%2)*2+1-x%2)|1024
            k.L[0,y,x]=e|P_F<<12;continue
        if al[y,x]:k.L[0,y,x]=k.tile(k.enc(cg[y,x],cs[y,x],P_G),P_G)
        else:
            k.L[0,y,x]=(RUN0+(y%4)*4+x%4)|P_W<<12
            if cs[y,x].any():k.L[1,y,x]=k.tile(k.enc(cg[y,x],cs[y,x],P_W),P_W)
k.tolc=0
dc=DEEP.reshape(H,16,W,16).mean((1,3));k.col[dc>.30]=1;k.col[lane!='']=0
print('ground: tiles left',len(k.free))
if len(sys.argv)>1:
    g=G.copy()
    for y in range(H):
        for x in range(W):
            if lane[y,x]:u=flow(0);g[y*16:y*16+16,x*16:x*16+16]={'N':u,'S':u[::-1],'E':np.rot90(u,-1),'W':np.rot90(u,1)}[lane[y,x]]
    Image.fromarray(g).save('/tmp/fr/z.png');sys.exit()
exec(open('/home/claude/w/thal/build.py').read())
