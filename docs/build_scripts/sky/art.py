"""jet pack on the two heroes, its flame, the storm clouds, the battle background"""
import numpy as np,sys,os
from PIL import Image
from scipy import ndimage as nd
R='/home/claude/repo/';J='/home/claude/w/jet/graphics/'
G=R+'graphics/object_events/pics/people/multiverse_test/';PD=R+'graphics/object_events/palettes/'
C=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
def pal(p):return np.array([[int(v) for v in l.split()] for l in open(p).read().replace('\r','').split('\n')[3:19]],np.uint8)
def wpal(p,L):open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in list(L)+[(0,0,0)]*(16-len(L))))
def save(a,p,L):i=Image.fromarray(a.astype(np.uint8),'P');q=[int(v) for c in L for v in c];i.putpalette(q+[0]*(48-len(q)));i.save(p,bits=4)
LAST={}
for s in('male','female'):
    a=np.array(Image.open(G+f'multiverse_{s}_surfing.png'))%16;P=pal(PD+f'multiverse_{s}_surfing.pal');k=Image.open(J+f'multiverse_{s}_aquadrive.png');K=np.array(k)%16;KP=np.array(k.getpalette()).reshape(-1,3)[:16]
    glow=(6,5) if s=='male' else (15,7)
    use=[1,6,14,15,12]+list(glow) if s=='female' else [1,8,14,15,13,12,5]+[7]
    use=[u for u in use if u<16]
    o=a.copy()
    for f in range(6):
        for y in range(32):
            for x in range(f*32,f*32+32):
                if K[y,x]==0:continue
                box=f in(2,3) and 26<=y and 10<=x-f*32<=21
                if a[y,x]==0 or box:
                    c=KP[K[y,x]].astype(int);u=np.array(use);d=((P[u].astype(int)-c)**2).sum(1);o[y,x]=u[d.argmin()]
    LAST[s]=(o,P);save(o,G+f'multiverse_{s}_jet.png',P)
# ---- flame: three directions, three flickers, 64x32 each; the hero's middle is (32,8) in it
FP=[C(h) for h in('f800f8','f8f8f8','c8f0f8','78d0f8','3898f0','2060c8','183888')]
def tongue(a,x0,y0,dx,dy,ln,w,sd):
    """a drop of fire from the nozzle (x0,y0) along (dx,dy)"""
    q=np.random.RandomState(sd);n=np.hypot(dx,dy);dx,dy=dx/n,dy/n
    for y in range(32):
        for x in range(64):
            t=((x-x0)*dx+(y-y0)*dy)/ln;u=abs((x-x0)*-dy+(y-y0)*dx)
            if t<-.05 or t>1:continue
            r=w*(1-t)**.75*(1+.25*np.sin(t*9+sd));
            if u<=r:
                v=u/max(r,.6)*.55+t*.75;k=1+min(5,int(v*6.2));a[y,x]=k if a[y,x]==0 else min(a[y,x],k)
    for i in range(3):
        t=.85+q.rand()*.4;x,y=int(x0+dx*ln*t+q.randint(-2,3)*abs(dy)),int(y0+dy*ln*t+q.randint(-1,2)*abs(dx))
        if 0<=x<64 and 0<=y<32 and a[y,x]==0:a[y,x]=4+q.randint(0,2)
def flames():
    F=[]
    for d in range(3):
        for k in range(3):
            a=np.zeros((32,64),int);L=(10,7.5,12)[k]
            if d==0:tongue(a,20.5,19,-.25,1,L,2.6,k);tongue(a,42.5,19,.25,1,L,2.6,k+5)
            if d==1:tongue(a,20.5,20,-.12,1,L,3,k);tongue(a,42.5,20,.12,1,L,3,k+5)
            if d==2:tongue(a,41,16.5,1,.55,L*1.35,3,k)
            F.append(a)
    return F
F=flames();save(np.concatenate(F,0),R+'graphics/field_effects/pics/jet_flame.png',FP);wpal(R+'graphics/field_effects/palettes/jet_flame.pal',FP)
# ---- a storm cloud, 64x64
def cloud():
    q=np.random.RandomState(5);SP=[C(h) for h in('f800f8','403860','383058','48406c','585080','6c6494','8880a8','a8a0c0','d0c8e0')];a=np.zeros((64,64),int);yy,xx=np.mgrid[0:64,0:64]
    L=[(11,38,10),(22,27,13),(37,22,13),(50,30,11),(54,42,9),(34,40,17),(20,46,11),(43,47,11),(8,46,7)]
    L+=[(q.randint(8,56),q.randint(20,50),q.randint(4,8)) for _ in range(9)]
    base=np.zeros((64,64),bool)
    for x,y,r in L:base|=np.hypot(xx-x,(yy-y)*1.1)<r
    H=np.full((64,64),-1.)
    for x,y,r in sorted(L,key=lambda t:t[1]):
        d=np.hypot(xx-x,(yy-y)*1.1);m=d<r;h=(1-((xx-x+r*.35)**2+((yy-y)*1.1+r*.45)**2)/(r*r*2.4));H=np.where(m,h,H)
    v=H*5.0+1.2-(yy-24)/11.+q.rand(64,64)*.35
    a[base]=np.clip(np.round(v[base]),2,8);e=base&~nd.binary_erosion(base,np.ones((3,3)));a[e]=np.where(yy[e]>34,2,np.clip(a[e]-1,3,6))
    lit=a.copy();bolt=[(31,40),(29,44),(32,45),(28,50),(31,51),(26,58)]                      # second picture: lightning inside
    lit[base&~e]=np.clip(lit[base&~e]+1,2,8);SP+=[C('f8f0a0'),C('f8f8f8')]
    for (x0,y0),(x1,y1) in zip(bolt,bolt[1:]):
        n=max(abs(x1-x0),abs(y1-y0))
        for i in range(n+1):
            x,y=round(x0+(x1-x0)*i/n),round(y0+(y1-y0)*i/n);lit[y,x]=10;lit[y,x+1]=9
    return a,lit,SP
A,Lt,SP=cloud();save(np.concatenate([A,Lt],1),R+'graphics/object_events/pics/misc/storm_cloud.png',SP);wpal(PD+'storm_cloud.pal',SP)
if __name__=='__main__':
    Z=6;w=Image.new('RGB',(1200,1010),(80,144,208))
    def rgba(a,P):P=np.array([tuple(int(v) for v in c) for c in P]+[(0,0,0)]*(16-len(P)),np.uint8);o=np.zeros(a.shape+(4,),np.uint8);o[...,:3]=P[a];o[...,3]=(a>0)*255;return Image.fromarray(o)
    y=4
    for s in('male','female'):
        o,P=LAST[s]
        for i,(f,d,fl) in enumerate(((0,0,0),(2,1,0),(4,2,0),(0,0,2),(2,1,2),(4,2,2))):
            t=Image.new('RGBA',(64,48));g=rgba(F[d*3+fl],FP);t.paste(g,(0,8),g);h=rgba(o[:,f*32:f*32+32],P);t.paste(h,(16,0),h);t=t.resize((192*1,144),0) if 0 else t.resize((64*3,48*3),0);w.paste(t,(4+i*196,y),t)
        t=rgba(o,P).resize((192*Z,32*Z),0);w.paste(t,(4,y+150),t);y+=150+196
    t=rgba(np.concatenate([A,Lt],1),SP).resize((512,256),0);w.paste(t,(4,y),t);w.save('/tmp/fr/c.png')
