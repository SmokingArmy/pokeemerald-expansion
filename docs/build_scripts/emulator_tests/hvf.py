src=open('new.py').read().replace('"Bot(\'bot.gba\',\'u.sav\')"','"Film(\'bot.gba\',\'u.sav\')"').replace("Bot('bot.gba','u.sav')","Film('bot.gba','u.sav')")
from film import *
src=src.replace("Film('bot.gba','u.sav')\",\"Film","Film('bot.gba','u.sav')\",\"Film")
exec(src.replace(".replace('from film import *','')",".replace('from film import *','')"))
import numpy as _n
from collections import deque
d=_n.fromfile(R+'data/layouts/Route102/map.bin','<u2').reshape(45,77);wat={(x,y) for y in range(45) for x in range(77) if d[y,x]>>10==4}
deep={c for c in wat if all((c[0]+a,c[1]+k) in wat for a in(-1,0,1) for k in(-1,0,1))}
def way(a,b_):
    q=deque([a]);p={a:None}
    while q:
        c=q.popleft()
        if c==b_:break
        for n,v in DV.items():
            e=(c[0]+v[0],c[1]+v[1])
            if e in wat and e not in p:p[e]=(c,n);q.append(e)
    r=[];c=b_
    if c not in p:return None
    while p[c]:r.append(p[c][1]);c=p[c][0]
    return r[::-1]
import re as _r
RP=int(_r.search(r'VAR_REPEL_STEP_COUNT\s+(0x\w+)',open(R+'include/constants/vars.h').read())[1],16)
b.on=False;b.flag(0x25,1);cmd(0xBEE3);cmd(0xBEE1,1584,100)
start=(35,16);comp={start};q=deque([start])
while q:
    c=q.popleft()
    for v in DV.values():
        e=(c[0]+v[0],c[1]+v[1])
        if e in wat and e not in comp:comp.add(e);q.append(e)
D=[c for c in deep if c in comp and 9<=c[0]<=67 and 7<=c[1]<=37];print(len(comp),len(D),min(D),max(D))
import random as _q
for g in(0,1):
    _q.seed(4+g);b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.warp('Route102',34,16,200);b.settle();b.step(30,('RIGHT',));b.on=False
    b.step(20);b.tap('A',4,60);b.step(90);b.tap('A',4,20);b.on=True;b.mark('ride');b.step(20);b.tap('A',4,90)
    n=0
    while n<60:
        T=[c for c in D if 7<=abs(c[0]-b.pos[0])+abs(c[1]-b.pos[1])<=16 and way(b.pos,c)]
        t=_q.choice(T)
        for k in way(b.pos,t):
            b.var(RP,240)
            p=b.pos
            for _ in range(20):
                b.step(1,(k,))
                if b.pos!=p:break
            b.step(7,(k,));n+=1
            if n>=60:break
    b.step(20);b.on=False
b.close();print(b.n/b.fps);os.rename('f.mkv','vh.mkv');os.rename('f.pcm','vh.pcm');json.dump(dict(sr=b.sr,fps=b.fps,marks=b.marks),open('vh.json','w'))
