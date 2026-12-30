exec(open('new.py').read())
import random as r
r.seed(9);T=lambda n,v:b.wr(SYM[n],struct.pack('<H',v))
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
ACT={int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' HandleInputChooseAction')}
for i in range(8):b.flag(0x867+i,1)
cmd(0xBEE3);cmd(0xBEE1,1573,100);mx=0
for m,x,y in(('LittlerootTown',30,34),('CorruptedWorld',25,59),('OldaleTown',25,25),('NebulaneBase',40,50),('DrescoCity',30,40),('Route102',34,12)):
    b.warp(m,x,y,150);b.settle()
    for n in('sSkyBirdTimer','sSaucerTimer','sFallingTimer'):T(n,3)
    b.step(60);b.tap('START',4,60);cap();b.tap('B',4,60);b.tap('B',4,40)
    for i in range(24):b.step(16,(r.choice(('UP','DOWN','LEFT','RIGHT')),))
    mx=max(mx,sum(b.rd(SYM['gSprites']+k*0x44+0x3e,1)[0]&1 for k in range(64)));cap()
    cmd(0xBEE2,16,3,0);b.step(60)
    for i in range(400):
        if f(0) in ACT:break
        b.step(5);b.tap('B',2,3) if i%20==19 else 0
    b.step(20);cap();b.wr(SYM['gActionSelectionCursor'],b'\3');b.tap('A',3,60)
    for _ in range(80):
        if b.ow:break
        b.step(20);b.tap('A',2,3)
    b.settle();b.step(120);cap();print(m,b.pos,b.lock,b.map,b.ow,'sprites',mx)
W=Image.new('RGB',(8*240,3*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%8*240,i//8*160))
W.save('/tmp/fr/soak2.png')
