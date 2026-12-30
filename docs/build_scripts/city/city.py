"""Neon city on a space platform. All neon is drawn in one blue ramp; every 8x8 cell carries a hue number, and the
hue only picks another palette, so one set of tiles gives blue, pink, gold and green districts."""
from parts import *
CW,CH=66,64;VW,VH=CW*16,CH*16
C=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
def neon(a):r,g,b=[a[...,i].astype(int) for i in range(3)];return (b>r+44)&(b>70)
# ---- shared palette: 10 greys + 5 neon steps
_n=[np.array(B[k]) for k in('b1','lab','side','cen','mart','booth','lamp','slamp','pave','lite','brH','brV','tower','tower2','stall','bench')]
px=np.concatenate([a[a[...,3]>0][:,:3] for a in _n]).astype(float);nm=neon(px);W3=np.sqrt(np.array([2,4,1.5]))
def km(p,k,s=0):
    u,c=np.unique(p,axis=0,return_counts=True);c=np.sqrt(c);best=None
    for sd in range(12):
        r=np.random.RandomState(sd);m=u[r.choice(len(u),k,False,c/c.sum())]
        for _ in range(40):
            l=(((u[:,None]-m[None])*W3)**2).sum(2).argmin(1);m=np.array([np.average(u[l==i],axis=0,weights=c[l==i]) if (l==i).any() else u[r.randint(len(u))] for i in range(k)])
        e=(c*(((u[:,None]-m[None])*W3)**2).sum(2).min(1)).sum()
        if best is None or e<best[0]:best=(e,m)
    m=best[1];return m[np.argsort(m.sum(1))]
