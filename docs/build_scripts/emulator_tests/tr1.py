exec(open('new.py').read())
import sys
exec(open('film.py').read().split('class AV')[0].replace('from bot import *',''))
import re as _r
RP=int(_r.search(r'VAR_REPEL_STEP_COUNT\s+(0x\w+)',open(R+'include/constants/vars.h').read())[1],16)
T=lambda n,v:b.wr(SYM[n],struct.pack('<H',v))
class Rec:on=False;n=0;fr=[]
_st=b.step
def step(n=1,keys=()):
    for _ in range(n):
        _st(1,keys)
        if Rec.on:
            Rec.n+=1
            if Rec.n%2==0:Rec.fr.append(np.array(b.img().convert('RGB')))
b.step=step
def end(name):
    Rec.on=False;a=np.stack(Rec.fr);np.save(f'/home/claude/tr/{name}.npy',a);Rec.fr=[];k=np.linspace(0,len(a)-1,8).astype(int);W=Image.new('RGB',(8*240,160))
    for i,q in enumerate(k):W.paste(Image.fromarray(a[q]),(i*240,0))
    W.save(f'/home/claude/tr/{name}.png');print(name,len(a))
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
def scene(m,x,y,sp=1584,g=0):
    cmd(0xBEE3);cmd(0xBEE1,sp,100);b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.warp(m,x,y,150);b.settle();b.step(110);Rec.on=True
OFF=json.load(open('off.json')) if 'json' in globals() else __import__('json').load(open('off.json'))
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
ACT={int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' HandleInputChooseAction')};MV={SYM['HandleInputChooseMove']&~1}
for i in range(8):b.flag(0x867+i,1)
def until(fn,n=500,press=True):
    for i in range(n):
        if f(0) in fn:return True
        b.step(5)
        if press and i%24==23:b.tap('B',2,3)
    print('TIMEOUT');return False
def heal():
    for k in(0,1):
        a=SYM['gBattleMons']+k*OFF['size'];m=b.u16(a+OFF['max']) if k==0 else 900;b.wr(a+OFF['max'],struct.pack('<H',m));b.wr(a+OFF['hp'],struct.pack('<H',m))
    a=SYM['gBattleMons']+OFF['size'];b.wr(a+12,struct.pack('<4H',150,150,150,150))
def battle(name,m,foe,me,n,where=('GalaxyRoute',62,45),trans=False):
    b.warp(*where,200);b.settle();cmd(0xBEE3);cmd(0xBEE1,me,60);b.step(90)
    if trans:Rec.on=True
    b.wr(SYM['gTestBox'],struct.pack('<5H',0xBEE2,foe,60,0,0));b.step(260 if trans else 80)
    if trans:end(name+'_in')
    until(ACT);a=SYM['gBattleMons'];b.wr(a+12,struct.pack('<H',m));b.wr(a+6,struct.pack("<H",990));heal();b.step(16);b.wr(SYM['gActionSelectionCursor'],b'\0');b.tap('A',3,10);until(MV,100,False);b.step(20);b.tap('A',3,30);Rec.on=True;b.step(n);end(name)
    heal();until(ACT);b.wr(SYM['gActionSelectionCursor'],b'\3');b.tap('A',3,60)
    for _ in range(60):
        if b.ow:break
        b.step(20);b.tap('A',2,3)
    b.settle()
HG=int(sys.argv[2]) if sys.argv[1]=='hover' else 0
for part in sys.argv[1:]:
    if part=='maps':
        scene('LittlerootTown',29,24);T('sSkyBirdTimer',20);go((29,33));b.step(20);end('town')
        scene('LittlerootTown',29,8,1581);T('sSkyBirdTimer',10);go((29,18));end('bridge')
        scene('GalaxyRoute',14,60,1583);T('sSaucerTimer',50);T('sFallingTimer',30);go((23,57));b.step(20);end('galaxy')
        scene('NebulaneBase',40,33,1584);T('sSaucerTimer',10);go((40,46));end('neb')
        scene('NebulaneBase',40,24,1573);T('sFallingTimer',10);go((40,21));b.step(60);end('nebtop')
        scene('CorruptedWorld',20,58,1573);T('sSaucerTimer',40);T('sFallingTimer',30);go((33,58));end('corr')
        scene('CorruptedWorld',62,17,1573);go((62,12));b.step(50);end('gate')
        scene('DrescoCity',19,41,1576);T('sSkyBirdTimer',10);go((28,41));end('dresco')
    if part=='hover':
        for g in(HG,):
            cmd(0xBEE6);scene('Route102',30,16,1584,g);Rec.on=False
            if not b.rd(SYM['gPlayerAvatar'],1)[0]&4:b.tap('SELECT',4,40)
            b.var(RP,240);Rec.on=True
            for k,n in(('RIGHT',100),('LEFT',30)):b.step(n,(k,));b.var(RP,240)
            b.step(20);end(f'hover{g}')
    if part=='trick':
        cmd(0xBEE6);scene('LittlerootTown',26,33);Rec.on=False;b.tap('SELECT',4,40);Rec.on=True;b.step(60,('RIGHT',));b.step(30);b.step(90,('B',));end('trick');b.tap('SELECT',4,40)
    if part=='moves':
        battle('wl',851,1579,1573,640,trans=True);battle('ec',849,1579,1573,520);battle('ri',848,1579,1573,360)
    if part=='starters':
        battle('grass',857,1576,1582,380);battle('grass2',857,1579,1582,380);battle('grass3',857,1573,1582,380)
    if part=='evo':
        b.warp('GalaxyRoute',62,45,200);b.settle();cmd(0xBEE3);cmd(0xBEE1,1584,40);b.step(30);cmd(0xBEE5);Rec.on=True
        for i in range(40):
            b.step(40)
            if i%2 and i>24:b.tap('A',3,3)
        end('evo')
    if part=='title':
        b=Bot('bot.gba');_st=b.step;b.step=step;b.step(300);b.tap('START',4,30);b.step(400);b.tap('START',4,30);Rec.on=True;b.step(900);end('title')
    if part=='five':
        battle('b_fire',860,1602,1590,300,trans=True);battle('b_void',861,1596,1593,300);battle('b_dream',863,1573,1599,300);battle('b_arc',864,1593,1602,300);battle('b_cube',859,1590,1587,900)
    if part=='hq':
        for q in(0x26,0x27,0x29):b.flag(q,1)
        b.var(0x40FA,1);b.var(0x40FB,1);b.var(0x40F9,2);b.flag(0x860,1)
        scene('NebulaneBase_HQ',13,13,1602);go((13,7));b.step(30);end('hq')
        scene('NebulaneBase_HQ',17,8,1599);go((21,8));b.step(40);end('hq2')
        scene('GalaxyRoute',14,60,1593);go((23,57));b.step(20);end('g2')
        scene('LittlerootTown',29,24,1590);T('sSkyBirdTimer',20);go((29,33));b.step(20);end('town2')
