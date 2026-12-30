exec(open('new.py').read())
import sys
q=int(sys.argv[1]);f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
G=lambda n:{int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' '+n)}
ACT=G('HandleInputChooseAction');MV=G('HandleInputChooseMove')
mv,foe=[(852,1574),(854,1577),(856,1580),(853,1576),(855,1579),(857,1582)][q];sh=q==0
b.warp('GalaxyRoute',62,45,200);b.settle();cmd(0xBEE3);cmd(0xBEE1,1573,60);b.step(30);cmd(0xBEE2,foe,60,0);b.step(60)
def until(S,n=600):
    for i in range(n):
        if f(0) in S:return
        b.step(5)
        if i%24==23 and S is ACT:b.tap('B',2,3)
until(ACT);a=SYM['gBattleMons'];b.wr(a+140+12,struct.pack('<4H',*[mv]*4));b.wr(a+6,struct.pack('<H',1));b.wr(a+140+6,struct.pack('<H',900));b.wr(a+12,struct.pack('<4H',*[150]*4))
b.wr(SYM['gActionSelectionCursor'],b'\0');b.tap('A',3,10);until(MV);b.wr(a+140+12,struct.pack('<4H',*[mv]*4));b.step(20);b.tap('A',3,5)
for i in range(40):
    b.step(9);cap()
o=[s for i,s in enumerate(o) if i%2==0][3:19]
W=Image.new('RGB',(8*240,2*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%8*240,i//8*160))
W.save(f'/tmp/fr/foe{q}.png')
