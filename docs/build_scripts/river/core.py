from art import *
import cpaint as pt
from cpaint import *
from scipy.cluster.vq import kmeans2
import mapr as MR
CL=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
def holes(k,least=8):                                  # the sheet's white shows through gaps
    a,m=ART[k];w=(a>=250).all(2)&m;l,n=nd.label(w);s=np.bincount(l.ravel());s[0]=0;ART[k]=(a,m&~(w&(s[l]>=least)))
for k,(x0,x1,y0,y1) in {}.items():a,m=ART[k];ART[k]=(a[y0:y1,x0:x1],m[y0:y1,x0:x1])
pic_=lambda i:np.asarray(pt.pic(i)).astype(np.uint8)
LAWNP,SAND,SEA=pic_(0),pic_(17),pic_(97)
WT=dict(WWWW=97,gggW=88,ggWg=90,Wggg=106,gWgg=104,ggWW=89,WWgg=105,gWgW=96,WgWg=98,WgWW=93,gWWW=92,WWWg=101,WWgW=100)
PT=dict(PPPP=17,gggP=8,ggPg=10,gPgg=24,Pggg=26,ggPP=9,PPgg=25,gPgP=16,PgPg=18,gPPP=12,PgPP=13,PPgP=20,PPPg=21)
def shore():                                           # same waterline as the lake, with sand and foam
    o={}
    for k,i in WT.items():
        if k=='WWWW':continue
        p=pic_(i).astype(int);water=(p[...,2]>p[...,0]+40)&(p[...,2]>150);water=nd.binary_fill_holes(water) if 0 else water
        a=np.where(water[...,None],SEA,SAND).astype(np.uint8);big=np.pad(water,4,mode='edge');dW=nd.distance_transform_cdt(big,'chessboard')[4:-4,4:-4];dS=nd.distance_transform_cdt(~big,'chessboard')[4:-4,4:-4]
        a[(dS==1)]=CL('c8a868');a[dS==2]=np.where(((np.add.outer(np.arange(16),np.arange(16)))%2)[dS==2][:,None]>0,CL('d0b478'),a[dS==2]);a[dW==1]=CL('f0f8f8');a[dW==2]=CL('a0d8f0');a[(dW==3)&((np.add.outer(np.arange(16),np.arange(16))%2)>0)]=CL('78c0e0');o[k.replace('g','P')]=a
    return o
SHORE=shore();SHKEY={k:(SHORE[k]!=SAND).any(2) for k in SHORE}
def mixed(k):                                          # grass, sand and water in one block
    if k in SHORE:return
    q=k.replace('g','P');a=pic_(PT[k.replace('W','P')]).copy();m=SHKEY[q];a[m]=SHORE[q][m];SHORE[k]=a
def shorepal():
    c=np.unique(np.concatenate([SHORE[k].reshape(-1,3) for k in list(SHKEY)]),axis=0);g=np.unique(np.concatenate([pic_(i).reshape(-1,3) for i in(0,9,12)]),axis=0);h=[v for v in g if not (c==v).all(1).any()];print('shore colours',len(c),'grass',len(h));return np.concatenate([[[0,0,0]],c,h])[:16].astype(float)
def sandshade(k):                                      # the shadow under a palm falls on sand
    a,m=ART[k];a=a.copy();h=a.shape[0];y=np.arange(h)[:,None]>h*.6;z=y&m&(a[...,2].astype(int)>a[...,0]+8);a[z]=CL('b09058');ART[k]=(a,m);print(k,'shade',int(z.sum()))
sandshade('palm')
a,m=ART['palm'];a=a[:,:52].copy();m=m[:,:52].copy();a[:,26:]=a[:,:26][:,::-1];m[:,26:]=m[:,:26][:,::-1];ART['palm']=(a,m)
def planks():                                          # boardwalk pieces: rows top/middle/end, columns left/middle/right
    a,m=ART['pier'];o={}
    for r,y in(('t',0),('m',19),('b',41)):
        for c,x in(('l',0),('c',16),('r',32)):o[r+c]=(a[y:y+16,x:x+16],m[y:y+16,x:x+16])
    return o
