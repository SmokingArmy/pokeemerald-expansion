import numpy as np
from PIL import Image
S=6;N=64
yy,xx=np.mgrid[0:N*S,0:N*S];X=(xx+.5)/S;Y=(yy+.5)/S
R='/home/claude/repo/graphics/pokemon/omnexion/'
rp=lambda p:[tuple(map(int,l.split())) for l in open(p).read().replace('\r','').split('\n')[3:19]]
PAL=rp(R+'overworld_normal.pal')
BODY=(2,2,3,4);ARM=(4,5,6,7);PUR=(8,9,10,12);BLU=(13,13,14,15);TAIL=(13,8,9,10)
class C:
    def __init__(s):s.a=np.zeros(X.shape,np.uint8)
    def fill(s,m,v):s.a[m]=v
    def part(s,sd,shade,ramp,th=(-.25,.35,.72),edge=1,w=.95):   # sd: signed distance (native px), shade: -1..1
        if w>0:s.a[(sd<w)&(sd>=0)]=edge
        m=sd<0;v=np.full(X.shape,ramp[0],np.uint8)
        for t,c in zip(th,ramp[1:]):v[shade>t]=c
        s.a[m]=v[m]
    def limb(s,P,ramp,th=(-.25,.35,.72),edge=1,w=.95,lx=-.55,ly=-.8):  # P: [(x,y,r)...]
        sd=np.full(X.shape,99.);sh=np.zeros(X.shape)
        for (x0,y0,r0),(x1,y1,r1) in zip(P[:-1],P[1:]):
            dx,dy=x1-x0,y1-y0;t=np.clip(((X-x0)*dx+(Y-y0)*dy)/(dx*dx+dy*dy+1e-9),0,1);r=r0+(r1-r0)*t;ux,uy=X-x0-t*dx,Y-y0-t*dy;d=np.hypot(ux,uy)-r;m=d<sd;sd=np.where(m,d,sd);sh=np.where(m,(ux*lx+uy*ly)/np.maximum(r,.3),sh)
        s.part(sd,sh,ramp,th,edge,w);return sd
    def poly(s,P,ramp,edge=1,w=.95,g=None,th=(-.25,.35,.72)):
        P=np.array(P,float);sd=np.full(X.shape,99.);ins=np.zeros(X.shape,bool)
        for (x0,y0),(x1,y1) in zip(P,np.roll(P,-1,0)):
            dx,dy=x1-x0,y1-y0;t=np.clip(((X-x0)*dx+(Y-y0)*dy)/(dx*dx+dy*dy+1e-9),0,1);sd=np.minimum(sd,np.hypot(X-x0-t*dx,Y-y0-t*dy));c=((y0>Y)!=(y1>Y))&(X<(x1-x0)*(Y-y0)/(y1-y0+1e-12)+x0);ins^=c
        sd=np.where(ins,-sd,sd);cx,cy=P.mean(0);h=max(np.ptp(P[:,0]),np.ptp(P[:,1]))/2
        s.part(sd,((X-cx)*-.55+(Y-cy)*-.8)/h if g is None else g,ramp,th,edge,w);return sd
    def ring(s,x,y,rx,ry,col=11,t=.85,rot=0,hi=None,back=None):
        u=(X-x)*np.cos(rot)+(Y-y)*np.sin(rot);v=-(X-x)*np.sin(rot)+(Y-y)*np.cos(rot);e=np.hypot(u/rx,v/ry);d=np.abs(e-1)*min(rx,ry);m=d<t/2
        if back is not None:m&=(v>0) if not back else (v<=0)
        s.a[m]=col
        if hi:s.a[m&(u<-.2*rx)&(v<.3*ry)]=hi
    def dot(s,x,y,r,c):s.a[np.hypot(X-x,Y-y)<r]=c
    def orb(s,x,y,r,glow=0,rot=-.25,rx=6.1):
        s.ring(x,y,rx,2.0,1,2.6,rot,back=True);s.ring(x,y,rx,2.0,15,1.05,rot,back=True)
        d=np.hypot(X-x,Y-y);s.a[d<r+.95]=1;s.a[d<r]=8;s.a[np.hypot(X-x+.5,Y-y+.5)<r*.86]=9;s.a[np.hypot(X-x+.6,Y-y+.7)<r*.62]=10;s.a[np.hypot(X-x+.6,Y-y+.7)<r*(.42 if not glow else .55)]=12;s.a[np.hypot(X-x+.6,Y-y+.7)<r*.26]=7
        s.ring(x,y,rx,2.0,1,2.4,rot,back=False);s.ring(x,y,rx,2.0,15,1.15,rot,hi=7,back=False)
    def mane(s,P,t):       # ribbon of galaxy: purple rim, blue heart, cyan stream
        s.limb(P,PUR,(-.5,.0,.62),w=.95);Q=[(x,y+.35,r*.62) for x,y,r in P[1:-1]]
        if len(Q)>1:s.limb(Q,(13,13,14,15),(-.2,.3,.8),w=0)
    def out(s):
        a=s.a;b=a.reshape(N,S,N,S).transpose(0,2,1,3).reshape(N,N,-1);o=np.zeros((N,N),np.uint8);best=np.zeros((N,N))
        wt=np.ones(16);wt[[7,11,12,15]]=1.35;wt[0]=1.05
        for v in range(16):
            c=(b==v).sum(2)*wt[v];m=c>best;o[m]=v;best[m]=c[m]
        # no lone pixels hanging off the outline
        for y in range(1,N-1):
            for x in range(1,N-1):
                if o[y,x] and (o[y-1:y+2,x-1:x+2]>0).sum()<=2:o[y,x]=0
        return o
