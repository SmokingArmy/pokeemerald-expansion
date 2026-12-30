s=open('ar.py').read();exec(s.split("if 'd' in sys.argv:")[0])
b.warp('NeonCity',48,39,150);go('UP',1);b.tap('A',4,120)
for i in range(30):
    if V():break
    b.tap('A',4,50)
for i in range(12):
    if not b.lock:break
    b.tap('A',4,50)
print('job',V(),b.lock);b.wr(S['sFrames'],struct.pack('<H',150));b.step(75);cap();b.step(200);cap();print('state',V(),b.lock)
for i in range(6):b.tap('A',4,50)
print('free',b.lock,V());go('UP',1);b.tap('A',4,150);cap()
for i in range(40):
    if V() not in(0,99):break
    b.tap('A',4,50)
for i in range(12):
    if not b.lock:break
    b.tap('A',4,50)
print('job2',V());b.warp('Route101',20,20,200);b.step(60);print('left city',V());cap()
b.flag(0x868,1)
for pick in(1,2):
    b.warp('NeonCity_Arena',6,10,150);go('LEFT',1);b.tap('A',4,160);b.tap('A',4,140);b.step(60);b.tap('A',4,60);[b.tap('DOWN',4,14) for _ in range(pick)];cap();n=0
    seen=0
    for i in range(6000):
        if b.ow and not b.lock and i>40:break
        if b.ow:
            b.step(14);b.tap('A',4,2)
        elif F(0) in ACT:
            if seen!=1:cap();seen=1
            b.wr(S['gBattleMons']+12,struct.pack('<H',53));b.wr(S['gActionSelectionCursor'],b'\0');b.step(4);b.tap('A',3,20)
        elif F(0) in MV:b.wr(S['gMoveSelectionCursor'],b'\0');b.step(4);b.tap('A',3,30)
        else:b.step(16);b.tap('B',2,2)
        if b.ow:seen=0
    print('class',pick,i,'prizes',[b.flag(0x4A+q) for q in range(3)],b.map,b.pos)
save('/tmp/fr/ar2.png')
