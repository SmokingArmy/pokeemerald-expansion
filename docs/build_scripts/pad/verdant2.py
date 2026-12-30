"""Verdant Expanse, built from the same tiles as Evermere and its routes. Only the pad, the ship, the marker stone,
the falls and a few alien plants are new."""
import sys;sys.path[:0]=['/home/claude/w/pad','/home/claude/w']
from verdant import *
import mapr
from plants import PLANT,glowbush,fixflag
FLAG_=fixflag(FLAG_);BOXV=BOXV.crop((0,0,BOXV.width,BOXV.height-1))
CW,CH=42,50;VW,VH=CW*16,CH*16;DX,DY=128,48
SRC={'L':mapr.Map('LAYOUT_EVERMERE_LAKESIDE'),'R':mapr.Map('LAYOUT_ROUTE102'),'O':mapr.Map('LAYOUT_ROUTE101')}
from totile import EN
def layers(m,i,_c={}):                                 # one metatile as three 16x16 pictures
    if (id(m),i) in _c:return _c[id(m),i]
    t=m.P if i<512 else m.S;k=i%512;o=np.zeros((3,16,16,4),np.uint8);o[0,...,:3]=m.P.pals[0][0];o[0,...,3]=255
    for q,v in enumerate(t.meta[k*12:k*12+12]):
        v=int(v);ti=v&1023;p=v>>12;T_=m.P.tiles if ti<512 else m.S.tiles;ti%=512
        if ti>=len(T_):continue
        c=T_[ti]
        if v&1024:c=c[:,::-1]
        if v&2048:c=c[::-1]
        pl=np.array((m.P if p<6 else m.S).pals[p],np.uint8);y,x=(q%4)//2*8,(q%4)%2*8;b=o[q//4,y:y+8,x:x+8];b[c>0,:3]=pl[c[c>0]];b[c>0,3]=255
    _c[id(m),i]=o;return o
class Grid:
    def __init__(s):s.img=np.zeros((3,VH,VW,4),np.uint8);s.blk=np.zeros((CH,CW),int);s.beh=np.zeros((CH,CW),int)
    def cell(s,x,y,k,sx,sy,flip=False):
        if not(0<=x<CW and 0<=y<CH):return
        m=SRC[k];v=int(m.d[sy,sx]);i=v&1023;p=layers(m,i);p=p[:,:,::-1] if flip else p;s.img[:,y*16:y*16+16,x*16:x*16+16]=p;s.blk[y,x]=v&~1023;s.beh[y,x]=int((m.P if i<512 else m.S).attr[i%512])&511
    def stamp(s,k,x0,y0,x1,y1,dx,dy,flip=False,skip=()):   # source corners included
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if (x,y) in skip:continue
                s.cell(dx+(x1-x if flip else x-x0),dy+y-y0,k,x,y,flip)
    def fill(s,k,sx,sy,x0,y0,x1,y1):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):s.cell(x,y,k,sx,sy)
GRASS_=('L',30,21)
def treesprite():                                      # the game's own big tree, lifted off the lawn
    g=np.array([[layers(SRC['L'],int(SRC['L'].d[30,21]&1023))[0] for _ in range(4)] for _ in range(3)])[0,0];o=np.zeros((48,64,4),np.uint8)
    for j,y in enumerate((8,9,10)):
        for i,x in enumerate((14,15,16,17)):
            c=layers(SRC['L'],int(SRC['L'].d[y,x]&1023));p=Image.fromarray(c[0]);p.alpha_composite(Image.fromarray(c[1]));p.alpha_composite(Image.fromarray(c[2]));p=np.array(p);q=np.array(Image.fromarray(layers(SRC['L'],int(SRC['L'].d[21,30]&1023))[0]));m=(p!=q).any(2);p[~m]=0;o[j*16:j*16+16,i*16:i*16+16]=p
    full=Image.new('RGBA',(64,48))
    for j,y in enumerate((8,9,10)):
        for i,x in enumerate((14,15,16,17)):
            for k in range(3):full.alpha_composite(Image.fromarray(layers(SRC['L'],int(SRC['L'].d[y,x]&1023))[k]),(i*16,j*16))
    o=np.array(full);_g=Image.new('RGBA',(16,16));[_g.alpha_composite(Image.fromarray(layers(SRC['L'],int(SRC['L'].d[21,30]&1023))[k])) for k in range(3)];lawn={tuple(v) for v in np.array(_g)[...,:3].reshape(-1,3)};isl=np.array([[tuple(v) in lawn for v in r] for r in o[...,:3]]);l,n=nd.label(isl);e=set(np.r_[l[0],l[-1],l[:,0],l[:,-1]])-{0};o[np.isin(l,list(e))]=0
    l,n=nd.label(o[...,3]>0,np.ones((3,3)));k=np.bincount(l.ravel());k[0]=0;o[l!=k.argmax()]=0;return Image.fromarray(o)
