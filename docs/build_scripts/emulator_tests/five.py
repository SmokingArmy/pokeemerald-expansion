exec(open('new.py').read())
import sys
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
G=lambda n:{int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' '+n)}
ACT=G('HandleInputChooseAction');MV=G('HandleInputChooseMove')
def until(S,n=600):
    for i in range(n):
        if f(0) in S:return
        b.step(5)
        if i%24==23 and S is ACT:b.tap('B',2,3)
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]))
for i in range(8):b.flag(0x867+i,1)
b.warp('GalaxyRoute',62,45,200);b.settle();rows=[]
B=1588;MVS=[860,861,862,863,864]
for q in range(5):
    for st in range(3):
        me=B+q*3+st;foe=B+((q+1)%5)*3+st
        cmd(0xBEE3);cmd(0xBEE1,me,[10,30,55][st]);b.step(30);cmd(0xBEE2,foe,[10,30,55][st],0);b.step(170);until(ACT);b.step(40);r=[b.shot()] if hasattr(b,'shot') else [np.array(b.img().convert('RGB'))]
        if st==2:
            a=SYM['gBattleMons'];b.wr(a+12,struct.pack('<H',MVS[q]));b.wr(a+140+12,struct.pack('<4H',*[150]*4));b.wr(a+6,struct.pack('<H',900))
            b.wr(SYM['gActionSelectionCursor'],b'\0');b.tap('A',3,10);until(MV);b.wr(SYM['gMoveSelectionCursor'],b'\0');b.step(10);b.tap('A',3,5);hp=b.u32(a+140+40)>>16
            for k in range(260):
                b.step(3);s=np.array(b.img().convert('RGB'))
                if 18<k<=130 and k%6==0:r.append(s)
                if f(0) in ACT:break
            print(me,'hp',hp,'->',b.u32(a+140+40)>>16)
        rows.append(r)
        for _ in range(3):b.tap('B',3,10)
        until(ACT);b.tap('DOWN',3,10);b.tap('RIGHT',3,10);b.tap('A',3,60)
        for _ in range(60):
            b.step(20);b.tap('A',3,10)
            if b.ow:break
        b.settle()
W=Image.new('RGB',(3*480,5*320))
for i,r in enumerate(rows):W.paste(Image.fromarray(r[0]).resize((480,320),0),(i%3*480,i//3*320))
W.save('/tmp/fr/fb.png')
W=Image.new('RGB',(9*213,10*142))
for q in range(5):
    for i,s in enumerate(rows[q*3+2][1:19]):W.paste(Image.fromarray(s).resize((213,142)),(i%9*213,(q*2+i//9)*142))
W.save('/tmp/fr/fm.png')
