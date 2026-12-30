import numpy as np
from PIL import Image
R='/home/claude/repo/'
PAL={'male':dict(K=1,D=4,M=3,L=15,C=5,B=12,X=6,W=13),'female':dict(K=1,D=5,M=3,L=14,C=7,B=15,X=4,W=12)}
def near(s,rgb):
    p=np.array(Image.open(R+f'graphics/object_events/pics/people/multiverse_test/multiverse_{s}_surfing.png').getpalette()[:48]).reshape(-1,3).astype(int);return int(np.abs(p-rgb).sum(1)[1:].argmin())+1
COL={'male':dict(K=(16,0,0),D=(40,32,48),M=(56,72,88),L=(80,88,96),C=(16,136,152),B=(40,208,224),X=(24,88,112),W=(232,232,224)),'female':dict(K=(16,0,0),D=(56,32,56),M=(56,72,88),L=(88,96,104),C=(208,56,160),B=(248,88,200),X=(120,24,88),W=(232,232,224))}
PAL={s:{k:near(s,v) for k,v in d.items()} for s,d in COL.items()};print(PAL)
def frame(view):
    g=np.full((32,32),'.',object);Y,X=np.mgrid[0:32,0:32];x=X-15.5
    def deck(dy):
        if view=='w':return (np.abs(x)/14.6)**3.2+(np.abs(Y-20.5-dy)/4.6)**2.4<=1
        t=(Y-12-dy)/15.
        w=np.where((t>=0)&(t<=1),6.2*(1-np.abs(2*t-1)**3.4)**.55+1.6,0)
        return (t>=0)&(t<=1)&(np.abs(x)<=w)
    top=deck(0);side=(deck(1)|deck(2)|deck(3))&~top
    glow=(deck(4)|deck(5))&~top&~side
    g[glow&((X+Y)%2==0)]='C';g[side]='X'
    low=side&~np.pad(side|top,((0,1),(0,0)))[1:];g[low]='B'          # light strip along the bottom
    g[top]='D'
    e=np.pad(top,1);rim=top&~(e[:-2,1:-1]&e[2:,1:-1]&e[1:-1,:-2]&e[1:-1,2:]);g[rim]='K'
    e2=np.pad(top&~rim,1);r2=(top&~rim)&~(e2[:-2,1:-1]&e2[2:,1:-1]&e2[1:-1,:-2]&e2[1:-1,2:])
    if view=='w':
        g[r2&(Y<20)]='L';g[r2&(Y>=20)]='M'
        g[top&~rim&~r2&(np.abs(Y-20.5)<1)&(np.abs(x)>8.5)]='B';g[(np.abs(Y-20.5)<2.1)&(X>=27)&(X<=28)&top&~rim]='W'     # thruster at the back (faces left)
        g[top&(Y==20)&(X>=3)&(X<=5)]='B'
    else:
        g[r2&(x<0)]='L';g[r2&(x>0)]='M';nose=(Y>=22) if view=='s' else (Y<=17)
        g[top&~rim&~r2&(np.abs(x)<1)]='C';g[top&~rim&nose&(np.abs(x)<1)]='B'
        if view=='n':g[(Y>=24)&(Y<=25)&(np.abs(np.abs(x)-3.5)<1.1)&top]='W'
        else:g[(Y>=14)&(Y<=15)&(np.abs(np.abs(x)-3.5)<1.1)&top&~rim]='W'
    return g
F=[frame(v) for v in 'snw']
for s,p in PAL.items():
    a=np.concatenate([np.vectorize(lambda c:p.get(c,0))(f) for f in F],1).astype(np.uint8);im=Image.fromarray(a)
    src=Image.open(R+f'graphics/object_events/pics/people/multiverse_test/multiverse_{s}_surfing.png');im.putpalette(src.getpalette()[:48]);im.save(R+f'graphics/field_effects/pics/hoverboard_{s}.png',bits=4)
W=Image.new('RGB',(1000,420),(72,144,216))
for j,s in enumerate(PAL):
    b=Image.open(R+f'graphics/field_effects/pics/hoverboard_{s}.png');h=Image.open(R+f'graphics/object_events/pics/people/multiverse_test/multiverse_{s}_surfing.png');z=5
    def pt(i,box,x,y):
        a=np.array(i)[:,box:box+32];pal=np.array(i.getpalette()[:48]).reshape(-1,3).astype(np.uint8);r=Image.fromarray(pal[a]).resize((160,160),0);W.paste(r,(x,y),Image.fromarray(((a>0)*255).astype(np.uint8)).resize((160,160),0))
    for k in range(3):pt(b,k*32,k*165,j*205+8*z-10);pt(h,k*64,k*165,j*205-10);pt(b,k*32,500+k*165,j*205+20)
W.save('/tmp/fr/hb.png')