TREEG=treesprite()
BLUE=set();TREES2=[]                                              # (column of the right half, bottom row)
def border():
    wl=[5,6,5,4,3,3,3,3,3,3,4,4,5,5,5,5,5,4,4,5,5,6,7,8];wr=[3,3,3,3,4,4,3,3,4,4,3,3,2,2,3,3,2,3,3,4,4,5,6,7]
    for r,(a,b) in enumerate(zip(wl,wr)):
        y=3+r*2
        # near the edges the rows line up with the 2x2 border that repeats outside the map
        for x in range(r%2 if y<38 else 0,a+1,2):TREES2.append((x,y))
        TREES2.extend(((0,y),(CW,y)))
        for x in range(CW-(r+1)%2+ (0),CW-b-1,-2):TREES2.append((x,y))
    for x in range(1,CW+1,2):
        if x not in(9,):TREES2.append((x,2 if 1 else 1))
    for x in range(0,CW+1,2):
        if x not in(8,10):TREES2.append((x,1))
    for x in list(range(9,18,2))+list(range(25,40,2)):TREES2.append((x,CH-2))
    for x in list(range(8,18,2))+list(range(24,40,2)):TREES2.append((x,CH-1))
    for x in range(0,CW+1,2):TREES2.append((x,CH+1))
    BLUE.update({(16,30),(14,8),(33,8),(16,37),(24,46),(8,45),(36,40),(36,14),(7,28)})
    for t in((16,30),(14,8),(31,7),(33,8),(16,37),(14,47),(24,46),(8,45),(36,40),(36,14),(7,28)):TREES2.append(t)
    TREES2[:]=sorted(set(TREES2),key=lambda t:(t[1],t[0] in(0,CW),t[0]))
LK={(10,17),(11,17),(12,17)}
# ---- lake, trail and tall grass are painted as free shapes with the tiles' own textures and edge colours
def flat(k,x,y):
    i=Image.new('RGBA',(16,16));[i.alpha_composite(Image.fromarray(layers(SRC[k],int(SRC[k].d[y,x]&1023))[q])) for q in range(3)];return np.array(i)
