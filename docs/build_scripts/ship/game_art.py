import sys,os,math,pickle
from gpt import *
from conv import grab,M1,bs,P as PAL
import fly2
from fly2 import noise,quant,planet,far2,BY,SAUC,MANTA,DART,art,haze
from PIL import Image,ImageDraw
G='/home/claude/repo/graphics/ship_flight/';os.makedirs(G,exist_ok=True)
from game_lib import savepal,png,out,G as _
KEY=(255,0,255);SP_=[KEY]+[tuple(int(v) for v in c) for c in PAL]
def idx(o,P=SP_):
    d=((o[:,:,None,:3].astype(int)-np.array(P[1:]))**2*np.array([2,4,3])).sum(3).argmin(2)+1;d[o[...,3]==0]=0;return d
def fit(o,w,h,cy=None):z=np.zeros((h,w),int);y=(h-o.shape[0])//2 if cy is None else cy;x=(w-o.shape[1])//2;z[y:y+o.shape[0],x:x+o.shape[1]]=o;return z
# ---- the ship, four views on one sheet: up, down, left, right
v=[grab(S1,M1,bs[k],8.15,w=w) for k,w in((1,64),(0,64),(2,62),(3,62))];sheet=np.concatenate([fit(idx(q),64,64) for q in v]);png(sheet,SP_,'ship');savepal(SP_,'ship')
n=lambda rgb:int(((np.array(SP_[1:])-rgb)**2).sum(1).argmin())+1;WH,CY,BL,DB,PK=n((208,248,248)),n((32,232,240)),n((16,160,192)),n((32,80,144)),n((240,56,160))
# ---- engine fire: 3 frames 16x32
f=np.zeros((96,16),int)
for k,L in enumerate((20,29,24)):
    for y in range(L):
        w=max(0,int(4.4*(1-y/L)+.4));c=WH if y<L*.28 else CY if y<L*.62 else BL if y<L*.85 else DB;f[k*32+y,8-w:8+w]=c
        if 0<w and y<L*.55:f[k*32+y,8-w]=f[k*32+y,7+w]=CY if y<L*.3 else BL
png(f,SP_,'fire')
# ---- energy orb: 4 frames 16x16
o=np.zeros((64,16),int);yy,xx=np.mgrid[0:16,0:16]-7.5
for k in range(4):
    r=np.hypot(xx,yy);R=[4.2,4.8,5.4,4.8][k];z=np.zeros((16,16),int);z[(r<R+2)&(r>=R+.9)&((xx.astype(int)+yy.astype(int)+k)%2==0)]=BL;z[r<R+.4]=BL;z[r<R-.5]=CY;z[r<R-2]=WH;z[(np.hypot(xx+1.6,yy+1.6)<1.2)]=WH
    q=[0,2,4,6][k]
    for a,b in((7,0),(8,15),(0,8),(15,7)):
        if k in(1,2):z[a,b]=PK
    o[k*16:k*16+16]=z
png(o,SP_,'orb')
s=np.zeros((24,8),int)                                    # spark, 3 frames
for k,p in enumerate(([(3,3),(4,4),(3,4),(4,3),(2,3),(5,4),(3,2),(4,5)],[(3,3),(4,4),(1,3),(6,4),(3,1),(4,6)],[(0,3),(7,4),(3,0),(4,7)])):
    for y,x in p:s[k*8+y,x]=[WH,CY,PK][k]
png(s,SP_,'spark')
# ---- target corners: 32x32 quarter, flipped for the others
t=np.zeros((32,32),int);t[1:3,1:12]=CY;t[1:12,1:3]=CY;t[3,3:12]=DB;t[3:12,3]=DB;png(t,SP_,'target')
# ---- asteroids: 2 shapes 32x32
AP=[KEY,(24,16,40),(56,40,72),(88,64,96),(128,96,112),(168,136,136),(208,184,168),(240,224,200)];a=np.zeros((64,32),int)
for k in range(2):
    y,x=np.mgrid[0:32,0:32]-15.5;th=np.arctan2(y,x);r=np.hypot(x,y);rr=[12.6,10.6][k]+1.7*np.sin(3*th+k*2)+1.1*np.sin(5*th+1.3+k)+.7*np.sin(8*th);m=r<rr
    l=(-x*.6-y*.75)/rr;h=noise(32,32,8,60+k,3);v_=np.clip(.5+l*.42+(h-.5)*.75,0,.99)
    for cx,cy,cr in[((-4,3,3.2),(5,-4,2.6),(3,7,1.9)),((3,3,2.7),(-4,-3,2.2),(-2,6,1.5))][k]:
        d=np.hypot(x-cx,y-cy);v_=np.where(d<cr,v_-.32,np.where((d<cr+1.1)&((x-cx)+(y-cy)>0),v_+.18,v_))
    q=np.clip(2+(v_*6+BY[np.arange(32)[:,None]%4,np.arange(32)[None]%4]*.9-.4).astype(int),2,7);e=m&~((np.roll(m,1,0))&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));z=np.where(m,q,0);z[e]=1;a[k*32:k*32+32]=z
