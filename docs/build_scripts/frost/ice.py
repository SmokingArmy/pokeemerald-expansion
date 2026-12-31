"""rocks on the lake: every spot of the light takes a few slides"""
import os,sys,json,random;os.environ['MODE']='north'
if os.path.exists('/home/claude/w/frost/ice.json'):os.remove('/home/claude/w/frost/ice.json')
exec(open('/home/claude/w/frost/pics.py').read().split("if __name__")[0])
from collections import deque
ice={(x,y) for y in range(H) for x in range(W) if ICEC[y,x] and not P.col[y,x]};solid_={(x,y) for y in range(H) for x in range(W) if P.col[y,x]}
D4=((1,0),(-1,0),(0,1),(0,-1));shore={(x+a,y+b) for x,y in ice for a,b in D4 if (x+a,y+b) not in ice and (x+a,y+b) not in solid_}
print(len(ice),len(shore))
def dist(starts,rocks,spots):
    D={s:0 for s in starts};q=deque(starts)
    while q:
        p=q.popleft()
        for dx,dy in D4:
            x,y=p
            if (x+dx,y+dy) in rocks or (x+dx,y+dy) in solid_:continue
            if (x+dx,y+dy) not in ice and (x+dx,y+dy) not in spots:
                n=(x+dx,y+dy)
                if n not in shore:continue
            else:
                while 1:
                    x+=dx;y+=dy
                    if (x,y) in spots or (x,y) not in ice:break
                    if (x+dx,y+dy) in rocks or (x+dx,y+dy) in solid_:break
                n=(x,y)
            if n not in D:D[n]=D[p]+1;q.append(n)
    return D
import time;T0=time.time();q=random.Random(4);best=None;I=sorted(ice)
for t in range(10**6):
    if time.time()-T0>95:break
    rocks=set(q.sample(I,q.randint(9,17)))
    if any(abs(a-c)+abs(b-d)<3 for a,b in rocks for c,d in rocks if (a,b)<(c,d)) or any(y>43 and x<33 and x>27 for x,y in rocks):continue
    cand=[p for p in I if p not in rocks and all((p[0]+a,p[1]+b) in ice for a in(-1,0,1) for b in(-1,0,1))];sp=q.sample(cand,3)
    if min(abs(a[0]-b[0])+abs(a[1]-b[1]) for a in sp for b in sp if a!=b)<8:continue
    d0=dist(list(shore),rocks,sp)
    if any(s not in d0 for s in sp):continue
    if any(36<x<48 and 29<y<38 for x,y in rocks):continue
    if any(abs(x-sp[k][0])<=(2 if k==2 else 1) and abs(y-sp[k][1])<=(1 if k<2 else 2) and not (abs(x-sp[k][0])+abs(y-sp[k][1])==1 and k<2) for x,y in rocks for k in(0,1,2)):continue
    v=[d0[sp[0]],dist([sp[0]],rocks,sp).get(sp[1],99),dist([sp[1]],rocks,sp).get(sp[2],99)]
    if max(v)>30:continue
    sc=-abs(v[0]-4)-abs(v[1]-5)-abs(v[2]-6)-len(rocks)*.15-.12*(abs(sp[2][0]-39)+abs(sp[2][1]-39))
    # nobody gets stuck: from every place that can be reached the shore can be reached
    ok=all(any(n in shore for n in dist([p],rocks,sp)) for p in list(d0)[::7]) and all(any(n in shore for n in dist([p],rocks,sp)) for p in sp)
    if ok and (best is None or sc>best[0]):best=(sc,sorted(rocks),sp,v);print(sc,v,len(rocks),flush=True)
near=(sx,sy);sp=best[2]
json.dump(dict(rocks=best[1],spots=sp),open('/home/claude/w/frost/ice.json','w'));print(sp)
