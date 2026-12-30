"""Meridian City, 80 x 60: an old stone city on both banks of a river; trams on the boulevard, the astronomical clock on its round square"""
from art import *
from kit import _a,_b
import pickle,os
W,H=80,60;PX,PY=W*16,H*16
yy,xx=np.mgrid[:PY,:PX].astype(float)
def tex(x0,y0,w,h,src='A',f=None):
    q=(_a if src=='A' else _b[...,:3])[y0:y0+h,x0:x0+w].copy();return f(q) if f else q
def q8(a):return (np.clip(np.asarray(a),0,255).astype(int)//8*8).astype(np.uint8)
# ---- ground pictures
def cream():                                              # pale stones laid like a herringbone
    a=np.zeros((16,16,3),np.uint8);a[:]=C('d8c8a8')
    for y in range(16):
        for x in range(16):
            u,v=(x+y)%16,(x-y)%16
            if u in(0,8) and (v//8==0 if u==0 else v//8==1) or v in(0,8) and (u//8==1 if v==0 else u//8==0):a[y,x]=C('b8a488')
            elif u in(1,9) and (v//8==0 if u==1 else v//8==1):a[y,x]=C('e8dcc0')
            elif (u//8+v//8)%2:a[y,x]=C('d0c0a0')
    return a
def cobble():
    a=np.zeros((16,16,3),np.uint8);a[:]=C('a09c98')
    for y in range(16):
        for x in range(16):
            o=(y//4%2)*4;c=((x+o)//8+y//4*3)%3;a[y,x]=C(('a09c98','a8a4a0','989490')[c])
            if y%4==3 or (x+o)%8==7:a[y,x]=C('807c80')
            elif y%4==0:a[y,x]=C('b8b4b0')
    return a
def lawn():
    a=np.zeros((16,16,3),np.uint8);a[:]=C('88b860')
    for x,y in((2,3),(9,1),(13,6),(5,8),(11,11),(1,13),(7,14)):a[y,x]=C('68a050');a[(y+1)%16,x]=C('68a050');a[y,(x+1)%16]=C('a0cc70')
    return a
T=lambda a:np.tile(a,(PY//a.shape[0]+1,PX//a.shape[1]+1,1))[:PY,:PX]
def thick(pts,w):                                         # a road through these points, w tiles wide
    i=Image.new('L',(PX,PY));d=ImageDraw.Draw(i);p=[(x*16,y*16) for x,y in pts];d.line(p,fill=1,width=int(w*16));[d.ellipse((x-w*8,y-w*8,x+w*8,y+w*8),fill=1) for x,y in p];return np.array(i)>0
def box(x0,y0,x1,y1,r=0):
    i=Image.new('L',(PX,PY));ImageDraw.Draw(i).rounded_rectangle((x0*16,y0*16,x1*16-1,y1*16-1),r*16,fill=1);return np.array(i)>0
def octo(cx,cy,rx,ry,c):
    i=Image.new('L',(PX,PY));X0,Y0,X1,Y1=[int(v*16) for v in(cx-rx,cy-ry,cx+rx,cy+ry)];c=int(c*16);ImageDraw.Draw(i).polygon([(X0+c,Y0),(X1-c-1,Y0),(X1-1,Y0+c),(X1-1,Y1-c-1),(X1-c-1,Y1-1),(X0+c,Y1-1),(X0,Y1-c-1),(X0,Y0+c)],fill=1);return np.array(i)>0
def disc(cx,cy,rx,ry):return ((xx-cx*16)/(rx*16))**2+((yy-cy*16)/(ry*16))**2<1
BOUL=box(0,27,80,32)
riv=lambda y:np.interp(np.asarray(y)/16,[0,49,53,60],[45,45,47,47])      # straight pieces and one slope, so the walls repeat
WATER=(xx>=np.round(riv(yy)*16)-48)&(xx<np.round(riv(yy)*16)+48)
PLAZA=box(3,14,25,27,1)|box(0,25.5,80,33.5)|octo(27,45,11,8,4)|box(18,33,22,42)|box(32,33,36,42)|box(0,44,20,48,0)|box(17,44,58,47)|box(0,9,41,12,0)|box(26,9,29,27)|box(29,20,41,27,0)|box(50,18,79,27,1)|box(56,33,60,49)|box(50,44,77,51,1)|box(70,33,74,48)
PLAZA&=~WATER
BRI=[(27,32,24),(44,47,16)]                               # bridges: first row, last row + 1, height of the arches below
G=T(lawn()).copy();cr=T(cream());co=T(cobble())
G[PLAZA]=cr[PLAZA]
PLAZA0=PLAZA;PLAZA=PLAZA|WATER&(yy>=44*16)&(yy<47*16);e=PLAZA&~nd.binary_erosion(PLAZA,iterations=1);e3=PLAZA&~nd.binary_erosion(PLAZA,iterations=4)
G[e3]=C('e8dcc0');G[e3&~nd.binary_erosion(PLAZA,iterations=3)]=C('c8b898');G[(e3&~nd.binary_erosion(PLAZA,iterations=3))&(((xx+yy)//1)%8<1)]=C('b8a488');G[e]=C('807868')
road=BOUL&~WATER;G[BOUL]=co[BOUL]
for y0,cs in((27*16-4,('807868','f0e8d0','d8c8a8','605c60')),(32*16,('605c60','d8c8a8','f0e8d0','807868'))):
    for k_,c in enumerate(cs):G[y0+k_,:]=C(c)
RAILS=(28*16+4,28*16+16,30*16+4,30*16+16)
for y in RAILS:
    G[y-1]=C('807c80');G[y]=C('484850');G[y+1]=C('c8c8d0')
PLAZA=PLAZA0
# a compass laid in the round square, and rings of darker stone
for m_,n_ in((octo(27,45,9,6,3),octo(27,45,8.5,5.5,3-.29)),(octo(27,45.5,5,4,2),octo(27,45.5,4.5,3.5,2-.29))):G[m_&~n_]=C('b8a488')
r=np.hypot(xx+.5-27*16,yy+.5-45.5*16);t=np.arctan2(yy+.5-45.5*16,xx+.5-27*16)
star=(r<50)&(r>5)&(np.abs(((t+np.pi/8)%(np.pi/4))-np.pi/8)<.23*(1-r/50));G[star]=C('b87850');G[star&(np.sin(t*8)>0)]=C('907c68')
# ---- river: walls, parapets
def water(f):
    y,x=np.mgrid[:32,:32]*2*np.pi/32;p=f/8*2*np.pi;v=np.sin(x+1.1*np.sin(y+p))+np.sin(y*2+1.1*np.sin(x-p)+.7)+.7*np.sin(x*2-y+1.3*np.sin(y+p)+2);k=np.digitize(np.abs(v),[.06,.2,1.6]);return np.array([C(c) for c in('a0d8e0','70b0c8','4890b0','4080a0')])[k].astype(np.uint8)
WAT=[water(f) for f in range(8)]
G[WATER]=T(WAT[0])[WATER]
DECK=np.zeros((PY,PX),bool)
for y0,y1,h_ in BRI:DECK|=(yy>=y0*16-4)&(yy<y1*16+4)&(np.abs(xx-riv(yy)*16)<3.8*16)
land=~WATER;STILL=land.copy()
def setg(m,c):G[m]=C(c);STILL[m]=1
near=lambda n:nd.binary_dilation(WATER,iterations=n)&~WATER
P5=near(6)&~DECK;setg(P5,'d8c8a8');setg(near(6)&~near(5)&~DECK,'605048');setg(near(5)&~near(4)&~DECK,'f0e8d0');setg(near(1)&~DECK,'605048');setg(P5&(yy%16<1)&near(4),'907c68')
for k_ in range(1,4):                                      # shade on the water next to the west wall
    pass
for y0,y1,h_ in BRI:
    m=(yy>=y0*16)&(yy<y1*16)&WATER;src=co if y0==27 else cr;G[m]=src[m];STILL|=m
    if y0==27:
        for y in RAILS:G[y-1][WATER[y]]=C('807c80');G[y][WATER[y]]=C('484850');G[y+1][WATER[y]]=C('c8c8d0')
    c0=int(riv(y0*16)*16);x0,x1=c0-64,c0+64
    I=Image.fromarray(G);d=ImageDraw.Draw(I);S_=Image.fromarray(STILL.astype(np.uint8)*255);ds=ImageDraw.Draw(S_)
    for yb,tall in((y0*16-6,0),(y1*16-6,1)):               # balustrades
        d.rectangle((x0,yb,x1-1,yb+9),fill=C('605048'));d.rectangle((x0+1,yb+1,x1-2,yb+3),fill=C('f0e8d0'));d.rectangle((x0+1,yb+4,x1-2,yb+8),fill=C('b8a488'));ds.rectangle((x0,yb,x1-1,yb+9),fill=255)
        for x in range(x0+4,x1-4,8):d.rectangle((x,yb+5,x+2,yb+7),fill=C('605048'))
        for x in(x0,x1-10):d.rectangle((x,yb-5,x+9,yb+10),fill=C('605048'));d.rectangle((x+1,yb-4,x+8,yb-1),fill=C('f0e8d0'));d.rectangle((x+1,yb,x+8,yb+9),fill=C('d8c8a8'));ds.rectangle((x,yb-5,x+9,yb+10),fill=255)
    yb=y1*16+4;xa,xb=int(riv(yb)*16)-48,int(riv(yb)*16)+47   # the arches under it
    d.rectangle((xa,yb,xb,yb+h_),fill=C('907c68'));ds.rectangle((xa,yb,xb,yb+h_),fill=255);d.line((xa,yb,xb,yb),fill=C('605048'));d.line((xa,yb+1,xb,yb+1),fill=C('d8c8a8'))
    n=3 if h_>16 else 2;w_=(xb-xa)/n
    for k_ in range(n):
        a_,b_=xa+k_*w_+4,xa+(k_+1)*w_-4;d.pieslice((a_-2,yb+3,b_+2,yb+3+2*h_),180,360,fill=C('d8c8a8'));d.pieslice((a_,yb+5,b_,yb+5+2*h_-4),180,360,fill=C('284858'))
    G=np.array(I);STILL=np.array(S_)>0
k=Kit('WillowmereFields','WillowmereVillage',());k.map(W,H,[0,0,0,0])
P_G,P_W,P_T,P_H1,P_H2,P_H3,P_H4,P_M,P_S,P_C,P_X,P_K,P_Q=range(13)
RAWW=np.unique(np.concatenate([w.reshape(-1,3) for w in WAT]),axis=0)
# two ground palettes: stone and lawn, stone and river
full=lambda a:(a.reshape(1,-1,3),np.ones((1,a.size//3),bool))
cells=G.reshape(H*2,8,W*2,8,3).swapaxes(1,2);st=STILL.reshape(H*2,8,W*2,8).swapaxes(1,2);grs=(np.abs(cells.astype(int)-np.array(C('88b860'))).sum(-1)<70).any((2,3))
import itertools
uA=[cells[j,i] for j in range(H*2) for i in range(W*2) if grs[j,i] or st[j,i].all()]
COB=[np.array(C(c)) for c in('a09c98','a8a4a0','989490','807c80')]
rd=np.zeros((H*2,W*2),bool)
for j in range(H*2):
    for i in range(W*2):rd[j,i]=sum((np.abs(cells[j,i].astype(int)-c).sum(-1)<4).sum() for c in COB)>8
k.colors(P_G,[full(np.concatenate([cells[j,i] for j in range(H*2) for i in range(W*2) if (grs[j,i] or st[j,i].all()) and not rd[j,i]]))],n=15);k.colors(P_Q,[full(np.concatenate([cells[j,i] for j in range(H*2) for i in range(W*2) if rd[j,i]]))],n=15)
WX=[cells[j,i][st[j,i]] for j in range(H*2) for i in range(W*2) if st[j,i].any() and not st[j,i].all()]
k.colors(P_W,[(np.concatenate(WX)[None],np.ones((1,sum(len(q) for q in WX)),bool))],fix=[tuple(c) for c in RAWW],n=15)
WT=k.reserve(52);WFR=[]
for f in range(8):WFR.append([k.enc(WAT[f][r*8:r*8+8,c*8:c*8+8],np.ones((8,8),bool),P_W) for r in range(4) for c in range(4)])
for n_ in range(16):k.T[WT+n_]=WFR[0][n_]
k.tolc=float(os.environ.get('TG','20'))
for ty in range(H*2):
    for tx in range(W*2):
        q,s_=cells[ty,tx],st[ty,tx]
        if s_.all():p_=P_Q if rd[ty,tx] else P_G;k.L[0,ty,tx]=k.tile(k.enc(q,s_,p_),p_)
        else:
            k.L[0,ty,tx]=(WT+(ty%4)*4+tx%4)|P_W<<12
            if s_.any():k.L[1,ty,tx]=k.tile(k.enc(q,s_,P_W),P_W)
k.tolc=0
wc=(~STILL).reshape(H,16,W,16).any((1,3));k.col[wc]=1
par=(P5).reshape(H,16,W,16).sum((1,3))>90;k.col[par]=1
for y0,y1,h_ in BRI:
    for x in range(W):
        if WATER[y0*16+8,x*16+8] or WATER[(y1-1)*16+8,x*16+8] or DECK[y0*16+8,x*16+8]:k.col[y0:y1,x]=0;k.col[y1:y1+(2 if h_>16 else 1),x]=1;k.col[y0-1,x]=1
print('ground: tiles left',len(k.free))
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='ground':
    Image.fromarray(G).save('/tmp/fr/z.png');sys.exit()
exec(open('/home/claude/w/meridian/build.py').read())
