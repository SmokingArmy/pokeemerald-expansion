s=open('ar.py').read();exec(s.split("if 'd' in sys.argv:")[0])
b.flag(0x868,1)
for pick in(1,2):
    b.warp('NeonCity_Arena',6,10,150);go('LEFT',1);b.tap('A',4,170);b.tap('A',4,260);b.tap('A',4,200);b.tap('A',4,120) if 0 else None;b.step(120);[b.tap('DOWN',6,24) for _ in range(pick)];b.step(20);cap();n=0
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