_g=px[~nm];_g=_g[(_g[:,2]-_g[:,0]<44)&(_g[:,0]<_g[:,2]+30)]
GREY=(km(_g,10)//8*8).astype(int);NEON=np.array([C(h) for h in('184890','2070c8','38a8e8','50f0f0','c8f8f8')])//8*8
NP=np.concatenate([GREY,NEON]);RAMPS=[NEON,np.array([C(h) for h in('701060','b82088','f04098','ff70b0','ffd0e8')]),np.array([C(h) for h in('804010','c07018','f0a828','f8e050','fff8c0')]),np.array([C(h) for h in('104850','188070','28b880','60f0a0','d8fff0')])]
RAMPS=[r//8*8 for r in RAMPS];G_=lambda i:tuple(GREY[i]);N_=lambda i:tuple(NEON[i])
def snap(i,force=None):
    a=np.array(i.convert('RGBA'));o=a[...,3]>127;p=a[...,:3].astype(float);m=neon(a) if force is None else force(a)
    q=np.where(m[...,None],(p[...,None,:]-0).sum(-1)*0,0)
    d=((p[...,None,:]-NP[None,None])*W3)**2;d=d.sum(-1);d[...,10:]+=np.where(m,0,1e9)[...,None];d[...,:10]+=np.where(m,1e9,0)[...,None];a[...,:3]=NP[d.argmin(-1)];a[...,3]=np.where(o,255,0);a[~o]=0;return a
def sym(a,ax,box=None):                                # right half mirrored to the left, except the roof box
    h,w=a.shape[:2];n=min(w-ax,ax);o=np.zeros((h,2*n,4),np.uint8);r=a[:,ax:ax+n];o[:,n:]=r;o[:,:n]=r[:,::-1]
    if box:x0,y0,x1,y1=box;o[y0:y1,x0-ax+n:x1-ax+n]=a[y0:y1,x0:x1]
    return o
S={k:snap(B[k]) for k in('b1','lab','side','cen','mart','booth','lamp','slamp','sign','tower','tower2','bench')}
_m0=S['mart'];S['mart']=sym(S['mart'],56,(8,8,28,28));S['b1']=sym(S['b1'][:,:80],40,(8,8,28,28));S['lab']=sym(S['lab'][:,:94],47,(14,8,34,28));S['side']=sym(S['side'][:,1:65],32,None)
S['mart'][40:60,44:70]=_m0[40:60,44:70]
S['side']=np.where(1,S['side'],0).astype(np.uint8)
def bar(a,x0,y0,x1,y1,c):a[y0:y1,x0:x1,:3]=c;a[y0:y1,x0:x1,3]=255
# shop front with an empty sign panel
_p=S['mart'].copy();DK=tuple(_p[44,20,:3])
for y in range(41,59):_p[y,34:78]=_p[y,20]
for y in range(41,59):
    if tuple(_p[y,20,:3]) in {tuple(v) for v in NEON}:_p[y,34:78,:3]=DK
S['shop']=_p
_l=S['lab'].copy();LB=(17,82,77,102)

def icon(rows):return np.array([[' .:oO#'.index(c) if c in ' .:oO#' else 0 for c in r.ljust(max(map(len,rows)))] for r in rows])
ICON=dict(
 mic=icon(['      OOO  ','     OoooO ','     Oo#oO ','     OoooO ','    ooOOO  ','   ooo     ','  ooo      ',' ooo       ','ooo        ','oo         ']),
 star=icon(['      #      ','     O#O     ','     O#O     ','OOOOOo#oOOOOO',' OOoooooooOO ','   OoooooO   ','   OooOooO   ','  OooO OooO  ','  OOO   OOO  ',' OO       OO ']),
 board=icon(['                  oo','                ooOO','   OOOOOOOOOOOOOOOO ',' OO###########OOO   ','OOOOOOOOOOOOOOO     ','  ::       ::       ',' ooo      ooo       ','  :        :        ']),
 box=icon(['OOOOOOOOOOOO','O    ##    O','O    ##    O','OOOOOOOOOOOO','O          O','O  oooo    O','O          O','O    oooo  O','OOOOOOOOOOOO']),
 alien=icon(['  OO        OO  ','   OO      OO   ','  OOOOOOOOOOOO  ',' OOO  OOOO  OOO ','OOOO  OOOO  OOOO','OOOOOOOOOOOOOOOO','OO OOOOOOOOOO OO','OO OO      OO OO','     OOO OOO    ']),
 bowl=icon(['   o   o   o ','    o   o   o','   o   o   o ','OOOOOOOOOOOOO','OO#########OO',' OOoooooooOO ','  OOoooooOO  ','    OOOOO    ']),
 bed=icon(['OO             ','OO             ','OO ##OOOOOOOO  ','OO ##OOOOOOOOO ','OOOOOOOOOOOOOOO','OOoooooooooooOO','OO           OO']),
 note=icon(['    OOOOOOO','    O#####O','    O     O','    O     O','    O     O',' OOOO  OOOO','OO#OO OO#OO','OOOO  OOOO ']),
 pot=icon(['   OOO   ','   ooo   ','   OOO   ','  OO OO  ',' OO   OO ',' OOoooOO ',' O#####O ',' OOOOOOO ']),
 bolt=icon(['     OOO','    OO# ','   OO#  ','  OOOOOO','    O#O ','   O#O  ','  OO    ',' OO     ']),
 cart=None,ball=None)
def putic(a,ic,cx,cy):
    h,w=ic.shape;x,y=cx-w//2,cy-h//2;m={2:N_(0),3:N_(1),4:N_(3),5:N_(4),1:N_(0)}
    for j in range(h):
        for i in range(w):
            if ic[j,i]:a[y+j,x+i,:3]=m[int(ic[j,i])]
    return a
def shop(ic):return putic(S['shop'].copy(),ICON[ic],56,49)
def labs(ic):
    a=_l.copy();bar(a,18,83,76,98,DK);return putic(a,ICON[ic],47,90)
CEN=S['mart'].copy();_c=snap(B['cen']);_c=_c[:,2:114] if _c.shape[1]>=114 else _c;CEN[40:60,44:68]=_c[40:60,44:68]
def big1(a):l,k=nd.label(a[...,3]>0,np.ones((3,3)));c=np.bincount(l.ravel());c[0]=0;a=a.copy();a[l!=c.argmax()]=0;return np.array(trim(a))
def fillh(a):m=nd.binary_fill_holes(a[...,3]>0)&(a[...,3]==0);a=a.copy();a[m,:3]=G_(1);a[m,3]=255;return a
_t=S['tower'][3:,:78].copy();_t[:,77:]=0;_t=big1(_t)
for y in range(_t.shape[0]):
    x=np.nonzero(_t[y,:,3])[0];q=_t[y,x[0]:x[-1]+1];q[q[:,3]==0]=(*G_(2),255)
S['tower']=_t
_u=S['tower2'];_v=np.zeros((44+_u.shape[0]-50,80,4),np.uint8);_v[44:,1:79]=_u[50:];_v[:44]=S['b1'][:44];S['tower2']=fillh(_v)
def lsym(a,ax):l=a[:,:ax];return np.concatenate([l,l[:,::-1]],1)
S['tower']=lsym(S['tower'],38);_x=S['tower2'][:,:40];_y2=S['tower2'].copy();_y2[44:]=lsym(_y2,40)[44:];S['tower2']=_y2
S['lamp']=fillh(big1(S['lamp']));S['bench']=big1(S['bench']);S['sign']=big1(S['sign'])
_q=S['lamp']
for y in range(18):
    x=np.nonzero(_q[y,:,3])[0]
    if len(x):q=_q[y,x[0]:x[-1]+1];q[q[:,3]==0]=(*G_(1),255)
# the gym: the sheet lost its right edge, so the left half is mirrored
g=np.array(Image.open('/home/claude/w/cy/review/multiverse_cyberpunk_gym/source_rgba.png').convert('RGBA'))[0:112,:104];g[g[...,3]<200]=0;_y,_x=np.nonzero(g[...,3]);g=g[_y.min():_y.max()+1,_x.min():]
GX=68;GYM=np.concatenate([g[:,:GX],g[:,:GX][:,::-1]],1)//8*8;GYM[...,3]=np.where(GYM[...,3]>0,255,0)
stall=B['stall'];_a=np.array(stall);_aw=(_a[...,0]>_a[...,2]+40);t=_a.copy();t[_aw,:3]=np.where((_a[_aw][:,1]>150)[:,None],N_(2),N_(1));STALL=snap(Image.fromarray(t));STALL=np.pad(STALL,((0,1),(0,1),(0,0)))
# room for a seller: posts are longer and the counter is deeper
_h=np.nonzero(STALL[:,20,3]==0)[0];_h=_h[(_h>8)&(_h<36)];_a,_b=_h.min(),_h.max()+1;_post=STALL[_a:_a+1].copy();_post[:,8:32]=0;_cnt=STALL[_b:39];_n=56-_a-len(_cnt)-6
STALL=np.concatenate([STALL[:_a],np.repeat(_post,_n,0),_cnt[:4],np.repeat(_cnt[4:5],6,0),_cnt[4:]]);
_t=int(np.nonzero(STALL[_a+3:,20,3])[0][0])+_a+3       # goods on the counter, steam and all
for x,w in((7,5),(15,6),(24,4),(30,4)):
    STALL[_t-2:_t+5,x:x+w,:3]=G_(0);STALL[_t-2:_t+5,x:x+w,3]=255;STALL[_t-1:_t+4,x+1:x+w-1,:3]=N_(2);STALL[_t-1:_t+1,x+1:x+w-1,:3]=N_(3);STALL[_t-1,x+1,:3]=N_(4)
STALL[_t+7:_t+8,5:35,:3]=N_(1)
def clean(n,big=True):
    a=np.array(B[n]);l,k=nd.label(a[...,3]>0,np.ones((3,3)));c=np.bincount(l.ravel());c[0]=0;a[l!=c.argmax()]=0;return np.array(trim(a))//8*8*np.array([1,1,1,1],np.uint8)
def opq(a):a=a.copy();a[...,3]=np.where(a[...,3]>0,255,0);return a
HEDGE_=None
CONE,HEDGE,TREE1,TREE2,ARENA=[opq(clean(n)) for n in('cone','hedge','tree1','tree2','arena')]
if __name__=='__main__' and 'parts' in sys.argv:
    L=[S[k] for k in('b1','side','tower','tower2','booth')]+[CEN,S['mart'],shop('mic'),shop('board'),shop('star'),labs('alien'),labs('star'),GYM,STALL,S['lamp'],S['sign'],S['bench'],HEDGE,TREE1,ARENA,CONE]
    W=Image.new('RGB',(1500,1300),(150,60,150));x=y=hm=0
    for a in L:
        q=Image.fromarray(a);q=q.resize((q.width*3,q.height*3),0)
        if x+q.width>1500:x=0;y+=hm+8;hm=0
        W.paste(q,(x,y),q);x+=q.width+8;hm=max(hm,q.height)
    W.save('/tmp/fr/parts2.png');print(GREY.tolist());sys.exit()

HEDGE=HEDGE[:24,2:40];ARENA=np.concatenate([ARENA[:,:37],ARENA[:,:37][:,::-1]],1);TREE1=np.pad(TREE1,((0,0),(2,32-2-TREE1.shape[1]),(0,0)));TREE2=TREE1[:,::-1]
# ---------------------------------------------------------------- layout
T=16
def poly(x0,y0,x1,y1,c=2,cs=None):                     # box in tiles with 45 degree corners (tl,tr,br,bl)
    cs=cs or(c,)*4;Y,X=np.mgrid[0:VH,0:VW]+.5;x0,y0,x1,y1=[v*T for v in(x0,y0,x1,y1)];m=(X>x0)&(X<x1)&(Y>y0)&(Y<y1);a,b,d,e=[v*T for v in cs]
    m&=(X-x0+Y-y0>a)&(x1-X+Y-y0>b)&(x1-X+y1-Y>d)&(X-x0+y1-Y>e);return m
BR_H=[(22,31,5),(22,39,5),(36,30,4),(36,39,4),(14,12,4),(44,16,5)]      # x, first walkway row, tiles long
BR_H=[(12,14,3),(50,16,4)]
REG=[(poly(14,9,51,20,cs=(1,1,2,3)),2),(poly(1,25,25,48,cs=(1,1,1,2)),1),(poly(39,24,64,48,cs=(1,1,2,1)),0),(poly(1,9,13,19,cs=(3,2,3,2)),3),(poly(53,10,65,20,cs=(2,3,2,3)),3),(poly(9,49,56,60,cs=(1,1,3,2)),0),(poly(26,33,39,43,cs=(1,1,2,2)),0),(poly(25,18,39,34,cs=(0,0,0,0)),0),(poly(27,18,38,64,0),0),(poly(24,33,40,50,0),0)]
DECK=np.zeros((VH,VW),bool);HMAP=np.full((VH,VW),-1)
for m_,h_ in REG:HMAP[m_&~DECK]=h_;DECK|=m_
ROAD=poly(30,18,35,64,0)|poly(16,14,49,18,cs=(0,0,1,1))|poly(3,29,24,32,cs=(0,0,0,0))|poly(3,29,6,46,cs=(0,0,0,1))|poly(3,45,25,47,cs=(0,0,0,1))|poly(39,45,63,47,cs=(0,0,1,0))|poly(59,31,62,46,0)|poly(3,37,27,41,0)|poly(40,28,62,31,0)|poly(59,28,62,45,cs=(0,1,0,0))|poly(38,37,62,40,0)|poly(12,53,54,56,cs=(0,0,1,1))|poly(27,29,38,33,0)|poly(11,14,14,16,0)|poly(53,15,62,18,cs=(0,1,1,0))|poly(22,29,25,40,0)
ROAD&=DECK;LITE=(poly(26,34,39,42,2)|poly(4,11,11,17,2)|poly(25,14,40,18,0))&DECK;ROAD&=~LITE
ROWS={};FIXED=[];OBJ=[]                                                 # name, centre px, base px, hue, solid rows, walk-behind px, picture
SOL=np.zeros((CH,CW),bool);DOORS={}
def add(a,cx,base,hue,rows,behind=16,half=None,door=None):
    OBJ.append((a,cx,base,hue,behind));ROWS[(cx,base,a.shape)]=rows;w=a.shape[1] if half is None else half*2
    for r in range(rows):
        for x in range(int((cx-w/2+5)//16),int((cx+w/2-5)//16)+1):
            if 0<=x<CW and 0<=(base-1)//16-r<CH:SOL[(base-1)//16-r,x]=1
    if door:DOORS[door]=(cx//16,(base-1)//16)
c8=lambda t:t*16+8
def holo(R=17):                                        # ringed planet of light
    o=np.zeros((48,64,4),np.uint8);Y,X=np.mgrid[0:48,0:64]-np.array([22,31.5])[:,None,None]+0.;d=np.hypot(X,Y);a=np.deg2rad(-16);u=X*np.cos(a)-Y*np.sin(a);v=(X*np.sin(a)+Y*np.cos(a))*3.4;r=np.hypot(u,v)
    lit=(-X*.6-Y*.8)/R
    for lo,c in((-9,0),(-.35,1),(.25,2),(.62,3),(.86,4)):o[(d<R)&(lit>lo),:3]=N_(c)
    o[(d<R)&((np.floor(Y+u*.12)%6)==0),:3]=N_(1);o[d<R,3]=255;ring=(r>23)&(r<30)&~((d<R+1.5)&(v<0));o[ring,:3]=np.where((r[ring]>26)[:,None],N_(3),N_(2));o[ring,3]=255;o[(r>25)&(r<26)&ring,3]=0
    return o[4:44]
def pedestal():
    o=np.zeros((32,48,4),np.uint8);Y,X=np.mgrid[0:32,0:48]+.5
    for rx,ry,cy,c in((23.5,9,21,0),(22.5,8,21,4),(22.5,8,17,0),(21.5,7.2,17,8),(18.5,5.8,17,5),(12,3.8,17,None),(9,2.6,17,None)):
        m=((X-24)/rx)**2+((Y-cy)/ry)**2<1;o[m,:3]=N_(3 if rx==12 else 4) if c is None else G_(c);o[m,3]=255
    beam=(np.abs(X-24)<5+(16-Y)*.45)&(Y<16)&((X.astype(int)+Y.astype(int))%2==0);o[beam,:3]=N_(2);o[beam,3]=255;return np.array(trim(o))
HOLO=holo();PED=pedestal()
def arrow_floor():                                     # the gold approach from the user's gym set, on a 16 pixel repeat
    Y,X=np.mgrid[0:96,0:80];o=np.zeros((96,80,4),np.uint8);o[...,3]=255;gold=[C(h) for h in('c87820','e8b848','f0d840','f8f878')];gold=[tuple(v//8*8 for v in g) for g in gold];c=(X-8)//16;u=(X-8)%16;k=np.where(c%2==0,Y+u//2,Y-u//2+8);r=k%16;b=(k//16)%2
    o[...,:3]=np.where(((b==0)[...,None]),gold[1],gold[2]);o[(b==1)&(c%2==0),:3]=gold[3];o[(r<2)|(u==0)|(u==15),:3]=gold[0]
    s=(X<8)|(X>=72);o[s,:3]=G_(4);e=np.minimum(X,79-X);o[e==0,:3]=G_(0);o[(e>0)&(e<3),:3]=G_(6);o[e==7,:3]=G_(0);o[s&(Y%16<2)&(e>0),:3]=G_(1);return o
GF=arrow_floor()
def boxpic(w,h,f):
    o=np.zeros((h,w,4),np.uint8);o[...,3]=255
    for y in range(h):
        for x in range(w):c=f(x,y);o[y,x]=(0,0,0,0) if c is None else (*(N_(c[1]) if isinstance(c,tuple) else G_(c)),255)
    return o
def _vend(x,y):
    if (x in(0,15) and y in(0,27)) :return None
    if x in(0,15) or y in(0,27):return 0
    if y<4:return 7 if y==1 else 5
    if y==4:return 1
    if 2<=x<=10 and 6<=y<=18:
        if x in(2,10) or y in(6,18):return 1
        return (0,4) if (x%3==0 and y%4 in(0,1)) else (0,2) if y%4==2 else (0,1)
    if 12<=x<=13 and 7<=y<=12:return (0,3) if y%2 else 1
    if 3<=x<=9 and 21<=y<=24:return 0
    return 4 if x<14 else 2
VEND=boxpic(16,28,_vend)
def _crate(x,y):
    if x in(0,15) or y in(0,17):return 0
    if y<6:return 7 if y==1 or x in(1,14) else 6 if (x+y)%5 else 7
    if y==6:return 1
    if 5<=x<=10 and 9<=y<=13:return (0,3) if x in(5,10) or y in(9,13) else 2
    return 5 if x==1 else 3 if x==14 or y==16 else 4
CRATE=boxpic(16,18,_crate)
def _vent(x,y):
    if x in(0,15) or y in(0,15):return 1
    if x in(1,14) or y in(1,14):return 5
    return (0,1) if y%4==3 and 3<=x<=12 else 0 if y%4==0 else 2
VENT=boxpic(16,16,_vent)
def _ring(x,y):
    d=max(abs(x-15.5),abs(y-15.5));e=abs(x-15.5)+abs(y-15.5)
    if d>15 or e>25:return None
    if d>14 or e>24:return (0,3)
    if d>13 or e>22.6:return (0,1)
    if (abs(x-15.5)<1 or abs(y-15.5)<1) and d>8:return (0,2)
    return 4 if (x%8 and y%8) else 2
RING=boxpic(32,32,_ring)
def gate():
    o=np.zeros((56,80,4),np.uint8)
    def r(x0,y0,x1,y1,c):o[y0:y1,x0:x1,:3]=N_(c[1]) if isinstance(c,tuple) else G_(c);o[y0:y1,x0:x1,3]=255
    for x in(0,68):r(x,6,x+12,56,0);r(x+1,7,x+11,55,4);r(x+2,8,x+4,54,6);r(x+5,12,x+7,50,(0,3));r(x+7,12,x+8,50,(0,1));r(x-0,50,x+12,56,0);r(x+1,51,x+11,55,5)
    r(8,0,72,18,0);r(9,1,71,17,2);r(9,1,71,2,6);r(11,3,69,4,(0,3));r(11,14,69,15,(0,3))
    for x in range(12,68,4):
        for k in(0,1):
            if (x//4+k)%2:r(x,5+k*4,x+4,9+k*4,(0,4))
    return o
GATE=gate();FLOOR=[]                                    # flat things: picture, tile x, tile y, hue
CHECK=boxpic(16,32,lambda x,y:9 if (x//4+y//4)%2 else 1)
def car():                                             # the user's hover car, parked
    I=np.load('/home/claude/w/city/hover_idx.npy');h,w=I.shape;o=np.zeros((24,48,4),np.uint8);q=o[:h,3:3+w];mp={1:G_(0),2:G_(2),3:G_(4),4:N_(3),5:N_(4),6:N_(2),7:G_(7),8:G_(8),9:G_(9)}
    for k,v in mp.items():q[I==k,:3]=v
    q[I>0,3]=255;o[22:24,10:38,:3]=G_(1);o[22:24,10:38,3]=255;return o
CAR=car()
def billboard(ic,w=48):                                # screen on two legs
    h=44;o=np.zeros((h,w,4),np.uint8)
    def r(x0,y0,x1,y1,c):o[y0:y1,x0:x1,:3]=N_(c[1]) if isinstance(c,tuple) else G_(c);o[y0:y1,x0:x1,3]=255
    for x in(6,w-10):r(x,24,x+4,h,0);r(x+1,24,x+3,h-1,5);r(x-1,h-3,x+5,h,0);r(x,h-3,x+4,h-1,4)
    r(0,0,w,28,0);r(1,1,w-1,27,6);r(2,2,w-2,26,(0,3));r(3,3,w-3,25,1)
    for y in range(4,24,2):r(3,y,w-3,y+1,2)
    return putic(o,ICON[ic],w//2,14)
def banner():                                          # tall neon sign
    o=np.zeros((46,16,4),np.uint8)
    def r(x0,y0,x1,y1,c):o[y0:y1,x0:x1,:3]=N_(c[1]) if isinstance(c,tuple) else G_(c);o[y0:y1,x0:x1,3]=255
    r(6,32,10,46,0);r(7,32,9,45,5);r(4,43,12,46,0);r(5,43,11,45,4);r(1,0,15,33,0);r(2,1,14,32,(0,2));r(3,2,13,31,1)
    for y,l in((4,('XXX  XXX','  XXXX  ','XXXXXXXX','   XX   ','  XXXX  ')),(12,('XXXXXXXX','X      X','X XXXX X','X      X','XXXXXXXX')),(20,('   XX   ','XXXXXXXX','  X  X  ',' XX  XX ','XX    XX')),(27,('XXXXXXXX','XXXXXXXX'))):
        for q,t in enumerate(l):
            for x,c in enumerate(t):
                if c=='X':r(4+x,y+q,5+x,y+q+1,(0,3))
    return o
BAN=banner()
def bulbs(w):                                          # string of lights over the market
    o=np.zeros((16,w,4),np.uint8)
    for x in range(w):
        t=(x%24)/24;y=int(2+4*4*t*(1-t));o[y,x]=(*G_(0),255)
        if x%8==4:
            for a,b,c in((0,1,3),(1,1,3),(0,2,4),(1,2,4),(0,3,2),(1,3,2)):o[y+b,(x+a)%w]=(*N_(c),255)
    return o
CREATE=None;LIFE=[]
def place():
    T8=c8
    def L(a,x0,base,hue,door=None,rows=6):              # stand a building with its left edge on tile x0
        w=a.shape[1];n=-(-w//16);cx=x0*16+n*8;cx=cx if n%2 else cx;add(a,cx,base*16,hue,rows,16,door=door)
    # ---- gym terrace, back edge
    add(GYM,520,14*16,0,6,16,door='GYM')
    L(S['side'],15,14,1);add(labs('bed'),T8(21),14*16,0,8,16,door='HOTEL');L(S['tower2'],37,14,1);L(S['tower'],42,14,0);L(S['side'],47,14,1)
    L(S['side'],25,26,2);L(S['side'],36,26,2);add(BAN,c8(26),14*16+14-16,1,1,30);add(VEND,c8(25),13*16+14,2,1,12);L(B4,57,14,3,'RACEHUT',3)
    # ---- pink district
    L(S['tower2'],1,29,3);L(shop('mic'),6,29,1,'KARAOKE');add(labs('star'),T8(16),29*16,1,8,16,door='COSMIC');L(shop('note') if 0 else S['b1'],19,29,2,'APT')
    for x,y,h in((26,45,1),(38,45,3),(15,57,2),(18,57,1),(21,57,3),(24,57,0),(41,57,1),(44,57,2),(47,57,0),(50,57,3)):add(STALL,T8(x),y*16+24,h,2,0);STALLS.append((x,y))
    for x,h in((8,1),(11,2),(14,3),(17,0),(20,1)):add(STALL,T8(x),35*16+24,h,2,0);STALLS.append((x,35))
    L(S['side'],1,40,0,None,4) if 0 else None
    L(shop('bowl'),7,45,2,'NOODLE',4);L(S['b1'],15,45,1,'CLUB',4);L(B4,20,45,2,None,3)
    # ---- blue district
    add(labs('alien'),T8(42),28*16,2,8,16,door='ARCADE');L(shop('board'),46,28,3,'RACE');L(S['tower'],53,28,1);L(S['tower2'],58,28,0)
    L(ARENA,40,37,0,'ARENA',4);L(S['b1'],45,37,2,'DELIVERY',5);L(shop('bolt'),51,37,1,'TECH',5)
    L(B4,40,45,2,None,3);L(shop('note'),45,45,0,'MUSIC',4);L(B4,53,45,2,None,3)
    # ---- arrivals
    L(S['tower'],9,53,1);L(CEN,15,53,0,'CENTER');L(S['side'],23,53,2);L(S['mart'],38,53,0,'MART');L(shop('pot') if 0 else S['b1'],45,53,3,'LAB');L(S['tower2'],51,53,1)
    add(PED,520,39*16,0,2,0);OBJ.append((HOLO,520,36*16,0,99))
    # ---- street furniture
    for x,y,h in((29,20,2),(35,22,2),(29,28,0),(35,30,0),(29,44,0),(35,48,0),(2,31,1),(2,42,1),(21,33,1),(39,33,0),(58,32,0),(63,39,0),(39,58,0),(18,19,2),(46,19,2),(56,13,3),(3,12,3),(11,57,0),(54,57,0)):add(S['lamp'],T8(x),y*16+14,h,1)
    for x,y in((27,28),(37,28),(36,51),(28,51),(22,19),(42,19),(10,12),(9,18),(3,16),(6,11),(63,14),(11,59),(5,18),(28,59),(36,59)):add(TREE1 if x%2 else TREE2,T8(x),y*16+14,0,1)
    for x,y in((7,12),(29,36),(36,36),(29,36)):add(S['bench'],x*16+8,y*16+12,0,1,0)
    for x,y in((25,19),(39,19),(7,17),(41,20) if 0 else (62,13)):add(HEDGE,x*16+8,y*16+14,0,1,0)
    for x,y,h,i_ in((20,20-1,1,'star'),(45-1,19,0,'note')) if 0 else ():pass
    for x,y,h,i_ in((26,46,1,'star'),(39,46,2,'alien')):pass
    add(billboard('star'),20*16,19*16+12,1,1);add(billboard('board'),44*16+0,19*16+12,3,1);add(billboard('bowl'),32*16-60,58*16+8,2,1) if 0 else None
    add(billboard('alien'),24*16,59*16-4-16*0,2,1) if 0 else None;add(billboard('bolt'),49*16+8 if 0 else 50*16,58*16+12,1,1) if 0 else None
    for x,y,h in((6-1,28,2),(13,28,1),(24-1,34,3),(45,27,2),(14,44,2) if 0 else (12+2,44,1),(52,44,0),(44,44,1) if 0 else (39,36,2),(22,52,2),(14,52,0) if 0 else (44,52,0),(37,52,3) if 0 else (27,52,1),(55,17-1,3) if 0 else (54,14,3)):add(BAN,T8(x),y*16+14,h,1,30)
    for x,y,h in((25,43-1,0) if 0 else (24,36,2),(2,33,3),(2,34,0),(63,36,2),(63,30,1),(10,55,1),(42,52+4,3) if 0 else (52,57,0),(48,19,1),(16,19,0)):add(VEND,T8(x),y*16+14,h,1,12);VENDS.append((x,y))
    for x,y,h in((50,36,2),(50,35,2),(58,36,2),(58,35,0),(44,44,2),(52,43,3) if 0 else (57,44,1),(58,44,1),(2,44,0) if 0 else (2,40,0),(2,39,1),(60,19,3),(61,19,0) if 0 else (59,19,0),(10,57,0),(40,43,3) if 0 else (38,55-3,0) if 0 else (63,41,3)):add(CRATE,T8(x),y*16+15,h,1,0)
    for x,y in((57,19),(56,19),(62,14)):add(CONE,T8(x),y*16+14,0,1,0)
    for x,y,h in((8,57,2) if 0 else (15,31-1,2) if 0 else (21,59,3) if 0 else (52,59,0) if 0 else (30,53,1) if 0 else (47,31,2),(55,31,1),(50,46,1),(13,46,2),(10,42-1,0) if 0 else (17,33-1,0) if 0 else (20,46,1)):add(CAR,x*16+8,y*16+12,h,1,6)
    for x,y,h in((18,28,1),(25,35-1,1) if 0 else (12,44+0,2) if 0 else (6,44,2),(39,27,2),(53-1,27,3),(44,36,0),(37,56,0),(37,51+1,0) if 0 else (24+2,56,0),(35,13+1,2) if 0 else (37,16,2),(24+1,16,0) if 0 else (24,16,0),(63,12+1,3) if 0 else (61,18,3)):add(S['sign'],T8(x),y*16+14,h,1,0);SIGNS.append((x,y))
    add(GATE,58*16,18*16-2,3,0,99);SOL[17,55]=SOL[17,60]=1
    for x0,y in((7,32),(13,32),(19,32),(14,54),(20,54),(40,54),(46,54)):OBJ.append((BULB,x0*16+48,y*16+14,2 if y==32 else 0,99))
    FLOOR.extend([(RING,31,49,0),(RING,31,22,2),(RING,31,58,0),(CHECK,57,16,3)])
    for x,y,h in((17,15,2),(47,16,2),(20,30,1),(4,40,1),(43,29,0),(50,30,0),(60,34,0),(47,39,0),(20,54,0),(45,54,0),(26,21,0) if 0 else (31,26,0),(33,31,0),(5,18-1,3) if 0 else (8,18,3),(33,46,0),(31,56-1,0),(24,38,1),(12,38,1)):FLOOR.append((VENT,x,y,h))
B4=S['booth'];BULB=bulbs(96)
STALLS=[];SIGNS=[];VENDS=[];place()
def compose():
    L=[np.zeros((VH,VW,4),np.uint8) for _ in range(3)];HU=[np.zeros((VH//8,VW//8),int) for _ in range(3)];base,mid,top=L;Y,X=np.mgrid[0:VH,0:VW]
    hm=HMAP.copy()
    for y in range(1,VH):q_=hm[y]<0;hm[y][q_]=hm[y-1][q_]                # an edge keeps the colour of the deck above it
    gh=np.array([[max(np.bincount(hm[y*8:y*8+8,x*8:x*8+8].ravel()+1,minlength=5)[1:].argmax(),0) for x in range(VW//8)] for y in range(VH//8)]);HU[0][:]=gh;HU[1][:]=gh
    rng=np.random.default_rng(11);sky=np.zeros((VH,VW,3),np.uint8);sky[:]=C('000020')
    cl=nd.gaussian_filter(np.random.default_rng(5).random((VH//8+1,VW//8+1)),5,mode='wrap');cl=(cl-cl.min())/(cl.max()-cl.min())
    st=[]
    for k in range(6):
        t=np.zeros((16,16),int);r=np.random.default_rng(k+3)
        for _ in range((1,2,1,2,1,1)[k]):t[r.integers(2,14),r.integers(2,14)]=1+r.integers(0,2)
        if k==5:t[7,8]=3;t[6,8]=t[8,8]=t[7,7]=t[7,9]=1
        st.append(t)
    for y in range(CH):
        for x in range(CW):
            if rng.random()<.42:
                t=st[rng.choice(6,p=(.22,.2,.22,.2,.12,.04))];q=sky[y*16:y*16+16,x*16:x*16+16]
                for v,c in((1,'4860a0'),(2,'a0b8e8'),(3,'f8f8f8')):q[t==v]=C(c)
    base[...,:3]=sky;base[...,3]=255
    # ground
    g=np.zeros((VH,VW,3),np.uint8);x_,y_=X%16,Y%16;g[:]=G_(3);g[(x_==0)|(y_==0)]=G_(2);g[(x_==1)&(y_>0)|(y_==1)&(x_>0)]=G_(4)
    for a,b in((3,3),(13,3),(3,13),(13,13)):g[(x_==a)&(y_==b)]=G_(5)
    pv=snap(B['pave'])[:,8:24,:3];pave=np.zeros((32,32,3),np.uint8);pave[:,:16]=pv;pave[:,16:]=pv;g[ROAD]=np.tile(pave,(VH//32+1,VW//32+1,1))[:VH,:VW][ROAD];lt=snap(B['lite'])[...,:3];g[LITE]=np.tile(lt,(VH//32+1,VW//32+1,1))[:VH,:VW][LITE]
    walk=ROAD.copy()
    for m,(a,b) in((ROAD|LITE,(3,1)),(LITE,(4,2))):
        for k,c in enumerate((a,b)):
            e=m&~nd.binary_erosion(m,np.ones((3,3)),iterations=1) if k==0 else nd.binary_erosion(m,np.ones((3,3)))&~nd.binary_erosion(m,np.ones((3,3)),iterations=2);e&=DECK;g[e]=N_(c)
    br=np.zeros((VH,VW),bool)
    for x,y,n in BR_H:br[y*16:y*16+32,x*16:(x+n)*16]=1
    d=nd.distance_transform_cdt(np.pad(DECK|br,1),'chessboard')[1:-1,1:-1];inner=DECK&~ROAD&~LITE
    c=DECK&~br
    g[c&(d==1)]=G_(0);g[c&(d>1)&(d<4)]=G_(7);g[c&(d==4)]=G_(1);g[c&(d>1)&(d<4)&((X%16>5)&(X%16<10)&(Y%16>5)&(Y%16<10)|(X%16>5)&(X%16<10)&(np.roll(~DECK,4,0)|np.roll(~DECK,-4,0))|(Y%16>5)&(Y%16<10)&(np.roll(~DECK,4,1)|np.roll(~DECK,-4,1)))]=N_(3)
    full=np.repeat(np.repeat(DECK.reshape(CH*2,8,CW*2,8).all((1,3)),8,0),8,1);base[full,:3]=g[full];e=DECK&~full;mid[e,:3]=g[e];mid[e,3]=255
    # hull under every front edge
    dd=np.full((VH,VW),99)
    for y in range(1,VH):dd[y]=np.where(DECK[y],0,np.where(DECK[y-1],1,dd[y-1]+1))
    h=np.zeros((VH,VW,3),np.uint8);t=dd;xx=X%16;h[:]=G_(1);h[t==1]=G_(8);h[t==2]=G_(6);h[t==3]=G_(0);p=(t>3)&(t<12);h[p]=G_(4);h[p&(t==4)]=G_(5);h[p&(xx==0)]=G_(1);h[p&(xx==1)]=G_(6);h[t==12]=G_(0);h[(t==13)|(t==14)]=N_(2);h[(t==13)&(xx>2)&(xx<13)]=N_(3);h[t==15]=G_(0);p=(t>15)&(t<24);h[p]=G_(2);h[p&(xx%8<2)]=G_(3);h[(t>=24)]=G_(1)
    m=(t>0)&(t<24)|(t>=24)&(t<31)&(np.abs(xx-7.5)<(31-t))&(np.abs(xx-7.5)<5);m&=~br;mid[m,:3]=h[m];mid[m,3]=255
    for x,y,n in BR_H:
        b=snap(B['brH'])[16:48];b=np.tile(b[:,:16],(1,n,1))[:, :n*16];q=(slice(y*16,y*16+32),slice(x*16,(x+n)*16));o=b[...,3]>0;gap=~DECK[q]
        mid[q][o]=b[o];HU[1][y*2:y*2+4,x*2:(x+n)*2]=gh[y*2,x*2-2 if x<30 else (x+n)*2+2]
    if VW>900:mid[14*16:20*16,480:560]=GF
    for a,x,y,h_ in FLOOR:
        q=(slice(y*16,y*16+a.shape[0]),slice(x*16,x*16+a.shape[1]));k=a[...,3]>0;tg=base if DECK[q].all() and k.all() else mid;tg[q][k]=a[k];HU[0 if tg is base else 1][y*2:y*2+a.shape[0]//8,x*2:x*2+a.shape[1]//8]=h_
    for a,cx,b,hue,beh in sorted(OBJ,key=lambda o:o[2]):
        h_,w=a.shape[:2];x0,y0=cx-w//2,b-h_;k=h_ if beh==99 else beh if a.shape[0]>40 else 0
        if a is STALL:k=h_-8
        if a.shape==S['lamp'].shape:k=h_-16+2
        if a is TREE1 or a is TREE2:k=h_-16+2
        if a is VEND:k=14
        if a is BAN:k=30
        if h_==44 and w==48:k=28
        if a is CAR:k=0
        # split on a tile row so nothing is cut in half between layers
        cut=((y0+k)//16)*16 if k and k<h_ else y0+k
        want=((b-1)//16-ROWS.get((cx,b,a.shape),0)+1)*16       # everything above the solid part is in front of whoever walks behind it
        if (cx,b,a.shape) in ROWS and h_<=64 and beh!=0 and a is not CAR:
            if want!=cut:FIXED.append((cx//16,b//16,a.shape,cut,want))
            cut=want
        k=max(0,min(h_,cut-y0))
        for lay,(u,v) in((2,(0,k)),(1,(k,h_))):
            if v<=u:continue
            p=a[u:v];ys,xs=np.nonzero(p[...,3]);ys2,xs2=ys+y0+u,xs+x0;ok=(ys2>=0)&(ys2<VH)&(xs2>=0)&(xs2<VW);L[lay][ys2[ok],xs2[ok]]=p[ys[ok],xs[ok]];HU[lay][ys2[ok]//8,xs2[ok]//8]=hue
            if lay==1:
                # lower layer hides anything of older objects still hanging in the top layer
                L[2][ys2[ok],xs2[ok]]=0
    # a walkway that runs off the map keeps going: no kerb across it
    if VW>900:s_=slice(28*16+4,37*16);L[0][VH-8:,s_]=L[0][VH-24:VH-16,s_];L[1][VH-8:,s_]=L[1][VH-24:VH-16,s_];HU[0][-1,56:74]=HU[0][-3,56:74]
    else:s_=slice(12*16+4,19*16-4);L[0][:8,s_]=L[0][16:24,s_];L[1][:8,s_]=L[1][16:24,s_];HU[0][0,24:38]=HU[0][2,24:38]
    return L,HU
def recol(L,HU):                                       # what the player sees: hues applied
    o=np.zeros((VH,VW,3),np.uint8)
    for a,hu in zip(L,HU):
        q=a[...,:3].copy();H8=np.repeat(np.repeat(hu,8,0),8,1)
        isN=np.isin(q[...,0]*65536+q[...,1].astype(int)*256+q[...,2],[int(v[0])*65536+int(v[1])*256+int(v[2]) for v in NP]) if 0 else None
        for i in range(5):
            m=(q==NEON[i].astype(np.uint8)).all(2)
            for h in(1,2,3):q[m&(H8==h)]=RAMPS[h][i]
        k=a[...,3]>0;o[k]=q[k]
    return Image.fromarray(o)
if __name__=='__main__':
    L,HU=compose();recol(L,HU).save('/tmp/fr/city.png')
    F=[lambda t:t,lambda t:t[:,::-1],lambda t:t[::-1],lambda t:t[::-1,::-1]];al=set()
    for i,a in enumerate(L):
        q=a.copy();u=set()
        for y in range(0,VH,8):
            for x in range(0,VW,8):
                t=q[y:y+8,x:x+8]
                if t[...,3].any():u.add(min(f(t).tobytes() for f in F))
        al|=u;print('layer',i,len(u),'all',len(al))
