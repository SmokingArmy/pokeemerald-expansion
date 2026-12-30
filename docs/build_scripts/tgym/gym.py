"""Tidehaven Gym: platforms in a sea basin. High tide lifts the docks, low tide uncovers the sandbars."""
import sys;sys.path[:0]=['/home/claude/w']
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
W,H=17,22
PLAT=dict(S=(2,17,14,20),B=(1,11,5,14),C=(11,10,15,13),D=(2,7,8,8),E=(3,3,13,4),I=(13,15,15,15))
rect=lambda x0,y0,x1,y1:{(x,y) for y in range(y0,y1+1) for x in range(x0,x1+1)}
DOCK=[rect(2,15,3,16),rect(9,7,13,8)|rect(12,9,13,9)];SAND=[rect(6,12,10,13),rect(4,5,5,6),{(14,14)}]
WHEEL=[(12,18),(1,12),(15,11),(2,7)]
FLOOR=set().union(*[rect(*v) for v in PLAT.values()])
# ---- water: a slow net of light, 32x32, eight frames
def water(f):
    y,x=np.mgrid[:32,:32]*2*np.pi/32;p=f/8*2*np.pi
    v=np.sin(x+1.2*np.sin(y+p))+np.sin(y*2+1.1*np.sin(x-p)+.7)+.7*np.sin(x*2-y+1.3*np.sin(y*1+p)+2)
    k=np.digitize(np.abs(v),[.07,.24,1.35,2.0]);pal=np.array([C(c) for c in('90d0f0','58a8e0','3888d0','3078c0','2868b0')]);return pal[k].astype(np.uint8)
