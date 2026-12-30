"""The Rift Pocket: a torn-off piece of Evermere, hanging in the fracture"""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/pad','/home/claude/w/city','/home/claude/w/clean']
import numpy as np,json
from PIL import Image,ImageDraw
from scipy import ndimage as nd
import paint as pt
W,H=21,23;p=pt.Paint(W,H);r=np.random.default_rng(8)
# the way: from the gate, round a corner, over the neck, up to the console
m=np.zeros((H,W),bool)
for x0,y0,x1,y1 in((9,17,12,19),(6,16,11,18),(5,14,9,17),(6,13,11,15),(9,11,11,14),(10,9,13,12),(12,7,15,10),(9,6,14,8),(8,4,11,7)):m[y0:y1+1,x0:x1+1]=1
p.path(m)
G=lambda rows:p.grass([(x,y) for y,a,b in rows for x in range(a,b+1) if not m[y,x]])
G([(15,12,15),(16,13,16),(17,13,17),(18,14,16)]);G([(5,3,5),(6,3,6),(7,4,7),(8,4,6)]);G([(4,14,16),(5,14,17),(6,16,17)])
TR=[(16,15),(12,3),(5,2),(17,8),(3,17),(2,5),(6,19)];p.tree(*TR);p.bake(np.ones((H,W),bool))
def layer(rows):
    keepP,keepS=pt.PM.copy(),pt.SM.copy();o=np.zeros((H*16,W*16,4),np.uint8)
    for y in range(H):
        for x in range(W):
            i=int(p.d[y,x])&1023;e=(pt.PM[i] if i<512 else pt.SM[i-512])
            for q in rows:
                v=int(e[q]);ti=v&1023;pl=v>>12;T=pt.P.tiles if ti<512 else pt.S.tiles;ti%=512
                if ti>=len(T):continue
                c=T[ti];c=c[:,::-1] if v&1024 else c;c=c[::-1] if v&2048 else c
                P_=np.array((pt.P if pl<6 else pt.S).pals[pl],np.uint8);yy,xx=y*16+(q%4)//2*8,x*16+(q%4)%2*8;b=o[yy:yy+8,xx:xx+8];b[c>0]=np.c_[P_[c[c>0]],np.full((c>0).sum(),255)]
    return o
low,top=layer(range(0,8)),layer(range(8,12))
# island outline: two lobes and a neck, frayed
yy,xx=np.mgrid[0:H*16,0:W*16].astype(float);n=nd.gaussian_filter(r.normal(size=(H*16,W*16)),9);n/=np.abs(n).max();n2=nd.gaussian_filter(r.normal(size=(H*16,W*16)),3);n2/=np.abs(n2).max()
f=lambda cx,cy,rx,ry:1-np.hypot((xx-cx*16)/(rx*16),(yy-cy*16)/(ry*16))
s=np.maximum.reduce([f(10.6,16.9,9.0,4.7),f(5.5,17.6,4.6,3.6),f(10.2,6.0,9.0,4.6),f(16.2,8.6,4.4,4.4),np.where((yy>9*16)&(yy<15*16),1-np.abs(xx-(10.4+.5*np.sin(yy/14))*16)/(3.4*16),-1)])
A=(s+n*.14+n2*.05)>.03;A=nd.binary_opening(A,iterations=3);lb,k=nd.label(A);A=lb==np.bincount(lb.ravel())[1:].argmax()+1;A=nd.binary_fill_holes(A);A[:26]=0;A[H*16-30:]=0
# whole trees only
TK=[]
for x,y in TR:
    q=A[y*16+8:y*16+30,x*16+2:x*16+30].mean();print('tree',x,y,round(q,2));TK.append(q>.97)
