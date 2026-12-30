from paint import *
import collections
import paint as pt
B=Map('LAYOUT_OLDALE_TOWN');BW,BH=B.w,B.h
def lay(m,i):                                          # three pictures of one block
    t=m.P if i<512 else m.S;o=np.zeros((3,16,16,4),int)
    for q,v in enumerate(t.meta[i%512*12:i%512*12+12]):
        v=int(v);ti=v&1023;pn=v>>12;T_=(m.P if ti<512 else m.S).tiles
        if not ti or ti%512>=len(T_):continue
        c=T_[ti%512];c=c[:,::-1] if v&1024 else c;c=c[::-1] if v&2048 else c;pl=np.array((m.P if pn<6 else m.S).pals[pn]);y,x=q%4//2*8,q%2*8;r=o[q//4,y:y+8,x:x+8];r[c>0,:3]=pl[c[c>0]];r[c>0,3]=255
    return o
def flat(o):
    f=o[0].copy()
    for k in(1,2):a=o[k][...,3]>0;f[a]=o[k][a]
    return f
_m=Map('LAYOUT_ROUTE102');_m.P=P;_m.S=S;P.meta=PM.ravel()
EV={}
for i in range(512):
    if any(ENT(i)) :
        o=lay(_m,i);EV.setdefault((flat(o)[...,:3].tobytes(),(o[2]).tobytes()),i)
def build(tr_extra=True):
    p=Paint(BW,BH);cus={};ids=B.d.astype(int)&1023;col=B.d.astype(int)>>10&3
    path=np.zeros((BH,BW),bool)
    fl={i:lay(B,i) for i in np.unique(ids)}
    def sand(i):f=flat(fl[i])[...,:3];return ((f[...,0]>f[...,1]+10)&(f[...,0]>200)&(f[...,2]>110)&(f[...,2]<170)).mean()
    PI={8,9,10,12,13,16,17,18,20,21,24,25,26}
    for y in range(BH):
        for x in range(BW):
            i=int(ids[y,x]);o=fl[i];k=(flat(o)[...,:3].tobytes(),o[2].tobytes());e=EV.get(k)
            if e is not None:
                p.put(x,y,e,int(col[y,x]))
                if e in PI:path[y,x]=1
            elif sand(i)>.3 and col[y,x]==0:path[y,x]=1;print('odd path',x,y,i,round(sand(i),2))
            else:cus[x,y]=i;p.col[y,x]=col[y,x]
    return p,cus,path,fl

N=7                                                    # new forest rows in front of the north entrance
def full():
    p0,cus,path,fl=build();H=BH+N;p=Paint(BW,H);z=np.zeros((H,BW),bool)
    p.g[N:]=p0.g;p.col[N:]=p0.col;cus={(x,y+N):i for (x,y),i in cus.items()}
    lamps=[c for c in cus if c[0] in(21,27) and c[1]<11]
    up=[(cus.pop(c),c) for c in sorted(lamps,key=lambda c:(c[0],c[1]))]
    for i,(x,y) in up:p.put(x,y,0,0)
    for k,(i,c) in enumerate(up[:3]):cus[22,16+k]=i;p.col[16+k,22]=1 if k else 0
    m=np.zeros((H+2,BW),bool);m[N:N+BH]=path;m[0:N,23:26]=1;m[17+N,22:27]=0;m[33+N:36+N]=0;m[36+N:,22:25]=1
    v=m[:H].copy()
    for x0,y in((10,8),(10,20),(10,28),(32,10),(30,21),(36,19),(10,11)):v[y+N,x0:x0+3]=1
    v[35+N,22:25]=1;v[32+N+1,22:25]=1
    for y,x in np.argwhere(m[:H]):p.put(x,y,path_id(v,x,y),0);cus.pop((x,y),None)
    # kiosk stands on lawn
    p.put(24,17+N,0,0)
    for x in(22,26):p.put(x,17+N,0,0)
    for y in range(36+N,H):
        for x in range(BW):
            if not m[y,x]:p.put(x,y,0,0)
    for y in(34,35):
        for x in range(BW):
            if not 21<=x<=25:p.put(x,y+N,0,0)
    L=[(x,1) for x in list(range(-1,16,2))+list(range(31,50,2))]+[(x,3) for x in list(range(0,17,2))+list(range(32,50,2))]+[(x,5) for x in list(range(-1,14,2))+list(range(31,50,2))]
    L+=[(x,35+N) for x in list(range(0,19,2))+list(range(28,50,2))]+[(x,37+N) for x in list(range(-1,18,2))+list(range(27,50,2))]+[(x,39+N) for x in list(range(0,19,2))+list(range(28,50,2))]+[(x,41+N) for x in list(range(-1,18,2))+list(range(27,50,2))]
    p.tree(*L,(18,5),(27,3));
    for x,y,i in((20,2,4),(28,6,6),(21,4,5),(29,1,3),(20,37+N,6),(26,39+N,4)):p.put(x,y,i,0)
    for x,y in((21,6),(26,5),(29,5),(19,2),(20,40+N),(26,36+N)):p.put(x,y,2,1)
    z[:]=1
    return p,cus,fl,z,H
