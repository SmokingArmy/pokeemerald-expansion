src=open('new.py').read().replace('"Bot(\'bot.gba\',\'u.sav\')"','"Film(\'bot.gba\',\'u.sav\')"').replace("Bot('bot.gba','u.sav')","Film('bot.gba','u.sav')")
from film import *
src=src.replace("Film('bot.gba','u.sav')\",\"Film","Film('bot.gba','u.sav')\",\"Film")
exec(src.replace(".replace('from film import *','')",".replace('from film import *','')"))
import re as _r
J=json.load(open('/home/claude/w/vr/cw.json'));A=tuple(J['A']);K=[tuple(k) for k in J['K']];G=[tuple(g) for g in J['G']]
RP=int(_r.search(r'VAR_REPEL_STEP_COUNT\s+(0x\w+)',open('/home/claude/repo/include/constants/vars.h').read())[1],16)
b.on=False;b.flag(0x20,0);b.flag(0x25,1);cmd(0xBEE3);cmd(0xBEE1,1584,100);b.warp('CorruptedWorld',*A,200);b.settle();b.step(30)
def go(t):
    for i in range(400):
        if b.pos==t:return True
        r=b.path(t)
        if not r:return False
        k=r[0];p=b.pos
        for _ in range(24):
            b.step(1,('B',k))
            if b.pos!=p:break
        b.var(RP,240)
        while b.rd(SYM['gObjectEvents']+0,1)[0]&0 :pass
        b.step(7,('B',k)) if len(r)>1 and r[1]==k else b.step(8)
    return False
def use():
    b.move('UP');b.tap('A',4,170);b.tap('A',4,30);b.tap('A',4,30)
b.on=True;b.mark('Corrupted World');b.step(60);print(go(K[0]));use();b.step(30);print(go(A));b.step(10);print(go(K[2]));use();print(go((G[0][0],G[0][1]+1)));b.step(24,('UP',));b.step(130);b.tap('A',4,40);b.talk();b.step(40)
b.on=False
import numpy as _n
d=_n.fromfile(R+'data/layouts/Route102/map.bin','<u2').reshape(45,77)
for g in(0,1):
    b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.warp('Route102',34,16,200);b.settle();b.step(30,('RIGHT',));b.on=True;b.mark('Hoverboard')
    b.step(30);b.tap('A',4,60);b.step(90);b.tap('A',4,60);b.tap('A',4,110)
    for k in('RIGHT','RIGHT','DOWN','DOWN','DOWN','LEFT','LEFT','UP','UP','RIGHT','DOWN','DOWN'):b.step(16,(k,))
    b.step(40);b.on=False
    b.warp('GalaxyRoute',62,45,150)
b.close();print(b.n/b.fps);os.rename('f.mkv','vc.mkv');os.rename('f.pcm','vc.pcm');json.dump(dict(sr=b.sr,fps=b.fps,marks=b.marks),open('vc.json','w'))
