"""Emberline Gym: a casting hall over the lava. Conveyor belts carry you; every lever turns ALL of them around."""
import sys;sys.path[:0]=['/home/claude/w']
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
W,H=19,27
PLAT=dict(N=(4,4,14,6),C=(7,9,11,12),NW=(1,9,5,12),NE=(13,9,17,12),W=(1,16,6,19),E=(12,16,17,19),S=(3,23,15,26))
rect=lambda x0,y0,x1,y1:{(x,y) for y in range(y0,y1+1) for x in range(x0,x1+1)}
# belts: cells, way they run first; a lever turns every one of them
BELT=[((3,20,4,22),'N'),((14,20,15,22),'S'),((2,13,3,15),'N'),((15,13,16,15),'S'),((6,10,6,11),'W'),((12,10,12,11),'W'),((8,7,10,8),'N')]
OPP=dict(N='S',S='N',E='W',W='E')
LEVER=[(7,23),(1,9),(17,9),(4,5)]
FLOOR=set().union(*[rect(*v) for v in PLAT.values()])
BC={c:d for r,d in BELT for c in rect(*r)}
def lava(f):
    y,x=np.mgrid[:32,:32]*2*np.pi/32;p=f/8*2*np.pi
    v=np.sin(x+1.3*np.sin(y+p))+np.sin(y*2+1.2*np.sin(x-p)+.7)+.8*np.sin(x*2-y+1.4*np.sin(y+p)+2)
    k=np.digitize(v,[-1.9,-1.2,.1,1.45,2.15]);return np.array([C(c) for c in('982018','b83018','d04820','e06828','f09030','f8c050')])[k].astype(np.uint8)
def belt(f,d):                                          # 16 x 16, moves two pixels a frame
    a=np.zeros((16,16,3),np.uint8);a[:]=C('383440');y,x=np.mgrid[:16,:16]
    t=y+f*2;a[(t%8==0)]=C('28242c');a[(t%8==1)]=C('504a58')
    v=(t-np.abs(x-7.5).astype(int))%16;m=(v<3)&(np.abs(x-7.5)<6);a[m]=C('f0b030');a[(v==3)&(np.abs(x-7.5)<6)]=C('a86818')
    return {'N':a,'S':a[::-1],'W':a.transpose(1,0,2),'E':a.transpose(1,0,2)[:,::-1]}[d].copy()