grade=lambda a:np.dstack([(a[...,:3].astype(float)*np.array([.80,.74,1.02])+np.array([10,0,26])).clip(0,255).astype(np.uint8),a[...,3]])
low,top=grade(low),grade(top)
# the void: deep violet, stars, the bright tear it all fell through
v=np.zeros((H*16,W*16,3));d=np.abs((xx-W*8)*.55+(yy-H*8)*.18+18*np.sin(yy/46)+n*60)/(W*16);v[:]=[14,8,34];v+=np.exp(-(d/.10)**2)[...,None]*np.array([70,24,110])*.7;v+=np.exp(-(d/.02)**2)[...,None]*np.array([60,60,90])*.6
mg=np.clip((np.minimum.reduce([xx,W*16-1-xx,yy,H*16-1-yy])-18)/30,0,1)[...,None];v=np.array([14,8,34])*(1-mg)+v*mg
bay=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16;lv=np.floor(v/12+np.tile(bay,(H*4,W*4))[...,None]*.9)*12;v=lv.clip(0,255)
void=Image.fromarray(v.astype(np.uint8)).convert('RGBA');D=ImageDraw.Draw(void)
for _ in range(120):
    x,y=int(r.integers(18,W*16-18)),int(r.integers(18,H*16-18));c=[(150,140,200),(90,80,150),(230,230,255),(120,220,240)][r.integers(4)];D.point((x,y),fill=c)
    if r.random()<.12:D.line((x-1,y,x+1,y),fill=c);D.line((x,y-1,x,y+1),fill=c)