PLK=planks()
def fishing_boat(hull,band):
    i=Image.new('RGBA',(64,40),(0,0,0,0));d=ImageDraw.Draw(i);K=CL('283040')
    d.polygon([(3,17),(56,17),(61,15),(57,27),(50,33),(12,33),(5,27)],fill=K);d.polygon([(5,19),(56,19),(59,17),(55,26),(49,31),(13,31),(7,26)],fill=CL(hull));d.polygon([(5,19),(56,19),(59,17),(58,20),(6,22)],fill=CL('f0f8f8'));d.line((8,25,55,25),fill=CL(band));d.line((8,26,54,26),fill=CL(band))
    d.rectangle((20,4,39,18),fill=K);d.rectangle((21,5,38,17),fill=CL('e8e8f0'));d.rectangle((19,2,40,5),fill=K);d.rectangle((20,3,39,4),fill=CL(band));d.rectangle((23,8,28,12),fill=CL('5090c8'));d.rectangle((31,8,36,12),fill=CL('5090c8'));d.line((23,8,28,8),fill=CL('a0d8f0'));d.line((31,8,36,8),fill=CL('a0d8f0'));d.rectangle((21,15,38,17),fill=CL('b8b8c8'))
    d.line((46,1,46,18),fill=K);d.line((47,1,47,18),fill=CL('a87848'));d.polygon([(48,2),(54,4),(48,6)],fill=CL(band));d.rectangle((9,14,15,18),fill=K);d.rectangle((10,15,14,17),fill=CL('a87848'))
    a=np.array(i);a[34:36,10:54]=(*CL('4080b0'),255);return a[...,:3],a[...,3]>0
def umbrella(c):
    i=Image.new('RGBA',(32,34),(0,0,0,0));d=ImageDraw.Draw(i);K=CL('483830')
    d.ellipse((6,24,27,32),fill=CL('c8a868'));d.line((16,10,16,29),fill=K);d.line((17,10,17,29),fill=CL('c8b088'));d.pieslice((1,1,31,29),180,360,fill=K);d.pieslice((2,2,30,28),180,360,fill=CL(c))
    d.polygon([(16,2),(10,14),(21,14)],fill=CL('f0f8f8'));d.polygon([(4,9),(2,14),(6,14)],fill=CL('f0f8f8'));d.polygon([(28,9),(26,14),(30,14)],fill=CL('f0f8f8'));d.line((2,15,30,15),fill=K);a=np.array(i);return a[...,:3],a[...,3]>0
