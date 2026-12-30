"""Pictures -> three layers of tiles over a sky that moves"""
import sys,os,json,re;sys.path[:0]=['/home/claude/w/sky','/home/claude/w/tunnel']
exec(open('/home/claude/w/sky/isl.py').read())
import picmap
from picmap import EN,merge
SW,SH_=128,64
def sky():
    """a sea of clouds, 128x64, goes on for ever; four quiet blues and white"""
    PS=[C(c) for c in('5090d0','68a8e0','88c0f0','b0d8f8','d8f0f8','f8f8f8')];z=np.zeros((SH_,SW),int);q=np.random.RandomState(12);yy,xx=np.mgrid[0:SH_,0:SW]
    L=[]
    for k in range(9):
        cx,cy=q.randint(0,SW),(k*23+q.randint(0,9))%SH_;n=q.randint(4,8);w=q.randint(16,30)
        for i in range(n):u=(i/(n-1)-.5)*2;L.append((cy,cx+u*w,cy-6*(1-u*u)*q.rand(),5+6*(1-abs(u))*(.6+.4*q.rand())))
    for lev,(dy,gr) in enumerate(((4,2.5),(2,0),(-1,-2),(-3,-4))):
        m=np.zeros((SH_,SW),bool)
        for _,cx,cy,r in L:
            r=r+gr
            if r<=1:continue
            dx=(xx-cx+SW/2)%SW-SW/2;ddy=(yy-cy-dy+SH_/2)%SH_-SH_/2;m|=(dx**2+(ddy*1.35)**2)<r*r
        z[m]=lev+1
    return PS,z
