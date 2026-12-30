import os
from route import *
import tart
from tart import sails
for k in tart.ART:ART[k]=tart.ART[k]
import core
def mir(k):a,m=ART[k];w=m.shape[1];a=a.copy();m=m.copy();a[:,w-w//2:]=a[:,:w//2][:,::-1];m[:,w-w//2:]=m[:,:w//2][:,::-1];ART[k]=(a,m)
SO=[C('d8b078'),C('b88850'),C('986838'),C('785028')]
def soil(w,h):                                          # a ploughed bed with soft corners
    W,H=w*16,h*16;i=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(i);d.rounded_rectangle((1,2,W-2,H-3),5,fill=SO[3]);d.rounded_rectangle((2,3,W-3,H-5),4,fill=SO[1])
    for y in range(6,H-6,8):
        for x in range(4,W-4):
            q=(x//4)%4==0;i.putpixel((x,y+(1 if q else 0)),SO[2]+(255,));i.putpixel((x,y+1+(1 if q else 0)),SO[2]+(255,));i.putpixel((x,y+3+(1 if q else 0)),SO[0]+(255,))
    a=np.array(i);return a[...,:3],a[...,3]>0
def tiled(k,nx,ny,sx=48,sy=32):                         # standing crops: rows overlap, front row last
    a,m=ART[k];h,w=m.shape;H=sy*(ny-1)+h;W=sx*nx;A=np.zeros((H,W,3),np.uint8);M=np.zeros((H,W),bool)
    for j in range(ny):
        for i in range(nx):s=(slice(j*sy,j*sy+h),slice(i*sx,i*sx+w));A[s][m]=a[m];M[s]|=m
    return A,M
_f=ART['fence'];FH=(_f[0][0:13,8:40],_f[1][0:13,8:40]);FV=(_f[0][0:45,0:6],_f[1][0:45,0:6])
def fence_h(n):                                         # n cells
    a,m=FH;A=np.zeros((13,n*16,3),np.uint8);M=np.zeros((13,n*16),bool);p=16
    for x in range(0,n*16,p):A[:,x:x+p]=a[:,:p];M[:,x:x+p]=m[:,:p]
    return A,M
TW,TH_=66,56
def town():
    W,H=TW,TH_;t=new(W,H);t.taken=set();t.elev={}
    st=along([(-2,29),(5,29),(12,28.2),(20,29.4),(27,29.6),(34,28.8),(41,29),(47,29),(51,27.5),(53.5,23.5),(58,22.6),(67,23)],1.5)
    mil=along([(32.5,28),(31.6,24),(32.5,18)],1.2);gv=along([(13.5,28),(12.6,22.5),(13,17)],.9) if 0 else (lambda x,y:False)
    up=along([(32.5,17),(30.5,15.6),(23,14.2),(15,13.6),(10,11.6)],1.0);gy=along([(53.6,23.5),(54.6,20),(54.5,17)],1.1)
    fa=along([(50,28),(51.6,32.5),(50.6,37),(55.5,38.9),(61,39.4)],1.05);bn=along([(28,30),(29.6,35),(28.6,41),(30,46.5),(28.4,52)],1.1);ln=along([(28.6,39.4),(20,39.3),(11,39.2),(4,39.4)],.6)
    pl=lambda x,y:((x-29)/7.6)**2+((y-29.6)/4.3)**2<1
    fr=lambda x,y:any(a<=x<=b and 25<=y<=29 for a,b in((6,8),(12,15),(18,21)))
    cx=lambda y:43.4+(3.0*np.sin((y-29)*.24))*(1-np.exp(-((y-29)/3.4)**4))
    water=lambda x,y:(7<=y<=48 and abs(x-cx(y))<=1.35) or ((x-45.2)/(4.4+.7*np.sin(y*1.7)))**2+((y-8.6)/(3.2+.5*np.sin(x*1.2)))**2<1 or ((x-42.6)/(5.4+.8*np.sin(y*1.5)))**2+((y-48)/(3.7+.7*np.sin(x*1.1)))**2<1
    sea=smooth(verts(W,H,water));sd=smooth(verts(W,H,lambda x,y:st(x,y) or mil(x,y) or up(x,y) or gy(x,y) or fa(x,y) or bn(x,y) or ln(x,y) or pl(x,y) or fr(x,y) or (28<=y<=30 and 38<=x<=48)));_dl=nd.binary_dilation(sea,np.ones((3,3)));_dl[28:31]=0;_dl[28:31,42:46]=1;sd&=~_dl
    # the upper village: one long uneven ledge from the west woods to the canal
    B={**{x:18 for x in range(3,11)},**{x:17 for x in range(11,17)},**{x:16 for x in range(17,23)},**{x:18 for x in range(23,29)},**{x:19 for x in range(29,37)},**{x:17 for x in range(37,39)}}
    m=np.zeros((H,W),bool)
    for x,b in B.items():m[:b+1,x]=1
    for y in range(9,14):m[y,38]=0
    vm=np.zeros((H+1,W+1),bool)                         # no sand across the ledge itself
    for y in range(H):
        for x in range(W):
            if m[y,x]!=m[min(H-1,y+1),x] or m[y,x]!=m[y,min(W-1,x+1)]:vm[y:y+3,x:x+2]=1
    vm[:,31:36]=0;sd&=~vm;sd[17:21,32:35]=1;sd=fixdiag(smooth(sd),sea);sd[:28,39:49]=0;sd[31:34,39:49]=0
    t.skip={(x,y) for x in range(41,46) for y in range(27,31)};t.terrain(sd,sea);t.sea=sea
    tk=lambda a,b,c,d:t.taken.update((x,y) for x in range(a,c+1) for y in range(b,d+1))
    for y in range(27,31):
        for x in range(41,46):t.special.pop((y,x),None);t.beh.pop((x,y),None);t.put(x,y,97,0);t.beh[x,y]='MB_NORMAL'
    t.add('deck',41,27,over=0,open_=[(i,j) for i in range(5) for j in(1,2)]);tk(39,26,47,31)
    ridge(t,m,[(31,19)])
    t.add('tower',30,8,dx=8,dy=6,door=(2,6),over=0);t.sail=(30,8);tk(29,7,35,15)
    t.add('cabin',5,20,dx=6,dy=11,door=(1,5),over=1);t.add('pc',11,20,dx=1,dy=2,door=(2,5),over=1);t.add('mart',18,21,dx=0,dy=9,door=(1,4),over=1);t.add('green',50,9,dx=0,dy=10,door=(4,7),over=2);t.add('farm',53,32,dx=8,dy=4,door=(2,5),over=2);t.add('barn',30,34,dx=13,dy=14,door=(3,5),over=1) if 0 else t.add('barn',31,35,dx=13,dy=14,door=(3,5),over=1)
    for a in((5,20,10,25),(11,20,16,25),(18,21,22,25),(50,9,59,17),(53,32,62,38),(31,35,38,41)):tk(*a)
    # the fields: a quilt, two rows deep, with a lane between
    for k,x,y,w,h,o in(('wheatF',4,33,9,5,0),('cornG',14,33,6,5,0),('soilA',21,34,6,3,0),('sunF',4,41,9,6,1),('soilB',14,42,7,3,0),('wheatG',22,41,6,5,0),('cornF',4,48,9,5,0),('wheatF',14,47,9,5,0)):
        t.add(k,x,y,dx=0 if k!='sunF' else 1,dy=0,over=0,solid=k not in('soilA','soilB'));tk(x-1,y-1,x+w,y+h)
    for x in range(21,27):
        for y in(34,36):t.add('cabb',x,y,dx=1,dy=0,over=0)
    for x in range(14,20,2):t.add('berry',x,43,dx=0,dy=0,over=0)
    for a in((4,32),(7,32),(10,32),(14,32),(17,32),(21,33),(24,33)):t.add('fh3',*a,dx=0,dy=2,over=0);tk(a[0],a[1],a[0]+2,a[1])
    t.add('bales',35,42,dx=0,dy=0,over=1);tk(34,41,39,46)
    # the green
    t.add('rk',57,22,over=0);t.add('rk',57,24,over=0);t.taken|={(57,22),(57,24)}
    t.add('well',28,28,dx=0,dy=4,over=1);t.add('stall',23,29,over=1) if 0 else t.add('stall',22,30,over=1);t.add('stall',33,31,over=1);tk(21,25,38,34)
    for x,y in((47,13),(47,16),(60,14),(60,17)):t.add('bed1',x,y,dx=0,dy=2,over=0);tk(x,y,x+2,y+1)
    for x,y in((5,6),(9,5) if 0 else (12,6),(19,7),(36,20),(46,31),(48,42),(32,46) if 0 else (31,46)):t.add('willow',x,y,over=6);tk(x-1,y,x+5,y+6)
    for y in(43,46,49):
        for x in range(54,63,3):t.tree((x+(1 if y==46 else 0),y));t.add('fruit',x+(1 if y==46 else 0),y-1,dx=0,dy=6,over=9,solid=False);tk(x,y-1,x+2,y+1)
    t.taken|=set(BOWLS)
    blob(t,8.6,13.6,3.4,1.5,1);blob(t,48.3,21,2.2,2.6,3);blob(t,34.5,50.8,3.4,1.8,4);blob(t,25.2,10.6,2.8,1.9,6);blob(t,61.5,41,2.4,1.2,7);blob(t,2.5,22,2,2.4,8)
    slim(t,(24,23),(18,18),(57,18),(26,20),(38,33),(48,38),(27,24),(49,33),(22,9),(16,11),(40,37),(47,37))
    one(t,2,(17,25),(24,21),(1,32),(39,34),(17,19),(36,33),(57,20),(57,21),(57,25),(57,26),(57,27),(57,28),(57,29),(57,30),(4,20),(29,21),(28,13),(47,25),(52,41));one(t,319,(23,20),(46,24),(1,24),(17,12));one(t,51,(23,25),(52,18),(12,40) if 0 else (13,40))
    for k,l in(('fl4',((25,22),(26,23),(9,19),(10,20) if 0 else (4,19),(49,18) if 0 else (50,20),(37,28) if 0 else (39,36),(2,34))),('fl5',((23,19),(15,18),(56,31) if 0 else (52,31),(33,24),(29,16),(38,47) if 0 else (51,45))),('fl6',((8,19),(34,23),(24,20),(51,33),(29,25),(6,15),(20,14) if 0 else (27,14),(51,46)))):
        for x,y in l:
            if t.g[y,x]==0 and (x,y) not in t.taken and (y,x) not in t.special:t.add(k,x,y,over=0,solid=False);t.taken.add((x,y))
    forest(t,lambda x,y:x>=0 and (y<=4 or x<2 and y<27 or (x<3 and 8<y<18) or (x<3 and y>31) or y>=54 or (x>62 and (y<21 or y>26)) or (x>60 and y<13) or (x<3 and y<17) or (x>57 and y in(20,26,28,30))),lambda x,y:(26<=y<=32 and x<4),phase=1)
    t.shut|={(x,y) for x in range(58,W) for y in range(18,32)}|{(x,y) for x in range(W) for y in(0,1,2,3,H-2,H-1)}|{(x,y) for x in(0,1) for y in range(36,H)}|{(0,y) for y in range(17)}
    return t,sd,sea
def deck():                                             # planks across, rails above and below
    W,H=80,64;i=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(i);w=[C('d8a060'),C('b88048'),C('906030'),C('583818')]
    d.rectangle((0,10,W-1,54),fill=w[3]);d.rectangle((0,11,W-1,52),fill=w[1])
    for x in range(0,W,8):d.line((x,11,x,52),fill=w[2]);d.line((x+1,11,x+1,52),fill=w[0])
    for y0 in(4,46):
        d.rectangle((0,y0+2,W-1,y0+7),fill=w[3]);d.rectangle((0,y0+3,W-1,y0+5),fill=w[0]);d.line((0,y0+6,W-1,y0+6),fill=w[2])
        for x in(0,24,49,73):d.rectangle((x,y0-3,x+6,y0+12),fill=w[3]);d.rectangle((x+1,y0-2,x+5,y0+11),fill=w[1]);d.rectangle((x+1,y0-2,x+5,y0),fill=w[0])
    a=np.array(i);return a[...,:3],a[...,3]>0
def bowl(full):
    i=Image.new('RGBA',(16,16),(0,0,0,0));d=ImageDraw.Draw(i);w=[C('d8a060'),C('b88048'),C('583818')]
    d.ellipse((1,6,14,14),fill=w[2]);d.ellipse((2,6,13,13),fill=w[1]);d.ellipse((2,5,13,10),fill=w[0]);d.ellipse((3,6,12,9),fill=w[2])
    if full:
        for x,y,c in((3,4,'d03838'),(7,3,'d03838'),(10,5,'d03838'),(6,6,'d03838')):d.ellipse((x,y,x+3,y+3),fill=C(c));d.point((x+1,y+1),fill=C('f88858'));d.point((x+2,y),fill=C('409848'))
    a=np.array(i);return a[...,:3],a[...,3]>0
def campfire(k):                                        # 16 x 24, four frames
    i=Image.new('RGBA',(16,24),(0,0,0,0));d=ImageDraw.Draw(i);W3=[C('f8f0d8'),C('f8d048'),C('f08828'),C('c84820')];w=[C('b07848'),C('684020')];g=[C('b8b0a0'),C('787068'),C('403830')]
    d.ellipse((0,15,15,23),fill=g[2])
    d.line((3,21,12,16),fill=w[1],width=3);d.line((3,16,12,21),fill=w[1],width=3);d.line((3,20,12,16),fill=w[0]);d.line((3,16,12,20),fill=w[0])
    F=[((7,1),(3,7),(12,6)),((9,2),(4,5),(12,8)),((8,0),(3,8),(13,7)),((6,2),(3,6),(12,5))][k];(a,b),(c,e),(f,h)=F
    d.polygon([(2,18),(c,e),(5,11),(a,b),(10,9),(f,h),(14,18),(8,20)],fill=W3[3]);d.polygon([(4,18),(c+1,e+4),(6,13),(a,b+4),(10,12),(f-1,h+4),(12,18),(8,19)],fill=W3[2]);d.polygon([(5,18),(6,14),(a,b+9),(10,14),(11,18),(8,19)],fill=W3[1]);d.polygon([(7,18),(8,14),(9,18)],fill=W3[0])
    for x,y in((0,19),(3,21),(7,21),(11,21),(13,19)):d.ellipse((x,y-1,x+3,y+2),fill=g[2]);d.rectangle((x+1,y,x+2,y+1),fill=g[0] if x%2 else g[1])
    A_=np.array(i);return A_[...,:3],A_[...,3]>0
ART['fire']=campfire(0);ART['fire2']=campfire(2)
_r=pic_(319);ART['rk']=(_r,nd.binary_fill_holes(np.abs(_r.astype(int)-pic_(0)).sum(2)>30))
ART['bowl0'],ART['bowl1']=bowl(0),bowl(1);BOWLS=[(52,41),(49,26),(29,23),(12,19)]
ART['wheatS']=tiled('wheat',2,2);ART['sunS']=tiled('sun3',2,1);ART['deck']=deck();ART['soilA']=soil(6,3);ART['soilB']=soil(7,3);ART['wheatG']=tiled('wheat',2,2);ART['cornG']=tiled('corn',2,2);ART['wheatF']=tiled('wheat',3,2);ART['cornF']=tiled('corn',3,2);ART['sunF']=tiled('sun3',3,2,48,32)
_a,_m=ART['mart'];_a[:52,32:64]=_a[:52,:32][:,::-1];_m[:52,32:64]=_m[:52,:32][:,::-1];_g=ART['green'];mir('green');mir('pc');mir('barn');_a,_m=ART['green'];_a[64:80,52:93]=_g[0][64:80,52:93];_a[84:,60:84]=_g[0][84:,60:84]
def fruit():
    a=np.zeros((32,32,3),np.uint8);m=np.zeros((32,32),bool)
    for x,y in((8,5),(24,5),(3,13),(19,13)):
        a[y:y+4,x:x+4]=C('d03838');a[y,x+1:x+3]=C('f88858');a[y+1,x]=C('f88858');a[y+3,x:x+4]=C('882028');m[y:y+4,x:x+4]=1
        for q in((0,0),(0,3),(3,0),(3,3)):m[y+q[0],x+q[1]]=0
    return a,m
ART['fruit']=fruit();ART['fh3']=fence_h(3);ART['fh5']=fence_h(5)
def townkeep(r,cols=9):                                # both tilesets of the town are its own; only what shows at the border stays put
    core.PM0,core.PA0,core.SM0,core.SA0,core.TP0,core.T0=PM.copy(),PA.copy(),SM.copy(),SA.copy(),POOL.TP.copy(),POOL.T.copy()
    keep={int(v)&1023 for v in np.asarray(r.d)[:,-cols:].ravel()}|{int(v)&1023 for v in ST.ravel()}|set(KEEP)
    tl={int(v)&1023 for q in list(T_TOP)+list(T_MID)+list(T_BOT)+[OL,OR] for v in q}
    for k in keep:tl|={int(v)&1023 for v in ENT(k)}
    for k in range(1,1024):
        if k not in keep:
            if k<512:PM[k]=0;PA[k]=0
            else:SM[k-512]=0;SA[k-512]=0
    pt.IDX.clear()
    for i in range(1024):
        e=ENT(i)
        if any(e) or i==0:pt.IDX.setdefault((tuple(e),ATT(i)),i)
    pt.FP[:]=[k for k in range(1,512) if k not in keep];pt.FS[:]=[k for k in range(513,1024) if k not in keep]
    fr=[t for t in range(1,1024) if t not in tl and t!=512]
    for t in fr:
        if t<512:POOL.TP[t]=0
        else:POOL.T[t-512]=0
    f=set(fr);[POOL.seen.pop(b) for b in [b for b,v in POOL.seen.items() if v in f]];POOL.free[:]=fr;POOL.near.clear()
    print('users',{p:[k for k in sorted(keep) if any(int(v)>>12==p and int(v)&1023 for v in ENT(k))] for p in range(1,13)});use={int(v)>>12 for k in keep for v in ENT(k) if int(v)&1023};print('town may use',len(fr),'tiles; colours in use at the border',sorted(use));return use
KEEP=sorted(set(WT.values()))+sorted(set(GR.values()))+[64,65,66,72,74,80,81,82,116,117,118,227,327,TLI,TRI,0,2,3,4,5,6,8,9,10,12,13,16,17,18,20,21,24,25,26,51,56,57,94,97,112,113,120,121,319]
def palette(g,ks,seeds=10,fix=None):
    zz=[]
    for k in ks:
        a,m=ART[k];u,n=np.unique(a[m].astype(float),axis=0,return_counts=True);n=np.ceil(np.sqrt(n/n.sum()*4000)).astype(int);zz.append(np.repeat(u,n,0));POOL.lock[k]=[g]
    X=np.concatenate(zz)*np.array([1.18,1.41,1.18]);b=None
    F=np.array([POOL.pals[g][i] for i in fix])*np.array([1.18,1.41,1.18]) if fix else None;N=15-(len(fix) if fix else 0)
    for sd_ in range(seeds):
        np.random.seed(sd_);Y=X
        if fix:Y=X[((X[:,None]-F[None])**2).sum(2).min(1)>150]
        c,l=kmeans2(Y,min(N,len(np.unique(Y,axis=0))),minit='++',seed=sd_,iter=80);e=((Y-c[l])**2).sum(1).mean()
        if b is None or e<b[0]:b=(e,c)
    c=np.round(b[1]/np.array([1.18,1.41,1.18])/8).clip(0,31)*8;q=np.zeros((16,3))
    if fix:
        for i in fix:q[i]=POOL.pals[g][i]
    fr=[i for i in range(1,16) if not fix or i not in fix]
    for i,v in zip(fr,c):q[i]=v
    POOL.pals[g]=q;print('palette',g,ks,round(b[0]**.5,1))
def quads8(a,m):return [(a[y:y+8,x:x+8],m[y:y+8,x:x+8]) for y in range(0,80,8) for x in range(0,80,8)]
def enc9(s,q,m):s.only=[9];r=s.enc(q,m)[2].astype(np.uint8);s.only=None;return r
Pool.enc9=enc9
def putsail(t,run,live):
    X,Y=t.sail
    for j in range(5):
        for i in range(5):
            v=int(t.d[Y+j,X+i]);e=ENT(v&1023);a=ATT(v&1023);n=0
            if not any(e[:4]):e=e[4:8]+[0]*4+e[8:]
            for q in range(4):
                k=(j*2+q//2)*10+i*2+q%2
                if k in live:
                    assert not e[8+q],(X+i,Y+j);e[8+q]=(run+live.index(k))|9<<12;n=1
            if n:t.d[Y+j,X+i]=block([int(w) for w in e],a)|(v&~1023)
if __name__=='__main__':
    palette(9,['bridge']);palette(10,['willow']);palette(12,['tent','sun3','logs','stump','soilA','wheat','fence','fl4','fl5','fl6','fire','fire2','rk'])
    for k in('wheatS','sunS','fh3','fh5'):POOL.lock[k]=[12]
    r,_,_=route();r.finish();POOL.pals[11]=GOLD.copy();valley(r);show(r,'/tmp/fr/r4.png');print('route: tiles left',len(POOL.free),'blocks',len(pt.FS),'err',(POOL.err/POOL.n)**.5)
    # a short lane between the two maps, painted with blocks that both of them have
    def lane():
        H=TH_;t=new(9,H);t.taken=set();rd=along([(-3,29),(2,29),(5,28.7),(9,29),(12,29)],1.45)
        t.terrain(smooth(verts(9,H,rd)),verts(9,H,lambda x,y:False))
        t.add('sunS',2,24,dx=1,dy=0,over=1);t.taken|={(x,y) for x in range(2,9) for y in(24,25,26)}
        blob(t,4,33.6,3,1.5,3);blob(t,1.6,22.4,1.6,1.2,4)
        for k,x,y in(('fl5',1,26),('fl4',7,31),('fl6',2,31)):t.add(k,x,y,over=0,solid=False);t.taken.add((x,y))
        one(t,2,(0,32),(8,33),(8,23))
        forest(t,lambda x,y:x>=0 and x<9 and (y<=20 or y>=37),lambda x,y:False,phase=1);t.shut|={(x,y) for x in range(9) for y in list(range(0,20))+list(range(38,H))}
        t.finish();golden(t,np.ones((H,9),bool));return np.asarray(t.d).copy()
    ST=lane()
    # the campfire: six tiles of their own, four pictures
    def e12(q,m_):POOL.only=[12];v_=POOL.enc(q,m_)[2].astype(np.uint8);POOL.only=None;return v_
    FF=[]
    for k in range(4):a_,m_=campfire(k);FF.append([e12(a_[y:y+8,x:x+8],m_[y:y+8,x:x+8]) for y in(0,8,16) for x in(0,8)])
    fr=next(t0 for t0 in range(513,1018) if all((t0+j) in POOL.free for j in range(6)))
    for j in range(6):POOL.free.remove(fr+j);POOL.T[fr+j-512]=FF[0][j]
    fx,fy=r.fire
    for y,ks in((fy,(None,None,0,1)),(fy+1,(2,3,4,5))):
        v=int(r.d[y,fx]);e=ENT(v&1023);e=e if any(e[:4]) else e[4:8]+[0]*4+e[8:];o_=8 if y==fy else 4;assert not any(e[o_:o_+4]),e
        e[o_:o_+4]=[0 if k is None else (fr+k)|12<<12 for k in ks];r.d[y,fx]=block([int(q) for q in e],0)|(1<<10 if y>fy else 0)|3<<12
    show(r,'/tmp/fr/r4.png');FIRE=(fr,np.array(FF,np.uint8))
    src=open('../coast/final.py').read();exec(src[src.index('def level'):src.index("print('water kinds'")]);RD=r.d.copy();DR=level(np.asarray(RD).copy());ST=level(ST);RP={k:v.copy() for k,v in POOL.pals.items()}
    print('seam',[(x,y,int(RD[y,x])&1023) for y in range(HH) for x in range(9) if (int(RD[y,x])&1023)>=512 and (int(RD[y,x])&1023) not in pt.KS])
    e0,n0=POOL.err,POOL.n
    use=townkeep(r);assert not use&{4,6,9},use
    pass
    palette(3,['farm','cabin'],fix=(1,3,5,15));POOL.pals[3][15]=GOLD[3];
    q1=POOL.pals[1].copy()
    for a_,b_ in((3,3),(7,3),(4,4),(8,4),(11,4),(12,2)):q1[a_]=GOLD[b_]
    POOL.pals[1]=q1;palette(6,['pc','mart']);palette(13,['stall','bed1','well']);palette(4,['green','cabb','sprout','corn','berry']);palette(9,['tower','sail0'])
    for k,g in(('wheatG',12),('cornG',4),('soilB',12),('wheatF',12),('sunF',12),('hay0',12),('cornF',4),('deck',1),('fruit',4),('fh3',12),('fh5',12),('bales',12),('hay',12),('barn',3)):POOL.lock[k]=[g]
    POOL.tol=float(os.environ.get('TOL','9'))
    SAILS=[quads8(*sails(k)) for k in range(6)];z=[[POOL.enc9(q,m) for q,m in f] for f in SAILS];live=[i for i in range(100) if any(f[i].any() for f in z)];n=len(live);run=[t0 for t0 in range(1,512-n) if all((t0+j) in POOL.free for j in range(n))][0]
    for j in range(n):POOL.free.remove(run+j);POOL.TP[run+j]=z[0][live[j]]
    MILL=(run,n,np.array([[f[i] for i in live] for f in z],np.uint8));print('sails',run,n)
    # the turning sails get tiles of their own, one block of numbers, so they can be swapped while the mill turns
    t,sd,sea=town();t.bank3=False;t.finish();golden(t,np.ones((TH_,TW),bool));
    for A_ in(PM,SM):A_[(A_>>12)==13]=(A_[(A_>>12)==13]&0xFFF)|7<<12
    POOL.pals[7]=POOL.pals.pop(13);putsail(t,run,live);BOW=[]
    for x,y in BOWLS:
        q=[]
        if t.g[y,x]!=0 or any(ENT(int(t.d[y,x])&1023)[8:]):print('BOWL',x,y,'taken')
        for k in('bowl0','bowl1'):POOL.only=[4];q.append(block([v_&0xFFF|11<<12 for v_ in LAWN]+[POOL.tile(*z_) for z_ in quads(*ART[k])]+[0]*4,0));POOL.only=None
        t.d[y,x]=q[0]|1<<10|3<<12;BOW.append((x,y,q[0],q[1]))
    print('town: OVER',getattr(POOL,'over',0),'tiles left',len(POOL.free),'blocks',len(pt.FS),len(pt.FP),'folded',POOL.fold,'err',((POOL.err-e0)/(POOL.n-n0))**.5);show(t,'/tmp/fr/t4.png')
    DT=np.concatenate([ST,level(np.asarray(t.d).copy())],1);BOW=[(x+9,y,a_,b_) for x,y,a_,b_ in BOW];t.d=DT;t.w+=9;show(t,'/tmp/fr/t4.png')
    assert all((SM[i-512]==core.SM0[i-512]).all() if i>=512 else (PM[i]==core.PM0[i]).all() for i in {int(v)&1023 for v in ST.ravel()}|{int(v)&1023 for v in RD[:,-9:].ravel()})
    np.savez('final.npz',route=DR,town=DT,PM0=core.PM0,PM=PM,PA=PA,SM0=core.SM0,SA0=core.SA0,SM=SM,SA=SA,TP=POOL.TP,T0=core.T0,T=POOL.T,bowls=np.array(BOW),fire=FIRE[1],firerun=FIRE[0],mill=MILL[2],millrun=MILL[:2],**{'pal%d'%k:v for k,v in POOL.pals.items()},**{'r%d'%k:v for k,v in RP.items()})
