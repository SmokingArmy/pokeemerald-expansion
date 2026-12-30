import numpy as np,math
from PIL import Image
W,H=256,112
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
BY=np.tile(B4,(H//4,W//4));Y,X=np.mgrid[0:H,0:W].astype(float)
def noise(seed,sx,sy):
    r=np.random.RandomState(seed);gx,gy=int(W/sx)+3,int(H/sy)+3;g=r.rand(gy,gx);u,v=X/sx,Y/sy;i,j=u.astype(int),v.astype(int);a,b=u-i,v-j;a=a*a*(3-2*a);b=b*b*(3-2*b)
    return (g[j,i]*(1-a)+g[j,i+1]*a)*(1-b)+(g[j+1,i]*(1-a)+g[j+1,i+1]*a)*b
def fbm(seed,sx,sy,n=4):return sum(noise(seed+k,sx/2**k,sy/2**k)*.5**k for k in range(n))/sum(.5**k for k in range(n))
nrm=lambda f:(f-f.min())/(f.max()-f.min())
def ramp(f,cols,d=.8):
    c=np.array(cols);n=len(c);q=np.clip(np.floor(np.clip(f,0,.9999)*n+BY*d),0,n-1).astype(int);return c[q]
def stars(im,seed,n,mask=None,cols=((248,248,248),(152,200,248),(96,120,184))):
    r=np.random.RandomState(seed)
    for k in range(n):
        x,y=r.randint(1,W-2),r.randint(1,H-2)
        if mask is not None and mask[y,x]:continue
        c=cols[min(2,int(r.rand()**.7*3))]
        im[y,x]=c
        if r.rand()<.09 and 3<x<W-4 and 3<y<H-4 and (mask is None or not mask[y-2:y+3,x-2:x+3].any()):
            im[y,x]=(248,248,248)
            for a,b in((1,0),(-1,0),(0,1),(0,-1)):im[y+b,x+a]=cols[1]
            for a,b in((2,0),(-2,0),(0,2),(0,-2)):im[y+b,x+a]=cols[2]
PADS=((176,67,58,12),(62,114,66,16))
def holo(im,hot,mid,low,dark):
    for cx,cy,rx,ry in PADS:
        e=lambda k,dy=0:((X-cx)/(rx*k))**2+((Y-cy-dy)/(ry*k))**2
        side=(e(1,4)<=1)&(e(1)>1);im[side]=dark;im[side&((X.astype(int)%6)==0)]=low
        rim=(e(1,4)<=1)&(e((rx-1.2)/rx,4)>1)&(Y>cy+2);im[rim]=mid
        top=e(1)<=1;im[top]=dark
        g=(np.sqrt(e(1))*5).astype(int);im[top&((X+Y).astype(int)%2==0)&(e(1)>.55)]=low
        for k in(.42,.72):
            r_=(e(k)<=1)&(e(k-1.3/ry)>1);im[r_]=low
        for a in range(0,180,30):
            t=math.radians(a);d=np.abs((X-cx)*math.sin(t)/rx-(Y-cy)*math.cos(t)/ry);im[top&(d<.016)&(e(.42)>1)]=low
        ring=top&(e((ry-1.3)/ry)>1);im[ring]=mid
        im[ring&(Y<cy)&(np.abs(X-cx)<rx*.55)]=hot
        im[(e(.86)<=1)&(e(.86-1/ry)>1)]=mid
def sphere(im,cx,cy,r,cols,seed,light=(-.6,-.6),band=0):
    m=(X-cx)**2+(Y-cy)**2<=r*r;nx,ny=(X-cx)/r,(Y-cy)/r;nz=np.sqrt(np.clip(1-nx**2-ny**2,0,1));l=nx*light[0]+ny*light[1]+nz*.53;f=np.clip(.08+l*.95,0,1)+(fbm(seed,max(3,r*.7),max(2,r*.35))-.5)*.45
    im[m]=ramp(f,cols,.7)[m];return m
def rock(im,cx,cy,rx,ry,seed,cols):
    a=np.arctan2(Y-cy,X-cx);r=np.random.RandomState(seed);w=1+sum(r.uniform(-.11,.11)*np.cos(k*a+r.uniform(0,6.3)) for k in range(2,7));d=np.sqrt(((X-cx)/rx)**2+((Y-cy)/ry)**2)/w;m=d<=1
    nx,ny=(X-cx)/rx,(Y-cy)/ry;nz=np.sqrt(np.clip(1-d**2,0,1));f=np.clip(.12+(-.55*nx-.62*ny+.5*nz)*.85,0,1)+(fbm(seed+9,max(3,rx*.6),max(3,ry*.6),3)-.5)*.5
    for _ in range(max(1,int(rx/6))):
        u,v,s=cx+r.uniform(-.55,.55)*rx,cy+r.uniform(-.5,.4)*ry,r.uniform(.12,.24)*rx;c=((X-u)/s)**2+((Y-v)/(s*.75))**2;f=np.where(c<1,f-.28,f);f=np.where((c>=1)&(c<1.7)&(X-u+Y-v>0),f+.2,f)
    im[m]=ramp(f,cols,.6)[m];e=m&(d>1-1.4/min(rx,ry));im[e&((X-cx)/rx+(Y-cy)/ry>-.1)]=cols[0];return m
def orbit():
    im=ramp(nrm(fbm(11,90,40))*.75,((0,0,24),(0,0,40),(8,16,56),(16,24,80)),.9).astype(int)
    R=230;cy=66+R;d=np.sqrt((X-120)**2+(Y-cy)**2);pl=d<=R
    stars(im,3,95,d<R+12)
    sphere(im,122,20,11,((24,24,56),(56,56,96),(96,104,144),(152,160,192),(208,216,232)),70)
    for k,c in((9,(8,24,88)),(6,(8,48,128)),(3.5,(16,96,184)),(1.6,(88,184,240))):im[(d<R+k)&~pl&((BY<.15)|(k<9))]=c
    dep=np.clip((R-d)/46,0,1);n=fbm(31,46,9,5);land=nrm(fbm(51,30,8,4));f=.95-dep*.72+(n-.5)*.35
    sea=ramp(f,((0,16,64),(0,32,96),(8,56,136),(24,88,176),(64,136,216),(144,208,248)),.8);im[pl]=sea[pl]
    ln=ramp(f*.95,((0,40,64),(8,72,80),(24,112,96),(72,152,112),(136,200,152)),.7);L=pl&(land>.62)&(dep>.05);im[L]=ln[L]
    cl=nrm(fbm(81,40,5,4))+dep*-.12;C=pl&(cl>.6)&(dep>.04);cc=ramp(np.clip(1.05-dep*.8,0,1),((64,88,152),(128,160,208),(184,216,240),(248,248,248)),.7);im[C]=cc[C]
    im[pl&(d>R-1.3)]=(200,240,248);holo(im,(200,248,248),(0,224,248),(0,120,176),(0,32,72));return im
def belt():
    f=nrm(fbm(12,80,36))*.6+.35*np.exp(-((Y-30-.12*(X-120))/20)**2)
    im=ramp(f,((8,0,24),(16,8,40),(32,16,56),(56,24,72),(88,40,88)),.95).astype(int);stars(im,8,110)
    far=((24,16,48),(48,32,72),(72,56,96),(104,80,120));r=np.random.RandomState(4)
    for k in range(34):
        x=r.uniform(4,250);y=30+.12*(x-120)+r.normal(0,11);s=r.uniform(1.5,4.5);rock(im,x,y,s,s*.8,100+k,far)
    mid=((24,16,40),(56,40,64),(96,72,88),(144,112,112),(192,160,144),(232,208,184))
    for x,y,a,b,s in((22,58,15,11,1),(108,14,12,9,2),(228,18,17,13,5),(112,58,8,6,4),(145,30,5,4,8),(60,8,6,5,7),(250,92,11,9,6)):rock(im,x,y,a,b,s*13,mid)
    for (cx,cy,rx,ry),s in zip(PADS,(5,6)):
        w=(fbm(200+s,14,6,3)-.5)*.22;e=((X-cx)/rx)**2+((Y-cy)/ry)**2;top=np.sqrt(e)+w*.6<=1
        depth=(1-np.abs(X-cx)/rx)*(ry*1.5)+4+(fbm(210+s,9,40,3)-.5)*9;und=(np.abs(X-cx)<rx)&(Y>cy)&(Y<cy+np.sqrt(np.clip(1-((X-cx)/rx)**2,0,1))*ry*.7+depth)&~top
        im[und]=ramp(.62-(Y-cy)/(ry*3.2)+(fbm(220+s,6,20,3)-.5)*.6,mid[:4],.7)[und]
        im[top]=ramp(.62+(fbm(230+s,16,5,4)-.5)*.75-(Y-cy)/ry*.06,mid[1:],.6)[top]
        im[top&(np.sqrt(e)+w*.6>1-1.5/ry)&(Y<cy)]=mid[5];im[top&(np.sqrt(e)+w*.6>1-1.2/ry)&(Y>=cy)]=mid[1]
    return im
def nebula():
    a=nrm(fbm(21,85,42,5));b=nrm(fbm(41,60,30,5));wx=nrm(fbm(61,40,24,4));g=np.clip(1.15-np.abs((Y-46)-.28*(X-128)*0-22*(wx-.5)*2)/52,0,1);f=np.clip(a*.65+g*.55-.22-(b>.62)*(b-.62)*1.6,0,1)
    im=ramp(f,((8,0,32),(24,0,56),(56,8,88),(104,16,120),(168,40,144),(224,88,160),(248,160,192),(248,224,224)),.95).astype(int)
    t=np.clip(b*1.15-.42,0,1)*np.clip(1.2-f*1.1,0,1);cy=ramp(t*1.7,((8,0,32),(16,16,72),(16,48,112),(16,96,160),(40,160,200),(120,216,232)),.95);m=(t>.12)&(f<.5);im[m]=cy[m]
    stars(im,17,120,f>.72,((248,248,248),(192,216,248),(136,120,208)))
    for x,y in((132,22),(40,52),(226,30)):
        im[y-4:y+5,x]=(248,224,248);im[y,x-4:x+5]=(248,224,248);im[y-1:y+2,x-1:x+2]=(248,248,248)
    holo(im,(248,224,248),(232,104,248),(136,40,176),(40,0,72));return im
def hole():
    cx,cy=122,33;dx,dy=X-cx,Y-cy;th=-.16;u=dx*math.cos(th)-dy*math.sin(th);v=dx*math.sin(th)+dy*math.cos(th);r=np.hypot(u,v)
    im=ramp(nrm(fbm(14,80,40))*.7+.25*np.exp(-r/60),((0,0,16),(8,0,32),(16,8,48),(32,16,72),(56,24,88)),.95).astype(int);stars(im,29,120,r<32)
    fire=((48,8,40),(96,16,32),(152,40,16),(208,80,16),(248,136,32),(248,200,88),(248,240,192));D=np.sqrt(u**2+(v*5.4)**2);sw=fbm(77,26,2.2,4)
    disk=(D>22)&(D<106);b=np.clip(1.12-(D-22)/84,0,1)+(sw-.5)*.55-(u/300);dc=ramp(b,fire,.85);back=disk&(v<0);im[back&(b>.1)]=dc[back&(b>.1)]
    halo=(r<27)&(r>=16);im[halo]=ramp(np.clip(1-(r-16)/11,0,1)*.95+(sw-.5)*.2,fire,.8)[halo]
    im[r<16.5]=(0,0,8);im[(r<18.2)&(r>=16.5)]=(248,240,192)
    fr=disk&(v>=0)&(b>.1);im[fr]=dc[fr]
    holo(im,(248,240,192),(248,152,56),(152,64,24),(40,8,32));return im
S=dict(orbit=orbit,asteroids=belt,nebula=nebula,blackhole=hole)
def pair(n):
    global PADS
    a=S[n]();p=PADS;PADS=();b=S[n]();PADS=p;return a//8*8,b//8*8
if __name__=='__main__':
    o=Image.new('RGB',(960,480))
    for k,n in enumerate(S):o.paste(Image.fromarray(np.clip(S[n](),0,248).astype(np.uint8)).crop((0,0,240,112)).resize((480,224),0),(k%2*480,k//2*240))
    o.resize((1440,720),0).save('sp.png')
