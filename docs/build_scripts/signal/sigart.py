"""Signal Platform: an old radar station on stilts, out in the fog south of Tidehaven"""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/coast','/home/claude/w/clean']
import os,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
_c=os.getcwd();os.chdir('/home/claude/w/coast')
from art import ART
os.chdir(_c)
import mapr
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
W,H=44,46
K=C('202830')                                            # outline
class Pic:
    def __init__(s,w,h):s.i=Image.new('RGBA',(w,h),(0,0,0,0));s.d=ImageDraw.Draw(s.i)
    def r(s,x0,y0,x1,y1,c):s.d.rectangle((x0,y0,x1,y1),fill=C(c) if isinstance(c,str) else c)
    def l(s,x0,y0,x1,y1,c):s.d.line((x0,y0,x1,y1),fill=C(c) if isinstance(c,str) else c)
    def p(s,x,y,c):s.d.point((x,y),fill=C(c) if isinstance(c,str) else c)
    def pg(s,P,c):s.d.polygon(P,fill=C(c) if isinstance(c,str) else c)
    def e(s,x0,y0,x1,y1,c):s.d.ellipse((x0,y0,x1,y1),fill=C(c) if isinstance(c,str) else c)
    def paste(s,o,x,y):s.i.alpha_composite(o.i if isinstance(o,Pic) else o,(x,y))
def few(a,m,n):                                          # an old picture in n colours
    from scipy.cluster.vq import kmeans2
    v=a[m].astype(float);u,c=np.unique(v,axis=0,return_counts=True);np.random.seed(3);ce,_=kmeans2(np.repeat(u,np.minimum(c,60),0),n,minit='++',seed=3,iter=40);ce=(np.round(ce/8).clip(0,31)*8).astype(np.uint8);o=a.copy();o[m]=ce[((v[:,None]-ce[None].astype(float))**2).sum(2).argmin(1)];return o
