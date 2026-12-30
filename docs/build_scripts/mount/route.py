from terrain import *
import sys
TOWN=np.asarray(Map('LAYOUT_WILLOWMERE').d);W,H=76,52
odd=lambda x:(x+75)%2                                   # the lane goes on with the woods of Willowmere
def lane(x,y):
    o=odd(x)
    if y in(22,23,24):return 418
    if y==21:return 414
    if y==25:return 448 if o else 449
    if y==20:return 757
    if y==19:return 756 if o else 753
    l=o==(1 if (y//2*2)%4==0 else 0)                    # the left half of a tree, or its right half
    return (750 if l else 751) if y%2==0 else (755 if l else 754)
LANE=np.array([[lane(x,y) for x in range(9)] for y in range(H)])
RD=dict(PPPP=418,gggP=428,ggPg=411,gPgg=447,Pggg=431,ggPP=414,PPgg=422,gPgP=412,PgPg=427,gPPP=429,PgPP=413,PPgP=417,PPPg=430)
GRS={15:110,6:814,7:109,12:816,3:833,13:198,14:815,11:882,9:843}
keep=set((TOWN[13:33,67:]&1023).ravel().tolist())|set(LANE.ravel().tolist())|set(RD.values())|{0}|set(GRS.values())
k=Kit('WillowmereFields','WillowmereVillage',keep)
LAWN=[int(v) for v in k.M[757][:4]];print('lawn',[hex(v) for v in LAWN],[int(v) for v in k.M[757]])
Tt=([5,6,7,8],[0x406,0x405,0x408,0x407]);Tm=([0xd,0xe,0xf,0x10],[0x40e,0x40d,0x410,0x40f]);Tb=([0x11,0x12,0x13,0x14],[0x412,0x411,0x414,0x413]);OL=[0,0x80,0,0x81];OR=[0x480,0,0x481,0];PP=LAWN[0]>>12<<12
LAWN=[int(v) for v in k.M[757][4:8]];PP=LAWN[0]>>12<<12
P_ROCK,P_PINE,P_ENG,P_STAT,P_WAT,P_WOOD,P_GREY=1,2,5,6,9,10,3
ART={}
ART['pineD']=B(212,60,270,130);ART['pineL']=B(18,60,78,130);ART['pineS']=B(452,146,478,192);ART['dead']=B(1078,144,1130,214)
ART['engine']=B(1650,845,1709,976);ART['dozer']=B(1712,860,1792,932);ART['station']=B(1395,2100,1504,2204)
ART['tun']=B(196,596,238,642);ART['tunR']=B(244,596,286,642);ART['cave']=B(100,596,142,642)
ART['railH']=B(1108,894,1229,926);ART['railV']=B(1072,886,1104,976)
ART['spA']=A(2350,518,2390,572);ART['spB']=A(2438,480,2480,534);ART['r1']=A(2530,198,2552,218);ART['r2']=A(2552,198,2578,222);ART['r3']=A(2530,226,2552,250);ART['r4']=A(2552,224,2584,256);ART['r5']=A(2604,216,2636,248);ART['r6']=A(2584,214,2606,232);ART['spA']=A(2350,518,2392,572);ART['bo']=A(2002,450,2036,482)
ART['log']=B(16,192,50,210);ART['stump']=B(262,194,298,226);ART['barrel']=B(1392,918,1409,944);ART['barrel2']=B(1424,918,1440,944);ART['cone']=B(1377,912,1392,930)
ART['crate']=B(1408,878,1424,912) if 0 else B(1409,878,1424,895)
def rocky(a,m):                                        # purple stone in the brown of these cliffs
    a=a.astype(float);l=a.mean(2);p=(a[...,2]>a[...,1]-14)&(l>42)&m;r=np.array([(72,44,32),(120,80,52),(176,132,88),(216,176,128)],float);q=np.clip((l-50)/40,0,2.99);i=q.astype(int);f=(q-i)[...,None];a[p]=(r[i]*(1-f)+r[i+1]*f)[p];return a.astype(np.uint8),m
for n_ in('tun','cave','tunR'):ART[n_]=rocky(*ART[n_])
_w=Image.new('RGBA',(48,24),(0,0,0,0));D_=ImageDraw.Draw(_w);K=C('302018')   # barrier
for x in(4,40):D_.rectangle((x,4,x+4,23),fill=K);D_.rectangle((x+1,5,x+3,22),fill=C('a87040'))
D_.rectangle((0,6,47,14),fill=K);D_.rectangle((1,7,46,13),fill=C('f0f0e8'))
for x in range(-6,48,12):
    for j in range(7):
        for i in range(6):
            X=x+i+j
            if 1<=X<=46:_w.putpixel((X,7+j),C('e07030')+(255,))
ART['bar']=rgba(_w)
_w=Image.new('RGBA',(48,20),(0,0,0,0));D_=ImageDraw.Draw(_w)                  # buffer stop at the end of the line
D_.rectangle((2,2,37,12),fill=K);D_.rectangle((3,3,36,11),fill=C('c84830'));D_.rectangle((3,3,36,5),fill=C('f08060'));D_.rectangle((16,3,23,11),fill=C('f0f0e8'))
for x in(6,30):D_.rectangle((x,12,x+4,19),fill=K);D_.rectangle((x+1,12,x+3,18),fill=C('805030'))
ART['buffer']=cut(*rgba(_w))
def slab(w,h):                                          # a stone platform, w x h cells
    i=Image.new('RGBA',(w*16,h*16),(0,0,0,0));d=ImageDraw.Draw(i);c=[C('e0d8c8'),C('c8bca8'),C('a89880'),C('786858'),C('403830')]
    d.rectangle((0,0,w*16-1,h*16-1),fill=c[4]);d.rectangle((1,1,w*16-2,h*16-8),fill=c[1]);d.rectangle((1,h*16-7,w*16-2,h*16-2),fill=c[3])
    for y in range(1,h*16-8,8):
        for x in range(1+(y//8%2)*4,w*16-2,8):d.line((x,y,min(x+6,w*16-2),y),fill=c[0]);d.line((x+7,y,x+7,min(y+7,h*16-9)),fill=c[2]) if x+7<w*16-1 else 0
        d.line((1,y+7,w*16-2,y+7),fill=c[2]) if y+7<h*16-8 else 0
    d.line((1,1,w*16-2,1),fill=c[0]);d.rectangle((1,2,3,h*16-9),fill=C('e8c040'));d.line((3,2,3,h*16-9),fill=C('b88820'))
    return rgba(i)
def vent():
    i=Image.new('RGBA',(16,16),(0,0,0,0));d=ImageDraw.Draw(i);c=[C('e0b888'),C('c09060'),C('986840'),C('603820'),C('281810')]
    d.ellipse((0,4,15,14),fill=c[3]);d.ellipse((1,4,14,12),fill=c[1]);d.ellipse((2,4,13,9),fill=c[0]);d.ellipse((4,5,11,9),fill=c[4]);return rgba(i)
ART['vent']=vent()
for a in('station','engine','pineD','pineL','pineS'):                                   # left half mirrored, so the tiles count once
    q,m=ART[a];w=m.shape[1]
    if w%2:q=q[:,:-1];m=m[:,:-1];w-=1
    q=q.copy();m=m.copy();q[:,w-w//2:]=q[:,:w//2][:,::-1];m[:,w-w//2:]=m[:,:w//2][:,::-1];ART[a]=(q,m)
LPX=np.zeros((16,16,3),np.uint8)
for q_ in range(4):LPX[q_//2*8:q_//2*8+8,q_%2*8:q_%2*8+8]=k.pal[11][k.px(LAWN[q_])]
exec(open('camp.py').read())
k.colors(P_ROCK,[CL_[c] for c in CL_]+STEP+[ART[a] for a in('r1','r2','r3','r4','r5','r6','vent')],fix=[tuple(c) for c in np.unique(LPX.reshape(-1,3),axis=0)[:4]])
k.colors(P_PINE,[ART[a] for a in('pineD','pineL','pineS')]);k.colors(P_ENG,[ART[a] for a in('engine','dozer')]);k.colors(P_STAT,[ART['station'],slab(2,3)]);k.colors(P_WOOD,[ART[a] for a in('railH','railV','tun','log','stump','barrel','barrel2','crate','bar','buffer','dead')]);k.colors(P_GREY,[ART[a] for a in('spA','spB','bo','cave','tunR')])
WAT=[C(h) for h in('2f8f98','48b0b0','70ccc4','a8e4d8','e0f8f0','f8f8f8','c8e8e8','a0c8d0','306878')];k.colors(P_WAT,[(np.array(WAT*2,np.uint8)[None],np.ones((1,18),bool))])
k.map(W,H,LAWN)
wob=lambda t,a=1.0,s=0:a*(np.sin(t*.55+s)+.6*np.sin(t*1.13+s*2.1))
T1=np.zeros((H,W),bool);T2=T1.copy()
def shape(T,rows,top=0):                                # (first column, last column, last row of the top)
    for a,b,r in rows:T[top:r+1,a:b+1]=1
shape(T1,[(22,26,9),(27,30,12),(31,37,13),(38,43,11),(44,48,31),(49,52,29),(53,59,32),(60,66,30),(67,75,28)]);shape(T2,[(28,31,1),(32,38,3),(39,42,2),(43,52,3),(53,57,2),(58,62,3),(63,75,10),(72,75,23)]);T3=np.zeros((H,W),bool);shape(T3,[(63,66,2),(67,71,4),(72,75,6)])
T1|=T2
F=lambda T,x:int(np.nonzero(T[:,x])[0].max())
sx=33;sb=F(T1,sx);s2x=55;sb2=F(T1,s2x)
print('stairs',sx,sb,s2x,sb2)
road=along([(-3,23.5),(9,23.5),(14,24),(19,26),(25,26.2),(30,23),(34.4,20),(34.5,sb+4)],1.5);rd2=along([(20,26),(22,31),(27,36),(35,40),(44,42.5),(52,42),(56.5,sb2+4)],1.05)
rv=verts(W,H,lambda x,y:(22<=y<=25 if x<=10 else road(x,y) or rd2(x,y)));rv[:sb+4]=0;rv=smooth(rv)
lawnT=0;PATCH=[(58.5,42.6,5.2,2.4),(63,44.6,2.6,1.4),(29.5,38.0,2.4,1.6),(44.6,36.2,2.2,1.3),(46.8,37.6,2.0,1.2),(69.8,43.4,1.7,1.4),(68.2,44.8,1.6,1.1),(36.5,45.2,2.0,1.3)]
low=nd.distance_transform_edt(~T1);
rk=lambda x,y:(x>12 and low[min(y,H-1),min(x,W-1)]<2.6+wob(x+y,.9)) or x>27+wob(y,1.6)+2*np.sin(y*.9) and y<34+wob(x,1.2) and x<48 or any(((x-a)/c)**2+((y-b)/d)**2+.2*np.sin(x*1.9+a)+.18*np.sin(y*2.3+b)<1 for a,b,c,d in PATCH) or T1[min(y,H-1),min(x,W-1)]
EL=[(58,18.6,6.0,3.4),(27,4.8,3.2,3.4),(37.6,8.6,3.6,1.9),(47.9,27.6,2.8,3.2),(63.6,28.0,3.4,1.7),(51.6,24.2,2.4,2.0)]
lawnT=lambda x,y:any(((x-a)/c)**2+((y-b)/d)**2+.18*np.sin(x*2.1+a)+.15*np.sin(y*1.9+b)<1 for a,b,c,d in EL)
RK=smooth(verts(W,H,lambda x,y:rk(x,y) and not lawnT(x,y)));RK[:,:11]=0
ground(k,RK,TAN,P_ROCK,C('a87850'),LPX)
F1=level(k,T1,P_ROCK,[(sx,sb,3),(s2x,sb2,3)]);F2=level(k,T2,P_ROCK,h=3);F3=level(k,T3,P_ROCK)
KEY=lambda x,y:''.join('P' if rv[c] else 'g' for c in((y,x),(y,x+1),(y+1,x),(y+1,x+1)))
for y in range(H):                                      # the farm road runs on
    for x in range(9,W):
        q=KEY(x,y)
        if q=='gggg' or k.col[y,x] or T1[y,x] or q not in RD:continue
        e=k.M[RD[q]];l=[v for v in e[:4] if v>>12==8]+[v for v in e[4:8] if v>>12==8];l=[int(v) for v in(e[4:8] if any(int(v)>>12==8 for v in e[4:8]) else e[:4])]
        for i,v in enumerate(l):
            if v>>12==8:k.L[1 if not k.px(v).all() else 0,y*2+i//2,x*2+i%2]=v
        k.busy[y,x]=1
def tree(x,y):                                          # the valley's round trees, whole
    for i in(0,1):
        for r,q,l in((y-1,Tt[i],2),(y,Tm[i],1),(y+1,Tb[i],0)):
            if 0<=r<H and 0<=x+i<W:
                for j,v in enumerate(q):
                    if l==0:k.L[1,r*2+j//2,(x+i)*2+j%2]=0
                    k.L[l,r*2+j//2,(x+i)*2+j%2]=v|PP
                k.busy[r,x+i]=1;k.col[r,x+i]=1 if l<2 else max(k.col[r,x+i],0)
    for i,q in((-1,OL),(2,OR)):
        if 0<=y<H and 9<=x+i<W and not k.col[y,x+i]:
            for j,v in enumerate(q):
                if v and not k.L[1,y*2+j//2,(x+i)*2+j%2]:k.L[1,y*2+j//2,(x+i)*2+j%2]=v|PP
def put(n,x,y,p,dx=0,dy=0,over=0,solid=40,layer=1):return k.draw(layer,x*16+dx,y*16+dy,ART[n],p,over=over,solid=solid,name=n)
def tk(x0,y0,x1,y1):k.busy[max(0,y0):y1+1,max(0,x0):x1+1]=1
RS=np.random.RandomState(11)
exec(open('things.py').read())
print(sorted(k.use_.items(),key=lambda v:-v[1]));k.block[:,:9]=LANE;k.finish()
for y in range(H):
    for x in range(9):k.d[y,x]=LANE[y,x]|(0 if 21<=y<=25 else 1)<<10|3<<12
k.d[:6,:28]|=1<<10;k.d[46:]|=1<<10;k.d[32:,70:]|=1<<10;k.show('/tmp/fr/mr.png',walk=int(os.environ.get('WALK','0')))

if __name__=='__main__':import pickle;pickle.dump(dict(k=k,FR=FR,ST0=ST0,SPR=SPR,VENTS=VENTS),open('route.pkl','wb'))