def fallframes(n=8):
    o=[];q=np.random.RandomState(4);col=nd.gaussian_filter1d(q.rand(32),1.2,mode='wrap');col=(col-col.min())/(col.max()-col.min());ph=(q.rand(32)*32).astype(int)
    for f in range(n):
        a=np.zeros((32,32,3),np.uint8)
        for x in range(32):
            for y in range(32):
                t=(y-f*4+ph[x//2*2])%32;v=col[x]*2.2+(1.3 if t<7 else .5 if t<13 else 0)
                a[y,x]=[C(c) for c in('3890d8','58b0e8','90d0f8','c8ecf8','f8f8f8')][min(4,int(v))]
        a[:,[0,31]]=C('3080c8');o.append(a)
    return o
def storm():
    """the wall of dark clouds: a pattern of 32x32 that fits itself"""
    a=np.zeros((32,32,3),np.uint8);yy,xx=np.mgrid[0:32,0:32];a[:]=C('403858')
    for cx,cy,r in((4,6,9),(20,3,8),(12,16,10),(28,18,9),(4,26,8),(20,28,9)):
        for k,(dr,h) in enumerate(((0,'302848'),(-1,'584c78'),(-3,'706490'),(-5,'8c80a8'))):
            dx=(xx-cx+1*(k>1)+16)%32-16;dy=(yy-cy+(k>1)*k+16)%32-16;a[dx*dx+dy*dy<(r+dr)**2]=C(h)
    return a
FX=globals().get('fx',0);PS,ZS=sky();ST=storm();sys.path.insert(0,'.')
FR=fallframes()
def encode(limit=22,budget=None):
    # the storm: cells around the middle island
    yy_,xx_=np.mgrid[0:H,0:W];cr=np.zeros((H,W),bool);lab,n=nd.label(P.land);mid=lab==lab[min(35*16,H*16-1),min(32*16,W*16-1)];cl=mid.reshape(H,16,W,16).any((1,3));mg=P.ga&(nd.binary_dilation(mid,iterations=2)|(np.abs(xx-32*16)<170)&(yy>21*16)&(yy<44*16))
    solidm=(nd.binary_dilation(mg.reshape(H,16,W,16).any((1,3)),iterations=1))
    band=nd.binary_dilation(solidm,np.ones((3,3)),iterations=2)&~solidm
    band=np.array([[band[y,x] for x in range(W)] for y in range(H)]);band&=~(P.ga.reshape(H,16,W,16).any((1,3))&~cl&(np.abs(xx_-32)>12))
    band&=False;stp=np.zeros((H*16,W*16),bool)
    for y in range(H):
        for x in range(W):
            if band[y,x]:
                cy,cx=y*16+8,x*16+8;stp[max(0,cy-13):cy+13,max(0,cx-13):cx+13]|=(np.hypot(*(np.mgrid[-13:13,-13:13]+.5))<12.6)[:min(H*16,cy+13)-max(0,cy-13),:min(W*16,cx+13)-max(0,cx-13)]
    TS_=np.tile(ST,(H//2+1,W//2+1,1))[:H*16,:W*16];ed_=stp&~nd.binary_erosion(stp,iterations=1);e2=stp&~nd.binary_erosion(stp,iterations=3)&~ed_;tt=TS_.copy();tt[ed_]=C('302848');tt[e2]=C('8c80a8')
    pics=[P.g]+[LAMPS[i][0] for i in range(len(LP))]+[P.o]+[LAMPS[i][2] for i in range(len(LP))]+[tt]+FR
    for q in pics[:-len(FR)-1]:q[~(P.ga|P.oa)&False]=0
    pics=merge([p.copy() for p in pics],limit);g=pics[0];n_=len(LP);LG=pics[1:1+n_];o=pics[1+n_];LO=pics[2+n_:2+2*n_];tt=pics[2+2*n_];fr=pics[3+2*n_:]
    CAP=int(os.environ.get('CAP','13'))
    def few(q,m):
        for y in range(0,H*16,8):
            for x in range(0,W*16,8):
                b=q[y:y+8,x:x+8];k=m[y:y+8,x:x+8]
                while k.any():
                    u,n=np.unique(b[k],axis=0,return_counts=True)
                    if len(u)<=CAP:break
                    i=int(n.argmin());d=((u.astype(int)-u[i])**2).sum(1);d[i]=1e9;b[(b==u[i]).all(-1)&k]=u[d.argmin()]
    few(g,P.ga);few(o,P.oa)
    for i in range(len(LP)):few(LG[i],LAMPS[i][1]);few(LO[i],LAMPS[i][3])
    key=lambda q,m:frozenset(tuple(int(v) for v in t) for t in q[m])
    tiles=[];S_=set()
    full=np.ones((8,8),bool)
    def cellparts(g,ga,o,oa,x,y,st=False):
        out=[]
        for i in range(4):
            r=(slice(y*16+i//2*8,y*16+i//2*8+8),slice(x*16+i%2*8,x*16+i%2*8+8));e=[None]*3
            if FALL[r].all():e[0]=('f',(r[0].start//8%4)*4+(r[1].start-FX)//8);
            elif ga[r].all():e[0]=('t',g[r],full)
            else:
                e[0]=('s',(r[0].start//8%(SH_//8))*(SW//8)+r[1].start//8%(SW//8))
                if ga[r].any():e[1]=('t',g[r],ga[r])
            if oa[r].any():e[2]=('t',o[r],oa[r])
            if st and stp[r].any():
                if e[1] is None and e[0][0]=='s':e[1]=('t',tt[r],stp[r])
                else:e[2]=('t',tt[r],stp[r])
            out.append(e)
        return out
    cells={}
    for y in range(H):
        for x in range(W):
            cells[0,x,y]=cellparts(P.g if 0 else g,P.ga,o,P.oa,x,y,True)
            if stp[y*16:y*16+16,x*16:x*16+16].any():cells['c',x,y]=cellparts(g,P.ga,o,P.oa,x,y,False)
    for i in range(len(LP)):
        a=LAMPS[i];d=((LG[i]!=g).any(2)&(a[1]|P.ga))|((LO[i]!=o).any(2)&(a[3]|P.oa))|(a[1]!=P.ga)|(a[3]!=P.oa);lx,ly=LP[i];z=np.zeros_like(d);z[int(ly*16)-56:int(ly*16)+8,int(lx*16)-16:int(lx*16)+16]=1;d&=z
        for y in range(H):
            for x in range(W):
                if d[y*16:y*16+16,x*16:x*16+16].any():cells['l%d'%i,x,y]=cellparts(LG[i],a[1],LO[i],a[3],x,y)
    for c in cells.values():
        for e in c:
            for q in e:
                if q and q[0]=='t':S_.add(key(q[1],q[2]))
    for r in range(4):
        for c_ in range(4):S_.add(key(np.concatenate([f[r*8:r*8+8,c_*8:c_*8+8] for f in fr]),np.ones((8*len(fr),8),bool)))
    NP=int(os.environ.get('NP','12'));W3_=np.array([1.18,1.41,1.18]);allt=[]
    for c in cells.values():
        for e in c:
            for q in e:
                if q and q[0]=='t':allt.append(q[1][q[2]])
    for r in range(4):
        for c_ in range(4):allt+=[np.concatenate([f[r*8:r*8+8,c_*8:c_*8+8].reshape(-1,3) for f in fr])]*4
    U,iv=np.unique(np.concatenate(allt),axis=0,return_inverse=True);iv=iv.ravel();HS=np.zeros((len(allt),len(U)));k0=0
    for i,t_ in enumerate(allt):HS[i]=np.bincount(iv[k0:k0+len(t_)],minlength=len(U));k0+=len(t_)
    HS=np.unique(HS,axis=0);CU=U.astype(float)*W3_;print('tile pictures',len(HS),'colours',len(U))
    from scipy.cluster.vq import kmeans2
    def fitp(w,sd):                                   # 15 colours out of those there are
        nz=np.nonzero(w>0)[0]
        if len(nz)<=15:return CU[nz]
        rs=np.repeat(CU[nz],np.maximum(1,np.ceil((w[nz]/w[nz].sum())**.6*300)).astype(int),0);np.random.seed(sd);c,_=kmeans2(rs,15,minit='++',seed=sd,iter=25);return CU[nz][((CU[nz][None]-c[:,None])**2).sum(2).argmin(1)]
    best=None
    for sd in range(int(os.environ.get('SEEDS','6'))):
        np.random.seed(sd);F_=np.sqrt(HS/HS.sum(1,keepdims=True));_,asg=kmeans2(F_,NP,minit='++',seed=sd,iter=30)
        for it in range(14):
            pp=[]
            for p in range(NP):
                w=HS[asg==p].sum(0) if (asg==p).any() else HS[np.random.randint(len(HS))];pp.append(fitp(w,sd*100+it))
            md=np.stack([((CU[:,None]-q[None])**2).sum(2).min(1) for q in pp],1);cost=HS@md;na=cost.argmin(1)
            if (na==asg).all():break
            asg=na
        e=cost.min(1).sum()/HS.sum()
        if best is None or e<best[0]:best=(e,pp)
    PALS=[[tuple(int(round(v)) for v in c/W3_) for c in {tuple(x) for x in q}] for q in best[1]];PALS=[sorted(set(p)) for p in PALS];print('mean error',best[0]**.5,[len(p) for p in PALS])
    PF=[np.array(p,float)*W3_ for p in PALS]
    def pickp(cols):d=[((cols[:,None]*W3_-q[None])**2).sum(2).min(1).sum() for q in PF];return int(np.argmin(d))
    TS=[np.zeros((8,8),np.uint8)]+[ZS[r*8:r*8+8,c_*8:c_*8+8].astype(np.uint8)+1 for r in range(SH_//8) for c_ in range(SW//8)];SKYP=len(PALS);FB=len(TS);FRZ=[[] for _ in fr];fp=[]
    enc=lambda q,m,p:np.where(m,((q.astype(float)[...,None,:]*W3_-PF[p])**2).sum(-1).argmin(-1)+1,0).astype(np.uint8)
    for r in range(4):
        for c_ in range(4):
            p=pickp(np.concatenate([f[r*8:r*8+8,c_*8:c_*8+8].reshape(-1,3) for f in fr]).astype(float));fp.append(p)
            for k,f in enumerate(fr):FRZ[k].append(enc(f[r*8:r*8+8,c_*8:c_*8+8],full,p))
    TS+=FRZ[0];seen={TS[0].tobytes():0};first=len(TS);byp={}
    pa=[np.array([(0,0,0)]+p+[(0,0,0)]*(15-len(p)),float) for p in PALS];merged=0;tol=encode.tol
    def tl(q,m):
        nonlocal merged
        p=pickp(q[m].astype(float));z=enc(q,m,p)
        for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
            if v.tobytes() in seen:return seen[v.tobytes()]|f|p<<12
        if tol and p in byp:
            for f,v in((0,z),(1024,z[:,::-1])):
                Zs=np.stack([t for t,_ in byp[p]]);ok=((Zs>0)==(v>0)).all((1,2));e=((pa[p][Zs]-pa[p][v])**2).sum(-1).mean((1,2))+1e9*~ok;i=int(e.argmin())
                if e[i]<tol**2:merged+=1;return byp[p][i][1]|f|p<<12
        WHO.append(CUR[0]);TS.append(z);seen[z.tobytes()]=len(TS)-1;byp.setdefault(p,[]).append((z,len(TS)-1));return len(TS)-1|p<<12
    PM=[[0]*12];A=[0];IX={(tuple([0]*12),0):0};out={}
    for (st,x,y),c in cells.items():
        CUR[0]=(st,x//8,y//8);e=[0]*12
        for i,q in enumerate(c):
            for l,v in enumerate(q):
                if v is None:continue
                e[l*4+i]=(1+v[1])|SKYP<<12 if v[0]=='s' else (FB+v[1])|fp[v[1]]<<12 if v[0]=='f' else tl(v[1],v[2])
        land=P.land[y*16+4:y*16+12,x*16+4:x*16+12].mean()>.5
        rockish=not land and P.ga[y*16:y*16+16,x*16:x*16+16].mean()>.18
        open_sky=not land and not rockish
        b=BEH(x,y,land,open_sky or rockish);k=(tuple(e),EN[b])
        if k not in IX:IX[k]=len(PM);PM.append(e);A.append(EN[b])
        wall=((MODE=='edge' and not OX<=x<W-OX) or (land and P.col[y,x]) or (P.col[y,x] and not open_sky) or (st==0 and band[y,x]));el=3 if land else 1
        out[st,x,y]=IX[k]|(1 if wall else 0)<<10|el<<12
    print('tiles',len(TS),'merged',merged,'blocks',len(PM));PALS.append([tuple(int(v) for v in c) for c in PS])
    return dict(TS=TS,PM=PM,A=A,PALS=PALS,out=out,FB=FB,FRZ=FRZ,W=W,H=H,band=band)
encode.tol=0;WHO=[];CUR=[0]
def BEH(x,y,land,sky):return 'MB_OCEAN_WATER' if sky else 'MB_NORMAL'
if __name__=='__main__':
    encode.tol=float(os.environ.get('TOL','0'));z=encode(float(os.environ.get('LIM','22')))
    import collections;print(collections.Counter(WHO).most_common(24))
    # look at it as the game will
    S=np.zeros((H*16,W*16,3),np.uint8);TS,PM,PL=z['TS'],z['PM'],z['PALS']
    for y in range(H):
        for x in range(W):
            m=PM[z['out'][0,x,y]&1023]
            for q,v in enumerate(m):
                if not v&1023:continue
                t=TS[v&1023];t=t[:,::-1] if v&1024 else t;t=t[::-1] if v&2048 else t;pl=np.array([(0,0,0)]+list(PL[v>>12])+[(0,0,0)]*15,np.uint8);yy0,xx0=y*16+q%4//2*8,x*16+q%2*8;b=S[yy0:yy0+8,xx0:xx0+8];b[t>0]=pl[t[t>0]]
    Image.fromarray(S).save('/tmp/fr/sk_%s.png'%MODE)

    if 'pickle' in sys.argv:
        import pickle
        G=np.array([[z['out'][0,x,y] for x in range(W)] for y in range(H)]);ST_={i:{(x,y):v for (s,x,y),v in z['out'].items() if s=='l%d'%i} for i in range(len(LP))}
        SK=[0]*32
        for y in range(H):
            for x in range(W):
                if not P.land[y*16:y*16+16,x*16:x*16+16].any() and not P.ga[y*16:y*16+16,x*16:x*16+16].any() and not P.oa[y*16:y*16+16,x*16:x*16+16].any():SK[y%4*8+x%8]=int(G[y,x])&1023
        assert all(SK),SK
        pickle.dump(dict(TS=z['TS'],PM=z['PM'],A=z['A'],PALS=z['PALS'],runs=[],FRZ=z['FRZ'],FB=z['FB'],W=W,H=H,g=G,BLACK=SK[0]|0x1400,SK=SK,lit=ST_,LP=LP),open('/home/claude/w/sky/%s.pkl'%MODE,'wb'))
        print(len(z['TS']));
        for y in range(H):print('%2d '%y+''.join('.' if (G[y,x]>>10&3)==0 and G[y,x]>>12==3 else '~' if (G[y,x]>>10&3)==0 else '#' if G[y,x]>>12==3 else '=' for x in range(W)))
