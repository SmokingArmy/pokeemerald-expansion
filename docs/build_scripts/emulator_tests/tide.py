exec(open("sea5.py").read().split("\nb.flag(0x860,1)")[0])
b.flag(0x860,1);b.flag(F_('FLAG_CHAPTER1_COMPLETE'),1);b.flag(F_('FLAG_ADVENTURE_STARTED'),1);cmd(0xBEE3);cmd(0xBEE1,65,90);b.step(20);[b.flag(0x867+q,1) for q in(0,1,3,4,5,6,7)]
A=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='sLightingPreview'][0];b.wr(A,bytes([12]))
def wheel(d):
    b.tap(d,4,20);b.tap('A',4,90);cap();b.tap('A',4,90);b.tap('A',4,60)
    for _ in range(12):
        b.step(30)
        if not b.lock:break
    snap('wheel')
b.warp('Tidehaven',45,18,240);go('UP',2);b.step(200);snap('in')
go('UP',2);go('LEFT',4);go('UP',1);go('LEFT',1);snap('?');go('UP',2);go('UP',2);b.step(30);fight('finley')
go('LEFT',1);snap('at');go('UP',1);print(b.pos);go('LEFT',1);wheel('UP')
go('RIGHT',9);snap('sand');go('UP',1);b.step(60)
if b.ow is False or b.lock:fight('maren')
print(b.pos);b.warp('Tidehaven_Gym',14,16,200) if 0 else None
sheet('/tmp/fr/t1.png')