def leg(c,hip,foot,front,far=False,lift=0):
    (hx,hy,hr),(fx,fy)=hip,foot;fy-=lift
    kx,ky=((hx+fx)/2+(-.9 if front else 1.9)-(lift*.5 if front else 0),(hy+fy)/2-(0 if front else -.4))
    if far:c.limb([(hx,hy,hr*.9),(kx,ky,1.55),(fx,fy-1.4,1.2)],(1,2,2,3));c.limb([(kx*.35+fx*.65,ky*.35+fy*.65-.5,1.15),(fx,fy-1.3,1.25),(fx-1.1,fy-1.0,1.25)],(4,4,5,5))
    else:c.limb([(hx,hy,hr),(kx,ky,1.95),(fx,fy-1.6,1.35)],BODY);c.limb([(kx*.45+fx*.55,ky*.45+fy*.55,1.35),(fx,fy-1.5,1.45),(fx-1.3,fy-1.15,1.5)],ARM)
def side(phase=0,glow=0):   # faces left. phase 0 idle, 1/2 steps
    c=C();b={0:0,1:-1,2:-1}[phase];w={0:0,1:1,2:-1}[phase];B=44+b
    if phase==0 and glow:B+=0
    FL={0:((23,61),(27,60.4),(40.5,61),(44.5,60.4)),1:((19.5,61),(29.5,60),(44,61),(39.5,60)),2:((26.5,61),(20.5,60),(38.5,61),(45,60))}[phase];LF={0:(0,0,0,0),1:(0,2,0,2),2:(0,2,0,2)}[phase]
    # tail and orb behind the body
    tx,ty=46.5+w*.7,31+b+(-1 if glow else 0);c.limb([(42,B+0,2.3),(47,B+1,2.0),(51,B-3,1.7),(50.6+w*.5,B-7.5,1.35),(tx+1.2,ty+3,1.0)],TAIL,(-.4,.25,.8))
    leg(c,(27.5,B+2,3.2),FL[1],True,True,LF[1]);leg(c,(42.5,B+2,3.3),FL[3],False,True,LF[3])
    c.orb(tx,ty,3.0,glow)
    # torso
    c.limb([(25,B+.3,5.0),(30,B+.6,4.5),(35,B+.3,3.7),(40.5,B+.2,4.5)],BODY,(-.1,.45,.85))
    leg(c,(41,B+1.2,3.7),FL[2],False,False,LF[2]);leg(c,(24.6,B+1.5,3.3),FL[0],True,False,LF[0])
    # mane: three ribbons that stream back from the crest
    q=.9*w
    c.mane([(24,B-9,1.9),(28.5,B-11.4+q*.3,2.5),(33,B-10+q,2.4),(37,B-12.2+q,1.7),(39.6,B-14+q*1.3,.7)],0)
    c.mane([(24,B-5.5,2.1),(28.5,B-7.2-q*.3,2.3),(32.5,B-5.8-q*.6,1.7),(36,B-7.6-q,.7)],0)
    # neck and silver bib
    c.limb([(24.2,B-1.8,3.9),(22,B-5.5,2.9),(20.2,B-9.2,2.35)],BODY,(-.1,.5,.9))
    c.limb([(29.5,B-3.6,1.3),(25.5,B-2.7,1.7),(21.6,B-.4,1.9),(20.8,B+2.6,1.0)],ARM,(-.5,.0,.6))
    c.limb([(23.4,B-8.6,.9),(22.6,B-5.6,1.1),(22.4,B-2.6,1.0)],ARM,(-.5,.1,.7),w=.6)
    c.dot(20.6,B+.2,2.25,1);c.dot(20.6,B+.2,1.6,9);c.dot(20.4,B-.1,1.05,12);c.dot(20.2,B-.3,.55,7)
    # rings on shoulder and hip
    c.ring(27.2,B+1.8,1.75,2.3,11,1.0,.1,hi=12 if glow else None);c.ring(41.2,B+1.2,1.9,2.4,11,1.0,-.3,hi=12 if glow else None)
    # head
    hx,hy=17.6,33.2+b
    c.limb([(20.5,hy-1.2,2.0),(25,hy-4.6,1.55),(30.2,hy-7.6,.35)],ARM,(-.4,.1,.65))           # far horn
    c.limb([(19.8,hy-.2,3.0),(17,hy+.5,2.6),(14.2,hy+2.2,1.5),(13.2,hy+2.7,1.1)],BODY,(-.2,.4,.85))
    c.limb([(18.6,hy-2.2,1.9),(23.5,hy-2.7,1.75),(29.2,hy-4.4,.35)],ARM,(-.5,.0,.6))           # near horn
    c.limb([(18.8,hy-2.6,1.2),(16.8,hy-4.6,.9),(17.2,hy-6.4,.3)],ARM,(-.6,-.1,.5))              # brow spike
    c.limb([(21.6,hy+1.6,1.1),(20,hy+3.2,.9),(17.4,hy+3.6,.5)],ARM,(-.4,.2,.8),w=.6)           # jaw plate
    c.ring(17.3,hy-1.1,1.25,1.7,11,.95,.2,hi=12 if glow else None)
    c.dot(15.4,hy+1.5,.95,11);c.dot(15.1,hy+1.3,.55,7)
    return c.out()
