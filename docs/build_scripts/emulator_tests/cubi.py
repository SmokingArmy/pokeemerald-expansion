exec(open('new.py').read())
import sys
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
G=lambda n:{int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' '+n)}
ACT=G('HandleInputChooseAction');MV=G('HandleInputChooseMove');rows=[]
def until(S,n=600):
    for i in range(n):
        if f(0) in S:return True
        b.step(5)
        if i%24==23 and S is ACT:b.tap('B',2,3)
for i in range(8):b.flag(0x867+i,1)
b.warp('GalaxyRoute',62,45,200);b.settle()
for q,(me,foe,lv,sh) in enumerate(((1585,1587,20,0),(1586,1585,35,1),(1587,1586,55,1))):
    cmd(0xBEE3);cmd(0xBEE1,me,lv);b.step(30);o.clear();cmd(0xBEE2,foe,lv,sh);b.step(150);
    for i in range(3):b.step(40)
    until(ACT);b.step(20);cap();a=SYM['gBattleMons']
    b.wr(a+12,struct.pack('<H',859));b.wr(a+140+12,struct.pack('<4H',*[150]*4));b.wr(a+140+42,struct.pack('<H',999))
    b.wr(a+42,struct.pack('<H',300))
    b.wr(SYM['gActionSelectionCursor'],b'\0');b.tap('A',3,10);until(MV);b.step(20);cap();b.wr(SYM['gMoveSelectionCursor'],b'\0');b.tap('A',3,5);hp=b.u32(a+140+40)>>16;hits=0;last=hp
    for i in range(700):
        b.step(3);h=b.u32(a+140+40)>>16
        if h!=last:hits+=1;last=h
        if i%9==0 and i>50:cap()
        if f(0) in ACT:break
    print(me,'hits on foe',hits,'hp',hp,'->',last)
    rows.append(o[2:34])
    for _ in range(3):b.tap('B',3,10)
    until(ACT);b.tap('DOWN',3,10);b.tap('RIGHT',3,10);b.tap('A',3,60)
    for _ in range(60):
        b.step(20);b.tap('A',3,10)
        if b.ow:break
    b.settle()
for k,r in enumerate(rows):
    W=Image.new('RGB',(8*240,4*160))
    for i,s in enumerate(r):W.paste(Image.fromarray(s),(i%8*240,i//8*160))
    W.save(f'/tmp/fr/cubi{k}.png')
