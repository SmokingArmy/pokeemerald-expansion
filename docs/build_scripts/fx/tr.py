import sys;sys.path.insert(0,'/home/claude/w/fx')
import numpy as np
from PIL import Image
Z=6
def dn(a,z=Z):
    h,w=a.shape;b=a.reshape(h//z,z,w//z,z).transpose(0,2,1,3).reshape(h//z,w//z,-1);o=np.zeros(b.shape[:2],np.uint8);m=np.zeros(b.shape[:2])
    for v in range(16):
        c=(b==v).sum(2);k=c>m;o[k]=v;m[k]=c[k]
    return o
# tunnel: 240x160, colours 1-13 run along a spiral, so turning the palette flies through it
y,x=np.mgrid[0:160*3,0:240*3];x=(x+.5)/3-120;y=(y+.5)/3-80;r=np.hypot(x,y)+.01;a=np.arctan2(y,x)
u=np.log(r)*9.5+a/(2*np.pi)*26+1.1*np.sin(3*a+np.log(r)*5)
T=(np.floor(u)%13+1).astype(np.uint8);T[r<5+1.2*np.sin(6*a)]=14
T=dn(T,3)
TP=[(0,0,0),(8,8,32),(16,8,56),(32,16,88),(56,24,128),(96,32,168),(152,40,192),(216,64,192),(168,56,208),(88,56,200),(40,96,216),(32,56,160),(16,32,104),(8,16,64),(232,248,248),(0,0,0)]
TP2=[(0,0,0),(32,8,16),(56,8,32),(88,16,48),(136,24,56),(184,32,64),(232,72,56),(248,144,56),(232,64,96),(168,40,136),(104,32,144),(64,24,112),(40,16,72),(32,8,40),(248,248,224),(0,0,0)]
# emblem 128x128, mirrored left/right
y,x=np.mgrid[0:128*Z,0:128*Z];x=np.abs((x+.5)/Z-64);y=(y+.5)/Z-64;r=np.hypot(x,y);a=np.arctan2(y,x)
E=np.zeros(x.shape,np.uint8)
EP=[(0,248,0),(8,8,24),(16,24,72),(24,72,152),(40,152,224),(120,232,248),(240,248,248),(56,16,88),(120,32,136),(208,56,160),(248,144,208),(48,56,96),(96,112,160),(168,184,216),(248,216,120),(16,16,48)]
def star(R,w,ph=0):
    k=np.abs(np.cos(2*(a+ph)));return r<R*np.where(k>0,k**w,0)
E[star(62,9)]=1;E[star(59.5,11)]=4;E[star(56,20)]=5
E[star(52,7,np.pi/4)]=1;E[star(49,9,np.pi/4)]=8;E[star(46,16,np.pi/4)]=10
E[r<46]=1
ring=(r<44.5)&(r>33.5);E[ring&(y<0)]=9;E[ring&(y>=0)]=4
sh=(r-39)/5.5
E[ring&(y<0)&(sh>.35)]=8;E[ring&(y<0)&(sh<-.25)&(sh>-.75)]=10;E[ring&(y>=0)&(sh>.35)]=3;E[ring&(y>=0)&(sh<-.25)&(sh>-.75)]=5
E[(np.abs(y)<6.2)&(r<46)&(r>31)]=1;E[(np.abs(y)<4.4)&(r<44.5)&(r>33.5)]=12;E[(y<-1)&(y>-4.4)&(r<44.5)&(r>33.5)]=13
for q in(-60,-30,30,60):
    px,py=39*np.cos(np.radians(q)),39*np.sin(np.radians(q));E[np.hypot(x-px,y-py)<2.6]=1;E[np.hypot(x-px,y-py)<1.7]=6
inn=r<31.5;E[inn]=15
g=np.log(r+1)*6.2-np.abs(a)*1.35;E[inn&(np.sin(g*1.6)>.15)]=7;E[inn&(np.sin(g*1.6)>.72)]=8
E[(r<32)&(r>30.6)]=2
E[(np.abs(y)<3.4)&(r<32)]=1;E[(np.abs(y)<1.9)&(r<32)]=12
E[r<15.5]=1;E[(r<13.8)]=12;E[(r<13.8)&(x*0-y>1.5)]=13;E[r<10.6]=1;E[r<9.2]=3;E[r<7.6]=4;E[r<5.6]=5;E[r<3.4]=6
s4=star(12.5,5);E[s4&(r<9.2)]=6
rng=np.random.RandomState(3)
for k in range(9):
    q=rng.uniform(-1.4,1.4);d=rng.uniform(18,28)
    if abs(d*np.sin(q))>6:E[np.hypot(x-d*np.cos(q),y-d*np.sin(q))<.75]=5 if k%2 else 10
E=dn(E)
# word: 128x32
W=np.zeros((32*Z,128*Z),np.uint8);yy,xx=np.mgrid[0:32*Z,0:128*Z];xx=(xx+.5)/Z;yy=(yy+.5)/Z
G={'M':[(0,1,0,0),(0,0,.5,.6),(.5,.6,1,0),(1,0,1,1)],'U':[(0,0,0,.8),(0,.8,.2,1),(.2,1,.8,1),(.8,1,1,.8),(1,.8,1,0)],'L':[(0,0,0,1),(0,1,1,1)],'T':[(0,0,1,0),(.5,0,.5,1)],'I':[(.5,0,.5,1)],'V':[(0,0,.5,1),(.5,1,1,0)],'E':[(1,0,0,0),(0,0,0,1),(0,1,1,1),(0,.5,.8,.5)],'R':[(0,1,0,0),(0,0,.8,0),(.8,0,1,.2),(1,.2,1,.38),(1,.38,.8,.55),(.8,.55,0,.55),(.5,.55,1,1)],'S':[(1,0,.2,0),(.2,0,0,.2),(0,.2,0,.35),(0,.35,.2,.5),(.2,.5,.8,.5),(.8,.5,1,.65),(1,.65,1,.8),(1,.8,.8,1),(.8,1,0,1)]}
D=np.full(xx.shape,99.);wd=dict(I=2.5,M=10.5);tot=sum(wd.get(c,8.2) for c in 'MULTIVERSE')+9*3.9;X=64-tot/2
for c in 'MULTIVERSE':
    w=wd.get(c,8.2);sk=lambda t:(.5-t)*3
    for x0,y0,x1,y1 in G[c]:
        ax,ay,bx,by=X+x0*w+sk(y0),9+y0*13.5,X+x1*w+sk(y1),9+y1*13.5;dx,dy=bx-ax,by-ay;t=np.clip(((xx-ax)*dx+(yy-ay)*dy)/max(dx*dx+dy*dy,1e-6),0,1);D=np.minimum(D,np.maximum(np.abs(xx-ax-t*dx),np.abs(yy-ay-t*dy)))
    X+=w+3.9
W[D<3.3]=1;W[D<1.55]=4;t=(yy-7.5)/16.5;W[(D<1.55)&(t<.62)]=5;W[(D<1.55)&(t<.3)]=6;W[(D<1.55)&(t>.86)]=9
W=dn(W)
if __name__=='__main__':
    R='/home/claude/repo/graphics/battle_transitions/'
    def pal(p,P):open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in P))
    def sv(f,a,P):im=Image.fromarray(a,'P');im.putpalette([v for c in P for v in c]);im.save(f,bits=4)
    # the tunnel is stored tile by tile in reading order: 30x20 tiles
    sv(R+'multiverse_tunnel.png',T,TP);pal(R+'multiverse_wild.pal',TP);pal(R+'multiverse_trainer.pal',TP2)
    assert (E==E[:,::-1]).mean()>.99
    sv(R+'multiverse_emblem.png',E[:,:64],EP);sv(R+'multiverse_word.png',np.concatenate([W[:,:64],W[:,64:]]),EP);pal(R+'multiverse_emblem.pal',EP)
    V=Image.new('RGB',(1460,970))
    for k,P in enumerate((TP,TP2)):
        t=Image.fromarray(T,'P');t.putpalette([v for c in P for v in c]);b=t.convert('RGB').resize((720,480),0)
        e=np.concatenate([E[:,:64],E[:,:64][:,::-1]],1);
        for q,ox,oy in((e,56,2),(W,56,124)):
            m=Image.fromarray(((q>0)*255).astype(np.uint8)).resize((q.shape[1]*3,q.shape[0]*3),0);i=Image.fromarray(q,'P');i.putpalette([v for c in EP for v in c]);b.paste(i.convert('RGB').resize(m.size,0),(ox*3,oy*3),m)
        V.paste(b,(k*730,0));V.paste(t.convert('RGB').resize((720,480),0),(k*730,488))
    V.save('/tmp/fr/tn.png')