png(a,AP,'asteroid');savepal(AP,'asteroid')
# ---- alien craft share one palette
al=[haze(art(L,k),.88) for L in(SAUC,) for k in(0,8)]+[haze(art(MANTA,1),.84),haze(art(DART,1),.88)];px=np.concatenate([np.array(i)[np.array(i)[...,3]>0][:,:3] for i in al]);q=Image.fromarray(px.reshape(1,-1,3)).quantize(15,kmeans=2);P=[KEY]+[tuple(q.getpalette()[i*3:i*3+3]) for i in range(15)]
png(np.concatenate([fit(idx(np.array(i),P),32,16) for i in al]),P,'alien');savepal(P,'alien')
st=np.zeros((24,8),int);st[3,3]=1;st[8+3,3]=1;[st.__setitem__((8+y,x),2) for y,x in((2,3),(4,3),(3,2),(3,4))];st[16+3,3]=1;[st.__setitem__((16+y,x),1) for y,x in((2,3),(4,3),(3,2),(3,4))];[st.__setitem__((16+y,x),2) for y,x in((1,3),(5,3),(3,1),(3,5))]
P=[KEY,(255,255,255),(128,160,224)];png(st,P,'star');savepal(P,'star')
# ---- backgrounds
def tiles4(z,pal=0):
    U={bytes(64):0};T=[np.zeros((8,8),int)];M=np.zeros((32,32),np.uint16)
    for y in range(z.shape[0]//8):
        for x in range(32):
            t=z[y*8:y*8+8,x*8:x*8+8]
            for fl,q in((0,t),(1,t[:,::-1]),(2,t[::-1]),(3,t[::-1,::-1])):
                k=q.astype(np.uint8).tobytes()
                if k in U:M[y,x]=U[k]|fl<<10|pal<<12;break
            else:U[t.astype(np.uint8).tobytes()]=len(T);M[y,x]=len(T)|pal<<12;T.append(t)
    b=np.array(T).reshape(-1,64);return (b[:,0::2]|b[:,1::2]<<4).astype(np.uint8),M
y,x=np.mgrid[0:256,0:256].astype(float);w=2*np.pi/256;dd=np.minimum(np.abs(x-127.5),127.5)
side=(x>127.5)*1.0;edge=80+4*np.sin(2*y*w+side*2)+3*np.sin(5*y*w+1.2+side);wall=np.clip((dd-edge)/48,0,1)
r0=np.random.default_rng(4);e=wall*.34
for i in range(15):                                        # strands of light that run along the tunnel
    p1,p2=r0.uniform(0,6.28,2);n1,n2=int(r0.integers(1,4)),int(r0.integers(4,8));a1,a2=r0.uniform(3,9),r0.uniform(1,3);d0=82+48*((i+.5)/15);sg=r0.uniform(.7,2.4);sd=i%2
    pos=d0+a1*np.sin(n1*y*w+p1)+a2*np.sin(n2*y*w+p2);am=.55+.45*np.sin(int(r0.integers(1,5))*y*w+p2*2)
    g_=np.exp(-((dd-pos)/sg)**2)+.35*np.exp(-((dd-pos)/(sg*3.2))**2);e=e+g_*am*(.35+.75*wall)*np.where(side==sd,1,.0 if i<11 else .8)
e=np.clip(e,0,1.12)
hue=np.clip((np.sin(2*y*w+(x>127.5)*2.4)+np.sin(3*y*w+1+(x>127.5))*.5)/1.5,-1,1)*.5+.5
WP=[(8,4,28),(16,8,48),(16,24,88),(16,56,136),(24,112,192),(48,184,240),(168,240,255),(48,8,72),(96,16,112),(160,32,144),(224,56,176),(255,136,216),(255,216,240),(56,32,120),(104,64,176)]
b=BY[np.arange(256)[:,None]%4,np.arange(256)[None]%4];lv=np.clip(np.floor(e*6.2+b*.95-.35),0,6).astype(int);mg=(hue+(b-.5)*.22)>.5
z=np.where(lv==0,0,np.where(mg,np.array([0,1,7,8,9,10,11])[lv],np.array([0,1,2,3,4,5,6])[lv]));z=np.where(z==0,0,z+0);T,M=tiles4(np.where(lv==0,0,z));out('walls',T,M);savepal(WP,'walls')
r=np.random.default_rng(6);s=np.zeros((256,256),int)
for _ in range(58):
    x0,y0,L,c=int(r.integers(0,256)),int(r.integers(0,256)),int(r.integers(7,34)),int(r.integers(0,3))
    for q in range(L):s[(y0-q)%256,x0]=1+c*4+min(3,int(q*4/L))
SPL_=[(8,4,28)]+[tuple(int(v*f+u*(1-f)) for v,u in zip(cc,(8,4,28))) for cc in((255,255,255),(152,224,255),(255,168,232)) for f in(1,.62,.36,.18)];T,M=tiles4(s,1);out('streaks',T,M);savepal(SPL_,'streaks')
I=Image.new('RGB',(1500,1000),(20,16,48));x=0
for n_ in('ship','fire','orb','spark','target','asteroid','alien','star'):
    q=Image.open(G+n_+'.png');a=np.array(q);p=np.array(q.getpalette()[:48]).reshape(16,3);r_=np.dstack([p[a],(a>0)*255]).astype(np.uint8);k=2 if n_=='ship' else 3;q=Image.fromarray(r_);q=q.resize((q.width*k,q.height*k),0);I.paste(q,(x,0),q);x+=q.width+8
W=np.array(WP)[np.where(lv==0,0,z)].astype(np.uint8);W[s>0]=np.array(SPL_)[s[s>0]];I.paste(Image.fromarray(W).resize((480,480),0),(980,515));I.save('/tmp/fr/ga.png')