ART['boatR']=fishing_boat('c84038','f0c048');ART['boatB']=fishing_boat('4878c8','f08838');ART['umbR']=umbrella('d85040');ART['umbB']=umbrella('5088d0')
class Pool:                                            # the shared second tileset
    def __init__(s):
        s.T=np.asarray(S.tiles).copy();s.T=np.concatenate([s.T,np.zeros((max(0,512-len(s.T)),8,8),s.T.dtype)]);need=set()
        for i in range(512):
            if i in used:need|={int(t)&1023 for t in PM[i] if int(t)&1023>=512}
        for i in pt.KS:need|={int(t)&1023 for t in SM[i-512] if int(t)&1023>=512}
        s.need=need;s.T[[k for k in range(512) if k+512 not in need]]=0;s.free=[t for t in range(513,1024) if t not in need]
        pp={int(t)&1023 for t in PM.ravel()};s.free+=[t for t in range(1,512) if not np.asarray(P.tiles)[t].any() and t not in pp] if 0 else []
        s.near={};s.TP=np.asarray(P.tiles).copy();s.seen={};pr=np.asarray(P.tiles)
        for t in list(range(1,512))+sorted(need):
            z=pr[t] if t<512 else s.T[t-512]
            if z.any():s.seen.setdefault(z.astype(np.uint8).tobytes(),t)
        s.pals={k:np.array(P.pals[k],float) for k in range(1,6)};s.pals.update({k:np.array(S.pals[k],float) for k in(6,7,8,11)});s.err=0;s.n=0
    def fit(s,tiles,it=8,K=(6,9,10,12),seeds=1):
        base=dict(s.pals);best=None
        for q in range(seeds):
            s.pals=dict(base);e=s.fit1(tiles,it,K,q);best=(e,s.pals) if best is None or e<best[0] else best
        s.pals=best[1];print('best',best[0]**.5)
    def fit1(s,tiles,it,K,sd):                             # tiles: list of (8x8x3, mask)
        fixed=dict(s.pals);X=[(q.astype(float),m) for q,m in tiles if m.any()];np.random.seed(2+sd);h=np.array([[q[m].mean(0).tolist()+q[m].std(0).tolist()] for q,m in X])[:,0];_,lab=kmeans2(h,len(K),minit='++',seed=5+sd,iter=30);lab=np.array([K[i] for i in lab])
        W_=np.array([1.4,2,1.4])
        for r in range(it):
            for k in K:
                z=[q[m] for (q,m),l in zip(X,lab) if l==k]
                if not z:continue
                z=np.concatenate(z);u,c=np.unique(z,axis=0,return_counts=True)
                p=u if len(u)<=15 else kmeans2(np.repeat(u,np.minimum(c,60),0),15,minit='++',seed=r,iter=30)[0];s.pals[k]=np.r_[[[0,0,0]],np.round(p/8).clip(0,31)*8,np.zeros((15-len(p),3))]
            lab=np.array([s.enc(q,m)[1] for q,m in X])
        e=[s.enc(q,m)[0]/m.sum() for q,m in X];print('palette fit rms %.1f worst %.1f'%(np.mean(e)**.5,max(e)**.5),{k:int((lab==k).sum()) for k in s.pals});return np.mean(e)
    lock={};only=None
    def enc(s,q,m):
        best=None;w=np.array([1.4,2,1.4]);q=q.astype(float)
        for k,p in s.pals.items():
            if s.only and k not in s.only:continue
            e=((q[:,:,None]-p[None,None,1:])**2*w).sum(3)
            for b_ in(s.only or ()):                  # BAN: a colour this piece may not use, written as its negative number
                if b_<0:e[:,:,-b_-1]=1e9
            v=(e.min(2)*m).sum()
            if best is None or v<best[0]:best=(v,k,np.where(m,e.argmin(2)+1,0))
        return best
    def tile(s,q,m):
        if not m.any():return 0
        e,p,z=s.enc(q,m);s.err+=e;s.n+=m.sum();z=z.astype(np.uint8)
        for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
            if v.tobytes() in s.seen:return s.seen[v.tobytes()]|f|p<<12
        if s.tol:                                       # close enough to one we have, in the same colours
            L=s.near.setdefault(p,[]);c=s.pals[p][z]
            if L:
                B=np.stack([q for q,_,_ in L]);e=(((B-c)**2).sum(-1)*(z>0)).sum((1,2))/max(1,(z>0).sum())+1e9*np.array([((r>0)!=(z>0)).any() for _,_,r in L]);j=int(e.argmin())
                if e[j]<s.tol**2*3:s.fold+=1;return L[j][1]
        if not s.free:s.free=[0]*1;s.over=getattr(s,'over',0)+1
        t=s.free.pop(0);s.store(t,z);s.seen[z.tobytes()]=t
        for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):s.near.setdefault(p,[]).append((s.pals[p][v],t|f|p<<12,v))
        return t|p<<12
    tol=0;fold=0
    def store(s,t,z):
        if t>=512:s.T[t-512]=z
        else:s.TP[t]=z
