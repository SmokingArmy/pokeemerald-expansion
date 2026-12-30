exec(open('amf.py').read().split("scene('corrupted'")[0])
import sys
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
G=lambda n:{int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' '+n)}
ACT=G('HandleInputChooseAction');MV=G('HandleInputChooseMove')
def until(S,n=600):
    for i in range(n):
        if f(0) in S:return
        b.step(5)
        if i%24==23 and S is ACT:b.tap('B',2,3)
for i in range(8):b.flag(0x867+i,1)
b.warp('GalaxyRoute',62,45,200);b.settle();cmd(0xBEE3);cmd(0xBEE1,1587,45);b.step(30);b.on=True;cmd(0xBEE2,1586,60,0);b.step(150);until(ACT);b.step(30)
a=SYM['gBattleMons'];b.wr(a+12,struct.pack('<H',859));b.wr(a+140+12,struct.pack('<4H',*[150]*4));b.wr(SYM['gActionSelectionCursor'],b'\0');b.tap('A',3,10);until(MV);b.step(40);b.wr(SYM['gMoveSelectionCursor'],b'\0');b.tap('A',3,5)
hp=b.u32(a+140+40)>>16;last=hp;n=0;t0=0
for i in range(900):
    b.step(3);h=b.u32(a+140+40)>>16
    if h!=last:n+=1;last=h
    if f(0) in ACT:break
print('hits',n,hp,last,'frames',i*3);b.step(40)
b.on=False;b.close();os.rename('f.mkv','vc.mkv');os.rename('f.pcm','vc.pcm')
