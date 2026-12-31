"""Dragon Gym: decks in a dark tower. The old dragon lies between them, and you walk over its back.
Every drum calls it to one of three beds. 32x32 squares."""
import random,sys,json,time
from collections import deque
W,H=13,19;K=4
def ring(P):
    d={}
    for i,(a,b,c,e) in enumerate(P):
        for x in range(a,c+1):
            for y in range(b,e+1):d[x,y]=i
    return d
N4=((0,-1),(1,0),(0,1),(-1,0))
def walk(q,cell,n):                                        # a dragon that does not cross itself
    for _ in range(60):
        x,y=q.randint(1,W-2),q.randint(3,H-4)
        if (x,y) in cell:continue
        p=[(x,y)];d=q.randrange(4)
        while len(p)<n:
            o=[k for k in range(4) if k!=(d+2)%4];r=q.random();o=[d]+[k for k in o if k!=d] if r<.62 else q.sample(o,3)
            for k in o:
                a=(p[-1][0]+N4[k][0],p[-1][1]+N4[k][1])
                if a in cell or a in p or not(1<=a[0]<=W-2 and 3<=a[1]<=H-3):continue
                if sum((a[0]+u,a[1]+v) in p for u,v in N4)>1:continue      # not beside itself: you could step across
                p.append(a);d=k;break
            else:break
        if len(p)==n:return p
def joins(p,cell):return {cell[x+u,y+v] for x,y in p[1:-1] for u,v in N4 if (x+u,y+v) in cell}
def solve(P,D,J,s0):
    L=len(P)-1;s=(0,s0);S={s:0};PR={};q=deque([s]);E={}
    while q:
        a=q.popleft();i,k=a;r=[(i,c) for c in D[i] if c!=k]
        if i in J[k]:r+=[(j,k) for j in J[k] if j!=i]
        E[a]=r
        for b in r:
            if b not in S:S[b]=S[a]+1;PR[b]=a;q.append(b)
    e=[a for a in S if a[0]==L]
    if not e:return None
    b=min(e,key=S.get);path=[b]
    while path[-1] in PR:path.append(PR[path[-1]])
    path.reverse();R={}
    for a in E:
        for c in E[a]:R.setdefault(c,[]).append(a)
    q=deque(e);T=set(e)
    while q:
        for a in R.get(q.popleft(),[]):
            if a not in T:T.add(a);q.append(a)
    if len(T)<len(S):return None
    return S,path
def gen(q):
    P=[(5,16,7,17)]
    for y in(12,8,5):
        for x in q.sample((1,5,9),q.choice((2,2,3))):
            a=max(1,min(W-4,x+q.randint(-1,1)));b=y+q.randint(-1,0);P.append((a,b,a+q.choice((1,2)),b+1))
    P.append((4,1,8,2))
    for i,a in enumerate(P):
        for b in P[:i]:
            if max(a[0],b[0])-min(a[2],b[2])<2 and max(a[1],b[1])-min(a[3],b[3])<2:return None
    cell=ring(P);bank=[]
    for _ in range(260):
        w=walk(q,cell,q.choice((11,12,13,14)))
        if w:
            j=joins(w,cell)
            if len(j)==2 or len(j)==3 and q.random()<.4:bank.append((w,j))
    return (P,bank) if len(bank)>20 else None
def score(P,t,D,s0):
    B=[w for w,_ in t];J=[j for _,j in t];r=solve(P,D,J,s0)
    if not r:return -1,None
    S,path=r;use=len({a[0] for a in S});drums=sum(a[0]==b[0] for a,b in zip(path,path[1:]));vis=len({a[0] for a in path});hops=len(path)-1-drums
    turns=sum(sum((b[0]-a[0],b[1]-a[1])!=(c[0]-b[0],c[1]-b[1]) for a,b,c in zip(p,p[1:],p[2:])) for p in B)
    spread=sum(max(x for x,y in p)-min(x for x,y in p)+max(y for x,y in p)-min(y for x,y in p) for p in B)
    return min(drums,7)*2+vis*2.2+min(hops,8)*.8-(len(P)-use)*1.5+spread*.08-abs(turns-13)*.2-(0 in J[s0])*1.0,path
if __name__=='__main__':
    q=random.Random(int(sys.argv[1]));t0=time.time();best=None
    while time.time()-t0<108:
        g=gen(q)
        if not g:continue
        P,bank=g;cur=None
        for k in range(5000):
            if cur is None or q.random()<.02 and cur[0]<0:
                t=q.sample(bank,K);D=[[q.randrange(K)] if i<len(P)-1 else [] for i in range(len(P))];s0=q.randrange(K);cur=(-2,t,D,s0)
            _,t,D,s0=cur;t=list(t);D=[list(d) for d in D]
            for _ in range(q.choice((1,1,2,3))):
                r=q.random()
                if r<.4:t[q.randrange(K)]=q.choice(bank)
                elif r<.85:
                    i=q.randrange(len(P)-1);D[i]=sorted(q.sample(range(K),1 if q.random()<.7 else 2))
                else:s0=q.randrange(K)
            if sum(len(d)>1 for d in D)>3:continue
            sc,path=score(P,t,D,s0)
            if sc>=cur[0]:cur=(sc,t,D,s0)
            if path and (best is None or sc>best[0]):best=(sc,(P,[w for w,_ in t],None,D,s0),path);print(round(sc,1),len(path)-1,sum(a[0]==b[0] for a,b in zip(path,path[1:])),len({a[0] for a in path}),len(P),flush=True)
    sc,(P,B,J,D,s0),path=best;json.dump(dict(sc=sc,P=P,B=B,D=D,s0=s0,path=path),open('level%s.json'%sys.argv[1],'w'))
    for k,p in enumerate(B):
        g=[['.']*W for _ in range(H)]
        for i,(a,b,c,e) in enumerate(P):
            for x in range(a,c+1):
                for y in range(b,e+1):g[y][x]=chr(65+i)
        for i,(x,y) in enumerate(p):g[y][x]='@' if i==len(p)-1 else '-' if i==0 else 'o'
        print(k,'\n'+'\n'.join(''.join(r) for r in g))
    print(D,s0,path)
