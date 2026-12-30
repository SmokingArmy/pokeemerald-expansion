src=open('new.py').read().replace('"Bot(\'bot.gba\',\'u.sav\')"','"Film(\'bot.gba\',\'u.sav\')"').replace("Bot('bot.gba','u.sav')","Film('bot.gba','u.sav')")
from film import *
src=src.replace("Film('bot.gba','u.sav')\",\"Film","Film('bot.gba','u.sav')\",\"Film")
exec(src.replace(".replace('from film import *','')",".replace('from film import *','')"))
import re as _r,random as _q
RP=int(_r.search(r'VAR_REPEL_STEP_COUNT\s+(0x\w+)',open(R+'include/constants/vars.h').read())[1],16)
T=lambda n,v:b.wr(SYM[n],struct.pack('<H',v))
def go(t,most=99):
    for i in range(most):
        if b.pos==t:return
        r=b.path(t)
        if not r:print('no path',b.pos,t);return
        p=b.pos
        for _ in range(24):
            b.step(1,(r[0],))
            if b.pos!=p:break
        b.var(RP,240);b.step(11,(r[0],)) if len(r)>1 else b.step(12)
def scene(name,m,x,y,sp=1584):
    b.on=False;cmd(0xBEE3);cmd(0xBEE1,sp,100);b.warp(m,x,y,150);b.settle();b.step(50);b.on=True;b.mark(name)
def birds():return [struct.unpack('<hh',b.rd(SYM['gSprites']+k*0x44+0x20,4)) for k in range(64) if (b.u32(SYM['gSprites']+k*0x44+0x1c)&~1)==(SYM['SpriteCB_GroundBird']&~1) and b.rd(SYM['gSprites']+k*0x44+0x3e,1)[0]&1]
off=lambda n:struct.unpack('<h',b.rd(SYM[n],2))[0]
scene('corrupted','CorruptedWorld',20,58,1573);T('sSaucerTimer',90);T('sFallingTimer',30);go((32,58));b.step(40);T('sFallingTimer',1);b.step(90)
scene('galaxy','GalaxyRoute',14,60,1583);T('sSaucerTimer',60);go((23,57),12);b.step(100);T('sFallingTimer',1);b.step(110)
scene('nebulane','NebulaneBase',40,50,1584);T('sSaucerTimer',150);T('sFallingTimer',20);go((40,44));b.step(150)
scene('town','LittlerootTown',30,34,1584);T('sSkyBirdTimer',20);go((25,34));b.step(200);T('sSkyBirdTimer',1);b.step(190)
scene('route','Route102',34,12,1581);T('sSkyBirdTimer',10);b.step(40);go((30,12),5);b.step(170);T('sSkyBirdTimer',1);b.step(170)
for m,x,y in(('OldaleTown',25,25),):
    b.on=False;cmd(0xBEE3);cmd(0xBEE1,1576,100);b.warp(m,x,y,150);b.settle();T('sSkyBirdTimer',9999);t=None
    for i in range(120):
        T('sGroundBirdTimer',0);b.step(16);B=birds()
        if B:
            t=(b.pos[0]+round((B[0][0]+off('gSpriteCoordOffsetX')-120)/16),b.pos[1]+round((B[0][1]+off('gSpriteCoordOffsetY')-76)/16))
            if b.path(t):break
            t=None;b.warp(m,x,y,150);b.settle();T('sSkyBirdTimer',9999)
    print(m,t)
    if t:
        b.on=True;b.mark('pidgey');n=max(1,len(b.path(t))-6);go(t,n);b.step(110);go(t);b.step(70)
b.on=False;b.close();print(b.n/b.fps);os.rename('f.mkv','va.mkv');os.rename('f.pcm','va.pcm');json.dump(dict(sr=b.sr,fps=b.fps,marks=b.marks),open('va.json','w'))