def front(phase=0,glow=0):
    c=C();b={0:0,1:-1,2:-1}[phase];w={0:0,1:1,2:-1}[phase];B=46+b;cx=30
    # tail sweeps out to the right with the orb
    ox,oy=43.4+w*.6,36.5+b+(-1 if glow else 0);c.limb([(33,B+2,2.0),(39,B+3.4,1.9),(43.3,B,1.6),(ox+.6,oy+3.4,1.1)],TAIL,(-.4,.25,.8));c.orb(ox,oy,2.9,glow,-.2,5.4)
    # hind legs, half hidden
    for s in(-1,1):c.limb([(cx+s*4.4,B+3,3.2),(cx+s*6.0,B+8,1.7),(cx+s*6.0,59.4,1.5)],(1,2,2,3));c.limb([(cx+s*6.0,58.2,1.1),(cx+s*6.1,59.6,1.4)],(4,4,5,5))
    # mane fans out behind the neck
    for s in(-1,1):
        c.mane([(cx+s*2,B-9,2.4),(cx+s*6.2,B-8+w*s*.5,2.5),(cx+s*8.8,B-5.2+w*s*.7,1.6),(cx+s*9.4,B-2.2,.6)],0)
    # chest
    c.limb([(cx,B-1,5.2),(cx,B+3.4,4.7)],BODY,(-.1,.45,.9))
    for s in(-1,1):
        up=(phase==1 and s<0) or (phase==2 and s>0);fy=61-(2 if up else 0)+(.0);fx=cx+s*3.1
        c.limb([(cx+s*4.0,B+1.6,2.9),(cx+s*3.5,B+7.4,1.95),(fx,fy-1.7,1.55)],BODY);c.limb([(cx+s*3.3,fy-5.2,1.4),(fx,fy-1.8,1.6),(fx,fy-1.2,1.75)],ARM)
        c.ring(cx+s*5.0,B+1.6,1.1,1.9,11,.9,-s*.15,hi=12 if glow else None)
    # silver collar and gem
    c.poly([(cx-5.6,B-4.4),(cx-2.2,B-2.6),(cx,B-1.4),(cx+2.2,B-2.6),(cx+5.6,B-4.4),(cx+3.6,B-.2),(cx,B+4.4),(cx-3.6,B-.2)],ARM,w=.8)
    c.dot(cx,B+.5,2.15,1);c.dot(cx,B+.5,1.55,9);c.dot(cx-.2,B+.2,1.0,12);c.dot(cx-.3,B,.5,7)
    # neck
    c.limb([(cx,B-3.6,2.7),(cx,B-8,2.5)],BODY,(-.1,.5,.9));
    hy=36+b
    for s in(-1,1):
        c.limb([(cx+s*2.6,hy-1.6,1.9),(cx+s*5.6,hy-5.4,1.45),(cx+s*5.2,hy-10.2,.35)],ARM,(-.5,.0,.6))
        c.limb([(cx+s*3.2,hy+.2,1.5),(cx+s*6.6,hy-1.4,1.1),(cx+s*8.8,hy-4.4,.3)],ARM,(-.5,.0,.6))
    c.limb([(cx,hy-.6,3.9),(cx,hy+2.6,2.2),(cx,hy+4.0,1.5)],BODY,(-.2,.4,.85))
    c.limb([(cx,hy-4.2,1.1),(cx,hy-6.4,.3)],PUR,(-.5,.0,.6))
    c.ring(cx,hy-1.6,1.35,1.9,11,.95,0,hi=12 if glow else None)
    for s in(-1,1):c.poly([(cx+s*1.2,hy+2.3),(cx+s*3.3,hy+.9),(cx+s*2.7,hy+2.6)],(11,11,12,12),w=0);c.dot(cx+s*2.1,hy+1.9,.42,7)
    return c.out()
