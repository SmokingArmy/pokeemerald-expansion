# Land riding frames for the hoverboard: 27 frames of 64x64, same order as the trick bike
import numpy as np, sys
from PIL import Image
sys.argv=['x']
src=open('hb.py').read().split("F=[frame(v)")[0];exec(src)
D=R+'graphics/object_events/pics/people/multiverse_test/multiverse_%s_%s.png'
def load(s,n):
    im=Image.open(D%(s,n));return np.array(im),np.array(im.getpalette()[:48]).reshape(-1,3)
def shift(a,dx,dy):
    o=np.zeros_like(a);h,w=a.shape;ys,xs=np.nonzero(a)
    ny,nx=ys+dy,xs+dx;k=(ny>=0)&(ny<h)&(nx>=0)&(nx<w);o[ny[k],nx[k]]=a[ys[k],xs[k]];return o
def lean(a,k,foot=55):   # move rows sideways in whole pixels, feet stay put
    o=np.zeros_like(a)
    for y in range(64):
        d=int(round((foot-y)*k));o[y]=np.roll(a[y],d)
    return o
def build(s):
    p=PAL[s];sp,pal=load(s,'surfing');nm,np_=load(s,'normal')
    m=[0]+[int(np.abs(pal.astype(int)-c.astype(int)).sum(1)[1:].argmin())+1 for c in np_[1:]];nm=np.array(m)[nm]
    riders={'s':(nm[:,0:32],sp[:,0:32]),'n':(nm[:,32:64],sp[:,64:96]),'w':(nm[:,224:256],sp[:,128:160])}
    B={v:np.vectorize(lambda c:p.get(c,0))(frame(v)) for v in 'snw'}
    C,X,K=p['C'],p['X'],p['K']
    def board(v,tilt=0,ph=0,fl=0):
        g=np.zeros((64,64),int)
        b=B[v].copy();gl=np.zeros((32,32),bool)
        Y,Xx=np.mgrid[0:32,0:32]
        dots=(b==C)&(Y>(25 if v=='w' else 28))&(np.pad(b,((0,1),(0,0)))[1:]!=X)
        g[32:,16:48]=b
        if ph:                                         # glow flickers while moving
            low=np.zeros((64,64),bool);low[32:,16:48]=dots
            g[low]=0;l2=np.roll(low,1,1)&(g==0);g[l2]=C
        if v=='w' and tilt:                            # nose is on the left
            o=np.zeros_like(g)
            for x in range(16,48):
                t=(47-x)/31. if tilt>0 else (x-16)/31.
                o[:,x]=np.roll(g[:,x],-int(round(t*abs(tilt))))
            g=o
        elif tilt:                                     # nose/tail lifted: deck looks shorter, more light under it
            near=(tilt>0)==(v=='s');n=abs(tilt);o=np.zeros_like(g);q=32+12;rows=list(range(q,q+16))
            keep=[r for i,r in enumerate(rows) if not (6<=i<6+n)]
            if near:
                for i,r in enumerate(keep):o[q+i]=g[r]
                e=q+len(keep)
                for j in range(3):o[e+j]=g[q+16+j]
                w=np.nonzero(o[e+1])[0]
                for j in range(3,3+n-1):
                    for x in w[2:-2]:
                        if (x+j)%2==0:o[e+j,x]=C if j%2 else X
            else:
                for i,r in enumerate(keep[::-1]):o[q+15-i-0]=g[r]
                o[q+16:]=g[q+16:]
                o=np.where(o>0,o,0)
            g=o
        if v=='w' and fl:                              # thruster flame behind the board
            y0=52+(0 if tilt<=0 else 0)-(abs(tilt) if tilt<0 else 0);W_=p['W'];L=p['C']
            for i in range(fl):
                x=48+i;h=1 if i<fl*.55 else 0
                for d in range(-h,h+1):
                    g[y0+d,x]=W_ if (i<2 and d==0) else (L if (d==0 or i<fl*.35) else X)
        return g
    def fr(v,pose=0,tilt=0,ph=0,fl=0,dy=0,k=0,dx=0):
        g=board(v,tilt,ph,fl);r=np.zeros((64,64),int);r[24:56,16:48]=riders[v][pose]
        r=lean(shift(r,dx,dy),k) if k else shift(r,dx,dy)
        return np.where(r>0,r,g)
    F=[fr('s'),fr('n'),fr('w'),
       fr('s',1,0,1,dy=1),fr('s',1),fr('n',1,0,1,dy=1),fr('n',1),fr('w',1,0,1,7,dy=1),fr('w',1,0,0,11),
       fr('s',1,2,dy=-1),fr('s',1,4,dy=-2),fr('s',1,-2),fr('s',1,-4,dy=1),
       fr('n',1,2),fr('n',1,4,dy=1),fr('n',1,-2,dy=-1),fr('n',1,-4,dy=-2),
       fr('w',1,4,0,0,dy=-2,k=.05),fr('w',1,8,0,0,dy=-4,k=.12,dx=1),fr('w',1,-4,0,0,dy=-2,k=-.05),fr('w',1,-8,0,0,dy=-4,k=-.12,dx=-1),
       fr('s',1,4,1,dy=-1),fr('s',1,4,dy=-2),fr('n',1,4,1,dy=2),fr('n',1,4,dy=1),fr('w',1,8,1,7,dy=-3,k=.12,dx=1),fr('w',1,8,0,11,dy=-4,k=.12,dx=1)]
    a=np.concatenate(F,1).astype(np.uint8);im=Image.fromarray(a);im.putpalette([int(c) for c in pal.reshape(-1)])
    im.save(D%(s,'hoverboard'),bits=4);return im
if 1:
    W=Image.new('RGB',(9*64*3,6*56*3),(140,190,120))
    for j,s in enumerate(('male','female')):
        im=build(s);a=np.array(im);pal=np.array(im.getpalette()[:48]).reshape(-1,3).astype(np.uint8)
        for i in range(27):
            f=a[8:,i*64:i*64+64];W.paste(Image.fromarray(pal[f]).resize((192,168),0),(i%9*192,(j*3+i//9)*168),Image.fromarray(((f>0)*255).astype(np.uint8)).resize((192,168),0))
    W.save('/tmp/fr/ride.png')