FR=[dict(L=lava(f),**{d:belt(f,d) for d in 'NSWE'}) for f in range(8)]
def scene(rev,f=0):
    Y,X=H*16,W*16;a=np.tile(FR[f]['L'],(H//2+1,W//2+1,1))[:Y,:X].copy();K=np.full((Y,X),'L');yy,xx=np.mgrid[:Y,:X]
    def put(m,c):a[m]=c;K[m]='.'
    F=np.zeros((Y,X),bool)
    for x0,y0,x1,y1 in PLAT.values():
        i=Image.new('L',(X,Y));d=ImageDraw.Draw(i);X0,Y0,X1,Y1=x0*16,y0*16,x1*16+15,y1*16+15;c=5;d.polygon([(X0+c,Y0),(X1-c,Y0),(X1,Y0+c),(X1,Y1-c),(X1-c,Y1),(X0+c,Y1),(X0,Y1-c),(X0,Y0+c)],fill=1);F|=np.array(i)>0
    # glow on the lava around the iron, then the iron's thick side
    for t,c in((13,'f8e070'),(12,'401820'),(11,'401820'),(10,'5c4048'),(9,'5c4048'),(8,'403038'),(7,'5c5060'),(6,'5c5060'),(5,'706478'),(4,'706478'),(3,'706478'),(2,'403038'),(1,'403038')):
        s=np.zeros_like(F);s[t:]=F[:-t];put(s&~F,C(c))
    s=np.zeros_like(F);s[6:]=F[:-6];z=s&~F&(xx%16==8);z&=(a==C('706478')).all(2)|(a==C('5c5060')).all(2);a[z]=C('a89cb0')
    # floor plates with rivets
    B=np.zeros((Y,X,3),np.uint8);B[:]=C('9088a0');chk=((xx//16+yy//16)%2==0);B[chk]=C('888098')
    B[(xx%16==0)|(yy%16==0)]=C('686078');B[((xx%16==1)&(yy%16>0))|((yy%16==1)&(xx%16>0))]=C('b0a8c0')
    for p,q in((3,3),(13,3),(3,13),(13,13)):B[(xx%16==p)&(yy%16==q)]=C('585068');B[(xx%16==p-1)&(yy%16==q)]=C('c8c0d0')
    dm=((xx%16>4)&(xx%16<12)&(yy%16>4)&(yy%16<12))&(((xx+yy)%4==0)&((xx//2+yy//2)%2==0));B[dm]=C('a098b0')
    put(F,C('9088a0'));a[F]=B[F]
    e=F&~nd.binary_erosion(F,iterations=1);e3=F&~nd.binary_erosion(F,iterations=4)&~e
    st=((xx+yy)//5)%2==0;a[e3]=np.where(st[...,None],C('f0b030'),C('403038'))[e3].astype(np.uint8);inn=F&~nd.binary_erosion(F,iterations=5)&~nd.binary_erosion(F,iterations=0)&~e&~e3;a[inn]=C('686078');a[e]=C('302028')
    I=Image.fromarray(a);d=ImageDraw.Draw(I);M=K.copy()
    # belts: rails left and right, the running part shows the moving tiles
    def st_(x0,y0,x1,y1,c):d.rectangle((x0,y0,x1,y1),fill=C(c));M[y0:y1+1,x0:x1+1]='.'
    A=np.array(I)
    for (x0,y0,x1,y1),dr in BELT:
        dr=OPP[dr] if rev else dr;q=FR[f][dr];X0,Y0,X1,Y1=x0*16,y0*16,x1*16+15,y1*16+15;v=dr in 'NS'
        # let the belt bite 0 px into the platforms: their stripes stay as the edge
        t=np.tile(q,(y1-y0+1,x1-x0+1,1));A[Y0:Y1+1,X0:X1+1]=t;M[Y0:Y1+1,X0:X1+1]=dr
        if v:
            for xa,cs in((X0,('302028','c8c0d0','8880a0')),(X1-2,('8880a0','585068','302028'))):
                for k,c in enumerate(cs):A[Y0:Y1+1,xa+k]=C(c);M[Y0:Y1+1,xa+k]='.'
        else:
            for ya,cs in((Y0,('302028','c8c0d0','8880a0')),(Y1-2,('8880a0','585068','302028'))):
                for k,c in enumerate(cs):A[ya+k,X0:X1+1]=C(c);M[ya+k,X0:X1+1]='.'
            for k,c in enumerate(('5c5060','706478','706478','5c5060','403038','401820','f8e070')):A[Y1+1+k,X0:X1+1]=C(c);M[Y1+1+k,X0:X1+1]='.'
    I=Image.fromarray(A);d=ImageDraw.Draw(I)
    def mark(b):                                          # everything drawn inside this box is no longer moving
        x0,y0,x1,y1=b;q=np.array(I)[y0:y1+1,x0:x1+1];o=(q!=A[y0:y1+1,x0:x1+1]).any(2);M[y0:y1+1,x0:x1+1][o]='.'
    for x,y in LEVER:                                     # a lever in its box; the lamp tells which way the belts run
        x0,y0=x*16,y*16;d.rectangle((x0+1,y0+6,x0+14,y0+15),fill=C('302028'));d.rectangle((x0+2,y0+7,x0+13,y0+13),fill=C('706478'));d.line((x0+2,y0+7,x0+13,y0+7),fill=C('c8c0d0'));d.rectangle((x0+5,y0+9,x0+10,y0+11),fill=C('302028'))
        c=C('48d0f8') if rev else C('f0b030');k=1 if rev else -1;hx=x0+7+k*4
        d.line((x0+7,y0+10,hx,y0),fill=C('302028'),width=4);d.line((x0+7,y0+10,hx,y0),fill=C('c8c0d0'),width=2);d.ellipse((hx-3,y0-4,hx+3,y0+2),fill=C('302028'));d.ellipse((hx-2,y0-3,hx+2,y0+1),fill=c);d.point((hx-1,y0-2),fill=C('f8f8f0'))
        d.rectangle((x0+3,y0+12,x0+4,y0+12),fill=c);d.rectangle((x0+11,y0+12,x0+12,y0+12),fill=c)
    # the great ladle over the lake pours into the lava
    def ladle(cx,cy):
        d.rectangle((cx-1,cy-34,cx+1,cy-14),fill=C('302028'))
        for q in range(cy-33,cy-14,4):d.rectangle((cx-2,q,cx+2,q+2),fill=C('302028'));d.rectangle((cx-1,q,cx+1,q+1),fill=C('a89cb0'))
        d.line((cx-20,cy-2,cx,cy-15),fill=C('302028'),width=4);d.line((cx+20,cy-2,cx,cy-15),fill=C('302028'),width=4);d.line((cx-20,cy-2,cx,cy-15),fill=C('8880a0'),width=2);d.line((cx+20,cy-2,cx,cy-15),fill=C('585068'),width=2)
        d.polygon([(cx-22,cy),(cx+22,cy),(cx+17,cy+24),(cx+11,cy+29),(cx-11,cy+29),(cx-17,cy+24)],fill=C('302028'))
        d.polygon([(cx-20,cy+2),(cx+20,cy+2),(cx+15,cy+23),(cx+10,cy+27),(cx-10,cy+27),(cx-15,cy+23)],fill=C('5c5060'));d.polygon([(cx-20,cy+2),(cx-9,cy+2),(cx-7,cy+27),(cx-10,cy+27),(cx-15,cy+23)],fill=C('8880a0'));d.polygon([(cx+11,cy+2),(cx+20,cy+2),(cx+15,cy+23),(cx+10,cy+27),(cx+8,cy+27)],fill=C('403038'))
        for q in(9,19):d.line((cx-18+q//5,cy+q,cx+18-q//5,cy+q),fill=C('302028'));d.line((cx-18+q//5,cy+q+1,cx+17-q//5,cy+q+1),fill=C('a89cb0'))
        d.ellipse((cx-22,cy-6,cx+22,cy+6),fill=C('302028'));d.ellipse((cx-20,cy-5,cx+20,cy+5),fill=C('a89cb0'));d.ellipse((cx-18,cy-4,cx+18,cy+4),fill=C('b83018'));d.ellipse((cx-16,cy-3,cx+16,cy+4),fill=C('f08828'));d.ellipse((cx-10,cy-2,cx+8,cy+2),fill=C('f8e070'))
        for t,(w_,c) in enumerate(((5,'b83018'),(4,'e05820'),(3,'f8b838'),(1,'f8e070'))):d.rectangle((cx+20-w_,cy+2,cx+20+w_,cy+46),fill=C(c))
        for r_,c in((13,'b83018'),(11,'f08828'),(8,'f8b838'),(4,'f8e070')):d.ellipse((cx+20-r_,cy+46-r_//3,cx+20+r_,cy+46+r_//3),fill=C(c))
        mark((cx-26,cy-36,cx+36,cy+54))
    ladle(152,270)
    # moulds with cooling iron at the edges of the platforms
    for x0,y0 in((88,300),(200,300),(22,180),(262,180)) if 0 else ():pass
    for x0,y0 in((52,404),(228,404),(18,292),(262,292)):
        d.rectangle((x0,y0,x0+22,y0+11),fill=C('302028'));d.rectangle((x0+1,y0+1,x0+21,y0+10),fill=C('5c4048'))
        for q in(3,13):d.rectangle((x0+q,y0+3,x0+q+6,y0+8),fill=C('b83018'));d.rectangle((x0+q+1,y0+3,x0+q+5,y0+6),fill=C('f08828'));d.line((x0+q+1,y0+4,x0+q+3,y0+4),fill=C('f8e070'))
    mark((0,64,X-1,Y-1))
    # back wall: brick, pipes, three furnace mouths, the big one behind the leader
    d.rectangle((0,0,X-1,63),fill=C('4c2c30'))
    for y in range(0,64,6):
        d.line((0,y,X-1,y),fill=C('301c24'))
        for x in range((y//6%2)*6,X,12):d.line((x,y,x,y+5),fill=C('301c24'));d.line((x+1,y+1,x+8,y+1),fill=C('6c4440'))
    d.rectangle((0,56,X-1,59),fill=C('706478'));d.line((0,56,X-1,56),fill=C('c8c0d0'));d.rectangle((0,60,X-1,63),fill=C('302028'))
    for y in(6,13):d.rectangle((0,y,X-1,y+4),fill=C('302028'));d.rectangle((0,y+1,X-1,y+3),fill=C('8880a0'));d.line((0,y+1,X-1,y+1),fill=C('c8c0d0'))
    for x in range(20,X,56):d.rectangle((x,4,x+6,20),fill=C('302028'));d.rectangle((x+1,5,x+5,19),fill=C('706478'));d.line((x+1,5,x+1,19),fill=C('c8c0d0'))
    for cx,w_,h_ in((152,30,46),(48,17,32),(256,17,32)):
        y0=58-h_;d.rectangle((cx-w_-6,y0+10,cx+w_+6,59),fill=C('302028'));d.ellipse((cx-w_-6,y0-8,cx+w_+6,y0+w_),fill=C('302028'));d.rectangle((cx-w_-4,y0+12,cx+w_+4,59),fill=C('a85838'));d.ellipse((cx-w_-4,y0-6,cx+w_+4,y0+w_),fill=C('a85838'))
        for q in range(-w_-2,w_+4,8):
            t=q/(w_+4);yy_=y0+6-np.sqrt(max(0,1-t*t))*11;d.line((cx+q,yy_,cx+q*.82,yy_+7),fill=C('5c3838'))
        for q in range(y0+16,58,7):d.line((cx-w_-4,q,cx-w_,q),fill=C('5c3838'));d.line((cx+w_,q,cx+w_+4,q),fill=C('5c3838'))
        d.rectangle((cx-w_,y0+12,cx+w_,59),fill=C('301018'));d.ellipse((cx-w_,y0,cx+w_,y0+w_-2),fill=C('301018'))
        for s_,c in((1.,'801818'),(.84,'b83018'),(.66,'e05820'),(.48,'f08828'),(.3,'f8b838')):
            hh=(h_-6)*s_;pts=[(cx-w_*s_,59)]+[(cx-w_*s_+2*w_*s_*k/8,59-hh*(.55+.45*np.sin(np.pi*k/8))*(1 if k%2 else .66)) for k in range(1,8)]+[(cx+w_*s_,59)];d.polygon(pts,fill=C(c))
        for q in range(-w_+4,w_,9):d.rectangle((cx+q,58-h_//3,cx+q+1,59),fill=C('302028'))
        d.rectangle((cx-w_,58-h_//3,cx+w_,59-h_//3),fill=C('302028'))
    M[:64]='.'
    x0=(3+3)*16+0;d.rectangle((8*16,26*16+6,11*16-1,26*16+15),fill=C('302028'));d.rectangle((8*16+2,26*16+8,11*16-3,26*16+15),fill=C('b83018'));d.line((8*16+2,26*16+8,11*16-3,26*16+8),fill=C('f08828'))
    return np.array(I),M
if __name__=='__main__':
    o=np.concatenate([scene(s)[0] for s in(0,1)],1);Image.fromarray(o).resize((o.shape[1]*2,o.shape[0]*2),0).save('/tmp/fr/bg.png');print(o.shape)
