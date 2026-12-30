import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/pad','/home/claude/w/ship']
import numpy as np,colorsys
from PIL import Image,ImageDraw
from scipy import ndimage as nd
import game_lib as gl
G='/home/claude/repo/graphics/ship_flight/'
def pal(n):return np.array([tuple(map(int,l.split())) for l in open(G+n+'.pal').read().split('\n')[3:] if l.strip()])
def pic(n):
    P=pal(n);T=np.fromfile(G+n+'_tiles.bin',np.uint8).reshape(-1,8,8);M=np.fromfile(G+n+'_map.bin','<u2').reshape(32,32);a=np.zeros((256,256,3),np.uint8)
    for y in range(32):
        for x in range(32):a[y*8:y*8+8,x*8:x*8+8]=P[np.maximum(T[M[y,x]&1023].astype(int)-16,0)]
    return a
city=Image.open('/tmp/fr/city_game.png').convert('RGB');ca=np.array(city);import mapr
import city as c
deck=c.DECK.copy()
INKC=(12,10,30)
NEO=[(255,72,184),(40,224,248),(255,208,64),(160,96,255),(72,248,184)]
def skyline(W,H,base,rx,ry,maxh,seed,small=False):
    """A floating city from the side: towers on an oval deck, engines and hull below"""
    r=np.random.default_rng(seed);I=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(I);cx=W//2
    if not small:base-=14
    # hull: stacked rings getting smaller
    n=3 if small else 5;st=3 if small else 7
    for k in range(n,0,-1):
        w=int(rx*(.9-.15*k));w=max(w,4);h=max(2,int(ry*w/rx));y=base+ry-h+k*st+(2 if small else 5)
        d.ellipse((cx-w,y-h,cx+w,y+h),fill=INKC);d.ellipse((cx-w+1,y-h,cx+w-1,y+h-1),fill=(34+4*(n-k),30+4*(n-k),70+6*(n-k)))
        if not small or k%2:
            for q in range(-w+3,w-2,5 if small else 9):
                yy=int(y+h*np.sqrt(max(0,1-(q/w)**2)))-2;d.line((cx+q,yy,cx+q+(1 if small else 3),yy),fill=NEO[(k+q//9)%2])
    if not small:
        for q,c_ in((-24,1),(0,0),(24,1)):
            y=base+ry+n*st+3-abs(q)//3
            for t in range(16):w=int(5*(1-t/16));d.line((cx+q-w,y+t,cx+q+w,y+t),fill=(40,200,248,max(0,255)) if t<7 else (24,96,200))
    d.ellipse((cx-rx,base-ry,cx+rx,base+ry+st),fill=INKC);d.ellipse((cx-rx+1,base-ry+1,cx+rx-1,base+ry+st-1),fill=(72,68,124));d.ellipse((cx-rx+1,base-ry+1,cx+rx-1,base+ry-1),fill=(40,232,248));d.ellipse((cx-rx+2,base-ry+2,cx+rx-2,base+ry-2),fill=(44,40,88))
    T=[]
    rows=((-.62,1.0),(-.2,.72),(.25,.42)) if not small else ((-.5,1.),(.1,.6))
    for row,(v,hs) in enumerate(rows):
        x=-rx*np.sqrt(1-v*v)+(3 if small else 8);e=-x
        while x<e-3:
            w=int(r.integers(4,7) if small else r.integers(10,19));mid=1-abs((x+w/2)/e)
            h=int(maxh*hs*(.28+.72*mid**1.3)*r.uniform(.62,1.));T.append((base+int(v*ry),cx+int(x),w,max(h,3 if small else 8),r.integers(5),row));x+=w+(1 if small else r.integers(1,5))
    for y,x,w,h,c_,row in sorted(T):
        neon=NEO[c_];body=[(36,34,78),(48,44,96),(60,56,112)][row if not small else min(row+1,2)];lit=tuple(v+26 for v in body);t=y-h
        d.rectangle((x-1,t-1,x+w,y),fill=INKC);d.rectangle((x,t,x+w-1,y),fill=body);sd=max(1,w//4);d.rectangle((x+w-sd,t,x+w-1,y),fill=tuple(int(v*.7) for v in body));d.line((x,t,x,y),fill=lit)
        d.line((x,t,x+w-1,t),fill=neon)
        if small:
            for yy in range(t+2,y-1,2):
                if r.random()<.7:d.point((x+1+r.integers(max(1,w-sd-1)),yy),fill=(255,232,144) if r.random()<.5 else neon)
            continue
        kind=r.integers(4)
        if h>26 and kind<2:d.rectangle((x+w//2-2,t-5,x+w//2+1,t),fill=INKC);d.line((x+w//2-1,t-12,x+w//2-1,t),fill=(120,116,176));d.point((x+w//2-1,t-12),fill=(255,80,120))
        elif h>18 and kind==2:d.rectangle((x+1,t-4,x+w-sd-1,t-1),fill=tuple(v+10 for v in body));d.line((x+1,t-4,x+w-sd-1,t-4),fill=neon)
        if h>22 and r.random()<.45:                                       # a tall sign down the wall
            sx=x+2;hh=min(h-8,int(r.integers(12,24)));d.rectangle((sx,t+4,sx+4,t+4+hh),fill=tuple(int(v*.35) for v in neon));
            for q in range(t+6,t+3+hh,4):d.rectangle((sx+1,q,sx+3,q+1),fill=neon)
            wx0=sx+6
        else:wx0=x+2
        for yy in range(t+4,y-2,4):
            for xx in range(wx0,x+w-sd-1,3):
                q=r.random()
                if q<.62:d.rectangle((xx,yy,xx+1,yy+1),fill=(255,224,136) if q<.3 else (104,216,240) if q<.48 else (84,80,148))
        if h>30:d.line((x,t+h//2,x+w-1,t+h//2),fill=neon)
    # hover traffic around it
    if not small:
        for k in range(16):
            a=r.uniform(0,6.28);px,py=int(cx+(rx+9)*np.cos(a)),int(base-12+(ry+8)*np.sin(a))
            if np.sin(a)>.1 or abs(np.cos(a))>.9:d.line((px,py,px+3,py),fill=NEO[k%2]);d.point((px+4*(1 if k%2 else -1),py),fill=(255,248,220))
    return np.array(I)
SEED=11
def sky():
    s=pic('space')[:176,:240];s=np.concatenate([s,np.zeros((40,240,3),np.uint8)]);s[176:]=s[136:176][::-1];s=s.astype(float)
    L=Image.fromarray(skyline(240,216,150,104,24,104,SEED));l=np.array(L).astype(float);a=l[...,3]>0
    g=nd.gaussian_filter(a.astype(float),14)[...,None]*np.array([70,40,130])+nd.gaussian_filter(a.astype(float),5)[...,None]*np.array([10,70,90]);s=s*.8+g*.9;s[a]=l[a][:,:3];return s.clip(0,255).astype(np.uint8)
def q15(a,name):
    m=a[...,3]>0;px=a[m][:,:3];q=Image.fromarray(px.reshape(1,-1,3)).quantize(15,kmeans=4);P=[(255,0,255)]+[tuple(v//8*8 for v in (q.getpalette()+[0]*48)[i*3:i*3+3]) for i in range(15)];d=((a[:,:,None,:3].astype(int)-np.array(P[1:]))**2).sum(3).argmin(2)+1;d[~m]=0;gl.png(d,P,name);gl.savepal(P,name)
S=sky();N=skyline(64,64,44,29,7,36,5,True)
# Nebulane: a violet moon with the base's ring of lights
h=np.array(Image.open(G+'planet_home.png').convert('RGB'));m=(h!=np.array(Image.open(G+'planet_home.png').convert('RGB'))[0,0]).any(2);l=h.max(2)*.45+h.mean(2)*.55;ramp=np.array([(30,20,64),(56,40,104),(88,64,144),(128,96,184),(168,136,216),(216,192,248)]);o=np.zeros((64,64,4),np.uint8);k=((l-l[m].min())/(np.ptp(l[m]))*5.99).clip(0,5).astype(int);o[m]=np.concatenate([ramp[k[m]],np.full((m.sum(),1),255)],1)
yy,xx=np.mgrid[0:64,0:64];r=np.hypot((xx-31.5)/30.5,(yy-31.5-(xx-31.5)*-.18)/8.5);front=(yy>31.5-(xx-31.5)*.18);ring=(abs(r-.94)<.07)&(front|~m);o[ring]=(72,80,128,255);o[ring&(((xx//4)%3)==0)]=(64,232,248,255);
W=Image.new('RGB',(480+400,432));W.paste(Image.fromarray(S).resize((480,432),0));
for i,a in enumerate((N,o)):b=Image.new('RGBA',(64,64),(8,8,24,255));b.alpha_composite(Image.fromarray(a));W.paste(b.resize((192,192),0).convert('RGB'),(490,i*200))
W.save('/tmp/fr/skyn.png')
if '-w' in sys.argv:q15(N,'planet_neon');q15(o,'planet_nebulane');gl.bg8(Image.fromarray(S),'sky_neon',160)
