exec(open('five.py').read().split("rows=[]")[0])
def go(me,foe,mv,fm):
    cmd(0xBEE3);cmd(0xBEE1,me,50);b.step(30);cmd(0xBEE2,foe,50,0);b.step(170);until(ACT);a=SYM['gBattleMons'];sb=lambda k,i:(b.u32(a+140*k+(24+i)//4*4)>>(((24+i)%4)*8))&255
    st0=[sb(0,i) for i in range(8)];S1=[sb(1,i) for i in range(8)];out=[];cap()
    for t in range(2):
        b.wr(a+12,struct.pack('<4H',*[mv]*4));b.wr(a+152,struct.pack('<4H',*[fm]*4));b.wr(a+36,struct.pack('<I',b.u32(a+36)));b.wr(SYM['gActionSelectionCursor'],b'\0');b.tap('A',3,10);until(MV);b.wr(SYM['gMoveSelectionCursor'],b'\0');b.step(10);h=b.u32(a+180)>>16;b.tap('A',3,5);b.step(60);until(ACT);out.append((h,b.u32(a+180)>>16))
    print(me,foe,st0,S1,'foe hp',out,[sb(1,i) for i in range(8)])
    for _ in range(3):b.tap('B',3,10)
    until(ACT);b.tap('DOWN',3,10);b.tap('RIGHT',3,10);b.tap('A',3,60)
    for _ in range(60):
        b.step(20);b.tap('A',3,10)
        if b.ow:break
    b.settle()
go(1597,1594,33+0,150);go(1584,1595,858,150);go(1590,1602,84,150)
Image.fromarray(o[0]).save('/tmp/fr/ab.png')
