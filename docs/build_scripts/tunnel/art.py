"""The service tunnel under Emberline (42 x 28) and the old laboratory behind it (20 x 15), drawn as whole pictures"""
import sys;sys.path[:0]=['/home/claude/w']
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
rect=lambda x0,y0,x1,y1:{(x,y) for y in range(y0,y1+1) for x in range(x0,x1+1)}
def turbine(f,R=36):                                        # 72 x 72, eight blades, four frames are one eighth of a turn
    n=R*2;a=np.zeros((n,n,3),np.uint8);y,x=np.mgrid[:n,:n]-R+.5;r=np.hypot(x,y);t=np.arctan2(y,x);a[:]=C('38485c')
    a[r<R]=C('182028');a[r<R-1]=C('a8b8c0');a[(r<R-1)&(x+y>0)]=C('708494');a[r<R-4]=C('182028')
    u=((t+r*.018-f*np.pi/16)%(np.pi/4))/(np.pi/4);b=(r<R-5)&(r>8);a[b&(u<.62)]=C('5c7084');a[b&(u<.42)]=C('88a0b0');a[b&(u<.14)]=C('d0dce0');a[b&(u>=.62)]=C('202c38')
    a[r<10]=C('182028');a[r<9]=C('d88838');a[(r<9)&(x+y>3)]=C('a05820');a[r<4]=C('f8d078');a[r<2]=C('182028');return a
TURB=[turbine(f) for f in range(4)]
def steam(f,wall):                                          # 16 x 32: small clouds rising from a leaking joint
    i=Image.fromarray(wall.copy());d=ImageDraw.Draw(i)
    for k in range(3):
        p=((f+k*8/3)%8)/8;y=27-p*24;r=2+p*3.4;x=7+np.sin(p*5+k)*2;c=C('e0e8e8') if p<.35 else C('b0bcc0') if p<.7 else C('70808a')
        if p<.93:d.ellipse((x-r,y-r,x+r,y+r),fill=c);d.ellipse((x-r*.5,y-r*.7,x+r*.4,y),fill=C('e0e8e8') if p<.6 else c)
    return np.array(i)