def wob(p,s,seed):return (np.tile(norm(pn(p,s,seed)),(VH//p+1,VW//p+1))[:VH,:VW]-.5)*2
_Y,_X=np.mgrid[0:VH,0:VW].astype(float)
def ell(l,amp=.0,seed=5):
    m=np.zeros((VH,VW));n=wob(64,16,seed)*amp
    for x,y,a,b in l:m=np.maximum(m,1-np.hypot((_X-x)/a,(_Y-y)/b)+n)
    return m
def trail(pts,r=23.5):
    from scipy.interpolate import CubicSpline
    p=np.array(pts,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];q=np.linspace(0,t[-1],int(t[-1]/2));c=CubicSpline(t,p)(q);d=np.full((VH,VW),99.)
    for x,y in c:
        a,b=slice(max(0,int(y)-40),int(y)+40),slice(max(0,int(x)-40),int(x)+40);d[a,b]=np.minimum(d[a,b],np.hypot(_X[a,b]-x,_Y[a,b]-y))
    return d<r+wob(32,4,9)*2.2
PATHM=trail([(328,310),(328,345),(318,395),(330,445),(338,495),(318,550),(304,605),(318,655),(340,705),(334,755),(328,800),(328,830)])|trail([(322,398),(272,412),(222,402),(188,364),(176,318),(172,296)],21)|trail([(312,580),(352,604),(404,612),(450,600),(471,580),(472,568)],22)|trail([(312,630),(268,664),(222,668),(192,642),(184,612)],21)
LAKEM=((ell([(150,148,64,50),(112,178,44,46),(168,196,40,40)],.10)>0)&(_Y>100))|((np.abs(_X-144-3*np.sin(_Y/9))<23)&(_Y<110))
GRASSM=ell([(132,492,50,38),(182,520,58,36),(214,548,36,20)],.22,6)>0,ell([(448,690,62,34),(508,706,52,34),(470,722,40,20)],.22,7)>0,ell([(520,336,52,26),(566,350,34,26)],.22,8)>0
def curve(m,seed,amp=.16):
    """the shape again, but cut from 8x8 pieces: straight, 45 degree and rounded edges that repeat"""
    pad=np.pad(m.astype(float),4,mode='edge');gy,gx=VH//8+1,VW//8+1;bits=np.array([[pad[max(0,y*8):y*8+8,max(0,x*8):x*8+8].mean()>.5 for x in range(gx)] for y in range(gy)],float)
    f=(np.arange(8)+.5)/8;Y=np.repeat(np.arange(VH//8),8);X=np.repeat(np.arange(VW//8),8);u=np.tile(f,VH//8)[:,None];v=np.tile(f,VW//8)[None]
    F=(bits[Y][:,X]*(1-v)+bits[Y][:,X+1]*v)*(1-u)+(bits[Y+1][:,X]*(1-v)+bits[Y+1][:,X+1]*v)*u;n=np.tile((norm(pn(16,4,seed)+.5*pn(16,2,seed+1))-.5)*2*amp,(VH//16,VW//16));full=(bits[Y][:,X]+bits[Y][:,X+1]+bits[Y+1][:,X]+bits[Y+1][:,X+1])
    return np.where(full==4,9,np.where(full==0,-9,F+n))
PATHF=curve(PATHM,9);LAKEF=curve(LAKEM,11,.10);GRASSF=[curve(m,33,.2) for m in GRASSM];PATHM=PATHF>.5;LAKEM=LAKEF>.5;GRASSM=[f>.5 for f in GRASSF]
def paint(g):
    b=g.img[0];lawn=flat(*GRASS_);b[...,:3]=np.where(g.img[0][...,3:]>0,b[...,:3],0)
    tex=lambda k,x,y:np.tile(flat(k,x,y),(CH,CW,1))
    def lay(F,t,edge,wd,light=None):
        m=F>.5;b[m,:3]=t[m,:3];b[m,3]=255;g.img[1][m]=0;g.img[2][m]=0;r=m&(F<.5+wd);b[r,:3]=edge
        if light is not None:r=m&(F<.5+wd*.5);b[r,:3]=light
    lay(PATHF,tex('L',22,8),C('c8a868'),.24);lay(LAKEF,tex('L',12,22),C('c88050'),.26,C('e8a878'))
    tg=flat('L',10,33);lset={tuple(v) for v in lawn[...,:3].reshape(-1,3)};op=np.array([[tuple(v) not in lset for v in r] for r in tg[...,:3]]);T_=np.tile(tg,(CH,CW,1));OP=np.tile(op,(CH,CW));LW=np.tile(lawn,(CH,CW,1))
    for F in GRASSF:
        m=F>.5;g.img[1][m]=0;g.img[2][m]=0;b[m,:3]=LW[m,:3];b[m,3]=255;q=m&(OP|(F>.86));b[q,:3]=T_[q,:3];b[q&~OP,:3]=C('409868');b[m&(F<.68),:3]=C('287858')
    for y in range(CH):
        for x in range(CW):
            c=(slice(y*16,y*16+16),slice(x*16,x*16+16))
            if LAKEM[c].mean()>.30:g.blk[y,x]=1<<10|1<<12;g.beh[y,x]=int((SRC['L'].P if int(SRC['L'].d[22,12]&1023)<512 else SRC['L'].S).attr[int(SRC['L'].d[22,12]&1023)%512])&511
            elif any(m[c].mean()>.5 for m in GRASSM):
                i=int(SRC['L'].d[33,10]);g.blk[y,x]=i&~1023;g.beh[y,x]=int((SRC['L'].P if (i&1023)<512 else SRC['L'].S).attr[(i&1023)%512])&511
def recolour(im,mp):
    a=np.array(im);o=a.copy()
    for k,v in mp:
        d=np.abs(a[...,:3].astype(int)-np.array(C(k))).sum(2);o[(d<=np.array([np.abs(a[...,:3].astype(int)-np.array(C(q))).sum(2) for q,_ in mp]).min(0))&(a[...,3]>0)&(a[...,1]>a[...,0]+18),:3]=C(v)
    return Image.fromarray(o)
TREEB=recolour(TREEG,(('28504c','182858'),('287858','184880'),('309858','2068a0'),('48b078','3890c0'),('58d080','60b8e0'),('80f0b0','b8f0f8')))
def nebobj(x0,y0,x1,y1):                               # glowing plants from the Nebulane tiles, without the orange ground
    m=NB;i=np.concatenate([np.concatenate([np.array(m.metat(int(m.d[y,x]&1023))) for x in range(x0,x1)],1) for y in range(y0,y1)]).astype(int);k=~((i[...,0]>i[...,2]+12));k=nd.binary_opening(k,np.ones((2,2)));l,n=nd.label(k,np.ones((3,3)));c=np.bincount(l.ravel());c[0]=0;k=np.isin(l,np.nonzero(c>25)[0]);return Image.fromarray(rgba(*trim(i.astype(float),k)),'RGBA')
NB=mapr.Map('LAYOUT_NEBULANE_BASE');GLOWF=nebobj(14,38,15,39);GLOWB=glowbush()
def terrain():
    g=Grid();g.fill(*GRASS_,0,0,CW-1,CH-1)
    g.fill('R',35,4,0,5,12,5);g.stamp('R',39,3,40,4,13,4);g.cell(14,3,'R',71,5);g.cell(14,5,*GRASS_)
    # hill with its own stairs
    g.stamp('L',24,3,37,12,24,24)
    for x,y in((37,32),):g.cell(x,y,*GRASS_)
    paint(g)
    for (sx,sy),l in SMALL.items():
        for x,y in l:
            g.cell(x,y,'L',sx,sy)
            if (sx,sy) not in((8,12),(5,30)):g.blk[y,x]=3<<12
    for x,y in SAPLING:g.cell(x,y-1,'L',9,7);g.cell(x,y,'L',9,8)
    return g
SMALL={(16,12):[(27,22),(24,40)],(18,12):[(24,23),(17,44)],(16,13):[(14,23),(29,22),(22,40)],(5,30):[(36,23),(18,46)],(38,16):[(27,9)],(32,16):[(35,10)]}
SAPLING=[(17,22),(9,25),(23,25),(12,44),(35,45),(28,12),(30,11)]
DECO2=dict(PLANT=[(15,22),(36,36),(8,41),(27,20)],CYAN=[(13,20),(24,22),(32,38),(8,37),(23,32),(7,23)],GLOWF=[(9,20),(25,24),(29,23),(9,39),(14,39),(34,35),(34,39),(16,33),(28,10),(34,11),(14,28),(37,24),(6,25),(10,44)],GLOWB=[(6,20),(31,40),(10,46),(15,27)])
def build2(FR=0,ship=True):
    if not TREES2:border()
    g=terrain();b,O,T=g.img[0][...,:3].astype(float),Image.fromarray(g.img[1]),Image.fromarray(g.img[2]);blk=g.blk;beh=g.beh
    def solid(x,y):
        if 0<=x<CW and 0<=y<CH:blk[y,x]=1<<10
    # the falls
    x0,x1=8*16-8,10*16+8;r=np.random.default_rng(77);ph=r.integers(0,16,x1-x0);kind=r.random(x1-x0);W5=[C(v) for v in('3078a8','4898c0','58a8d0','88d0e8','c0ecf8','f8f8f8')]
    for i,x in enumerate(range(x0,x1)):
        for y in range(4*16+4,6*16+10):
            q=(y-FR*2-ph[i]+int(kind[i]*3)*5)%16;c=3 if kind[i]<.42 else 2 if kind[i]<.72 else 4
            if q<5:c=4 if kind[i]<.72 else 5
            elif q>12:c=2 if kind[i]<.72 else 3
            if i<2 or i>=x1-x0-2:c=1
            b[y,x]=W5[c]
    top=np.array(T);md=np.array(O);top[4*16+4:6*16+10,x0:x1]=0;md[4*16+4:6*16+10,x0:x1]=0
    for i in range(x0-5,x1+5):
        for y in range(6*16+2,7*16+2):
            d=((i-(x0+x1)/2+.5)/((x1-x0)/2+5))**2+((y-6*16-9)/7.5)**2
            if d<1 and ((i*7+y*5+FR*3)%8<5 if d<.6 else (i*3+y*7+FR*5)%8<3):b[y,i]=W5[5] if (i+y+FR)%3 else W5[4];md[y,i]=0;top[y,i]=0
    O,T=Image.fromarray(md),Image.fromarray(top)
    # deep forest floor is in shade
    _o,_t=np.array(O),np.array(T);oc=np.pad(np.zeros((CH,CW),bool),1,constant_values=True)
    for x,y in TREES2:
        for c in(x-1,x):
            for q in(y,y-1):
                if 0<=c<CW and 0<=q<CH:oc[q+1,c+1]=1
    for y in range(CH):
        for x in range(CW):
            if oc[y:y+3,x:x+3].all():
                q=(slice(y*16,y*16+16),slice(x*16,x*16+16));b[q]=C('28604c');_o[q]=0;_t[q]=0
    O,T=Image.fromarray(_o),Image.fromarray(_t)
    for x in range(7,11):
        for y in(4,5):solid(x,y)
    # pad
    bi,ii,ti=PADS[ship];sub=b[DY:DY+H_,DX:DX+W];pad=PADM;m=np.array(O);n=np.array(T);m[DY:DY+H_,DX:DX+W][pad]=0;n[DY:DY+H_,DX:DX+W][pad]=0;O,T=Image.fromarray(m),Image.fromarray(n)
    sub[pad]=np.array(ii if ship else bi)[...,:3][pad];e=nd.binary_dilation(pad,iterations=2)&~nd.binary_dilation(pad);sub[e]=sub[e]*.8
    if ship:
        k=96-(193-SHIP.height);x=CX-SHIP.width//2+DX;T.alpha_composite(SHIP.crop((0,0,SHIP.width,k)),(x,193-SHIP.height+DY));sm=np.zeros((H_,W),bool);sm[193-SHIP.height:193,CX-SHIP.width//2:CX-SHIP.width//2+SHIP.width]=np.array(SHIP)[...,3]>0;sm[:96]=0;sm&=~pad;o=np.array(O);q=o[DY:DY+H_,DX:DX+W];q[sm,:3]=np.array(ii)[...,:3][sm];q[sm,3]=255;O=Image.fromarray(o)
        for a0,b0,a1,b1 in((10,6,14,6),(9,7,15,7),(8,8,16,8),(10,9,14,9),(10,10,11,10),(13,10,14,10)):
            for y in range(b0,b1+1):
                for x in range(a0,a1+1):solid(x+8,y+3)
    def put(o,cx,base,cols,rows=1,cut=None):
        x,y=cx-o.width//2,base-o.height;k=0 if cut is None else max(0,cut-y)
        if k:T.alpha_composite(o.crop((0,0,o.width,k)),(max(0,x),max(0,y))) if x>=0 and y>=0 else None
        O.alpha_composite(o.crop((0,k,o.width,o.height)),(x,y+k))
        for r_ in range(rows):
            for c in range(*cols):solid(c,(base-1)//16-r_)
    big=Image.new('RGBA',(VW+96,VH+96),(0,0,0,0));up=big.copy()   # trees may hang over the edge
    for x,y in TREES2:
        px,py=x*16-32+48,y*16-32+48;tr=TREEB if (x,y) in BLUE else TREEG;up.alpha_composite(tr.crop((0,0,64,24)),(px,py));low=tr.crop((0,24,64,48));big.alpha_composite(low,(px,py+24))
        # a tree in front hides the foot of the one behind
        u=np.array(up.crop((px,py+24,px+64,py+48)));w_=np.array(low)[...,3]>0;u[w_]=0;up.paste(Image.fromarray(u),(px,py+24))
        for c in(x-1,x):
            solid(c,y);solid(c,y-1)
    O.alpha_composite(big.crop((48,48,48+VW,48+VH)));T.alpha_composite(up.crop((48,48,48+VW,48+VH)))
    q_=flat('L',5,30);lw={tuple(v) for v in flat(*GRASS_)[...,:3].reshape(-1,3)};ro=q_.copy();ro[np.array([[tuple(v) in lw for v in r_] for r_ in q_[...,:3]])]=0;ro=Image.fromarray(ro)
    for x in(19,21,22):O.alpha_composite(ro,(x*16,47*16));solid(x,47)
    for n_,l in DECO2.items():
        for x,y in l:put(globals()[n_],x*16+8,y*16+15,(x,x+1) if n_!='GLOWF' else (0,0))
    put(FLAG_,29*16+14,17*16+15,(29,30),1,16*16);put(BOXV,33*16+8,17*16+15,(31,36),2,16*16-8);put(STONE,11*16+8,37*16+15,(10,13),1,37*16-8)
    for x,y in((136,127),(265,127),(136,255),(265,255)):put(LAMP,x+DX,y+DY,((x+DX)//16,(x+DX)//16+1),1,y+DY-15)
    return b,np.array(O),np.array(T),blk,beh
PADS={True:compose(True)};PADS[False]=compose(False)
PADM=nd.binary_dilation(symm(pm(octa(CX,108,262,95,40))))|nd.binary_dilation(symm(pm([(CX-24,246),(CX+23,246),(CX+34,261),(CX+23,276),(CX-24,276),(CX-35,261)])))
im=lambda a,b_,c:(lambda i:(i.alpha_composite(Image.fromarray(b_)),i.alpha_composite(Image.fromarray(c)),i)[2])(Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA'))
if __name__=='__main__':
    b,o,t,k,h=build2();b=b[...,:3];im(b,o,t).convert('RGB').resize((VW*2,VH*2),0).save('/tmp/fr/v2.png')
