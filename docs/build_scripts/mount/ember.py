"""Emberline: a foundry town on dark rock, with a channel of lava running through it"""
from terrain import *
import terrain as TR
W,H=74,56
def dark(a):                                             # the mountain's stone, burnt darker
    a=a.astype(float);l=a.mean(-1,keepdims=True);c=a*.42+l*np.array([.36,.31,.34]);return np.clip(c+np.array([2,-2,4]),0,255).astype(np.uint8)
for c_ in list(CL_):CL_[c_]=(dark(CL_[c_][0]),CL_[c_][1])
TR.MID[:]=[(dark(a),m) for a,m in TR.MID];TR.STEP[:]=[(dark(a),m) for a,m in TR.STEP];TAN=dark(TAN);TR.TAN=TAN
TX=lambda x,y:A(200+x,940+y,216+x,956+y,trim=0,fill=0)[0]
SLATE=TX(141,304);SL2=np.clip(SLATE.astype(float)*np.array([1.02,.98,1.04])+np.array([10,6,12]),0,255).astype(np.uint8)
P_R,P_S,P_L,P_PC,P_GY,P_MA,P_BR,P_ST,P_PI,P_WD,P_SM=0,1,2,3,4,5,6,7,8,9,10
ART={}
ART['pc']=B(572,1808,690,1936);ART['mart']=B(716,1820,806,1932);ART['gym']=A(1378,2226,1512,2434);ART['fdy']=A(1516,2226,1668,2424);ART['shed']=A(1670,2246,1802,2424)
ART['bell']=B(1556,2004,1646,2206);ART['town']=B(2104,2050,2202,2206);ART['gold']=B(742,1536,860,1634);ART['row']=A(2280,3280,2378,3360)
ART['stat']=B(1138,2040,1360,2212);ART['pineD']=B(212,60,270,130);ART['spA']=A(2350,518,2392,572);ART['railH']=B(1108,894,1229,926);ART['tun']=B(100,596,142,642)
ART['barrel']=B(1392,918,1409,944);ART['barrel2']=B(1424,918,1440,944);ART['crate']=B(1409,878,1424,895);ART['cr']=A(1736,3730,1798,3796);ART['lamp']=A(2470,205,2486,250) if 0 else None
print({k_:v[1].shape for k_,v in ART.items() if v})
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='art':
    W_=Image.new('RGB',(1500,900),(120,110,115));x=y=mh=0
    for n,v in ART.items():
        if not v:continue
        a,m=v;h,w=m.shape;q=np.full((h,w,3),(120,110,115),np.uint8);q[m]=a[m];
        if x+w*2>1490:x=0;y+=mh+8;mh=0
        W_.paste(Image.fromarray(q).resize((w*2,h*2),0),(x,y));x+=w*2+8;mh=max(mh,h*2)
    q=np.concatenate([np.tile(SLATE,(3,4,1)),np.tile(SL2,(3,4,1)),np.tile(TAN,(3,4,1)),np.tile(CL_[1,2][0],(3,3,1))],1);W_.paste(Image.fromarray(q).resize((q.shape[1]*2,q.shape[0]*2),0),(900,780));W_.save('/tmp/fr/z.png')