W,H=42,28
ROOM=[(18,23,24,27),(4,19,37,21),(19,22,23,23),(4,9,7,19),(3,5,11,9),(33,9,36,19),(29,4,38,9),(8,22,10,23),(5,23,12,26),(13,6,28,16),(19,16,22,19),(30,22,32,23),(28,23,34,25)]
FLOOR=set().union(*[rect(*r) for r in ROOM])
FLOOR-={(4,19),(37,19),(37,21),(3,5),(38,4),(13,16),(28,16),(5,26),(12,26),(4,21)}
FUSE=dict(R=(6,4),Y=(35,3),B=(9,22) if 0 else (6,22))       # wall cells; you stand below them
SOL=set()
def tunnel(lit=(),door=False):
    X,Y=W*16,H*16;yy,xx=np.mgrid[:Y,:X];F=np.zeros((H,W),bool)
    for x,y in FLOOR:F[y,x]=1
    G=np.kron(F,np.ones((16,16),bool))
    # round the outer corners of the rooms a little
    a=np.zeros((Y,X,3),np.uint8);K=np.zeros((Y,X),int)
    n=np.random.RandomState(4);rs=lambda s,h,w:np.tile(nd.gaussian_filter(n.rand(h,w),s,mode='wrap'),(Y//h+1,X//w+1))[:Y,:X]
    # rock around everything
    v=rs(3.2,64,64);v=(v-v.min())/np.ptp(v);a[:]=C('181a20');a[v>.62]=C('20242c');pass
    # concrete floor in long slabs
    fl=np.zeros((Y,X,3),np.uint8);fl[:]=C('788088');q=rs(2.4,64,48);q=(q-q.min())/np.ptp(q);fl[q>.6]=C('808890');fl[q<.36]=C('707880')
    j=(yy%32==0)|((xx+(yy//32%2)*24)%48==0);fl[j]=C('586068');j2=(yy%32==1)|((xx+(yy//32%2)*24)%48==1);fl[j2&~j]=C('8c949c')
    cr=n.rand(H,W)
    a[G]=fl[G]
    # walls: two cells of face above every floor edge
    wall=np.zeros((Y,X),bool)
    for y in range(H):
        for x in range(W):
            if F[y,x]:continue
            r=1 if y+1<H and F[y+1,x] else 2 if y+2<H and F[y+2,x] else 0
            if not r:continue
            s=(slice(y*16,y*16+16),slice(x*16,x*16+16));wall[s]=1;t=np.zeros((16,16,3),np.uint8);ty,tx=np.mgrid[:16,:16];X0=x*16+tx
            if r==2:
                t[:]=C('4c545c');t[(ty%8==0)]=C('30363c');t[((X0+(ty//8%2)*8)%16==0)]=C('30363c');t[(ty%8==1)&((X0+(ty//8%2)*8)%16!=0)]=C('606a74');t[ty<3]=C('30363c');t[ty==0]=C('10141a');t[ty==3]=C('7c8890')
            else:
                t[:]=C('4c545c');t[(ty%8==0)]=C('30363c');t[((X0+(ty//8%2)*8)%16==0)]=C('30363c');t[(ty%8==1)&((X0+(ty//8%2)*8)%16!=0)]=C('606a74');t[ty>11]=C('c89838');t[(ty>11)&(((X0+ty)//4)%2==0)]=C('202428');t[ty==11]=C('202428');t[ty==15]=C('10141a')
            a[s]=t
    # pipes run along the upper wall
    I=Image.fromarray(a);d=ImageDraw.Draw(I)
    for y in range(H):
        for x in range(W):
            if not F[y,x] and y+2<H and F[y+2,x] and not F[y+1,x]:
                X0,Y0=x*16,y*16;d.rectangle((X0,Y0+5,X0+15,Y0+11),fill=C('202428'))
                for k,c in enumerate(('d89858','b87038','b87038','905028','683820')):d.line((X0,Y0+6+k,X0+15,Y0+6+k),fill=C(c))
                d.rectangle((X0,Y0+13,X0+15,Y0+16),fill=C('202428'));d.line((X0,Y0+14,X0+15,Y0+14),fill=C('88b0b8'));d.line((X0,Y0+15,X0+15,Y0+15),fill=C('507880'))
                if x%4==1:d.rectangle((X0+5,Y0+4,X0+9,Y0+12),fill=C('202428'));d.rectangle((X0+6,Y0+5,X0+8,Y0+11),fill=C('d89858'));d.line((X0+8,Y0+5,X0+8,Y0+11),fill=C('905028'))
    a=np.array(I)
    # shade: under the walls, and along the left and right rims
    sh=np.zeros((Y,X),bool)
    for y in range(H):
        for x in range(W):
            if F[y,x] and y and not F[y-1,x]:sh[y*16:y*16+5,x*16:x*16+16]=1
    dk={C('788088'):C('586068'),C('808890'):C('606870'),C('707880'):C('505860'),C('586068'):C('40484e'),C('8c949c'):C('687078')}
    def shade(m):
        for k_,v_ in dk.items():a[m&(b0==np.array(k_)).all(2)]=v_
    b0=a.copy();shade(sh)
    L=G&~np.roll(G,3,1)|G&~np.roll(G,-3,1);b0=a.copy();shade(L&~sh)
    edge=(~G)&~wall&(nd.maximum_filter(G,3));a[edge]=C('505860');e2=(~G)&~wall&~edge&nd.maximum_filter(G,7);a[e2]=C('343a44')
    I=Image.fromarray(a);d=ImageDraw.Draw(I)
    # cables on the floor show the way: red west, yellow east, blue south; all of them end at the turbine
    def cable(p,c,c2,off):
        q=[(x*16+8+off,y*16+8+off) for x,y in p];d.line([(x,y+1) for x,y in q],fill=C('30383e'),width=4);d.line(q,fill=C(c2),width=3);d.line([(x-(1 if 0 else 0),y-1) for x,y in q],fill=C(c),width=1)
    cable([(6,5),(6,8),(5,8),(5,20),(19.6,20),(19.6,12),(18.6,12),(18.6,11)],'f07860','a83828',0)
    cable([(35,4),(35,8),(34.6,8),(34.6,19.6),(21.4,19.6),(21.4,13),(22.4,13),(22.4,11)],'f8d860','b08828',0)
    cable([(6,23),(6,24.6),(9,24.6),(9,20.6),(20.5,20.6),(20.5,11)],'70b8f0','3068a8',0)
    # floor grates over a warm glow
    for x,y in((12,20),(28,20),(5,13),(35,14),(21,25)):
        X0,Y0=x*16,y*16;d.rectangle((X0+1,Y0+2,X0+30,Y0+13),fill=C('202428'));d.rectangle((X0+2,Y0+3,X0+29,Y0+12),fill=C('a83c18'))
        for k in range(3,29,4):d.rectangle((X0+k,Y0+3,X0+k+1,Y0+12),fill=C('f09038'))
        for k in range(5,29,4):d.rectangle((X0+k,Y0+3,X0+k+1,Y0+12),fill=C('484f56'))
    def mark(x0,y0,x1,y1):SOL.update(rect(x0,y0,x1,y1))
    # the turbine: a housing against the north wall of the hall
    tx,ty=20*16+8,9*16-28;hx0,hy0=tx-62,4*16-6
    d.rectangle((hx0,hy0+10,tx+62,11*16-3),fill=C('182028'));d.rectangle((hx0+1,hy0+11,tx+61,11*16-6),fill=C('38485c'));d.rectangle((hx0+1,hy0+11,tx+61,hy0+13),fill=C('88a0b0'));d.rectangle((hx0+1,11*16-12,tx+61,11*16-6),fill=C('202c38'))
    for x in range(hx0+4,tx+60,10):d.point((x,hy0+17),fill=C('a8b8c0'));d.point((x,11*16-15),fill=C('a8b8c0'))
    for s in(-1,1):                                         # side drums
        cx=tx+s*50
        d.rectangle((cx-9,hy0+22,cx+9,11*16-18),fill=C('182028'));d.rectangle((cx-8,hy0+23,cx+8,11*16-19),fill=C('a05820'));d.rectangle((cx-8,hy0+23,cx-4,11*16-19),fill=C('d88838'));d.rectangle((cx+5,hy0+23,cx+8,11*16-19),fill=C('683820'))
        for y in range(hy0+30,11*16-20,12):d.line((cx-9,y,cx+9,y),fill=C('182028'));d.line((cx-8,y+1,cx-2,y+1),fill=C('f8d078'))
    mark(16,5,24,10)
    T0=(tx//8*8-36+4,ty//8*8-36+4);A_=np.array(I);T0=((tx-36)//8*8,(ty-32)//8*8);A_[T0[1]:T0[1]+72,T0[0]:T0[0]+72]=TURB[0];K[T0[1]:T0[1]+72,T0[0]:T0[0]+72]=1;I=Image.fromarray(A_);d=ImageDraw.Draw(I)
    # hazard line around it
    for x in range(15*16+8,25*16+8,8):d.polygon([(x,11*16+2),(x+4,11*16+2),(x+8,11*16+6),(x+4,11*16+6)],fill=C('d8a838'))
    # control desk
    X0,Y0=25*16+2,12*16;d.rectangle((X0,Y0-6,X0+42,Y0+14),fill=C('182028'));d.rectangle((X0+1,Y0-5,X0+41,Y0+4),fill=C('5c7084'));d.rectangle((X0+1,Y0+5,X0+41,Y0+13),fill=C('38485c'))
    for k,c in enumerate(('f07860','f8d860','70b8f0')):on=len(lit)==3;d.rectangle((X0+4+k*7,Y0-3,X0+7+k*7,Y0),fill=C(c if on else '202c38'))
    d.rectangle((X0+27,Y0-4,X0+38,Y0+2),fill=C('182028'));d.rectangle((X0+28,Y0-3,X0+37,Y0+1),fill=C('48c088') if door else C('203830'));mark(25,12,27,12)
    # shelves, crates, drums, lockers
    def shelf(x,y,w,empty=False):
        X0,Y0=x*16,y*16;d.rectangle((X0+1,Y0-14,X0+w*16-2,Y0+13),fill=C('182028'))
        for r in(0,1):
            yb=Y0-2+r*13;d.rectangle((X0+2,yb-10,X0+w*16-3,yb-1),fill=C('202c38'));d.rectangle((X0+2,yb,X0+w*16-3,yb+1),fill=C('a8b8c0'))
            if not empty:
                for k in range(X0+4,X0+w*16-8,8):
                    c=('b87038','507880','5c7084','c89838')[(k//8+r)%4];h=5+(k//8*3+r)%4;d.rectangle((k,yb-h,k+5,yb-1),fill=C(c));d.line((k,yb-h,k+5,yb-h),fill=C('d0dce0'))
        mark(x,y-1,x+w-1,y)
    shelf(13,8,2,True);shelf(9,6,2);shelf(30,5,2);shelf(33,24,2) if 0 else shelf(29,24,2)
    def crate(x,y,s=0):
        X0,Y0=x*16+s,y*16;d.rectangle((X0+1,Y0+1,X0+14,Y0+14),fill=C('302018'));d.rectangle((X0+2,Y0+2,X0+13,Y0+13),fill=C('a87848'));d.line((X0+2,Y0+2,X0+13,Y0+13),fill=C('785028'),width=2);d.rectangle((X0+2,Y0+2,X0+13,Y0+3),fill=C('d0a068'));d.rectangle((X0+2,Y0+12,X0+13,Y0+13),fill=C('785028'));mark(x,y,x,y)
    def drum(x,y,c='b87038'):
        X0,Y0=x*16,y*16;l,m,k=dict(b87038=('d89858','b87038','683820')).get(c,('88b0b8','507880','30484e'));d.ellipse((X0+2,Y0+8,X0+13,Y0+15),fill=C('182028'));d.rectangle((X0+2,Y0-1,X0+13,Y0+11),fill=C('182028'));d.rectangle((X0+3,Y0,X0+12,Y0+12),fill=C(m));d.rectangle((X0+3,Y0,X0+5,Y0+12),fill=C(l));d.rectangle((X0+11,Y0,X0+12,Y0+12),fill=C(k));d.ellipse((X0+2,Y0-4,X0+13,Y0+3),fill=C('182028'));d.ellipse((X0+3,Y0-3,X0+12,Y0+2),fill=C(l));d.line((X0+3,Y0+6,X0+12,Y0+6),fill=C(k));mark(x,y,x,y)
    for x,y in((3,8),(3,9),(38,8),(12,24),(28,15),(24,24),(16,21),(13,15)):crate(x,y)
    for x,y,c in((4,8,'b87038'),(37,8,'x'),(38,9,'b87038'),(18,24,'x'),(18,25,'b87038'),(27,15,'x'),(34,23,'b87038'),(30,21,'x'),(7,12,'x'),(14,15,'b87038')):drum(x,y,c)
    def rubble(x,y):                                        # a piece of the ceiling came down
        X0,Y0=x*16,y*16;d.ellipse((X0-3,Y0+9,X0+34,Y0+17),fill=C('40484e'))
        for px,py,r in((4,9,5),(13,6,8),(24,9,6),(17,12,5),(30,12,3),(8,13,3)):d.polygon([(X0+px-r,Y0+py+r*.7),(X0+px-r*.7,Y0+py-r*.6),(X0+px+r*.2,Y0+py-r),(X0+px+r,Y0+py-r*.1),(X0+px+r*.8,Y0+py+r*.7)],fill=C('182028'));d.polygon([(X0+px-r+1,Y0+py+r*.7-1),(X0+px-r*.7+1,Y0+py-r*.6+1),(X0+px+r*.2,Y0+py-r+1),(X0+px+r-1,Y0+py),(X0+px+r*.8-1,Y0+py+r*.7-1)],fill=C('606870'));d.polygon([(X0+px-r*.7+1,Y0+py-r*.6+1),(X0+px+r*.2,Y0+py-r+1),(X0+px+r*.3,Y0+py)],fill=C('8c949c'))
        mark(x,y,x+1,y)
    for x,y in((24,19),(33,12),(5,16),(26,8)):rubble(x,y)
    # wall lamps
    for x,y in((10,17),(17,17),(25,17),(32,17),(5,7) if 0 else (8,3),(32,2),(15,4),(27,4),(20,21),(33,21)):
        if F[min(H-1,y+2),x] and not F[y+1,x]:
            X0,Y0=x*16+4,y*16+17;on=len(lit)==3;d.rectangle((X0,Y0,X0+7,Y0+6),fill=C('182028'));d.rectangle((X0+1,Y0+1,X0+6,Y0+5),fill=C('f8e8a8') if on else C('606a74'));d.line((X0+1,Y0+1,X0+6,Y0+1),fill=C('f8f8f0') if on else C('88949c'))
    # fuse boxes
    for k,(x,y) in FUSE.items():
        X0,Y0=x*16,y*16;c=dict(R=('f07860','a83828'),Y=('f8d860','b08828'),B=('70b8f0','3068a8'))[k];on=k in lit
        d.rectangle((X0,Y0-6,X0+15,Y0+13),fill=C('182028'));d.rectangle((X0+1,Y0-5,X0+14,Y0+12),fill=C(c[1]));d.rectangle((X0+1,Y0-5,X0+14,Y0-4),fill=C(c[0]));d.rectangle((X0+3,Y0-2,X0+12,Y0+10),fill=C('202c38'))
        for q in(0,1,2):d.rectangle((X0+4+q*3,Y0+3,X0+5+q*3,Y0+8 if on or q!=1 else Y0+4),fill=C('d0dce0'))
        d.rectangle((X0+4,Y0-1,X0+11,Y0+1),fill=C('60e890') if on else C('682020'));d.line((X0+8,Y0+13,X0+8,Y0+15),fill=C(c[1]),width=3)
    # the steel door in the north wall of the hall
    X0,Y0=26*16,4*16
    x0=X0;d.rectangle((x0-2,Y0-2,x0+33,6*16-1),fill=C('182028'));d.rectangle((x0,Y0,x0+31,6*16-1),fill=C('88a0b0'));d.rectangle((x0+3,Y0+4,x0+28,6*16-1),fill=C('10141a') if door else C('5c7084'))
    if door:
        for k,c in enumerate(('203038','284450','305c68')):d.rectangle((x0+6+k*3,Y0+10+k*6,x0+25-k*3,6*16-1),fill=C(c))
    else:
        d.line((x0+15,Y0+4,x0+15,6*16-1),fill=C('182028'),width=2)
        for q in(0,1):
            z=x0+4+q*13;d.rectangle((z,Y0+6,z+10,Y0+16),outline=C('38485c'));d.rectangle((z,Y0+19,z+10,Y0+29),outline=C('38485c'));d.line((z,Y0+5,z+10,Y0+5),fill=C('a8b8c0'))
    d.rectangle((x0+12,Y0-1,x0+19,Y0+2),fill=C('60e890') if door else C('682020'))
    # way out: daylight at the bottom
    X0=20*16;d.rectangle((X0,27*16+2,X0+47,27*16+15),fill=C('f0c880'));d.rectangle((X0,27*16+2,X0+47,27*16+4),fill=C('b88848'))
    a=np.array(I)
    for x,y in((12,17),(30,17),(36,2),(10,3),(14,4)):                    # steam from the pipes; two cells of wall
        if y+2<H and not F[y,x] and not F[y+1,x]:
            s=(slice(y*16,y*16+32),slice(x*16,x*16+16));b=a[s].copy();ST.append(b);assert (b==ST[0]).all();K[s]=2
    return a,K
ST=[]
LW,LH=20,15
LFLOOR=rect(1,4,18,13)|{(9,14),(10,14)}
LSOL=set()
def reel(f):                                                # 32 x 16: the two spools of the tape recorder
    a=np.zeros((16,32,3),np.uint8);a[:]=C('504038');i=Image.fromarray(a);d=ImageDraw.Draw(i)
    for cx in(8,23):
        d.ellipse((cx-7,1,cx+7,15),fill=C('181418'));d.ellipse((cx-6,2,cx+6,14),fill=C('c8c0b0'));d.ellipse((cx-5,3,cx+5,13),fill=C('684830'))
        for k in range(3):t=f*np.pi/6+k*2*np.pi/3;d.line((cx,8,cx+np.cos(t)*5,8+np.sin(t)*5),fill=C('e8e0d0'),width=2)
        d.rectangle((cx-1,7,cx+1,9),fill=C('181418'))
    return np.array(i)
def crt(f):                                                 # 16 x 16 screen, a line that wanders
    a=np.zeros((16,16,3),np.uint8);a[:]=C('103020');a[(np.arange(16)+f*4)%16<2]=C('184830');i=Image.fromarray(a);d=ImageDraw.Draw(i);p=[(x,8+int(4*np.sin(x*.8+f*np.pi/2)*(1 if 4<x<12 else .3))) for x in range(16)];d.line(p,fill=C('70e898'));return np.array(i)
def field(f):                                               # 32 x 48: the sleeping light inside the old ring
    y,x=np.mgrid[:48,:32];r=np.hypot((x-15.5)/15,(y-23.5)/23);t=np.arctan2(y-23.5,x-15.5);v=np.sin(t*2+r*7-f*np.pi/2)+.6*np.sin(t*3-r*5+f*np.pi/2);a=np.zeros((48,32,3),np.uint8);a[:]=C('181828');a[v>-.2]=C('202848');a[v>.75]=C('304880');a[v>1.25]=C('5890c8');a[(r<.25)]=C('5890c8');a[r<.13]=C('b8e8f8');return a
REEL=[reel(f) for f in range(4)];CRT=[crt(f) for f in range(4)];FIELD=[field(f) for f in range(4)]
UND=[]
def lab(taken=False):
    X,Y=LW*16,LH*16;a=np.zeros((Y,X,3),np.uint8);a[:]=C('181418');yy,xx=np.mgrid[:Y,:X];K=np.zeros((Y,X),int);n=np.random.RandomState(3)
    F=np.zeros((Y,X),bool)
    for x,y in LFLOOR:F[y*16:y*16+16,x*16:x*16+16]=1
    f=np.zeros_like(a);f[:]=C('b8a880');f[((xx//16+yy//16)%2==0)]=C('88906c');f[(xx%16==0)|(yy%16==0)]=C('706850')
    k=((xx//16+yy//16)%2==0);f[(yy%16==1)&(xx%16>0)&k]=C('989f78');f[(yy%16==1)&(xx%16>0)&~k]=C('c8b890')
    v=np.tile(nd.gaussian_filter(n.rand(96,96),5,mode='wrap'),(3,4))[:Y,:X];v=(v-v.min())/np.ptp(v);w=(v>.62)&((xx+yy)%2==0);f[w&~((xx%16==0)|(yy%16==0))]=C('88806a')   # worn and dusty
    a[F]=f[F]
    sh=F&(yy<4*16+5);d1={C('b8a880'):C('887c60'),C('88906c'):C('606850'),C('706850'):C('504838'),C('989f78'):C('606850'),C('c8b890'):C('887c60'),C('88806a'):C('605848')};b0=a.copy()
    for c,q in d1.items():a[(sh|F&(xx<19))&(b0==np.array(c)).all(2)]=q
    I=Image.fromarray(a);d=ImageDraw.Draw(I)
    # walls: panelling and faded green paper
    d.rectangle((16,16,19*16-1,63),fill=C('90a088'));
    for x in range(16,19*16,8):
        d.line((x,16,x,44),fill=C('808f78'));
    d.rectangle((16,12,19*16-1,17),fill=C('684830'));d.line((16,13,19*16-1,13),fill=C('a07850'))
    d.rectangle((16,44,19*16-1,63),fill=C('805838'));d.rectangle((16,44,19*16-1,46),fill=C('a87848'));d.line((16,47,19*16-1,47),fill=C('402c20'))
    for x in range(16,19*16,16):d.rectangle((x+2,50,x+13,59),outline=C('684830'));d.line((x+3,59,x+13,59),fill=C('a07850'))
    d.rectangle((16,61,19*16-1,63),fill=C('402c20'))
    for x in(12,19*16):d.rectangle((x,12,x+3,14*16+3),fill=C('684830'));d.line((x+1,13,x+1,14*16+2),fill=C('a07850'))
    d.rectangle((12,14*16,9*16-1,14*16+4),fill=C('684830'));d.rectangle((11*16,14*16,19*16+3,14*16+4),fill=C('684830'))
    def S(x0,y0,x1,y1):LSOL.update(rect(x0,y0,x1,y1))
    # the big survey map with pins and red thread
    X0,Y0=4*16+8,19;d.rectangle((X0-2,Y0-2,X0+66,Y0+24),fill=C('402c20'));d.rectangle((X0-1,Y0-1,X0+65,Y0+23),fill=C('d8c8a0'))
    for q,c in(([(3,16),(9,9),(19,6),(28,10),(33,17),(24,21),(9,20)],'98a878'),([(37,5),(48,3),(59,7),(61,15),(50,19),(41,14)],'98a878'),([(44,8),(52,8),(50,13)],'b89870')):d.polygon([(X0+x,Y0+y) for x,y in q],fill=C(c))
    d.line([(X0+8,Y0+15),(X0+22,Y0+12),(X0+31,Y0+17),(X0+46,Y0+9),(X0+56,Y0+12)],fill=C('c04838'))
    for x,y in((8,15),(22,12),(31,17),(46,9),(56,12)):d.rectangle((X0+x-1,Y0+y-1,X0+x,Y0+y),fill=C('c04838'));d.point((X0+x-1,Y0+y-1),fill=C('f8d078'))
    # brass plaque
    X0=9*16+4;d.rectangle((X0,23,X0+23,37),fill=C('402c20'));d.rectangle((X0+1,24,X0+22,36),fill=C('c89838'));d.line((X0+1,24,X0+22,24),fill=C('f8d078'))
    for y in(27,30,33):d.line((X0+4,y,X0+19-(y%2)*4,y),fill=C('805838'))
    # a photograph, a little crooked
    X0=10*16+14;d.polygon([(X0,22),(X0+17,20),(X0+18,35),(X0+1,37)],fill=C('402c20'));d.polygon([(X0+2,24),(X0+15,22),(X0+16,33),(X0+3,35)],fill=C('e8e0d0'))
    for x,c in((4,'684830'),(8,'5c7084'),(12,'805838')):d.rectangle((X0+x,27,X0+x+2,32),fill=C(c));d.rectangle((X0+x,25,X0+x+2,27),fill=C('d8a880'))
    # tape recorder: a tall cabinet with two spools
    X0,Y0=2*16,4*16-26;d.rectangle((X0-1,Y0-2,X0+33,Y0+46),fill=C('181418'));d.rectangle((X0,Y0-1,X0+32,Y0+45),fill=C('504038'));d.rectangle((X0,Y0-1,X0+32,Y0),fill=C('907860'))
    rx,ry=2*16,3*16;A_=np.array(I);A_[ry:ry+16,rx:rx+32]=REEL[0];K[ry:ry+16,rx:rx+32]=1;I=Image.fromarray(A_);d=ImageDraw.Draw(I)
    d.rectangle((X0+2,66,X0+30,80),fill=C('302420'))
    for k,c in enumerate(('c04838','f8d078','70e898','c8c0b0','c8c0b0')):d.rectangle((X0+4+k*5,69,X0+6+k*5,72),fill=C(c))
    d.rectangle((X0+4,75,X0+28,77),fill=C('907860'));S(2,4,3,4)
    # console with three small screens
    for n_,x in enumerate((5,6,7)):
        X0=x*16;d.rectangle((X0-1,4*16-10,X0+17,5*16+4),fill=C('181418'));d.rectangle((X0,4*16-9,X0+16,5*16+3),fill=C('a89878'));d.rectangle((X0,4*16-9,X0+16,4*16-8),fill=C('d8c8a0'))
        A_=np.array(I);
        if n_!=1:A_[64-0:80,X0:X0+16]=CRT[0];K[64:80,X0:X0+16]=2
        else:A_[64:80,X0:X0+16]=C('202420')
        I=Image.fromarray(A_);d=ImageDraw.Draw(I);d.rectangle((X0,5*16,X0+16,5*16+3),fill=C('706850'));d.rectangle((X0+3,5*16+1,X0+5,5*16+2),fill=C('c04838'))
    S(5,4,7,5) if 0 else S(5,4,7,4)
    # rack with the diagnostic gear; the relay sits in it
    X0,Y0=16*16,4*16-24;d.rectangle((X0+1,Y0,X0+30,5*16-2),fill=C('181418'));d.rectangle((X0+2,Y0+1,X0+29,5*16-4),fill=C('5c7084'));d.rectangle((X0+2,Y0+1,X0+29,Y0+2),fill=C('a8b8c0'))
    for r in range(3):
        y=Y0+5+r*11;d.rectangle((X0+4,y,X0+27,y+8),fill=C('202c38'))
        for k in range(4):d.rectangle((X0+6+k*4,y+2,X0+7+k*4,y+3),fill=C(('70e898','f8d078','c04838','202c38')[(k+r)%4]))
        d.rectangle((X0+6,y+6,X0+20,y+6),fill=C('5c7084'))
    d.rectangle((X0+21,Y0+16,X0+27,Y0+24),fill=C('181418' if taken else 'c89838'));d.rectangle((X0+22,Y0+17,X0+26,Y0+19),fill=C('302420' if taken else 'f8d078'));S(16,4,17,4)
    # the old ring: a gate that never opened
    cx,cy=13*16,6*16-6
    d.ellipse((cx-37,8*16-6,cx+37,9*16+5),fill=C('606850'));d.polygon([(cx-35,8*16+2),(cx+35,8*16+2),(cx+31,9*16),(cx-31,9*16)],fill=C('181418'));d.polygon([(cx-33,8*16+3),(cx+33,8*16+3),(cx+30,9*16-2),(cx-30,9*16-2)],fill=C('706850'));d.line((cx-33,8*16+3,cx+33,8*16+3),fill=C('d8c8a0'))
    d.ellipse((cx-29,cy-38,cx+28,cy+40),fill=C('181418'));d.ellipse((cx-28,cy-37,cx+27,cy+39),fill=C('805838'));d.ellipse((cx-27,cy-36,cx+24,cy+36),fill=C('b87848'));d.ellipse((cx-22,cy-31,cx+21,cy+33),fill=C('683820'));d.ellipse((cx-19,cy-28,cx+18,cy+30),fill=C('181418'))
    A_=np.array(I);fx,fy=cx-16,cy-22-2;fy=fy//8*8;m=np.hypot((np.mgrid[:48,:32][1]-15.5)/15.6,(np.mgrid[:48,:32][0]-23.5)/23.6)<1;und=A_[fy:fy+48,fx:fx+32].copy();UND.append(und);q=FIELD[0].copy();q[~m]=und[~m];A_[fy:fy+48,fx:fx+32]=q;K[fy:fy+48,fx:fx+32]=3;I=Image.fromarray(A_);d=ImageDraw.Draw(I)
    for k in range(10):                                     # coils round the ring, two are broken
        t=k*np.pi/5+.3;x,y=cx+np.cos(t)*24,cy+1+np.sin(t)*34;c='302420' if k in(1,7) else 'c89838';d.ellipse((x-5,y-5,x+5,y+5),fill=C('181418'));d.ellipse((x-4,y-4,x+4,y+4),fill=C(c));d.point((x-1,y-2),fill=C('f8d078' if c!='302420' else '706850'))
    d.line([(cx+30,8*16+6),(cx+44,8*16+10),(cx+52,7*16),(cx+54,5*16)],fill=C('302420'),width=2);d.line([(cx-31,8*16+6),(cx-48,8*16+2),(cx-60,6*16),(cx-76,5*16+4)],fill=C('302420'),width=2)
    S(11,4,14,8);LSOL.difference_update({(11,4),(14,4)}) if 0 else 0
    # crystals have grown in through the corner
    def cr(x,y,h,w,hue=('301850','6838a8','9860d8','d8b0f8')):
        K_,dk,md,lt=[C(c) for c in hue]
        for lean,dx,hh in((-.35,-w,h*.6),(.3,w,h*.7),(0,0,h)):
            q=w*.55;tx=x+dx+lean*hh;b=x+dx*.8;d.polygon([(b-q-1,y+1),(tx-q-1,y-hh*.8),(tx,y-hh-1),(tx+q+1,y-hh*.8),(b+q+1,y+1)],fill=K_);d.polygon([(b-q,y),(tx-q,y-hh*.8),(tx,y-hh),(tx+q,y-hh*.8),(b+q,y)],fill=md);d.polygon([(b-q,y),(tx-q,y-hh*.8),(tx,y-hh),(tx,y)],fill=lt);d.polygon([(b+q*.4,y),(tx+q*.4,y-hh*.8),(tx+q,y-hh*.8),(b+q,y)],fill=dk)
    d.ellipse((17*16-8,13*16-6,19*16-2,14*16-1),fill=C('605848'));cr(18*16-2,14*16-4,38,7);cr(17*16-3,14*16-3,18,4,('501838','a83070','e05898','f8b0d0'));S(17,12,18,13);cr(24,14*16-3,20,4);S(1,13,1,13)
    # desk with papers, lamp and a cold cup; cabinets; boxes; an old armchair
    def desk(x,y,w):
        X0,Y0=x*16,y*16;d.rectangle((X0+1,Y0+2,X0+w*16-2,Y0+29),fill=C('302420'));d.rectangle((X0+2,Y0+3,X0+w*16-3,Y0+17),fill=C('a87848'));d.rectangle((X0+2,Y0+3,X0+w*16-3,Y0+4),fill=C('d0a068'));d.rectangle((X0+2,Y0+18,X0+w*16-3,Y0+28),fill=C('805838'));d.rectangle((X0+5,Y0+20,X0+17,Y0+26),outline=C('402c20'));d.rectangle((X0+w*16-18,Y0+20,X0+w*16-6,Y0+26),outline=C('402c20'))
        for px,py,r_ in((8,6,0),(20,9,1),(31,5,0)):
            if px<w*16-12:d.polygon([(X0+px,Y0+py+r_),(X0+px+9,Y0+py),(X0+px+10,Y0+py+7),(X0+px+1,Y0+py+8)],fill=C('e8e0d0'));d.line((X0+px+2,Y0+py+3,X0+px+7,Y0+py+3),fill=C('907860'));d.line((X0+px+2,Y0+py+5,X0+px+6,Y0+py+5),fill=C('907860'))
        S(x,y,x+w-1,y+1)
    desk(3,8,3);X0=5*16;d.rectangle((X0+6,8*16-9,X0+8,8*16+6),fill=C('302420'));d.polygon([(X0+1,8*16-8),(X0+13,8*16-8),(X0+10,8*16-15),(X0+4,8*16-15)],fill=C('302420'));d.polygon([(X0+2,8*16-9),(X0+12,8*16-9),(X0+9,8*16-14),(X0+5,8*16-14)],fill=C('c04838'))
    for x in(15,18):                                        # filing cabinets
        X0,Y0=x*16,4*16-14;d.rectangle((X0,Y0,X0+15,5*16-1),fill=C('181418'));d.rectangle((X0+1,Y0+1,X0+14,5*16-3),fill=C('707c68'));d.line((X0+1,Y0+1,X0+14,Y0+1),fill=C('a8b098'))
        for r in range(3):y=Y0+3+r*9;d.rectangle((X0+2,y,X0+13,y+7),outline=C('484f40'));d.rectangle((X0+6,y+2,X0+9,y+3),fill=C('d8c8a0'))
        S(x,4,x,4)
    X0,Y0=2*16,11*16;d.rectangle((X0+1,Y0-7,X0+22,Y0+15),fill=C('301418'));d.rectangle((X0+2,Y0-6,X0+21,Y0+4),fill=C('a04840'));d.rectangle((X0+2,Y0-6,X0+21,Y0-5),fill=C('d07860'));d.rectangle((X0+6,Y0+5,X0+17,Y0+10),fill=C('b85c50'));d.rectangle((X0+2,Y0+3,X0+5,Y0+13),fill=C('a04840'));d.rectangle((X0+18,Y0+3,X0+21,Y0+13),fill=C('803830'));d.rectangle((X0+6,Y0+11,X0+17,Y0+13),fill=C('803830'));S(2,11,3,11)
    for x,y in((16,8),(17,8),(17,7)):
        X0,Y0=x*16,y*16;d.rectangle((X0+1,Y0+2,X0+14,Y0+14),fill=C('302420'));d.rectangle((X0+2,Y0+3,X0+13,Y0+13),fill=C('b89870'));d.rectangle((X0+2,Y0+3,X0+13,Y0+5),fill=C('d8c8a0'));d.rectangle((X0+7,Y0+3,X0+8,Y0+13),fill=C('907860'));S(x,y,x,y)
    r=np.random.RandomState(5)
    for _ in range(9):                                      # loose sheets on the floor
        x,y=r.randint(6*16,15*16),r.randint(10*16,13*16);d.polygon([(x,y+1),(x+7,y),(x+8,y+5),(x+1,y+6)],fill=C('e8e0d0'));d.line((x+2,y+3,x+5,y+3),fill=C('907860'))
    d.rectangle((9*16,14*16,11*16-1,15*16-1),fill=C('706850'));d.rectangle((9*16+2,14*16+4,11*16-3,15*16-3),fill=C('805838'));d.line((9*16+2,14*16+4,11*16-3,14*16+4),fill=C('a87848'))
    return np.array(I),K
if __name__=='__main__':
    if 'lab' in sys.argv:a,K=lab();z=4;SO,FL,w,h=LSOL,LFLOOR,LW,LH
    else:a,K=tunnel('RYB' if 'on' in sys.argv else (),'on' in sys.argv);z=2;SO,FL,w,h=SOL,FLOOR,W,H
    if 'w' in sys.argv:
        for x,y in SO|{(x,y) for x in range(w) for y in range(h) if (x,y) not in FL}:a[y*16:y*16+16:2,x*16:x*16+16:2]=(200,0,0)
    Image.fromarray(a).resize((w*16*z,h*16*z),0).save('/tmp/fr/bg.png')
