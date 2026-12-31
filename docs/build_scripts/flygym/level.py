"""Flying Gym: platforms in the sky. The wind carries whoever holds a kite from a pad to the next platform. Vanes turn the wind by a quarter."""
import random,itertools
from collections import deque
W,H=34,42;DIR=[(0,-1),(1,0),(0,1),(-1,0)]              # north east south west
def world(P,pads,vanes,w0):
    cell={}
    for i,(x0,y0,x1,y1) in enumerate(P):
        for x in range(x0,x1+1):
            for y in range(y0,y1+1):cell[x,y]=i
    def fly(p,d):
        x,y=p;dx,dy=DIR[d];n=0
        while 1:
            x+=dx;y+=dy;n+=1
            if not(0<=x<W and 0<=y<H-4) or n>13:return None
            if (x,y) in cell:return (cell[x,y],n) if n>2 else None
    T={}
    for i in range(len(P)):
        for w in range(4):
            r=[]
            if i in vanes:r.append((i,(w+1)%4))
            for p in pads[i]:
                f=fly(p,w)
                if f:r.append((f[0],w))
            T[i,w]=r
    s=(0,w0);D={s:0};PR={};q=deque([s])
    while q:
        a=q.popleft()
        for b in T[a]:
            if b not in D:D[b]=D[a]+1;PR[b]=a;q.append(b)
    return cell,fly,T,D,PR
def solve(P,pads,vanes,w0):
    cell,fly,T,D,PR=world(P,pads,vanes,w0);L=len(P)-1;e=[s for s in D if s[0]==L]
    if not e:return None
    b=min(e,key=D.get);path=[b]
    while path[-1] in PR:path.append(PR[path[-1]])
    path.reverse()
    R={}
    for a in D:
        for c in T[a]:R.setdefault(c,[]).append(a)
    for goal in (L,):                                       # nobody is ever stuck
        q=deque(s for s in D if s[0]==goal);S=set(q)
        while q:
            for a in R.get(q.popleft(),[]):
                if a not in S:S.add(a);q.append(a)
        if len(S)<len(D):return None
    flights=sum(a[0]!=b[0] for a,b in zip(path,path[1:]));return len(path)-1,flights,len({s[0] for s in path}),path
def gen(q):
    P=[(14,33,20,37)];rows=[q.choice([24,25,26]),18,q.choice([10,11])]
    for r in rows:
        for c in q.sample([3,14,25],q.choice([2,3,3])):
            w,h=q.choice([5,6]),q.choice([4,4,5]);x=max(2,min(W-3-w,c+q.randint(-2,3)));y=r+q.randint(-1,1);P.append((x,y,x+w-1,y+h-1))
    P.append((12,3,21,7));pads=[]
    for i,(x0,y0,x1,y1) in enumerate(P):
        cs=[(x0,y0),(x1,y0),(x0,y1),(x1,y1)]
        if i==0:cs=[(x0,y0),(x1,y0)]
        if i==len(P)-1:cs=[(x0,y1),(x1,y1)]
        pads.append(q.sample(cs,2 if i in(0,len(P)-1) else q.choice([2,2,3])))
    for a,b in itertools.combinations(P,2):                    # room for the hulls and the wings
        gx=max(a[0],b[0])-min(a[2],b[2])-1;gy=max(a[1],b[1])-min(a[3],b[3])-1
        if gx<3 and gy<3:return None
    n=len(P);return P,pads,set(q.sample(range(0,n-1),q.choice([4,5,6]))),q.randrange(4)
if __name__=='__main__':
    import time;t0=time.time();best=None;q=random.Random(int(__import__('sys').argv[1]))
    for t in range(9000000):
        if time.time()-t0>95:break
        g=gen(q)
        if not g:continue
        r=solve(*g)
        if not r:continue
        *_,D,_=world(*g);use=sorted({s[0] for s in D})                       # leave out what nobody can reach
        g=([g[0][i] for i in use],[g[1][i] for i in use],{use.index(i) for i in g[2] if i in use},g[3]);r=solve(*g)
        if not r:continue
        st,fl,pl,path=r
        if st>18 or fl<5:continue
        sc=pl*3+fl-abs(st-13)*.7+len(g[0])*.5-len(g[2])*.8+(max(a[2] for a in g[0])-min(a[0] for a in g[0]))*.12
        if best is None or sc>best[0]:best=(sc,g,r);print(round(sc,1),st,fl,pl,len(g[0]),flush=True)
    import json;sc,(P,pads,v,w0),r=best;json.dump(dict(sc=sc,P=P,pads=pads,vanes=sorted(v),w0=w0,path=r[3]),open('level%s.json'%__import__('sys').argv[1],'w'));print(P,pads,v,w0,r)
    g=[['.']*W for _ in range(H)]
    for i,(x0,y0,x1,y1) in enumerate(P):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):g[y][x]=chr(65+i)
        for x,y in pads[i]:g[y][x]='o'
        if i in v:g[(y0+y1)//2][(x0+x1)//2]='V'
    print('\n'.join(''.join(r) for r in g))
