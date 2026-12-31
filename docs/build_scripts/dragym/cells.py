"""cell by cell: can the LEADER be reached, and which way?"""
import json,pickle,prev
from collections import deque
LV=json.load(open('/home/claude/w/dragym/level.json'));Z=pickle.load(open('/home/claude/w/dragym/tower.pkl','rb'));NPC={(12,3),(14,33),(16,4),(13,27),(18,25),(17,10),(21,16),(5,15),(3,9)}
g=Z['g'];DR={(x,y):k for x,y,k in Z['DRUM']}
deck={(x,y) for a,b,c,d in LV['P'] for x in range(a*2,c*2+2) for y in range(b*2,d*2+2) if not int(g[y,x])>>10&3}-NPC
OUT=dict(NE=2,ES=0,SW=1,NW=3)
def bed(k):
    r=set();p=LV['B'][k]
    for i,(x,y) in enumerate(p):
        n=prev.name(p,i)
        if n[0] in'HT':continue
        for q in range(4):
            if OUT.get(n)!=q:r.add((x*2+q%2,y*2+q//2))
    return r
B=[bed(k) for k in range(4)];s=((12,34),LV['s0']);D={s:None};Q=deque([s])
while Q:
    (p,k)=a=Q.popleft()
    for d in((0,-1),(1,0),(0,1),(-1,0)):
        n=(p[0]+d[0],p[1]+d[1])
        b=(p,DR[n]) if n in DR else (n,k) if n in deck or n in B[k] else None
        if b and b not in D:D[b]=a;Q.append(b)
g_=min((a for a in D if a[0]==(12,4)),key=lambda a:0,default=None)
# nobody is stuck
R={}
for a in D:
    (p,k)=a
    for d in((0,-1),(1,0),(0,1),(-1,0)):
        n=(p[0]+d[0],p[1]+d[1]);b=(p,DR[n]) if n in DR else (n,k)
        if b in D:R.setdefault(b,[]).append(a)
T={a for a in D if a[0]==(12,4)};Q=deque(T)
while Q:
    for a in R.get(Q.popleft(),[]):
        if a not in T:T.add(a);Q.append(a)
print('stuck states',len(D)-len(T))
path=[g_]
while D[path[-1]]:path.append(D[path[-1]])
path.reverse();json.dump(path,open('/tmp/dg_path.json','w'));print(len(path),[ (a[0],b[1]) for a,b in zip(path,path[1:]) if a[1]!=b[1]])