WAT=[water(f) for f in range(8)]
def grid(cells):m=np.zeros((H*16,W*16),bool);[m.__setitem__((slice(y*16,y*16+16),slice(x*16,x*16+16)),True) for x,y in cells];return m
def fall(f):
    a=np.zeros((32,32,3),np.uint8);P=[C(c) for c in('b0e8f8','70c0e8','3888d0','70c0e8','3888d0','3078c0')]
    for y in range(32):
        for x in range(32):a[y,x]=P[(x*5//3+(((y-4*f)%32+(x%3)*4)%32)//8*2)%6]
    return a
def scene(high):
    a=np.tile(WAT[0],(H//2+1,W//2+1,1))[:H*16,:W*16].copy();wet=np.ones(a.shape[:2],bool);yy,xx=np.mgrid[:H*16,:W*16]
    def put(m,c):a[m]=c;wet[m]=False
    # ---- platforms with cut corners
    F=np.zeros_like(wet)
    for x0,y0,x1,y1 in PLAT.values():
        i=Image.new('L',(W*16,H*16));d=ImageDraw.Draw(i);X0,Y0,X1,Y1=x0*16,y0*16,x1*16+15,y1*16+15;c=5;d.polygon([(X0+c,Y0),(X1-c,Y0),(X1,Y0+c),(X1,Y1-c),(X1-c,Y1),(X0+c,Y1),(X0,Y1-c),(X0,Y0+c)],fill=1);F|=np.array(i)>0
    for t,c in((9,'205090'),(8,'305878'),(7,'305878'),(6,'406c88'),(5,'406c88'),(4,'507c98'),(3,'507c98'),(2,'88a8b8'),(1,'88a8b8')):
        s=np.zeros_like(F);s[t:]=F[:-t];put(s&~F,C(c))
    foam=np.zeros_like(F);s=np.zeros_like(F);s[10:]=F[:-10];s2=np.zeros_like(F);s2[9:]=F[:-9];foam=s&~s2&~F&((xx+yy//3)%7<5);put(foam,C('d8f4f8'))
    # tiles: pale stone, thin joints, a darker one now and then
    base=np.zeros((H*16,W*16,3),np.uint8);u,v=xx%16,yy%16;base[:]=C('c8e0e8');base[(xx//16+yy//16)%2==0]=C('b8d4e0');base[(u==0)|(v==0)]=C('98b8c8');base[(u==1)&(v>0)|(v==1)&(u>0)]=C('e0f0f0');base[(u==15)|(v==15)]=C('a8c8d4');base[((u+v)%16==5)&(u>3)&(u<9)]=C('d8ecf0');a[F]=base[F];wet[F]=0
    e1=nd.binary_erosion(F,iterations=1);e2=nd.binary_erosion(F,iterations=3);e3=nd.binary_erosion(F,iterations=4);a[F&~e1]=C('184868');a[e1&~e2]=C('38a8b0');a[e1&~nd.binary_erosion(F,iterations=2)]=C('70d8d0');a[e2&~e3]=C('287880')
    I=Image.fromarray(a);d=ImageDraw.Draw(I);W_=Image.fromarray((wet*255).astype(np.uint8));dw=ImageDraw.Draw(W_)
    # emblem on the first platform, a round one under the leader
    def wave(cx,cy,r):
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=C('184868'));d.ellipse((cx-r+1,cy-r+1,cx+r-1,cy+r-1),fill=C('70d8d0'));d.ellipse((cx-r+3,cy-r+3,cx+r-3,cy+r-3),fill=C('287880'))
        n=r-4
        for k in range(-n,n+1):
            for o,c in((0,'e0f0f0'),(1,'70d8d0'),(5,'38a8b0')):
                y=int(round(cy-2+o+2.4*np.sin(k*.62)))
                if k*k+(y-cy)**2<n*n:d.point((cx+k,y),fill=C(c))
    wave(136,304,18);wave(136,64,14)
    # ---- the links
    A=np.array(I);wt=np.array(W_)>0
    for cells in DOCK:
        m=grid(cells);ed=m&~nd.binary_erosion(m)
        if high:
            sh=np.zeros_like(m);sh[5:]=m[:-5];z=sh&~m&wt;A[z]=C('205090');wt[z]=0
            q=np.zeros_like(A);b=yy%6;q[:]=C('b88850');q[b==0]=C('684020');q[b==1]=C('d8b078');q[(b==4)&((xx*7+yy//6*5)%19<3)]=C('987040');q[((xx%16==2)|(xx%16==13))&(b==3)]=C('484038');A[m]=q[m];A[ed]=C('583418');wt[m]=0
        else:
            q=np.zeros_like(A);q[:]=C('2c6098');q[yy%6==0]=C('205090');q[yy%6==1]=C('346ca4');k=m&~((yy%6==3)&((xx*5+yy)%11<3));A[k]=q[k];A[ed]=C('184878');wt[m]=0
    for cells in SAND:
        m=grid(cells);g=nd.binary_dilation(m,iterations=3)&wt;t=2.2*np.sin(xx*.5+yy*.23)+1.6*np.sin(yy*.61+xx*.17)
        dist=nd.distance_transform_edt(m|grid(FLOOR));body=m&(dist>2.2+t*.6)
        if high:
            A[body]=C('58a0b8');k=body&(np.sin(xx*.45+yy*.9)>.55);A[k]=C('70b0b8');wt[body]=0
        else:
            A[g&(t>-1.5)]=C('90d8e8');wt[g&(t>-1.5)]=0;A[m]=C('c0a068');wt[m]=0;A[body]=C('e8d8a0');k=body&(np.sin(xx*.5+yy*.95+np.sin(xx*.2)*2)>.82);A[k]=C('d0b878');r=np.random.RandomState(4).rand(*m.shape);A[body&(r>.985)]=C('f8f0d0')
    I=Image.fromarray(A);d=ImageDraw.Draw(I);W_=Image.fromarray((wt*255).astype(np.uint8));dw=ImageDraw.Draw(W_)
    def both(fn,*a,**k):getattr(d,fn)(*a,**k);k2=dict(k);k2['fill']=0;getattr(dw,fn)(*a,**k2)
    # floats on a line, buoys, water plants
    for x0,y0,n in((112,184+80,7),(98,150,5),(224,118 if 0 else 260,0),(150,152,0)):
        for i in range(n):
            both('ellipse',(x0+i*10,y0,x0+i*10+6,y0+5),fill=C('b03038') if i%2 else C('a8b8c8'));both('ellipse',(x0+i*10+1,y0,x0+i*10+5,y0+3),fill=C('e85858') if i%2 else C('f8f8f8'));
            if i<n-1:both('line',(x0+i*10+7,y0+3,x0+i*10+9,y0+3),fill=C('d8f4f8'))
    # ---- the wheels
    for x,y in WHEEL:
        X,Y=x*16,y*16;c=C('50e0f0') if high else C('f8c040');d.ellipse((X+1,Y+10,X+14,Y+15),fill=C('88a8b8'));d.rectangle((X+6,Y+6,X+9,Y+14),fill=C('184868'));d.rectangle((X+7,Y+7,X+8,Y+13),fill=C('98b8c8'))
        d.ellipse((X+1,Y-3,X+14,Y+10),fill=C('701820'));d.ellipse((X+2,Y-2,X+13,Y+9),fill=C('e85858'));d.ellipse((X+4,Y,X+11,Y+7),fill=C('701820'));d.ellipse((X+5,Y+1,X+10,Y+6),fill=c)
        for q in((X+7,Y-1,X+8,Y),(X+7,Y+7,X+8,Y+8),(X+3,Y+3,X+4,Y+4),(X+11,Y+3,X+12,Y+4)):d.rectangle(q,fill=C('f8b0a8'))
        if high:d.polygon([(X+7,Y+2),(X+8,Y+2),(X+9,Y+4),(X+6,Y+4)],fill=C('184868'))
        else:d.polygon([(X+7,Y+5),(X+8,Y+5),(X+9,Y+3),(X+6,Y+3)],fill=C('184868'))
    # potted palms at the entrance and by the leader
    for X,Y in((35,298),(222,298),(52,46),(206,46)):
        d.ellipse((X+1,Y+17,X+13,Y+21),fill=C('88a8b8'));d.polygon([(X+2,Y+11),(X+12,Y+11),(X+11,Y+19),(X+3,Y+19)],fill=C('184868'));d.polygon([(X+3,Y+12),(X+11,Y+12),(X+10,Y+18),(X+4,Y+18)],fill=C('38a8b0'));d.line((X+3,Y+12,X+11,Y+12),fill=C('70d8d0'))
        for dx,dy in((-6,2),(-5,6),(0,-3),(5,6),(6,2),(3,-2),(-3,-2)):
            d.line((X+7,Y+10,X+7+dx,Y+6+dy-2),fill=C('186048'),width=3);d.line((X+7,Y+9,X+7+dx,Y+5+dy-2),fill=C('48b868'))
    # ---- back wall: windows into the open sea
    d.rectangle((0,0,W*16,47),fill=C('285878'));dw.rectangle((0,0,W*16,47),fill=0)
    d.rectangle((0,0,W*16,4),fill=C('183850'));d.line((0,5,W*16,5),fill=C('88a8b8'));d.rectangle((0,42,W*16,44),fill=C('38a8b0'));d.line((0,41,W*16,41),fill=C('70d8d0'));d.rectangle((0,45,W*16,47),fill=C('184868'))
    r=np.random.RandomState(9)
    for x0 in(8,72,152,216):
        x1=x0+47;d.rounded_rectangle((x0-2,7,x1+2,39),4,fill=C('183850'));d.rounded_rectangle((x0-1,8,x1+1,38),3,fill=C('88a8b8'))
        for y in range(10,37):d.line((x0+1,y,x1-1,y),fill=C(('58c0e0','48a8d8','3890c8','3078b8','2868a8')[min(4,(y-10)//5)]))
        for k in range(3):
            q=x0+6+k*15;d.polygon([(q,10),(q+5,10),(q-1,36),(q-4,36)] if 0 else [(q,10),(q+4,10),(q+1,26),(q-1,26)],fill=C('70c8e8'))
        d.rectangle((x0+1,34,x1-1,36),fill=C('d0b878'))
        for k in range(5):
            q=x0+4+r.randint(0,40);h=r.randint(5,13)
            for t in range(h):d.point((q+(t//2)%2,34-t),fill=C('48b868'));d.point((q+1+(t//2)%2,34-t),fill=C('186048'))
        for k in range(3):
            fx,fy=x0+6+k*14+r.randint(-2,3),14+r.randint(0,14);c=[C('f8a040'),C('f8e060'),C('f078a0')][(k+x0//8)%3];d.ellipse((fx,fy,fx+6,fy+3),fill=c);d.polygon([(fx+6,fy+1),(fx+8,fy-1),(fx+8,fy+4)],fill=c);d.point((fx+1,fy+1),fill=C('183850'))
        for q in(12,14):d.line((x1-10+q-12,10,x1-16+q-12,20),fill=C('b0e8f8'))
    # the falls behind the leader
    d.rectangle((118,5,153,47),fill=C('183850'));d.rectangle((120,6,151,46),fill=C('3078c0'));I.paste(Image.fromarray(fall(0)),(120,8));d.rectangle((120,40,151,46),fill=C('70c0e8'))
    for x in range(120,152,3):d.ellipse((x,42+(x%2),x+5,47),fill=C('d8f4f8'))
    # way out
    d.rectangle((112,327,159,335),fill=C('184868'));d.rectangle((114,329,157,335),fill=C('e85858'));d.line((114,329,157,329),fill=C('f8b0a8'))
    return np.array(I),np.array(W_)>0
if __name__=='__main__':
    A,B=scene(True)[0],scene(False)[0];o=np.concatenate([A,np.zeros((H*16,8,3),np.uint8),B],1);Image.fromarray(o).resize((o.shape[1]*3,o.shape[0]*3),0).save('/tmp/fr/tg.png')