def mirror(n,cut_=None):
    a,m=ART[n];a,m=(a[:cut_],m[:cut_]) if cut_ else (a,m);w=m.shape[1]
    if w%2:a,m=a[:,:-1],m[:,:-1];w-=1
    a=a.copy();m=m.copy();a[:,w//2:]=a[:,:w//2][:,::-1];m[:,w//2:]=m[:,:w//2][:,::-1];ART[n]=(a,m)
fd=ART['fdy'][0].copy()
for n in('pc','mart','fdy','bell','town','row'):mirror(n)
mirror('stat',126);mirror('pineD')
def label(n,txt,col,cx,y):                               # a small sign on a front
    F=dict(M=('#...#','##.##','#.#.#','#...#','#...#'),A=('.##.','#..#','####','#..#','#..#'),R=('###.','#..#','###.','#.#.','#..#'),T=('###','.#.','.#.','.#.','.#.'),G=('.###','#...','#.##','#..#','.###'),Y=('#.#','#.#','.#.','.#.','.#.'),S=('.###','#...','.##.','...#','###.'),I=('#','#','#','#','#'),O=('.##.','#..#','#..#','#..#','.##.'),N=('#..#','##.#','#.##','#..#','#..#'))
    a,m=ART[n];w=sum(len(F[c][0])+1 for c in txt)-1;x=cx-w//2;a[y-3:y+8,x-4:x+w+4]=C('302018');a[y-2:y+7,x-3:x+w+3]=col;m[y-3:y+8,x-4:x+w+4]=1
    for c_ in txt:
        for j,l in enumerate(F[c_]):
            for i,v in enumerate(l):
                if v=='#':a[y+j,x+i]=C('f8f0d8')
        x+=len(F[c_][0])+1
label('mart','MART',C('4870b8'),ART['mart'][1].shape[1]//2,71);label('fdy','GYM',C('c04820'),ART['fdy'][1].shape[1]//2,122)
def chimney():
    i=Image.new('RGBA',(32,72),(0,0,0,0));d=ImageDraw.Draw(i);K=C('281818');b=[C('d08860'),C('a85838'),C('783828'),C('502820')]
    d.rectangle((4,8,27,71),fill=K)
    for x in range(5,27):d.line((x,9,x,70),fill=b[0] if x<9 else b[1] if x<18 else b[2] if x<23 else b[3])
    for y in range(14,71,6):
        d.line((5,y,26,y),fill=b[2])
        for x in range(8+(y//6%2)*4,26,8):d.line((x,y-5,x,y-1),fill=b[2])
    d.ellipse((1,1,30,14),fill=K);d.ellipse((2,2,29,12),fill=b[1]);d.ellipse((2,2,29,10),fill=b[0]);d.ellipse((6,3,25,9),fill=K);d.ellipse((8,5,23,9),fill=C('f07018'));d.ellipse((11,6,20,9),fill=C('f8c040'));d.rectangle((2,40,29,44),fill=K);d.line((3,41,28,41),fill=b[0]);d.line((3,42,28,42),fill=b[1]);return rgba(i)
ART['chim']=chimney()
from objs import cart as _ct
ART['cart']=rgba(_ct())
for n_,b_ in(('q1',(2530,198,2552,218)),('q2',(2552,198,2578,222)),('q4',(2552,224,2584,256))):a_,m_=A(*b_);ART[n_]=(dark(a_),m_)
def bits(v):
    a=np.zeros((16,16,3),np.uint8);m=np.zeros((16,16),bool);D=CL_[1,3][0][12,4];L_=np.clip(TAN[3,3].astype(int)+22,0,255)
    for x,y,w in(((2,4,3),(9,10,2),(12,3,1),(5,12,1)) if v==0 else ((3,9,2),(10,4,3),(7,13,2)) if v==1 else ()):
        a[y+1:y+3,x:x+w]=D;m[y+1:y+3,x:x+w]=1;a[y:y+1,x:x+w]=L_;m[y:y+1,x:x+w]=1
    if v==2:
        for x,y in((2,3),(3,4),(4,4),(5,5),(6,6),(7,6),(8,7),(9,9),(10,9),(11,10),(7,7),(6,8),(5,9)):a[y,x]=D;m[y,x]=1
    return a,m
for v_ in(0,1,2):ART['b%d'%v_]=bits(v_)
def lamp():
    i=Image.new('RGBA',(16,40),(0,0,0,0));d=ImageDraw.Draw(i);K=C('201820')
    d.rectangle((6,14,9,39),fill=K);d.line((7,14,7,38),fill=C('686070'));d.rectangle((4,36,11,39),fill=K);d.rectangle((3,2,12,14),fill=K);d.rectangle((4,4,11,12),fill=C('f8c040'));d.rectangle((6,5,9,11),fill=C('f8f0c0'));d.line((2,2,13,2),fill=K);d.line((5,0,10,0),fill=K);d.line((4,1,11,1),fill=K);d.line((7,4,7,12),fill=C('a85838'));return rgba(i)
ART['lampx']=lamp()
def grate(w):                                           # iron walkway over the lava, w cells wide, 4 high
    i=Image.new('RGBA',(w*16,64),(0,0,0,0));d=ImageDraw.Draw(i);K=C('201820');s=[C('a8a0a8'),C('686070'),C('403840')]
    d.rectangle((0,6,w*16-1,57),fill=K);d.rectangle((0,8,w*16-1,55),fill=s[1])
    for y in range(8,56,4):
        for x in range((y//4%2)*4,w*16,8):d.rectangle((x+1,y+1,x+4,y+2),fill=C('f07018') if 14<y<50 else s[2])
        d.line((0,y,w*16,y),fill=s[2])
    for y0 in(4,52):
        d.rectangle((0,y0,w*16-1,y0+6),fill=K);d.rectangle((0,y0+1,w*16-1,y0+3),fill=s[0]);d.rectangle((0,y0+4,w*16-1,y0+5),fill=s[1])
        for x in range(0,w*16,16):d.rectangle((x+5,y0-4,x+10,y0+8),fill=K);d.rectangle((x+6,y0-3,x+9,y0+7),fill=s[1]);d.line((x+6,y0-3,x+6,y0+7),fill=s[0])
    return rgba(i)
LV=[C(h) for h in('481018','801818','c03018','e85818','f88828','f8b838','f8e070')]
k=Kit('WillowmereFields','WillowmereVillage',())
k.map(W,H,[1,2,3,4])
# ---- ground, as one picture
def lvl(prof):
    T=np.zeros((H,W),bool)
    for a,b,r in prof:T[:r+1,a:b+1]=1
    return T
HI_=lvl([(0,4,14),(5,12,9),(13,19,7),(20,27,8),(28,33,7),(34,40,8),(41,52,6),(53,60,8),(61,67,11),(68,73,16)])
LO_=lvl([(0,9,27),(10,17,25),(18,26,26),(27,33,24),(34,42,25),(43,49,23),(50,58,26),(59,66,28),(67,73,29)])
ch=along([(37.5,6),(37.5,14),(37.2,22),(36.4,28),(32,33.5),(28.5,39),(28,45),(27,50)],1.0)
from scipy.interpolate import splprep,splev
_t,_=splprep(np.array([(37.5,4),(37.6,14),(37.2,22),(36.2,28),(32.2,33.5),(29,39),(28.2,45),(27,50)],float).T,s=0,k=3);CQ=np.array(splev(np.linspace(0,1,700),_t)).T
yy,xx=np.mgrid[:H*16,:W*16]/16.;from scipy.spatial import cKDTree;CD=cKDTree(CQ).query(np.stack([xx.ravel(),yy.ravel()],1))[0].reshape(xx.shape)
lv=lambda x,y:y>=9 and (cKDTree(CQ).query((x,y))[0]<1.45 or ((x-26)/7.2)**2+((y-49.6)/3.4)**2+.13*np.sin(x*1.1)+.1*np.sin(y*2)<1)
LV_=smooth(verts(W,H,lv));LM=np.zeros((H*16,W*16),bool);NC=lambda q:np.ones((16,16),bool) if all(q) else corner(q,.55)
for y in range(H):
    for x in range(W):
        q=(LV_[y,x],LV_[y,x+1],LV_[y+1,x],LV_[y+1,x+1])
        if any(q):LM[y*16:y*16+16,x*16:x*16+16]=NC(q)
st=[along([(8.5,13),(8.5,18),(9.5,22)],1.4),along([(7,22.4),(20,22.6),(36,22),(52,22.4),(64,22.2)],1.75),along([(12,40),(24,40.4),(40,39.8),(56,40),(66,40)],1.75),along([(22.5,22),(22.5,40)],1.15),along([(54.5,22),(54.5,40)],1.15)]
pz=lambda x,y:((x-46)/6.8)**2+((y-21.4)/3.6)**2<1 or ((x-46.8)/7)**2+((y-39.4)/4)**2<1 or ((x-17)/4)**2+((y-21)/2.5)**2<1 or 16<=x<=18 and 20<=y<=23 or ((x-16.5)/4.4)**2+((y-39)/2.6)**2<1 or ((x-61)/8)**2+((y-41.4)/3)**2<1
RV=smooth(verts(W,H,lambda x,y:any(s(x,y) for s in st) or pz(x,y)))
G=np.tile(TAN,(H,W,1)).astype(float);SM=np.zeros((H*16,W*16),bool);TS2=np.tile(SL2,(H,W,1)).astype(float)
for y in range(H):
    for x in range(W):
        q=(RV[y,x],RV[y,x+1],RV[y+1,x],RV[y+1,x+1])
        if any(q):SM[y*16:y*16+16,x*16:x*16+16]=True if all(q) else corner(q)
ed=SM&~nd.binary_erosion(SM);G[SM]=TS2[SM];G[ed]=C('403840')
G=G.astype(np.uint8);D_=nd.distance_transform_edt(~LM);full=lambda m:(G[m][None],np.ones((1,int(m.sum())),bool));cell=lambda a:np.kron(a.reshape(H,16,W,16).any((1,3)),np.ones((16,16),bool))
k.colors(P_R,[full(~SM)]+[CL_[c_] for c_ in CL_]+TR.STEP+TR.MID+[ART[a] for a in('q1','q2','q4')],n=15);k.colors(P_S,[full(cell(SM))])
P_RG,P_SG=11,12
for p,q in((P_R,P_RG),(P_S,P_SG)):c_=k.pal[p].copy();c_[1:]=np.clip(c_[1:]*np.array([1.10,.95,.84])+np.array([14,3,-3]),0,248)//8*8;k.pal[q]=c_;k.used[q]=k.used[p]
W2=W3*W3;GP={}
for ty in range(H*2):
    for tx in range(W*2):
        s_=SM[ty*8:ty*8+8,tx*8:tx*8+8];p=P_S if s_.any() else P_R;q=G[ty*8:ty*8+8,tx*8:tx*8+8]
        near=D_[ty*8+3,tx*8+3]<25+5*np.sin(ty*.9+tx*.7);k.L[0,ty,tx]=k.tile(k.enc(q,np.ones((8,8),bool),p),{P_R:P_RG,P_S:P_SG}[p] if near else p)
print('ground tiles',1007-len(k.free))
exec(open('ember2.py').read())
