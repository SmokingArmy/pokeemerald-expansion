# battle transition logo: a tilted spiral galaxy. The picture looks the same turned by 180 degrees, so only its left half is stored
from PIL import Image
import numpy as np
S=6;N=128;Y,X=np.mgrid[0:N*S,0:N*S];x=(X+.5)/S-64;y=(Y+.5)/S-64
PAL=[(0,0,0),(8,8,24),(24,24,72),(40,72,152),(56,144,224),(128,216,248),(224,248,255),(255,255,255),(120,56,8),(216,120,16),(255,184,40),(255,232,120),(255,248,208),(72,32,120),(168,72,216),(0,0,0)]
t=np.radians(-24);u=x*np.cos(t)-y*np.sin(t);v=x*np.sin(t)+y*np.cos(t);e=v/.52;r=np.hypot(u,e);a=np.arctan2(e,u)
o=np.zeros(x.shape,np.uint8)
def put(m,c):o[m]=c
W=2.35                                                  # winding of the arms
arm=lambda off=0:np.cos(2*(a-off)-2*W*np.log(np.maximum(r,1)/7))
n=np.sin(5*a+r*.35)*.06+np.sin(9*a-r*.22+1)*.05        # ragged, cloudy rim (same when turned by 180: use even waves)
n=np.sin(6*a+r*.35)*.05+np.sin(10*a-r*.22+1)*.045
R=60;s=arm()+n*4
body=r<R*(.70+.26*(s>-.2)*np.clip(s+.6,0,1)+n)
put(body,2)
fall=1-r/72
put(body&(s>-.55),13);put(body&(s>-.15)&(fall>.12),3);put(body&(s>.22),4);put(body&(s>.58),5);put(body&(s>.86)&(fall>.2),6)
put(body&(s<-.80)&(r>16),1)                             # dust lanes
put(body&(arm(-.42)>.93)&(r>20)&(r<54),14)              # violet edge of the arms
k=np.hypot(u,v*1.45);q=k*(1+.05*np.cos(2*a));put(q<21,9);put(q<18,10);put(q<14,11);put(q<10,12);put(q<6,7)
rng=np.random.default_rng(11)
for i in range(13):
    rr=rng.uniform(25,54);aa=W*np.log(rr/7)+rng.uniform(-.2,.2);z=rng.uniform(1.1,2.1)
    for h in(0,np.pi):put(np.hypot(u-rr*np.cos(aa+h),v-rr*np.sin(aa+h)*.52)<z,7)
def star(cx,cy,R,c,i=.5):
    for sg in(1,-1):
        X_,Y_=np.abs(x-sg*cx),np.abs(y-sg*cy);put((X_**i+Y_**i)<R**i,c)
star(0,0,30,12,.42);star(0,0,22,7,.42)
star(40,-44,11,11,.5);star(40,-44,7,7,.5);star(-22,-47,7,5,.5);star(56,-18,5,7,.55)
def down(o):
    h=o.reshape(N,S,N,S).transpose(0,2,1,3).reshape(N,N,-1);r=np.zeros((N,N),np.uint8)
    for j in range(N):
        for i in range(N):
            c=np.bincount(h[j,i],minlength=16);r[j,i]=0 if c[0]>S*S*.55 else (c[1:].argmax()+1)
    return r
g=down(o);g[64:]=0;g=np.where(np.arange(N)[:,None]<64,g,g[::-1,::-1])
# dark rim, three pixels, keeps it off any background
from scipy.ndimage import binary_dilation as bd
m=g>0;c3=np.hypot(*np.mgrid[-3:4,-3:4])<=3.2;rim=bd(m,c3)&~m;g[rim]=1
g=np.where(np.arange(N)[:,None]<64,g,g[::-1,::-1])
assert (g==g[::-1,::-1]).all()
half=g[:,:64];i=Image.fromarray(half,'P');i.putpalette([v for c in PAL for v in c]);D='/home/claude/repo/graphics/battle_transitions/';i.save(D+'multiverse_emblem.png',bits=4)
open(D+'multiverse_emblem.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in PAL))
P=np.array(PAL,np.uint8)
W=Image.new('RGB',(3*400,400))
for n,b in enumerate(((152,40,192),(232,72,56),(16,16,40))):
    q=Image.fromarray(np.where((g>0)[...,None],P[g],np.array(b,np.uint8)[None,None]).astype(np.uint8)).resize((384,384),0);W.paste(q,(n*400+8,8))
W.save('/tmp/fr/gal.png')