def fixplanter(im):                                    # the flower box lost its upper right corner
    return im
def convert():
    p,cus,fl,z,H=full();p.bake(z,primrows=list(range(0,8))+list(range(H-8,H)))
    # exact tiles that already exist under the shared palettes
    sh=sorted({int(v)&1023 for i in range(512) for v in PM[i] if (int(v)&1023)>=512});allt=[t for t in range(1,512) if P.tiles[t].any()]+sh
    fixed=[0,1,2,3,4,5,7,8,11];pal={k:np.array((P if k<6 else S).pals[k]) for k in fixed};D={}
    def rkey(px):return px.astype(np.uint8).tobytes()
    for t in allt:
        c=(P.tiles if t<512 else S.tiles)[t%512]
        for k in fixed:
            q=np.zeros((8,8,4),int);q[c>0,:3]=pal[k][c[c>0]];q[c>0,3]=255
            for f,h in((0,q),(1024,q[:,::-1]),(2048,q[::-1]),(3072,q[::-1,::-1])):D.setdefault(rkey(h),t|f|k<<12)
    # custom blocks to tiles
    B_={};T=[];TI={};F_=[lambda t:t,lambda t:t[:,::-1],lambda t:t[::-1],lambda t:t[::-1,::-1]]
    box={}
    for i in sorted(set(cus.values())):
        o=fl[i].copy();e=[]
        if i in PLANT:o=PLANT[i](o)
        for l in range(3):
            for q in range(4):
                t=o[l][q//2*8:q//2*8+8,q%2*8:q%2*8+8]
                if not t[...,3].any():e.append(0);continue
                k=D.get(rkey(t))
                if k is not None:e.append(k);continue
                ks=[rkey(h(t)) for h in F_];b=min(ks);f=ks.index(b)
                if b not in TI:TI[b]=len(T);T.append(F_[f](t).copy())
                e.append(('n',TI[b],f))
        B_[i]=e
    T=np.array(T);n=len(T);print('custom blocks',len(B_),'new tiles',n)
    # four free palettes
    C5=(T[...,:3]//8);cols=[np.unique(C5[i][T[i][...,3]>0],axis=0,return_counts=True) for i in range(n)];W3=np.array([2,4,1.5]);free=[6,9,10,12];PP={k:pal[k][1:]//8 for k in fixed}
    def cost(P_,i):d=(((cols[i][0][:,None]-P_[None])**2)*W3).sum(2).min(1);return (d*cols[i][1]).sum()
    def fit(ids):
        u=collections.Counter()
        for i in ids:
            for c,w in zip(map(tuple,cols[i][0]),cols[i][1]):u[c]+=w
        c=np.array(list(u));w=np.array([u[tuple(q)] for q in c],float);sel=[];cur=np.full(len(c),900.)
        for _ in range(min(15,len(c))):
            d=(((c[:,None]-c[None])**2)*W3).sum(2);g=(w[:,None]*np.maximum(cur[:,None]-d,0)).sum(0);b=int(g.argmax());sel.append(b);cur=np.minimum(cur,d[:,b])
        return c[sel]
    best=None;fc=np.array([[cost(PP[k],i) for k in fixed] for i in range(n)])
    for sd in range(40):
        r=np.random.RandomState(sd);hard=[i for i in range(n) if fc[i].min()>8];G=[fit([hard[q]]) for q in r.choice(len(hard),4,False)]
        for it in range(12):
            gc=np.array([[cost(g,i) for g in G] for i in range(n)]);al=np.concatenate([fc,gc],1);a=al.argmin(1)
            for j in range(4):
                m=[i for i in range(n) if a[i]==len(fixed)+j]
                if m:G[j]=fit(m)
        t=al.min(1).sum()
        if best is None or t<best[0]:best=(t,a.copy(),[g.copy() for g in G],al.min(1).max())
    print('colour cost',round(best[0]),'worst tile',round(best[3]));_,a,G,_w=best
    newpal={k:pal[k]//8 for k in fixed}
    for j,k in enumerate(free):q=np.zeros((16,3),int);q[1:1+len(G[j])]=G[j];newpal[k]=q
    names=fixed+free;tl=np.zeros((512,8,8),np.uint8)
    for t in sh:tl[t-512]=S.tiles[t-512]
    slots=[i for i in range(1,512) if i+512 not in sh];ent={}
    for i in range(n):
        k=names[a[i]];d=(((C5[i][:,:,None]-newpal[k][None,None,1:])**2)*W3).sum(-1);d[...,[j for j in range(15) if k in free and j>=len(G[free.index(k)])]]=1e9;q=d.argmin(-1)+1;q[T[i][...,3]==0]=0;s_=slots.pop(0);tl[s_]=q;ent[i]=(s_+512)|k<<12
    BM=np.zeros((512,12),int);BA=np.zeros(512,int);bid={}
    for j,(i,e) in enumerate(B_.items()):
        BM[j+1]=[v if isinstance(v,int) else ent[v[1]]|v[2]<<10 for v in e];BA[j+1]=int((B.P if i<512 else B.S).attr[i%512]);bid[i]=513+j
    # blocks of the painter that live in the town bank have to come along
    ex={}
    for y in range(H):
        for x in range(BW):
            v=int(p.d[y,x])&1023
            if v>=512 and (x,y) not in cus:raise SystemExit(('town block in Bellin',x,y,v))
    for (x,y),i in cus.items():p.d[y,x]=bid[i]|int(p.col[y,x])<<10|3<<12
    return p,tl,newpal,BM,BA,bid,H
def _pl(o):
    d=(0x52,0x42,0x29);w=(0x9c,0x84,0x4a);o=o.copy()
    for y in range(11,16):
        for x in range(8,14):o[0][y,x,:3]=d if y==11 or x>=12 or (y>12 and x<11) else w
    return o
PLANT={727:_pl}
if __name__=='__main__':
    p,tl,newpal,BM,BA,bid,H=convert()
    s2=TS('gTileset_EvermereTown');s2.tiles=tl;s2.pals=[[tuple(int(v)*8 for v in c) for c in newpal[k]] if k in newpal else [(0,0,0)]*16 for k in range(16)];s2.meta=BM.ravel()
    P.meta=PM.ravel();m=Map('LAYOUT_ROUTE102');m.P=P;m.S=s2;i=m.render(p.d);i.resize((i.width*2,i.height*2),0).save('/tmp/fr/bn.png');print({k:bid.get(k) for k in(545,577,609)})
