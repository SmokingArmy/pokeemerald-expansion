"""Willowmere Gym: a glasshouse over a pond. Three taps, three colours; only one garden has water, and its lily pads open."""
import sys;sys.path[:0]=['/home/claude/w']
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
W,H=17,22
PLAT=dict(S=(2,17,14,20),A=(1,11,6,14),B=(10,11,15,14),D=(8,7,15,8),N=(1,7,4,8),E=(4,3,12,4))
rect=lambda x0,y0,x1,y1:{(x,y) for y in range(y0,y1+1) for x in range(x0,x1+1)}
PADS=dict(R=rect(3,15,4,16)|rect(5,7,7,8),Y=rect(7,12,9,13)|rect(10,5,11,6),B=rect(12,15,13,16)|rect(12,9,13,10))
TAPS={(7,17):'R',(1,11):'Y',(15,11):'B',(8,7):'R',(13,7):'Y',(15,7):'B'}
FLOOR=set().union(*[rect(*v) for v in PLAT.values()])
COL=dict(R=('f8b0a0','e84840','982028'),Y=('f8f0a0','f0c030','a87018'),B=('b0d0f8','4880e8','283c98'))
def water(f):
    y,x=np.mgrid[:32,:32]*2*np.pi/32;p=f/8*2*np.pi
    v=np.sin(x+1.2*np.sin(y+p))+np.sin(y*2+1.1*np.sin(x-p)+.7)+.7*np.sin(x*2-y+1.3*np.sin(y*1+p)+2)
    k=np.digitize(np.abs(v),[.05,.18,1.5,2.1]);pal=np.array([C(c) for c in('98e0d8','58b8b8','389098','308088','287078')]);return pal[k].astype(np.uint8)
WAT=[water(f) for f in range(8)]
def pad(d,X,Y,c,open_):
    l,m,k=[C(v) for v in COL[c]]
    if not open_:
        d.ellipse((X+5,Y+9,X+11,Y+13),fill=C('287840'));d.ellipse((X+6,Y+9,X+10,Y+11),fill=C('48a858'));d.ellipse((X+5,Y+2,X+10,Y+10),fill=k);d.ellipse((X+6,Y+3,X+9,Y+9),fill=m);d.line((X+7,Y+3,X+7,Y+6),fill=l);return
    d.ellipse((X,Y+1,X+15,Y+15),fill=C('185830'));d.ellipse((X,Y,X+15,Y+13),fill=C('287840'));d.ellipse((X+1,Y+1,X+14,Y+12),fill=C('48a858'));d.ellipse((X+3,Y+2,X+11,Y+7),fill=C('78d068'))
    for a in((7,6,1,4),(7,6,3,11),(7,6,12,11),(7,6,14,4),(7,6,7,1)):d.line((X+a[0],Y+a[1],X+a[2],Y+a[3]),fill=C('287840'))
    for q in((5,4),(9,4),(5,7),(9,7),(7,3)):d.rectangle((X+q[0]-1,Y+q[1]-1,X+q[0]+1,Y+q[1]+1),fill=m)
    d.rectangle((X+6,Y+4,X+8,Y+6),fill=l);d.point((X+7,Y+5),fill=k)