def back(phase=0,glow=0):
    c=C();b={0:0,1:-1,2:-1}[phase];w={0:0,1:1,2:-1}[phase];B=46+b;cx=30;hy=35+b
    for s in(-1,1):
        c.limb([(cx+s*2.6,hy-1.6,1.9),(cx+s*5.6,hy-5.2,1.45),(cx+s*5.2,hy-9.6,.35)],ARM,(-.5,.0,.6));c.limb([(cx+s*3.2,hy+.2,1.5),(cx+s*6.6,hy-1.2,1.1),(cx+s*8.8,hy-4.0,.3)],ARM,(-.5,.0,.6))
    c.limb([(cx,hy-.4,3.9),(cx,hy+2.4,2.9)],BODY,(-.2,.45,.9));c.limb([(cx-2.6,hy-2.8,.8),(cx,hy-3.6,1.1),(cx+2.6,hy-2.8,.8)],ARM,(-.5,.1,.7),w=.6)
    c.limb([(cx,B-7,2.9),(cx,B-2,4.4),(cx,B+3.2,5.0)],BODY,(-.1,.45,.9))
    for s in(-1,1):c.limb([(cx+s*4.6,B+1,2.2),(cx+s*4.4,58.6,1.2)],(1,2,2,3))
    for s in(-1,1):
        up=(phase==1 and s>0) or (phase==2 and s<0);fy=61-(2 if up else 0);fx=cx+s*4.2
        c.limb([(cx+s*3.4,B+4,3.6),(cx+s*4.9,B+8.4,1.9),(fx,fy-1.8,1.5)],BODY);c.limb([(cx+s*4.5,fy-4.6,1.3),(fx,fy-1.7,1.55),(fx,fy-1.2,1.65)],ARM);c.ring(cx+s*4.8,B+4,1.3,2.0,11,.95,s*.2,hi=12 if glow else None)
    # mane falls down the back in three locks
    for s,l in((-1,.0),(1,.0)):c.mane([(cx+s*1.6,hy+.6,1.9),(cx+s*4.2,B-6+w*s*.4,2.5),(cx+s*5.0,B-2.4,2.0),(cx+s*(4.2+w*s*.5),B+1.2,.7)],0)
    c.mane([(cx,hy+.2,2.1),(cx-.6*w,B-6,2.9),(cx+.5*w,B-1.6,2.5),(cx+.9*w,B+2.6,.8)],0)
    ox,oy=41.6+w*.6,43+b+(-1 if glow else 0);c.limb([(cx+.6,B+4.6,2.0),(36,B+8.6,1.9),(41,B+6.4,1.6),(ox+.4,oy+3.4,1.1)],TAIL,(-.4,.25,.8));c.orb(ox,oy,2.9,glow,-.2,5.4)
    return c.out()
