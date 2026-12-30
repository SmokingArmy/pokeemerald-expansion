from route import *
import json
def town():
    W,H=60,52;t=new(W,H);t.taken=set();U=6;T_=lambda x0,y0,x1,y1:(lambda x,y:x0<=x<=x1 and y0<=y<=y1)
    # corner maps: sand streets, sea to the south and east, a headland for the lighthouse, a beach in the west
    R=[(12,-6,15,12),(5,12,47,15),(12,15,15,27),(5,26,48,29),(20,15,29,26),(33,8,42,12) if 0 else (36,10,39,12),(43,15,46,26),(46,24,51,26)]
    head=lambda x,y:((x-48.5)/5.2)**2+((y-36.5)/5.4)**2<1 or (45<=x<=49 and 28<=y<=33)
    beach=lambda x,y:(x>=4 or y>35) and x<=9-max(0,y-33)*.9 and 28<=y<=39
    def seaf(x,y):
        if head(x,y) or beach(x,y):return False
        return y>=31+(.6*np.sin(x*.8)>0.5) if x<44 else (y>=31 or (x>=51 and y>=24-0)) if x<54.5 else y>=20
    seaf_=lambda x,y:(not head(x,y)) and (not beach(x,y)) and not(x<5 and y<38) and (y>=31 or (x>=51.5-max(0,(y-18))*.0 and y>=22))
    sea=smooth(verts(W,H,lambda x,y:seaf_(x,y-U)));sd=smooth(verts(W,H,lambda x,Y:(lambda y:any(a<=x<=c and b<=y<=d for a,b,c,d in R) or beach(x,y) or (45<=x<=48 and 28<=y<=36))(Y-U))|nd.binary_dilation(sea,np.ones((3,3))))
    t.terrain(sd,sea);t.sea=sea
    # quay and piers
    plank(t,12,35,42,37,end=True)
    plank(t,16,37,18,46);plank(t,33,37,35,44)
    for x in(16,17,18):t.plank[x,37]='mc'
    for x in(33,34,35):t.plank[x,37]='mc'
    # buildings: name, cell of the top left corner, pixels into it, rows you can walk behind, door
    t.add('pc',17,12,dx=1,dy=8,door=(2,4),over=1);t.add('mart',24,12,dx=7,dy=0,door=(1,4),over=1)
    t.add('gym',33,9,dx=0,dy=4,door=(4,7),over=2)
    t.add('straw',4,12,dx=1,dy=13,door=(2,5),over=2);t.add('bluec',46,12,dx=8,dy=14,door=(1,5),over=2)
    t.add('pink',6,25,dx=0,dy=15,door=(1,5),over=2);t.add('teal',47,24,dx=0,dy=8,door=(1,5),over=2)
    t.add('harborA',30,25,dx=0,dy=10,door=(3,6),over=1) if 0 else None
    t.add('harborA',33,25,dx=0,dy=10,door=(3,6),over=1)
    t.add('fount',22,23,dx=0,dy=0,over=0)
    t.add('stY',17,22,dy=0,over=1);t.add('stB',17,26,dy=0,over=1);t.add('stO',30,22,dy=0,over=1) if 0 else None
    t.add('shop',44,23,dx=3,dy=0,door=None,over=1) if 0 else None
    t.add('light',46,34,dx=0,dy=2,door=(5,8),over=2)
    t.add('crane',36,37,dx=8,dy=0,over=2);t.add('crates',38,34,dx=0,dy=0,over=0) if 0 else None
    t.add('boatR',12,42,dy=0,over=1);t.add('boatR',19,39,dy=0,over=1);t.add('boatB',29,40,dy=0,over=1);t.add('boatB',12,42,dy=0,over=1) if 0 else None
    t.add('crates',22,32,dx=2,dy=3,over=1);t.add('truck',30,30,dx=0,dy=0,over=1) if 0 else None
    for x,y in((4,29),(5,33),(1,34),(43,38) if 0 else (46,36),(11,31) if 0 else (8,27),(41,29) if 0 else (42,24)):t.add('palm',x,y+U,dx=6,dy=9,over=3)
    t.shut|={(x,y) for x in range(53,60) for y in range(18,30)}|{(x,y) for x in range(3) for y in range(38,46)}
    t.add('umbB',7,37,over=1);t.add('umbR',2,43,over=1) if 0 else None
    bx=[(17,6,22,12),(24,6,28,11),(33,3,42,11),(4,6,9,12),(46,6,50,12),(6,19,9,25),(47,18,50,24),(33,19,41,26),(46,28,53,38)]
    for a,b,c,d in bx:
        for y in range(b+U,d+1+U):
            for x in range(a,c+1):t.taken.add((x,y))
    SL=lambda *l:slim(t,*[(x,y+U) for x,y in l]);ON=lambda i,*l:one(t,i,*[(x,y+U) for x,y in l])
    SL((10,8),(30,8),(23,8),(43,9),(4,18),(31,23),(4,23),(4,20))
    ON(3,(10,11),(16,9),(29,11),(17,24),(30,18));ON(4,(16,10),(30,11),(18,24),(31,17),(42,18));ON(5,(3,13),(4,14),(16,25),(9,17));ON(6,(3,15),(30,24),(16,24),(8,18),(41,17));ON(2,(16,5),(30,6),(3,11),(18,14) if 0 else (3,25))
    ON(51,(16,13) if 0 else (11,11),(32,12) if 0 else (31,11));ON(94,(24,38),(9,42),(30,42),(41,40),(52,44),(22,42))
    for x,y in((26,41),(5,42),(40,43)):
        for k,i in enumerate((112,113,120,121)):t.put(x+k%2,y+U+k//2,i,1)
    for q in((18,9),(27,9),(43,9),(47,10),(6,23),(34,22),(39,22),(48,22),(7,9)):t.tree(q)
    t.lamps=[]
    for x,y in((10,11),(31,14),(44,13),(10,23),(31,25)):
        z=[(x,y+k) for k in range(3)];ok=all(t.g[b,a]==0 and (a,b) not in t.taken and (b,a) not in t.special for a,b in z);print('lamp',x,y,ok,[(int(t.g[b,a]),(a,b) in t.taken) for a,b in z])
        if ok:
            for k,i in enumerate((607,615,623)):t.put(x,y+k,i,int(k==2))
            t.taken|=set(z);t.lamps.append((x,y))
    forest(t,lambda x,y:x<3 and y<41 or y<8 or (x>51 and y<26),lambda x,y:10<=x<=17 and y<12,phase=1)
    return t,sd,sea

UP=6                                                   # rows of wood between the route and the first houses
def shift():                                           # everything in the plan moves down together
    import inspect
    src=inspect.getsource(town)
KEEP=[0,2,3,4,5,6,8,9,10,12,13,16,17,18,20,21,24,25,26,51,56,57,94,112,113,120,121,97,319]
def halve(k):a,m=ART[k];w=m.shape[1];a=a.copy();m=m.copy();a[:,w-w//2:]=a[:,:w//2][:,::-1];m[:,w-w//2:]=m[:,:w//2][:,::-1];ART[k]=(a,m)
a,m=ART['light'];ART['light']=(a[:,:64] if 0 else a,m)
a,m=ART['crates'];m=m.copy();m[:27,:27]=0;m[:,:15]=0;m[48:,:44]=0;m[40:,:28]=0;ART['crates']=(a[3:60,15:66],m[3:60,15:66])
for k in('fount','pc','gym','harborA','stY','stB'):halve(k)
a,m=ART['stB'];a=a.copy();q=m&(a[...,2].astype(int)>a[...,0].astype(int)+60);a[q]=CL('3888e0');ART['stB']=(a,m)
GLASS=CL('488cb8')                                      # window glass of the harbor office gets a colour of its own, so it can light up
a,m=ART['harborA'];a=a.copy()
for x0,x1,y0,y1 in((29,54,63,73),(75,100,63,73),(12,40,87,98),(89,117,87,98)):
    r=a[y0:y1,x0:x1].astype(int);d=np.abs(r-np.array([72,128,184])).sum(2);r[d<60]=GLASS;a[y0:y1,x0:x1]=r
ART['harborA']=(a,m)
if __name__=='__main__':
    ro=['palm','umbR','umbB','boatB'];tn=['pc','mart','gym','straw','bluec','pink','teal','harborA','fount','stY','stB','light','crane','boatR','crates']
    Q=lambda L:[q for k in L for q in quads(*padded(k))]
    shr=[q for a in SHORE.values() for q in quads(a,np.ones((16,16),bool))]+[q for a in PLK.values() for q in quads(*a)]
    orig={k:v.copy() for k,v in POOL.pals.items()};K6=(10,12,1,3,4);sp=shorepal();POOL.pals[6]=np.concatenate([sp,np.zeros((16-len(sp),3))])
    [POOL.pals.pop(k) for k in(1,3,4)]
    ow=np.concatenate([ART[k][0][ART[k][1]] for k in('palm','umbR','umbB')]).astype(float);u,c=np.unique(ow,axis=0,return_counts=True);np.random.seed(1);cc=kmeans2(np.repeat(u,np.minimum(c,40),0),15,minit='++',seed=3,iter=60)[0];POOL.pals[9]=np.r_[[[0,0,0]],np.round(cc/8).clip(0,31)*8];print('palm colours',len(u))
    GR={1:['harborA','pc','pink'],3:['light','teal','bluec'],4:['gym','mart'],12:['straw','stY','stB','fount','crates'],10:['boatB','boatR','crane','+PLK']}
    for g,ks in GR.items():
        zz=[]
        for k in ks:
            c=np.concatenate([a[m] for a,m in(PLK.values() if k=='+PLK' else [ART[k]])]).astype(float);u,n=np.unique(c,axis=0,return_counts=True);n=np.ceil(np.sqrt(n/n.sum()*4000)).astype(int);zz.append(np.repeat(u,n,0));POOL.lock[k]=[g]
        X=np.concatenate(zz)*np.array([1.18,1.41,1.18]);bst=None
        for sd in range(12):
            np.random.seed(sd);c,l=kmeans2(X,15,minit='++',seed=sd,iter=80);e=((X-c[l])**2).sum(1).mean()
            if bst is None or e<bst[0]:bst=(e,c)
        c=bst[1]/np.array([1.18,1.41,1.18]);POOL.pals[g]=np.r_[[[0,0,0]],np.round(c/8).clip(0,31)*8];
        if g==1:p=POOL.pals[1];k=min(range(1,16),key=lambda i:p[i].sum());p[[k,15]]=p[[15,k]];q=int(np.abs(p[1:]-np.array([40,48,56])).sum(1).argmin())+1;p[q]=GLASS;json.dump(q,open('glass.json','w'))
        print('palette',g,ks,round(bst[0]**.5,1))
    for k in('palm','umbR','umbB'):POOL.lock[k]=[9]
    new_={k:POOL.pals[k] for k in(1,3,4)}
    # what stands on the route may only use the four shared palettes
    POOL.pals.update({k:orig[k] for k in(1,3,4)});r,_,_=route();r.prim=range(0,8);r.finish();show(r,'/tmp/fr/r.png');print('route err',(POOL.err/POOL.n)**.5,'tiles left',len(POOL.free),'metas',len(pt.FS));RD=r.d.copy();e0,n0=POOL.err,POOL.n
    fp=townmode(r,KEEP);print('palettes free for the town',fp);POOL.pals.update(new_);POOL.tol=float(os.environ.get('TOL','5'))
    t,sd,sea=town();t.finish();print('OVER',getattr(POOL,'over',0),'mixed',t.warn,'tiles',len(POOL.free),'folded',POOL.fold,'metas',len(pt.FS),len(pt.FP),'err',((POOL.err-e0)/(POOL.n-n0))**.5);show(t,'/tmp/fr/t.png')