def scene(state):
    a=np.tile(WAT[0],(H//2+1,W//2+1,1))[:H*16,:W*16].copy();wet=np.ones(a.shape[:2],bool);yy,xx=np.mgrid[:H*16,:W*16]
    def put(m,c):a[m]=c;wet[m]=False
    F=np.zeros_like(wet)
    for x0,y0,x1,y1 in PLAT.values():
        i=Image.new('L',(W*16,H*16));d=ImageDraw.Draw(i);X0,Y0,X1,Y1=x0*16,y0*16,x1*16+15,y1*16+15;c=6;d.polygon([(X0+c,Y0),(X1-c,Y0),(X1,Y0+c),(X1,Y1-c),(X1-c,Y1),(X0+c,Y1),(X0,Y1-c),(X0,Y0+c)],fill=1);F|=np.array(i)>0
    for t,c in((10,'205860'),(9,'205860'),(8,'583820'),(7,'784828'),(6,'986038'),(5,'986038'),(4,'986038'),(3,'b87848'),(2,'b87848'),(1,'d89860')):
        s=np.zeros_like(F);s[t:]=F[:-t];put(s&~F,C(c))
    s=np.zeros_like(F);s[8:]=F[:-8];b=s&~F&(yy%1==0)&(xx%12==0)&(a==C('986038')).all(2);a[b]=C('784828')
    # warm clay tiles laid corner to corner, a rim of moss and little flowers
    u,v=(xx+yy)%16,(xx-yy)%16;base=np.zeros((H*16,W*16,3),np.uint8);base[:]=C('e8c090');base[((xx+yy)//16+(xx-yy)//16)%2==0]=C('d8a878');base[(u==0)|(v==0)]=C('b88058');base[(u==1)&(v>1)|(v==1)&(u>1)]=C('f0d0a8');a[F]=base[F]
    e1=nd.binary_erosion(F,iterations=1);e4=nd.binary_erosion(F,iterations=4);w=np.sin(xx*.7+yy*.5)+np.sin(xx*.31-yy*.9);dist=nd.distance_transform_edt(F)
    moss=F&(dist<4.2+w*.8);a[moss]=C('48a858');a[moss&(dist<2.6+w*.5)]=C('78d068');a[F&~e1]=C('185830');k=moss&~(nd.binary_erosion(moss,border_value=1))&(dist>2.5);a[k]=C('287840')
    r=np.random.RandomState(5).rand(H*16,W*16);dots=e1&(dist<3.2)&(r>.955);a[dots]=C('f8f8f0');wet[F]=False
    I=Image.fromarray(a);d=ImageDraw.Draw(I);M=Image.fromarray((wet*255).astype(np.uint8));dm=ImageDraw.Draw(M)
    # a flower laid in the floor at the entrance and under the leader
    for cx,cy,r_ in((136,304,17),(136,64,14)):
        d.ellipse((cx-r_,cy-r_,cx+r_,cy+r_),fill=C('b88058'));d.ellipse((cx-r_+1,cy-r_+1,cx+r_-1,cy+r_-1),fill=C('f0d0a8'))
        for q in range(6):t=q*np.pi/3+.52;x,y=cx+np.cos(t)*r_*.52,cy+np.sin(t)*r_*.52;e=r_*.3;d.ellipse((x-e,y-e,x+e,y+e),fill=C('e84840') if q%3==0 else C('f0c030') if q%3==1 else C('4880e8'))
        d.ellipse((cx-r_*.26,cy-r_*.26,cx+r_*.26,cy+r_*.26),fill=C('48a858'));d.ellipse((cx-r_*.14,cy-r_*.18,cx+r_*.1,cy+r_*.06),fill=C('78d068'))
    for c,S in PADS.items():
        for x,y in S:
            i=Image.new('L',(W*16,H*16));pad(d,x*16,y*16,c,c==state)
            q=Image.new('RGB',(16,16),(255,0,255));pad(ImageDraw.Draw(q),0,0,c,c==state);z=(np.array(q)!=(255,0,255)).any(2);A=np.array(M);A[y*16:y*16+16,x*16:x*16+16][z]=0;M=Image.fromarray(A)
    dm=ImageDraw.Draw(M)
    for (x,y),c in TAPS.items():
        X,Y=x*16,y*16;l,m,k=[C(v) for v in COL[c]]
        d.ellipse((X+1,Y+10,X+14,Y+15),fill=C('b88058'));d.rectangle((X+5,Y+4,X+10,Y+14),fill=C('583820'));d.rectangle((X+6,Y+5,X+9,Y+13),fill=C('d89860'));d.line((X+6,Y+5,X+6,Y+13),fill=C('f0d0a8'));d.rectangle((X+9,Y+6,X+14,Y+9),fill=C('583820'));d.rectangle((X+9,Y+7,X+13,Y+8),fill=C('d89860'));d.rectangle((X+12,Y+9,X+14,Y+11),fill=C('583820'))
        d.ellipse((X+2,Y-3,X+13,Y+5),fill=k);d.ellipse((X+3,Y-2,X+12,Y+4),fill=m);d.ellipse((X+6,Y,X+9,Y+2),fill=k);d.line((X+4,Y-1,X+7,Y-2),fill=l)
    # big pots: ferns and flowers by the way in and beside the leader
    for X,Y,c in((36,300,'R'),(222,300,'B'),(68,44,'Y'),(190,44,'R')):
        d.ellipse((X-1,Y+16,X+15,Y+22),fill=C('b88058'));d.polygon([(X,Y+9),(X+14,Y+9),(X+12,Y+20),(X+2,Y+20)],fill=C('583820'));d.polygon([(X+1,Y+10),(X+13,Y+10),(X+11,Y+19),(X+3,Y+19)],fill=C('b87848'));d.line((X+1,Y+10,X+13,Y+10),fill=C('d89860'))
        for dx,dy in((-7,3),(-5,-3),(0,-6),(5,-3),(7,3)):d.line((X+7,Y+9,X+7+dx,Y+4+dy),fill=C('287840'),width=3);d.line((X+7,Y+8,X+7+dx,Y+3+dy),fill=C('78d068'))
        l,m,k=[C(v) for v in COL[c]]
        for dx,dy in((2,2),(10,1),(6,-2)):d.rectangle((X+dx,Y+dy,X+dx+3,Y+dy+3),fill=m);d.point((X+dx+1,Y+dy+1),fill=l)
    # back wall: glass, sky and the hedges outside
    under=np.array(I)[48:].copy()
    d.rectangle((0,0,W*16,47),fill=C('287078'));dm.rectangle((0,0,W*16,47),fill=0)
    for y in range(4,36):d.line((0,y,W*16,y),fill=C(('90d0f0','a8dcf4','c0e8f8','d8f4f8')[min(3,(y-4)//8)]))
    r=np.random.RandomState(3)
    for x in range(-4,W*16,9):
        h=r.randint(7,17);g=(C('48a858'),C('287840'))[r.randint(2)];d.ellipse((x-2,36-h,x+13,36+h),fill=g);d.ellipse((x+1,37-h,x+7,42-h),fill=C('78d068'))
        if r.rand()<.6:q=x+r.randint(1,9);c=C(COL['RYB'[r.randint(3)]][1]);d.rectangle((q,40-h,q+2,42-h),fill=c)
    for x in range(2,W*16,16*3):
        for k in range(3):
            for t in range(18):d.point((x+10+k+t//2,26-t),fill=C('f8f8f0'))
    for x in range(0,W*16+1,24):d.rectangle((x-1,0,x+1,36),fill=C('f8f8f0'));d.line((x+2,4,x+2,36),fill=C('88b8b8'))
    for y in(0,17):d.rectangle((0,y,W*16,y+2),fill=C('f8f8f0'));d.line((0,y+3,W*16,y+3),fill=C('88b8b8'))
    d.rectangle((0,36,W*16,46),fill=C('b87848'));d.rectangle((0,36,W*16,37),fill=C('f8f8f0'));d.line((0,38,W*16,38),fill=C('d89860'));d.line((0,42,W*16,42),fill=C('784828'));d.line((0,46,W*16,47),fill=C('583820'))
    for x in range(0,W*16,12):d.line((x,39,x,41),fill=C('784828'));d.line((x+6,43,x+6,45),fill=C('784828'))
    d.rectangle((0,47,W*16,47),fill=C('583820'))
    z=np.array(I);z[48:]=under;I=Image.fromarray(z);d=ImageDraw.Draw(I)
    d.rectangle((112,327,159,335),fill=C('185830'));d.rectangle((114,329,157,335),fill=C('48a858'));d.line((114,329,157,329),fill=C('78d068'))
    return np.array(I),np.array(M)>0
if __name__=='__main__':
    o=np.concatenate([scene(s)[0] for s in(None,'Y')],1);Image.fromarray(o).resize((o.shape[1]*2,o.shape[0]*2),0).save('/tmp/fr/bg.png')
