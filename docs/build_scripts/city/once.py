from cnt import ts,F
from city import *
import collections
OBJ.clear();STALLS.clear();SIGNS.clear();VENDS.clear();FLOOR.clear();place()
L,HU=compose();c=collections.Counter();w=collections.defaultdict(list)
for i,a in enumerate(L):
    for y in range(0,VH,8):
        for x in range(0,VW,8):
            t=a[y:y+8,x:x+8]
            if t[...,3].any():k=min(f(t).tobytes() for f in F);c[k]+=1;w[k].append((x//16,y//16,i))
r=collections.Counter()
for k,n in c.items():
    if n==1:x,y,i=w[k][0];r[x//3*3,y//3*3]+=1
print(len(c),sum(r.values()),r.most_common(50))
