exec(open('new.py').read())
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([1]))
cmd(0xBEE3);cmd(0xBEE1,1579,40)
for f in(0x26,0x27,0x29):b.flag(f,1)
b.var(0x40FA,1);b.var(0x40FB,1);b.var(0x40F9,2);b.flag(0x860,1)
b.warp('NebulaneBase_HQ',7,7,150);b.settle();b.step(60);cap();b.tap('START',4,90)
for _ in range(2):b.tap('RIGHT',4,24)
cap();b.tap('A',4,80);cap();b.tap('RIGHT',4,30);b.tap('A',4,60);cap();b.tap('B',4,50);b.tap('START',4,90);b.tap('B',4,60);b.settle()
if True:
    b.warp('NebulaneBase_HQ',7,7,150);b.settle();b.tap('START',4,90)
    for k in('RIGHT','RIGHT','RIGHT'):b.tap(k,4,24)
    b.tap('A',4,80);cap();b.tap('A',4,60);cap();b.tap('START',4,90);b.tap('B',4,60);b.settle()
b.warp('NebulaneBase_HQ',19,12,150);b.settle();b.step(60);cap()
b.warp('NebulaneBase_HQ',13,15,150);b.settle();b.step(50,('DOWN',));b.step(150);b.settle();print('exit',b.map,b.pos);cap()
b.step(30,('UP',));b.step(200);b.settle();print('in',b.map,b.pos)
b.warp('DrescoCity_RedDoor_Lab',7,5,150);b.settle();b.step(40,('UP',));b.step(60);cap();b.step(60);cap()
b.tap('A',4,250);b.settle();print('choice',b.map,b.pos);b.step(60);cap()
b.warp('DrescoCity_RedDoor_Lab',7,5,150);b.settle();b.step(40,('UP',));b.step(100);b.tap('DOWN',4,20);cap();b.tap('A',4,250);b.settle();print('choice2',b.map,b.pos)
# hologram scene
b.var(0x40F9,1);b.flag(0x26,0);b.warp('DrescoCity_RedDoor_Lab',7,9,150);b.step(30,('UP',));b.step(200)
for i in range(7):b.step(60);cap();b.tap('A',4,4)
for _ in range(120):
    if not b.lock:break
    b.tap('A',4,20)
# grove
b.flag(0x860,0);cmd(0xBEE3);b.var(V,3);b.warp('EvermereStarterGrove',17,22,150);b.settle()
for i in range(16):
    if b.lock:break
    b.step(18,('UP',))
for i in range(44):
    b.step(60)
    if i%2==0 or i<14:cap()
    if not b.lock and i>10:break
    b.tap('A',4,14)
b.goto((19,12));b.tap('UP',4,20);b.tap('A',4,120);cap();b.tap('A',4,120);cap();b.tap('A',4,100)
for i in range(60):
    b.step(40)
    if i%3==0:cap()
    b.tap('B' if i<12 else 'A',4,8)
    if not b.lock and i>20:break
print(b.map,b.pos,'mon',b.flag(0x860))
W=Image.new('RGB',(8*240,(len(o)+7)//8*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%8*240,i//8*160))
W.save('/tmp/fr/hq2.png');print(len(o))
