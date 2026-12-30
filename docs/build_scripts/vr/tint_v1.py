import numpy as np,colorsys
from PIL import Image
N=np.array(Image.open('/home/claude/w/cy/neb.png').convert('RGB'))
_sh=Image.open('/home/claude/w/cy/source_originals/05_magenta_city.png').convert('RGBA');M5=np.array(_sh);M5[...,3]=np.where(M5[...,3]>200,255,0)
ramp=lambda pts:(lambda l:np.array([np.interp(l,[p[0] for p in pts],[p[1][i] for p in pts]) for i in range(3)]).T)
VIO=ramp([(0,(8,0,24)),(24,(24,8,48)),(52,(56,16,88)),(86,(96,32,128)),(120,(152,48,152)),(165,(216,88,184)),(215,(248,176,224)),(255,(255,240,255))])
GRY=ramp([(0,(16,8,32)),(70,(56,48,80)),(110,(88,80,112)),(150,(128,120,152)),(190,(168,160,192)),(255,(232,224,240))])
PNK=ramp([(0,(24,0,40)),(50,(88,8,80)),(110,(200,32,120)),(160,(248,72,160)),(210,(255,160,208)),(255,(255,232,248))])
lum=lambda a:a[...,:3].astype(float)@np.array([.35,.5,.15])
def app(a,f,m):
    a=a.copy()
    if a.shape[2]==4:m=m&(a[...,3]>0)
    a[...,:3][m]=(np.clip(f(lum(a)[m]),0,255)//8*8).astype(np.uint8);return a
def RC(a,keep=()):
    m=np.ones(a.shape[:2],bool)
    for k in keep:m&=~(a[...,:3]==np.array(k)).all(2)
    return app(a,VIO,m)
ASH=lambda a:app(a,GRY,np.ones(a.shape[:2],bool))
def PINK(a):      # only the glowing blues
    q=a[...,:3].astype(int);return app(a,PNK,(q[...,2]>q[...,0]+34)&(q.max(2)>90))
rg=lambda y0,y1,x0,x1:M5[y0:y1,x0:x1].copy()
def noshadow(a):  # the sheet's soft shadows are half transparent, already dropped by the 200 cut
    return a
def pad16(a):
    h,w=a.shape[:2];H,W=-(-h//16)*16,-(-w//16)*16;o=np.zeros((H,W,4),np.uint8);x=(W-w)//2;o[H-h:,x:x+w]=a;return o
CRATE=pad16(rg(643,681,2,36));CRATE2=pad16(rg(652,681,40,78));TANK=pad16(rg(505,521,0,39));PIPE=pad16(rg(1258,1297,14,28));VENT=pad16(rg(599,615,79,91))
def cs(w,h):return [(i,j) for i in range(w) for j in range(h)]
P=lambda a,x,y,n=None:(a,x,y,cs(a.shape[1]//16,a.shape[0]//16))
PROPS=[P(TANK,42,32),P(CRATE2,32,37),P(CRATE,17,31),P(TANK,13,40),P(CRATE,3,5),P(CRATE2,18,14),P(TANK,34,13),P(CRATE,42,9),P(CRATE2,46,13),P(TANK,60,8),P(CRATE,60,10),P(CRATE2,57,13)]
def put(im,a,x,y):
    h,w=a.shape[:2];d=im[y:y+h,x:x+w];m=a[...,3]>0;d[m]=a[m]
c4=lambda a:np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
cel=lambda x,y,w=1,h=1:c4(N[y*16:(y+h)*16,x*16:(x+w)*16].copy())
def pinkdeck(a):
    q=a[...,:3].astype(int);return app(a,PNK,(q[...,2]>q[...,0]+60)&(q[...,2]>140))
def nosky(a):
    q=a[...,:3].astype(int);sky=(q[...,2]>q[...,0]*1.6+22);a[sky]=0;return a
def bridges(L0,L1,L2,HB,VB,allland,land0,RIM0,FLOOR,pix):
    top,bot=pinkdeck(cel(18,13)),pinkdeck(cel(18,14));rail=nosky(cel(18,12));rail[:8]=0
    for a,b,y in HB:
        void=[x for x in range(a,b+1) if any((x,y+k) not in land0 or (x,y+k) in RIM0 for k in(0,1))]
        for x in range(min(void),max(void)+1):
            s=lambda j:(slice((y+j)*16,(y+j)*16+16),slice(x*16,x*16+16))
            L1[s(0)]=top;L1[s(1)]=bot;L2[s(0)]=0;L2[s(1)]=0;put(L1,rail,x*16,y*16-16)
            f=bot.copy();f[:8]=0;L2[s(1)]=f
    st=pinkdeck(cel(22,16,2,2));
    for x,a,b in VB:
        void=[y for y in range(a,b+1) if any((x+k,y) not in land0 or (x+k,y) in RIM0 for k in(0,1))]
        for y in range(min(void),max(void)+1):
            j=(y%2)*16;L1[y*16:y*16+16,x*16:x*16+32]=st[j:j+16];L2[y*16:y*16+16,x*16:x*16+32]=0
def planet(L0,L1,c,r,allland):
    cx,cy,R=c[0]*16,c[1]*16,r*16;B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
    y0,x0,y1,x1=int(cy-R-16),int(cx-R-16),int(cy+R+16),int(cx+R+16);Y,X=np.mgrid[y0:y1,x0:x1];dx=(np.abs(X+.5-cx))/R;dy=(Y+.5-cy)/R;d=np.hypot(dx,dy)
    C=np.array([(16,0,32),(40,8,64),(72,16,96),(112,24,120),(168,40,136),(232,88,168)],np.uint8)
    z=np.sqrt(np.clip(1-dx**2-dy**2,0,1));l=np.clip(.15+.75*(-dy*.75+z*.62),0,1)
    band=.10*np.sin(dy*13+1.2*np.sin(dx*3))+.05*np.sin(dy*31+dx*2)
    lv=np.clip(((l+band)*5+B4[Y%4,X%4]*.9).astype(int),0,5);im=C[lv]
    m=d<=1;s=L0[y0:y1,x0:x1];free=np.zeros(m.shape,bool)
    for j in range(m.shape[0]):
        for i in range(0,m.shape[1]):free[j,i]=True
    g=(d>1)&(d<1.045);s[...,:3][g]=(136,24,128);s[...,:3][m]=im[m]
    # city lights on the night side, in mirrored pairs
    rs=np.random.RandomState(5)
    for _ in range(26):
        u,v=rs.uniform(.05,.7),rs.uniform(.05,.8)
        if u*u+v*v<.8:
            for q in(1,-1):
                px,py=int(cx+q*u*R)-(q<0),int(cy+v*R);L0[py,px,:3]=(248,88,168) if rs.rand()<.6 else (255,200,232)

CONS=pad16(rg(420,443,92,104))
LC=[[(120,8,88),(200,32,128),(240,88,160),(255,184,216)],[(8,40,120),(24,96,200),(72,168,240),(192,240,255)]]
def lightcell(c,d,k):       # one 16x16 cell of a light bridge; k = near or far half
    a=np.zeros((16,16,4),np.uint8);a[...,3]=255
    for y in range(16):
        for x in range(16):
            u,v=x%8,y%8;t=(u+v<7)^(((x//8)+(y//8))%2==1);a[y,x,:3]=LC[c][2 if t else 1]
            if u==0 or v==0:a[y,x,:3]=LC[c][0]
    e=[(0,3),(1,3),(2,0)] if k==0 else [(15,3),(14,3),(13,0)]
    for r,q in e:a[r,:,:3]=LC[c][q]
    return a if d=='h' else a.transpose(1,0,2)
def dotcell(c,d,k):         # switched off: only a faint row of sparks shows where it was
    a=np.zeros((16,16,4),np.uint8);r=1 if k==0 else 14
    for x in(3,4,11,12):a[r,x]=(*LC[c][2 if x in(3,11) else 1],255)
    return a if d=='h' else a.transpose(1,0,2)
def light(LDK,L0,L1,L2,land0,RIM0):
    on={}
    by={}
    for (x,y),(c,d,q,k) in LDK.items():by.setdefault((c,d,(y-k) if d=='h' else (x-k)),[]).append((x,y))
    for key,cells in by.items():
        i=0 if key[1]=='h' else 1
        void=[p[i] for p in cells if p not in land0 or p in RIM0];lo,hi=min(void),max(void)
        for p in cells:
            if not lo<=p[i]<=hi:continue
            c,d,q,k=LDK[p];x,y=p;s=(slice(y*16,y*16+16),slice(x*16,x*16+16));on[p]=lightcell(c,d,k)
            L2[s]=0;put(L1,dotcell(c,d,k),x*16,y*16)
    return on