_om=TS('gTileset_EvermereCoast').meta.reshape(-1,12);_oa=TS('gTileset_EvermereCoast').attr
for k in(607,615,623,885):                                 # blocks of the lakeside that show across the border
    SM[k-512]=_om[k-512];SA[k-512]=_oa[k-512]
    if k in pt.FS:pt.FS.remove(k)
POOL=Pool()
quads=lambda a,m:[(a[j*8:j*8+8,i*8:i*8+8],m[j*8:j*8+8,i*8:i*8+8]) for j in range(m.shape[0]//8) for i in range(m.shape[1]//8)]
def padded(k,dx=0,dy=0):                               # art on whole cells; dx,dy: pixels into the first cell
    a,m=ART[k];h,w=m.shape;H,W=-(-(h+dy)//16)*16,-(-(w+dx)//16)*16;A=np.zeros((H,W,3),np.uint8);M=np.zeros((H,W),bool);A[dy:dy+h,dx:dx+w]=a;M[dy:dy+h,dx:dx+w]=m;return A,M
class Town(Paint):
    def __init__(s,w,h):super().__init__(w,h);s.obj=[];s.beh={};s.open=set();s.shut=set()
    def terrain(s,sand,sea):                           # corner maps (h+1,w+1)
        for y in range(s.h):
            for x in range(s.w):
                q=[(y,x),(y,x+1),(y+1,x),(y+1,x+1)];k=''.join('W' if sea[c] else 'P' if sand[c] else 'g' for c in q)
                if k=='gggg' or (x,y) in getattr(s,'skip',()):continue
                if 'W' in k and 'P' in k:
                    if 'g' in k:mixed(k)
                    s.special[y,x]='shore'+k;s.col[y,x]=1;s.beh[x,y]='MB_OCEAN_WATER' if k.count('W')>1 else 'MB_NORMAL';s.col[y,x]=0 if k.count('W')>1 else 0
                elif 'W' in k:s.put(x,y,WT[k],0)
                else:s.put(x,y,PT[k],0)
    warn=[];prim=()
    def add(s,k,x,y,dx=0,dy=0,over=1,door=None,open_=(),solid=True):s.obj.append((k,x,y,dx,dy,over,door,tuple(open_),solid))
    def finish(s):
        s.bake(np.ones((s.h,s.w),bool),s.prim);base={}
        for (y,x),k in s.special.items():base[x,y]=k
        cells={}
        for k,x,y,dx,dy,over,door,op,solid in s.obj:
            A,M=padded(k,dx,dy)
            for ty in range(A.shape[0]//16):
                for tx in range(A.shape[1]//16):
                    q=(slice(ty*16,ty*16+16),slice(tx*16,tx*16+16))
                    if M[q].any():cells.setdefault((x+tx,y+ty),[]).append((A[q],M[q],ty<over,(tx,ty)==door,solid and (tx,ty) not in op,POOL.lock.get(k)))
        for (y,x) in sorted((b,a) for a,b in set(base)|set(cells)|set(s.plank)):
            if not(0<=x<s.w and 0<=y<s.h):continue
            v=int(s.d[y,x]);e=ENT(v&1023);a=ATT(v&1023);col=v>>10&3
            if (x,y) in base:POOL.only=[6];e=[POOL.tile(*t) for t in quads(SHORE[base[x,y][5:]],np.ones((16,16),bool))]+[0]*8;a=0;col=0;POOL.only=None
            if (x,y) in s.plank:
                A,M=PLK[s.plank[x,y]];POOL.only=POOL.lock.get('+PLK');z=[POOL.tile(*t) for t in quads(A,M)];POOL.only=None;full=[t[1].all() for t in quads(A,M)];b=pt.ENT(97)[:4] if any(pt.ENT(97)[:4]) else pt.ENT(97)[4:8]
                e=[z[i] if full[i] else b[i] for i in range(4)]+[0 if full[i] else z[i] for i in range(4)]+[0]*4;a=0;col=int(s.plank[x,y][0]=='b')
            for A,M,ov,dr,so,lk in cells.get((x,y),[]):
                if not any(e[:4]):e=e[4:8]+[0]*4+e[8:]
                for i,(q,m) in enumerate(quads(A,M)):
                    if not m.any():continue
                    POOL.only=lk;t=POOL.tile(q,m);POOL.only=None
                    if ov:e[8+i]=t
                    elif m.all():e[i]=t;e[4+i]=0;e[8+i]=0 if not dr else 0
                    elif not e[4+i]:e[4+i]=t
                    else:e[8+i]=t
                if so and not ov:col=1
                if ov and (e[8:]!=[0]*4) and not any(e[4:8]):pass
                a=a if not dr else EN_['MB_NON_ANIMATED_DOOR'];col=0 if dr else col
            if (x,y) in s.beh and (x,y) not in s.plank and s.beh[x,y] in EN_:a=EN_[s.beh[x,y]]
            if any(e[8:]) and not any(e[4:8]) and a==0:pass
            s.d[y,x]=block([int(t) for t in e],a)|col<<10|(v&0xF000)
        for x,y in s.open:s.d[y,x]=int(s.d[y,x])&~0xC00
        for x,y in s.shut:
            if int(s.d[y,x])>>10&3==0 and (int(s.d[y,x])&1023)==97:continue
            s.d[y,x]=int(s.d[y,x])&~0xC00|0x400
EN_={}
for i,l in enumerate(re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)):EN_.setdefault(l,i)
def show(t,path,z=1):
    P.tiles=POOL.TP;P.meta=PM.ravel();S.meta=SM.ravel();S.tiles=POOL.T
    for k in range(6,13):
        if k in POOL.pals:S.pals[k]=[tuple(int(v) for v in c) for c in POOL.pals[k]]
    for k in range(1,6):P.pals[k]=[tuple(int(v) for v in c) for c in POOL.pals[k]]
    m=Map('LAYOUT_ROUTE102');m.P=P;m.S=S;m.cache={};i=m.render(np.asarray(t.d));i.resize((i.width*z,i.height*z),0).save(path);return i

def townmode(route,keepmeta):                          # the town's own first tileset: ground the two maps share stays where it is
    global PM0,PA0,TP0
    PM0,PA0,TP0=PM.copy(),PA.copy(),POOL.TP.copy();keep=set(keepmeta)|{int(v)&1023 for v in np.asarray(route.d)[-12:].ravel()};keep={k for k in keep if k<512};tl=set()
    for k in keep:tl|={int(v)&1023 for v in PM[k]}
    for q in list(T_TOP)+list(T_MID)+list(T_BOT)+[OL,OR]:tl|={int(v)&1023 for v in q}
    for r in SM:tl|={int(v)&1023 for v in r}
    for k in range(1,512):
        if k not in keep:PM[k]=0;PA[k]=0
    IDX.clear()
    for i in range(1024):
        e=ENT(i)
        if any(e) or i==0:IDX.setdefault((tuple(e),ATT(i)),i)
    pt.FP[:]=[k for k in range(1,512) if k not in keep];fr=[t for t in range(1,512) if t not in tl]
    for t in fr:POOL.TP[t]=0;[POOL.seen.pop(b) for b in [b for b,v in POOL.seen.items() if v==t]]
    POOL.free+=fr;print('town may use',len(POOL.free),'tiles',len(pt.FP)+len(pt.FS),'blocks');used_p={int(v)>>12 for k in keep for v in PM[k]}|{int(v)>>12 for r in SM for v in r};return [k for k in(1,2,3,4,5) if k not in used_p]

def ridge(t,m,stairs=()):                              # high ground of any shape: m says which cells are up; stairs: (left cell, row)
    H,W=m.shape;g=lambda x,y:bool(m[min(max(y,0),H-1),min(max(x,0),W-1)])
    for y,x in np.argwhere(m):
        n,e,s,w=g(x,y-1),g(x+1,y),g(x,y+1),g(x-1,y)
        i=64 if not n and not w else 66 if not n and not e else 80 if not s and not w else 82 if not s and not e else 65 if not n else 81 if not s else 72 if not w else 74 if not e else pt.TLI if not g(x-1,y-1) else pt.TRI if not g(x+1,y-1) else 227 if not g(x-1,y+1) else 327 if not g(x+1,y+1) else None
        if i is not None:t.put(x,y,i,1);t.taken.add((x,y))
    for x,y in stairs:
        for k,i in enumerate((116,117,118)):t.put(x+k,y,i,0);t.taken|={(x+k,y),(x+k,y-1),(x+k,y+1)}
def along(pts,w):                                      # a road that bends: distance to a rounded line
    from scipy.interpolate import splprep,splev
    p=np.array(pts,float);k=min(3,len(p)-1);tck,_=splprep(p.T,s=0,k=k);q=np.array(splev(np.linspace(0,1,400),tck)).T
    return lambda x,y:((q[:,0]-x)**2+(q[:,1]-y)**2).min()<=w*w
GOLD=np.array([(0,0,0),(200,232,120),(200,224,120),(184,208,100),(168,196,92),(152,200,76),(128,176,68),(104,144,56),(104,152,56),(88,128,48),(72,104,48),(56,88,48),(48,72,40),(123,106,82),(106,90,65),(74,57,32)],float)
def golden(t,mask,X=11):                               # the valley's own grass: the same shapes in the second green
    wt=set(WT.values());P3={}
    def split(v):                                      # a bank tile without its green: earth line and water apart
        if v in P3:return P3[v]
        z_=(POOL.TP if (v&1023)<512 else POOL.T)[(v&1023)%512].copy();f=v>>10&3;z_=z_[:,::-1] if f&1 else z_;z_=z_[::-1] if f&2 else z_;P3[v]=z_;return z_
    def raw(z_,p):
        if not z_.any():return 0
        z_=z_.astype(np.uint8)
        for f,w_ in((0,z_),(1024,z_[:,::-1]),(2048,z_[::-1]),(3072,z_[::-1,::-1])):
            if w_.tobytes() in POOL.seen:return POOL.seen[w_.tobytes()]|f|p<<12
        i=POOL.free.pop(0);POOL.store(i,z_);POOL.seen[z_.tobytes()]=i;return i|p<<12
    for y,x in np.argwhere(mask):
        v=int(t.d[y,x]);i=v&1023;e=ENT(i);a=ATT(i)
        if i in wt and i!=97 and X==11 and getattr(t,'bank3',True):
            w2,l3,ln=[0]*4,[0]*4,[0]*4
            for q in range(4):
                b,m_=e[q],e[4+q]
                if b>>12==7:ln[q]=LAWN[q]
                if m_ and m_>>12==3:
                    z3=split(m_);l3[q]=raw(np.where(z3==15,0,z3),3);zw=split(b);ln[q]=LAWN[q] if (z3==15).any() else 0
                    if ln[q]:w2[q]=raw(np.where((z3==15),0,zw),b>>12)
                    else:w2[q]=b
                elif b>>12!=7:w2[q]=b
            e=[k_ if k_ else w2[n_] for n_,k_ in enumerate(ln)]+[w2[n_] if ln[n_] else 0 for n_ in range(4)]+l3
        if any(int(k)&1023 and int(k)>>12==7 for k in e):e=[(k&0xFFF)|X<<12 if int(k)&1023 and int(k)>>12==7 else k for k in e]
        else:
            if i not in wt or i==97:continue
        t.d[y,x]=block([int(k) for k in e],a)|(v&~1023)
def flowers():                                         # the little flowers as art of their own
    lawn=pic_(0)
    for k,i in(('fl3',3),('fl4',4),('fl5',5),('fl6',6)):q=pic_(i);ART[k]=(q,(np.abs(q.astype(int)-lawn).sum(2)>0))