# rock underneath
R0=[(20,14,40),(52,38,78),(84,62,104),(116,88,128),(150,118,148)]
def under(mask,img,dep):
    a=np.array(img);h,w=mask.shape;hh=nd.gaussian_filter(r.normal(size=w),2.2);hh/=np.abs(hh).max();h2=np.repeat(r.uniform(0,1,w//5+2),5)[:w]
    for x in range(w):
        ys=np.nonzero(mask[:,x]&~np.r_[mask[1:,x],False])[0]
        for y in ys:
            e=min(1,min(abs(x-t) for t in(np.nonzero(mask[y])[0].min(),np.nonzero(mask[y])[0].max()))/40+.35);t=int(dep*e*(.55+.35*hh[x]+.45*h2[x]))
            for q in range(1,t+1):
                if y+q>=h or mask[y+q,x]:break
                z=q/t;k=3 if q<3 else 2 if z<.45 else 1
                if (x+q//3)%7==0 or (q%6==0 and (x//5)%2):k=max(1,k-1)
                if (x*3+q*5)%23==0 and k<3:k+=1
                a[y+q,x]=R0[0]+(255,) if q==t or q==1 else R0[k]+(255,)
    return Image.fromarray(a)
base=under(A,void,34)
# small pieces that came loose
def chunk(cx,cy,rx,ry,img):
    q=np.zeros(A.shape,bool);q|=(np.hypot((xx-cx)/rx,(yy-cy)/ry)+n2*.35)<1;q&=~nd.binary_dilation(A,iterations=6);return q
C=np.zeros_like(A)
for cx,cy,rx,ry in((30,186,14,7),(322,215,9,5),(62,166,7,4),(44,214,6,4),(318,20,11,5),(20,40,9,5),(60,332,10,5),(292,340,12,6)):C|=chunk(cx,cy,rx,ry,None)
base=under(C,base,12);b=np.array(base);lawn=grade(np.dstack([np.tile(pt.pic(0),(H,W,1)),np.full(A.shape,255,np.uint8)]))
b[C]=lawn[C];b[A,:3]=low[A,:3];rim=A&~nd.binary_erosion(A,iterations=1);rim2=A&~nd.binary_erosion(A,iterations=3)&~rim;gr=(28,60,72);b[rim]=(24,30,56,255);b[rim2,:3]=(b[rim2,:3]*.78).astype(np.uint8);rc=C&~nd.binary_erosion(C);b[rc]=(24,30,56,255)
canopy=np.zeros(A.shape,bool)
for (x,y),ok in zip(TR,TK):canopy[(y-1)*16:(y+2)*16,max(0,x*16-8):x*16+40]=1
top[~A&~canopy]=0
LW=grade(np.dstack([np.tile(pt.pic(0),(H,W,1)),np.full(A.shape,255,np.uint8)]));tb=np.zeros(A.shape,bool)
for x,y in TR:
    q=(slice(y*16,y*16+32),slice(x*16,x*16+32));df=(np.abs(low[q][...,:3].astype(int)-LW[q][...,:3]).sum(2)>30);df=nd.binary_fill_holes(nd.binary_opening(df));tb[q]|=df
use=tb;b[use,:3]=low[use,:3]
B=Image.fromarray(b);T_=Image.fromarray(top)
D=ImageDraw.Draw(B)
# the gate home and the console
def gate(D,cx,cy):
    for k,(a,c) in enumerate(((11,(20,12,48)),(10,(40,208,248)),(8,(96,64,200)),(6,(48,28,112)),(4,(168,120,248)),(2,(248,240,255)))):D.ellipse((cx-a,cy-int(a*1.35),cx+a,cy+int(a*1.35)),fill=c)
    for t in range(14):
        z=t*.45+.6;q=9.5*z/7;x,y=cx+q*np.cos(z*2.1),cy+q*1.35*np.sin(z*2.1);D.point((int(x),int(y)),fill=(120,232,255))
gate(D,10*16+8,20*16+2)
import city as c
sg=Image.fromarray(c.S['sign']);print('sign',sg.size);B.alpha_composite(sg,(10*16+8-sg.width//2,4*16-sg.height))
for x,y in((6,4),(14,6),(11,20),(15,12)):
    l=Image.new('RGBA',(10,16),(0,0,0,0));q=ImageDraw.Draw(l);q.polygon([(4,0),(5,0),(8,9),(6,15),(3,15),(1,9)],fill=(24,16,56));q.polygon([(4,2),(5,2),(7,9),(5,14),(4,14),(2,9)],fill=(104,72,216));q.polygon([(4,2),(4,13),(2,9)],fill=(176,152,255));q.line((5,3,6,8),fill=(72,216,248))
    B.alpha_composite(l,(x*16+3,y*16))
v_=B.copy();v_.alpha_composite(T_);v_.convert('RGB').resize((W*16*3,H*16*3),0).save('/tmp/fr/pocket.png')
if '-i' in sys.argv:
    from pads import *
    CL=Image.new('RGBA',B.size,(0,0,0,0));wk=np.array([[A[y*16+1:y*16+15,x*16+1:x*16+15].mean()>.96 for x in range(W)] for y in range(H)]);col=(p.d>>10&3)
    wk&=(col==0)
    for x,y in((10,3),(6,4),(14,6),(11,20),(15,12),(10,20)):wk[y,x]=0
    gset={(x,y) for y in range(H) for x in range(W) if int(p.g[y,x]) in pt.GR.values() and wk[y,x]};print('grass cells',len(gset))
    beh={(x,y):'MB_TALL_GRASS' for x,y in gset}
    T,pal,M,g,_,bl,_=make([B,CL,T_],[B,CL,T_],60,beh);bk=g|(3<<12)|((~wk).astype(int)<<10)
    install(('RiftPocket','RiftPocketB'),('primary/rift_pocket','secondary/rift_pocket_b'),T,pal,M)
    bk.astype('<u2').tofile(R+'data/layouts/EvermereRiftPocket/map.bin');np.array([g[0,0]|1<<10,g[0,0]|1<<10,g[0,0]|1<<10,g[0,0]|1<<10],'<u2').tofile(R+'data/layouts/EvermereRiftPocket/border.bin')
    q=R+'data/layouts/layouts.json';j=json.load(open(q))
    for l in j['layouts']:
        if l.get('id')=='LAYOUT_EVERMERE_RIFT_POCKET':l.update(primary_tileset='gTileset_RiftPocket',secondary_tileset='gTileset_RiftPocketB')
    json.dump(j,open(q,'w'),indent=2)
    lab_,_n=nd.label(wk);print('reach',[lab_[y,x] for x,y in((10,19),(10,4),(11,5),(10,13),(10,14))]);print('\n'.join(''.join('.' if v else '#' for v in z) for z in wk))
