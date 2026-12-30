exec(open('new.py').read())
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]));b.flag(0x860,1)
cmd(0xBEE3);cmd(0xBEE1,1576,40)
b.flag(0x26,0);b.warp('LittlerootTown',29,24,150);b.settle();b.tap('START',4,60);cap();b.tap('DOWN',4,20);cap();b.tap('B',4,40)
b.warp('NebulaneBase',40,21,150);b.settle();b.step(100);cap();b.step(40,('UP',))
b.step(120);n=0
for i in range(170):
    b.step(26);
    if i%4==0:cap()
    if not b.lock and i>25:n+=1
    if n>2:break
    if i>2:b.tap('A',3,3)
print(b.map,b.pos,'flag',b.flag(0x26),'lock',b.lock,b.objs())
b.settle();b.step(60);cap();b.tap('START',4,90);cap();b.step(30);b.tap('RIGHT',4,20);b.tap('RIGHT',4,20);cap();b.tap('A',4,60);cap();b.tap('A',4,40);cap();b.tap('START',4,90);b.tap('B',4,60);b.step(60)
print('goto ring',b.goto((21,7)),b.pos);b.step(20,('UP',));b.step(60);cap();b.tap('A',4,60);b.tap('A',4,40);b.step(250);b.settle();print(b.map,b.pos);cap()
b.step(20,('UP',));b.step(100);b.settle(60);b.step(60);cap();print('lock',b.lock);b.tap('A',4,250);b.settle();print(b.map,b.pos);cap()
print('exit',b.goto((13,16)));b.step(40,('DOWN',));b.step(150);b.settle();print(b.map,b.pos);cap()
W=Image.new('RGB',(8*240,(len(o)+7)//8*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%8*240,i//8*160))
W.save('/tmp/fr/hqt.png');print(len(o))
