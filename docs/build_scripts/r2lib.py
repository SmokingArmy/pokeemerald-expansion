import sys;sys.path.insert(0,'/home/claude/w')
from mapr import *
import collections,random,math
random.seed(5)
W,H=70,40
T=Map('LAYOUT_LITTLEROOT_TOWN');RT=Map('LAYOUT_ROUTE101')
cnt=collections.Counter(np.concatenate([T.d.ravel(),RT.d.ravel()]).tolist())
best={}
for v,c in cnt.items():
    i=v&1023
    if i not in best or cnt[best[i]]<c:best[i]=v
IM={i:T.metat(i).astype(np.int16) for i in range(1024)}
key=collections.defaultdict(list)
for i in range(1024):
    if len(np.unique(IM[i].reshape(-1,3),axis=0))>1:key[IM[i].tobytes()].append(i)
G=IM[0]
WT=dict(gggg=0,WWWW=97,gggW=88,ggWg=90,Wggg=106,gWgg=104,ggWW=89,WWgg=105,gWgW=96,WgWg=98,WgWW=93,gWWW=92,WWWg=101,WWgW=100)
PT=dict(gggg=0,PPPP=17,gggP=8,ggPg=10,gPgg=24,Pggg=26,ggPP=9,PPgg=25,gPgP=16,PgPg=18,gPPP=12,PgPP=13,PPgP=20,PPPg=21)
base=np.zeros((H,W),int)
def verts(f): return np.array([[bool(f(x,y)) for x in range(W+1)] for y in range(H+1)])
def fix(v,val=True):  # remove diagonal saddles
    for _ in range(6):
        ch=False
        for y in range(H):
            for x in range(W):
                a,b,c,d=v[y,x],v[y,x+1],v[y+1,x],v[y+1,x+1]
                if a==d and b==c and a!=b: v[y,x]=v[y,x+1]=v[y+1,x]=v[y+1,x+1]=True;ch=True
        if not ch:break
    return v
def lay(v,tab,ch):
    v=fix(v)
    for y in range(H):
        for x in range(W):
            k=''.join(ch if q else 'g' for q in(v[y,x],v[y,x+1],v[y+1,x],v[y+1,x+1]))
            if k!='gggg':
                if base[y,x] and (x,y) in keep: continue
                assert base[y,x]==0,(x,y,base[y,x],'overlap');base[y,x]=tab[k]
def rects(R): return lambda x,y:any(a<=x<=c and b<=y<=d for a,b,c,d in R)
