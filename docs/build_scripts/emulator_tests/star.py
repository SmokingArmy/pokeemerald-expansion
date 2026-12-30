exec(open('tn1.py').read())
sys.path.insert(0,'/home/claude/w/ogym')
import itertools
from level import ROOMS,trace
b.flag(badge+3,0);b.var(0x40DC,6);b.var(0x40DE,5);b.wr(S['sLightingPreview'],bytes([13]))
b.warp('Meridian',64+8,47+6,300);cap();b.step(70,('UP',));b.step(200);P('in');cap()
fr=lambda x,y:(b.step(0) or True)
def near(m):
    for (dx,dy,k) in((0,1,'UP'),(-1,0,'RIGHT'),(1,0,'LEFT'),(0,-1,'DOWN')):
        t=(m[0]+dx,m[1]+dy)
        if b.pos==t or b.path(t):
            if to(*t):return k
for r,RM in enumerate(ROOMS):
    cmd(0xBEE3);cmd(0xBEE1,1576,100);cmd(0xBEE1,1579,100);b.var(REP,250)
    st=[q for _,q in RM['mir']];s=min((s for s in itertools.product((0,1),repeat=len(st)) if trace(r,s)[0]),key=lambda s:sum(a!=c for a,c in zip(s,st)))
    for (m,ori),w_ in zip(RM['mir'],s):
        if ori!=w_:
            k=near(m)
            if not k:P(f'no way {m}');continue
            b.tap(k,3,14);b.tap('A',4,40);cap()
            for _ in range(12):
                if not b.lock:break
                b.step(30);b.tap('A',4,20)
    P(f'room {r} solved {b.var(0x400A)}');cap()
cmd(0xBEE3);cmd(0xBEE1,1576,100);cmd(0xBEE1,1579,100);to(9,6);cap();P('leader');b.tap('UP',3,14);b.tap('A',4,30)
for i in range(14):
    say(40);
    if not b.ow:fight()
    if not b.lock and b.flag(badge+3) if 0 else 0:break
b.step(60);P('after');cap();print('state',b.var(0x40DE))
talk('UP');P('again');cap()
b.warp('Meridian_Museum',12,8,300);talk('LEFT',every=40);cap()
out('/tmp/fr/y.png',5)