_a,_m=ART['crates'];_m=_m.copy();_m[:27,:27]=0;_m[:,:15]=0;_m[48:,:44]=0;_m[40:,:28]=0;_a,_m=_a[3:60,15:66],_m[3:60,15:66];ART['crates']=(few(_a,_m,13),_m)
_a,_m=ART['palm'];_a=_a[:,:52].copy();_m=_m[:,:52].copy();_a[:,26:]=_a[:,:26][:,::-1];_m[:,26:]=_m[:,:26][:,::-1];_y=np.arange(_a.shape[0])[:,None]>_a.shape[0]*.6;_z=_y&_m&(_a[...,2].astype(int)>_a[...,0]+8);_a[_z]=C('b09058');ART['palm']=(few(_a,_m,11),_m)
def fromart(k):a,m=ART[k];return Image.fromarray(np.dstack([a//8*8,(m*255).astype(np.uint8)]).astype(np.uint8),'RGBA')
MASK=None
DK=(13,22,30,31)                                         # deck, cells x0,y0,x1,y1
def deck():
    x0,y0,x1,y1=DK;w=(x1-x0+1)*16;h=(y1-y0+1)*16;s=Pic(w,h+34);R=np.random.RandomState(5)
    # legs and the shade below, then the steel face, then the plates
    for x in list(range(11,w-8,48)):
        s.r(x,h+6,x+9,h+28,K);s.r(x+1,h+6,x+8,h+27,'586870');s.r(x+2,h+6,x+3,h+27,'889ca0');s.r(x+7,h+6,x+8,h+27,'404c58')
        s.r(x+1,h+18,x+8,h+27,'3c5c58');s.r(x+2,h+18,x+3,h+27,'5c8478')
        s.e(x-4,h+25,x+13,h+32,'a0d8f0');s.e(x-2,h+25,x+11,h+30,'f0f8f8');s.r(x+1,h+22,x+8,h+28,'3c5c58');s.r(x+2,h+22,x+3,h+28,'5c8478')
        if x+48<w-8:s.l(x+9,h+10,x+48,h+22,K);s.l(x+9,h+11,x+48,h+23,'586870');s.l(x+9,h+22,x+48,h+10,K);s.l(x+9,h+23,x+48,h+11,'404c58')
    s.r(0,h-2,w-1,h+9,K);s.r(1,h-1,w-2,h+8,'586870');s.r(1,h-1,w-2,h,'889ca0');s.r(1,h+6,w-2,h+8,'404c58')
    for x in range(6,w,16):s.p(x,h+3,'a8b8b8');s.p(x,h+4,'404c58')
    for x in range(w//2-60,w//2+60,1):pass
    s.r(0,0,w-1,h-2,K);s.r(1,1,w-2,h-3,'889ca0')
    for cy in range(h//16):
        for cx in range(w//16):
            X,Y=cx*16,cy*16;b='7c9098' if (cx+cy*3)%5 or cy in(0,h//16-1) or cx in(0,w//16-1) else '889ca0';s.r(X,Y,X+15,Y+15,b)
            s.l(X,Y,X+15,Y,'a8b8b8');s.l(X,Y,X,Y+15,'a8b8b8');s.l(X+15,Y,X+15,Y+15,'586870');s.l(X,Y+15,X+15,Y+15,'586870')
            for q in((2,2),(13,2),(2,13),(13,13)):s.p(X+q[0],Y+q[1],'586870')
            k=R.rand();plain=cy in(0,h//16-1) or cx in(0,w//16-1)
            if plain:continue
            if k<.2:                                     # grating
                for j in range(4,12,2):s.l(X+4,Y+j,X+11,Y+j,'586870')
            elif k<.38:                                  # rust, two kinds of it
                R2=np.random.RandomState(1+(k<.29))
                for _ in range(9):a_,b_=R2.randint(3,12),R2.randint(3,12);s.r(X+a_,Y+b_,X+a_+1,Y+b_,('a86c48','885038')[R2.randint(2)])
    s.l(0,0,w-1,0,K);s.l(0,0,0,h,K);s.l(w-1,0,w-1,h,K);return s
GATE=(17,18)                                             # where the floating dock meets the deck
def hazard(s,x0,x1,y):
    for x in range(x0,x1):
        for j in range(5):s.p(x,y+j,'e8b838' if (x+j)//4%2 else '303840')
def rail(s,x0,x1,y,front=True):
    for q in((0,K),(1,'d8e0e0'),(2,'98a8a8'),(3,K),(6,K),(7,'98a8a8'),(8,K)):s.l(x0,y+q[0],x1,y+q[0],q[1])
    x=x0
    while x<=x1-3:s.r(x,y-1,x+3,y+13,K);s.r(x+1,y,x+2,y+12,'d8e0e0');s.l(x+2,y,x+2,y+12,'98a8a8');x+=16
    s.r(x1-3,y-1,x1,y+13,K);s.r(x1-2,y,x1-1,y+12,'d8e0e0');s.l(x1-1,y,x1-1,y+12,'98a8a8')
def railside(s,x,y0,y1):
    s.r(x,y0,x+4,y1,K);s.r(x+1,y0+1,x+2,y1-1,'d8e0e0');s.r(x+3,y0+1,x+3,y1-1,'98a8a8')
    for y in range(y0,y1-8,16):s.r(x,y,x+4,y+3,K);s.r(x+1,y+1,x+3,y+2,'f0f8f8')
def dish(f,on):
    """the big antenna, 64x56, eight turns"""
    s=Pic(64,56);t=f/8*2*np.pi;c=np.cos(t);cx=32
    # yoke
    s.pg([(24,54),(40,54),(36,34),(28,34)],K);s.pg([(26,53),(38,53),(35,35),(29,35)],'889ca0');s.pg([(33,53),(38,53),(35,35),(33,35)],'586870')
    wx=max(5,int(round(27*abs(c)+3)));front=c>=0;y0,y1=3,43;tilt=int(round(np.sin(t)*4))
    X=cx+tilt
    s.e(X-wx-1,y0,X+wx+1,y1,K)
    if front:
        s.e(X-wx,y0+1,X+wx,y1-1,'d8e0e0');s.e(X-int(wx*.86),y0+4,X+int(wx*.9),y1-2,'a8b8b8');s.e(X-int(wx*.62),y0+10,X+int(wx*.74),y1-5,'889ca0');s.e(X-int(wx*.3),y0+17,X+int(wx*.45),y1-10,'7c9098')
        for k in(-.55,0,.55):s.l(X+int(wx*k*1.25),y0+int(4+abs(k)*9),X+int(wx*k*.4),y0+20,'7c9098')
        s.e(X-wx+2,y0+6,X-wx+2+max(2,wx//4),y0+18,'f0f8f8') if wx>9 else 0
        for q in(-1,1):s.l(X+int(q*wx*.7),y0+30,X+tilt,y0+19,K)
        s.l(X,y0+6,X+tilt,y0+19,K);s.r(X+tilt-3,y0+17,X+tilt+3,y0+23,K);s.r(X+tilt-2,y0+18,X+tilt+2,y0+22,'c84038' if not on else '48d8f0');s.p(X+tilt-1,y0+19,'f0f8f8')
    else:
        s.e(X-wx,y0+1,X+wx,y1-1,'889ca0');s.e(X-int(wx*.9),y0+2,X+int(wx*.6),y1-8,'a8b8b8');
        for k in(-.6,-.2,.2,.6):s.l(X+int(wx*k),y0+int(3+abs(k)*10),X+int(wx*k*.8),y1-int(3+abs(k)*10),'586870')
        s.l(X-int(wx*.9),y0+20,X+int(wx*.9),y0+20,'586870');s.r(X-4,y0+15,X+4,y0+27,K);s.r(X-3,y0+16,X+3,y0+26,'586870');s.r(X-3,y0+16,X-1,y0+26,'889ca0')
    return s
def tower():                                             # what the antenna stands on: 80x96, the dish goes on top
    s=Pic(80,104)
    # lattice mast
    for a,b in((22,12),(57,67)):s.l(a+6 if a<40 else a-6,0,b+6 if a<40 else b-6,56,K)
    s.pg([(27,0),(52,0),(60,58),(19,58)],K);s.pg([(29,1),(50,1),(57,57),(22,57)],'404c58')
    for j in range(4):
        y=2+j*14;a=28-j*2;b=51+j*2;s.l(a,y,b+2,y+13,'98a8a8');s.l(b,y,a-2,y+13,'98a8a8');s.r(a-1,y+12,b+1,y+14,K);s.l(a,y+13,b,y+13,'d8e0e0')
    s.l(28,0,20,57,'d8e0e0');s.l(29,0,21,57,'98a8a8');s.l(51,0,58,57,'98a8a8')
    # house below
    s.r(4,52,75,101,K);s.r(5,53,74,66,'a8b8b8');s.r(5,53,74,55,'d8e0e0');s.r(5,64,74,66,'889ca0');s.r(5,67,74,68,K);s.r(5,69,74,99,'c8a878');s.r(5,69,74,72,'a08058')
    for y in range(76,100,6):s.l(5,y,74,y,'b09068')
    s.r(5,94,74,99,'886848');s.r(5,96,74,96,'a08058')
    s.r(31,75,48,99,K);s.r(32,76,47,99,'586870');s.r(33,77,46,98,'889ca0');s.r(33,77,34,98,'d8e0e0');s.r(36,80,43,87,K);s.r(37,81,42,86,'304860');s.r(44,90,45,91,'e8b838')
    for x in(10,54):s.r(x,77,x+15,89,K);s.r(x+1,78,x+14,88,'304860');s.r(x+2,79,x+6,82,'5888a8');s.r(x+7,78,x+7,88,K);s.r(x-1,90,x+16,91,'d8e0e0')
    s.r(8,56,20,62,K);s.r(9,57,19,61,'586870');[s.l(9,y,19,y,'404c58') for y in(58,60)]
    s.r(60,57,66,62,'c84038');s.r(61,58,65,61,'f0f8f8');s.r(62,59,64,60,'c84038');return s
def hut():                                               # control cabin with the console in front, 64x64
    s=Pic(64,60);s.r(0,8,63,57,K);s.r(1,9,62,24,'4c8478');s.r(1,9,62,11,'78b0a0');s.r(1,22,62,24,'346458')
    for x in range(8,62,8):s.l(x,12,x,21,'346458');s.l(x+1,12,x+1,21,'78b0a0')
    s.r(1,25,62,26,K);s.r(1,27,62,55,'d8d0b0');s.r(1,27,62,30,'b0a888');s.r(1,51,62,55,'988c70')
    s.r(5,31,40,45,K);s.r(6,32,39,44,'304860')
    for x in(6,18,30):s.pg([(x+1,43),(x+7,33),(x+9,33),(x+3,43)],'5888a8')
    s.r(17,32,17,44,K);s.r(29,32,29,44,K);s.r(46,31,58,55,K);s.r(47,32,57,55,'346458');s.r(48,33,49,54,'78b0a0');s.r(55,43,56,44,'e8b838')
    s.r(10,0,11,9,K);s.r(6,2,15,3,K);s.r(44,3,56,10,K);s.r(45,4,55,9,'889ca0');s.r(45,4,55,5,'d8e0e0');return s
def console(on):
    s=Pic(32,26);s.r(1,8,30,25,K);s.pg([(2,9),(29,9),(27,2),(4,2)],K);s.pg([(4,9),(27,9),(26,3),(5,3)],'48d8f0' if on else '304860')
    if on:[s.p(6+i,int(6+2*np.sin(i*.9)),'f0f8f8') for i in range(20)]
    else:s.l(6,6,12,6,'5888a8')
    s.r(2,10,29,24,'889ca0');s.r(2,10,29,11,'d8e0e0');s.r(2,21,29,24,'586870')
    for i,x in enumerate(range(5,27,4)):s.r(x,14,x+1,15,('48d8f0','e8b838','c84038')[i%3] if on else ('586870','c84038')[i==2])
    s.r(5,18,14,19,K);s.r(18,18,26,19,K);return s
def genset():                                            # generator and two tanks, 64x40
    s=Pic(64,42);s.r(0,8,37,39,K);s.r(1,9,36,38,'c8983c');s.r(1,9,36,11,'f0c868');s.r(1,34,36,38,'906828')
    s.r(4,14,18,30,K);[s.l(5,y,17,y,'586870' if y%4 else 'a8b8b8') for y in range(15,30,2)];s.r(22,14,33,22,K);s.r(23,15,32,21,'304860');s.p(25,17,'5888a8');s.r(23,26,25,28,'c84038');s.r(29,26,31,28,'586870')
    s.r(8,2,13,9,K);s.r(9,3,12,8,'586870')
    for x in(41,52):s.r(x,4,x+11,40,K);s.r(x+1,5,x+10,39,'a84c40');s.r(x+2,5,x+3,39,'d87860');s.r(x+9,5,x+10,39,'783028');s.r(x+1,14,x+10,15,'783028');s.r(x+1,28,x+10,29,'783028');s.e(x+2,2,x+9,6,'783028')
    return s
def buoy(on):                                            # 16x32
    s=Pic(16,32);s.e(0,25,15,31,'a0d8f0');s.e(1,25,14,30,'f0f8f8');s.pg([(2,27),(13,27),(11,17),(4,17)],K);s.pg([(3,26),(12,26),(10,18),(5,18)],'c84038');s.r(4,21,11,23,'f0f8f8');s.l(9,18,11,26,'883028')
    s.r(5,9,10,17,K);s.r(6,10,6,16,'98a8a8');s.r(9,10,9,16,'98a8a8');s.r(4,2,11,9,K);s.r(5,3,10,8,'48d8f0' if on else '304860');s.r(5,3,6,5,'f0f8f8' if on else '5888a8');s.r(6,0,9,2,K)
    if on:
        for q in((2,5),(13,5),(1,1),(14,1)):s.p(*q,'48d8f0')
        s.l(1,5,2,5,'98f0f8');s.l(13,5,14,5,'98f0f8')
    return s
def wreck():                                             # a fishing boat that did not make it, 80x56
    s=Pic(80,58);s.e(1,38,78,55,'a0d8f0');s.e(4,38,75,53,'f0f8f8')
    P=[(6,30),(60,14),(74,10),(66,38),(56,47),(16,47)];s.pg(P,K);s.pg([(8,31),(60,16),(71,13),(64,37),(55,45),(17,45)],'7c6048');s.pg([(8,31),(60,16),(71,13),(69,18),(12,36)],'a88868')
    s.l(14,38,66,26,'584030');s.l(16,42,63,33,'584030');s.pg([(28,36),(38,33),(36,42),(29,43)],K);s.pg([(30,38),(36,35),(35,41),(30,42)],'283848')
    s.pg([(30,8),(50,2),(56,16),(36,22)],K);s.pg([(32,10),(49,4),(54,15),(37,20)],'c0c0b0');s.pg([(36,11),(42,9),(44,14),(38,16)],'304860');s.pg([(45,8),(49,7),(51,12),(47,13)],'304860')
    s.l(20,2,27,28,K);s.l(21,2,28,28,'a88868');s.l(21,3,14,14,K)
    for x in range(4,76,7):s.r(x,46+(x%3),x+3,47+(x%3),'f0f8f8')
    return s
def dock():                                              # floating dock, 32x35
    s=Pic(32,35);s.r(0,0,31,34,K);s.r(1,0,30,30,'b88850')
    for y in range(0,30,6):s.l(1,y,30,y,'684020');s.l(1,y+1,30,y+1,'d8b078')
    s.r(1,29,30,30,'583418');s.r(3,31,9,34,'c84038');s.r(22,31,28,34,'c84038');s.r(5,31,7,34,'f0f8f8');s.r(24,31,26,34,'f0f8f8');return s
def drum(c,l,d):                                         # 16x22
    s=Pic(16,22);s.r(1,4,14,20,K);s.r(2,5,13,19,c);s.r(3,5,4,19,l);s.r(12,5,13,19,d);s.r(2,10,13,10,d);s.r(2,15,13,15,d);s.e(1,0,14,7,K);s.e(2,1,13,6,l);s.e(4,2,11,5,c);return s
def coil():
    s=Pic(16,14)
    for k,c in enumerate((K,'b88850','684020','d8b078','684020','b88850')):s.e(1+k,1+k,14-k,12-k,c)
    s.e(6,5,9,8,'7c9098');return s
def driftwood():
    s=Pic(32,16);s.pg([(1,10),(26,3),(30,6),(5,14)],K);s.pg([(3,10),(26,4),(28,6),(5,13)],'a08058');s.l(4,10,26,4,'c8a878');s.l(16,7,20,1,K);s.l(17,7,21,1,'a08058');return s
def stone():                                             # an old anchor stone, half in the water, 32x40
    s=Pic(32,42);s.e(0,30,31,41,'a0d8f0');s.e(2,30,29,39,'f0f8f8');P=[(6,36),(4,14),(9,4),(20,2),(27,9),(27,36)];s.pg(P,K);s.pg([(8,35),(6,15),(10,6),(19,4),(25,10),(25,35)],'78808c');s.pg([(8,35),(6,15),(10,6),(13,5),(11,16),(13,35)],'a0a8b0');s.pg([(21,35),(21,8),(25,10),(25,35)],'585c70')
    s.e(10,12,21,23,'484c60');s.e(12,14,19,21,'78808c');s.r(15,16,16,18,'9878d8');s.p(15,16,'d0b8f8')
    for q in((9,28),(17,29),(22,27)):s.r(q[0],q[1],q[0]+3,q[1]+1,'4c8478')
    return s
SM=mapr.Map('LAYOUT_TIDEHAVEN');SEA=np.asarray(SM.metat(97))//8*8;SANDP=np.asarray(SM.metat(17))//8*8
def island(rows,x0,y0):                                  # sand from sixteen edge pieces, so both islands share them
    h,w=len(rows),len(rows[0]);v=np.zeros((h+1,w+1),bool)
    for y in range(h):
        for x in range(w):
            if rows[y][x]=='#':v[y:y+2,x:x+2]=1
    out=np.zeros((H*16,W*16),bool);yy,xx=np.mgrid[:16,:16]+.5
    for y in range(-1,h+1):
        for x in range(-1,w+1):
            g=lambda a,b:bool(0<=a<=h and 0<=b<=w and v[a,b]);c=[g(y,x),g(y,x+1),g(y+1,x),g(y+1,x+1)]
            if not any(c):continue
            f=np.zeros((16,16))                          # smooth blend between the corners
            for q,(cy,cx) in zip(c,((0,0),(0,16),(16,0),(16,16))):f+=q*(1-abs(yy-cy)/16)*(1-abs(xx-cx)/16)
            wob=.045*(np.sin(xx/16*2*np.pi)+np.sin(yy/16*2*np.pi))
            out[(y0+y)*16:(y0+y)*16+16,(x0+x)*16:(x0+x)*16+16]=f+wob>.42
    return out
def scene(on=False,turn=0):
    """returns ground (H*16,W*16,4) and what goes over the player"""
    G=Image.new('RGBA',(W*16,H*16),(0,0,0,0));T=G.copy();M=G.copy()
    I=island(['..###.','.#####','######','.####.'],33,15)|island(['.##.','####','.##.'],4,35);d1=nd.distance_transform_edt(~I);d2=nd.distance_transform_edt(I);g=np.zeros((H*16,W*16,4),np.uint8)
    tile=lambda p:np.tile(p,(H,W,1));yy,xx=np.mgrid[:H*16,:W*16]
    def put(m,c):g[m,:3]=c;g[m,3]=255
    put((d1>0)&(d1<4.5)&((xx+yy)%2==0),C('78c0e0'));put((d1>0)&(d1<=3),C('a0d8f0'));put((d1>0)&(d1<=1.6),C('f0f8f8'));g[I,:3]=tile(SANDP)[I];g[I,3]=255;put(I&(d2<=1.2),C('c8a868'));put(I&(d2>1.2)&(d2<=2.4)&((xx+yy)%2==0),C('d0b478'))
    G.alpha_composite(Image.fromarray(g,'RGBA'))
    def add(p,x,y,over=0,obj=True):                               # over: rows of pixels that go above people
        i=p.i if isinstance(p,Pic) else p;h=i.height
        if over:T.alpha_composite(i.crop((0,0,i.width,over)),(x,y))
        G.alpha_composite(i.crop((0,over,i.width,h)),(x,y+over))
        if obj:M.alpha_composite(i.crop((0,over,i.width,h)),(x,y+over))
    X,Y=DK[0]*16,DK[1]*16;D=deck();w,h=D.i.width,(DK[3]-DK[1]+1)*16
    gx=(GATE[0]-DK[0])*16
    rail(D,0,w-1,-4 if 0 else 0);railside(D,0,2,h-6);railside(D,w-5,2,h-6);rail(D,0,gx-1,h-14);rail(D,gx+32,w-1,h-14);hazard(D,gx,gx+32,h-7)
    # landing mark in faded paint
    mx,my=7*16+8+32,4*16+24+16
    for a in np.linspace(0,2*np.pi,420):
        for q in(25,26,27):
            x_,y_=int(round(mx+q*np.cos(a))),int(round(my+q*.8*np.sin(a)))
            if (x_*7+y_*3)%11>1:D.p(x_,y_,'e8b838')
    for q in((-9,-10,-6,10),(6,-10,9,10),(-6,-2,6,1)):
        for x_ in range(mx+q[0],mx+q[2]+1):
            for y_ in range(my+q[1],my+q[3]+1):
                if (x_*5+y_*3)%13>1:D.p(x_,y_,'e8b838')
    add(D,X,Y,obj=False);add(dock(),GATE[0]*16,(DK[3]+1)*16-3,obj=False)
    tw=tower();add(tw,22*16+8,19*16-8,over=56)
    if turn is not None:add(dish(turn,on),22*16+16,16*16,over=56)
    add(hut(),14*16+8,22*16+10-10,over=20);add(console(on),19*16,25*16-10 if 0 else 24*16-10,over=0)
    add(genset(),26*16+8,28*16-14,over=6)
    add(fromart('crates'),14*16+2,27*16-9,over=8);add(drum('4c8478','78b0a0','346458'),28*16+8,24*16+10,over=4);add(drum('4c8478','78b0a0','346458'),29*16+8,24*16+10,over=4)
    add(wreck(),5*16,13*16,over=20);add(stone(),33*16,38*16+6,over=22)
    p=fromart('palm');add(p,36*16-2,14*16-2,over=34)
    add(driftwood(),5*16+6,36*16+4)
    for x,y in BUOY:add(buoy(on),x*16,y*16-16,over=16)
    global SOLID;SOLID=(np.array(M),I);return np.array(G),np.array(T)
ROCKS={}                                                 # blocks both maps share: small and big rocks
def small(*l):[ROCKS.__setitem__(p,94) for p in l]
def big(*l):[ROCKS.update({(x,y):112,(x+1,y):113,(x,y+1):120,(x+1,y+1):121}) for x,y in l]
big((3,3),(31,1),(40,4),(7,8),(26,6),(1,13),(41,12),(2,24),(40,27),(7,29),(37,32),(1,41),(25,42),(41,42),(12,43),(15,9),(30,12))
small((9,2),(33,3),(36,1),(39,2),(42,1),(17,4),(12,6),(20,10),(24,13),(34,9),(1,8),(4,20),(9,23),(33,19) if 0 else (41,20),(35,27),(3,33),(10,32),(28,37),(15,37),(38,43),(7,42),(18,43),(32,43),(42,36),(30,36) if 0 else (30,40),(11,12),(0,18),(0,30),(43,24))
BUOY=[(11,18),(33,24),(20,39)]
if __name__=='__main__':
    for on in(0,1):
        G,T=scene(on);a=np.tile(SEA,(H,W,1)).astype(np.uint8)
        for q in(G,T):m=q[...,3]>0;a[m]=q[m][:,:3]
        for (x,y),k in ROCKS.items():a[y*16:y*16+16,x*16:x*16+16]=np.asarray(SM.metat(k))
        i=Image.fromarray(a);i.save(f'/tmp/fr/sig{on}.png')
    i.crop((12*16,15*16,32*16,35*16)).resize((1280,1280),0).save('/tmp/fr/sigz.png')