def frames():
    L=[side(p) for p in(0,1,2)]+[side(0,1)];mir=lambda a:a[:,::-1]
    F=[front(p) for p in(0,1,2)];K=[back(p) for p in(0,1,2)]
    return F+K+L[:3]+[mir(q) for q in L[:3]]+[front(0,1),back(0,1),L[3],mir(L[3])]
if __name__=='__main__':
    FR=frames();old=np.array(Image.open(R+'overworld.png'))&15;W=Image.new('RGB',(1536,1130),(120,176,120))
    def put(a,P,x,y,z):
        im=np.array(P,np.uint8)[a];W.paste(Image.fromarray(im).resize((a.shape[1]*z,a.shape[0]*z),0),(x,y),Image.fromarray(((a>0)*255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),0))
    for i,k in enumerate((0,3,6)):put(FR[k][20:64,4:64],PAL,10+i*500,0,8)
    for i in range(16):put(FR[i],PAL,(i%8)*190,360+(i//8)*180,3);
    g=R+'../dialga/';d=np.array(Image.open(g+'overworld.png'))&15;G='/home/claude/repo/graphics/object_events/';p=np.array(Image.open(G+'pics/people/multiverse_test/multiverse_male_normal.png'))&15
    y=760
    for i,(a,P) in enumerate(((p[:,64:96],rp(G+'palettes/multiverse_male_normal.pal')),(FR[6],PAL),(old[:,384:448],PAL),(d[:,256:320],rp(g+'overworld_normal.pal')))):
        ys=np.where(a>0)[0];put(a[:ys.max()+1],P,[0,190,560,930][i],y+360-(ys.max()+1)*5-20,5 if a.shape[0]==32 else 5)
    for i,a in enumerate((FR[0],old[:,0:64])):put(a,PAL,1230+i*150,820,3)
    W.save('/tmp/fr/om.png');np.save('/home/claude/w/om/fr.npy',np.array(FR))
