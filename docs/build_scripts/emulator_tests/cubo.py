exec(open('new.py').read())
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]))
for i in range(8):b.flag(0x867+i,1)
for m in(1585,1586,1587):
    cmd(0xBEE3);cmd(0xBEE1,m,30);b.warp('GalaxyRoute',62,45,200);b.settle()
    for d in('LEFT','RIGHT','UP','DOWN'):b.step(34,(d,));b.step(16);cap()
cmd(0xBEE3)
for m in(1585,1586,1587):cmd(0xBEE1,m,30);b.step(20)
b.warp('EvermereTown',12,12,150) if 0 else None
b.settle();b.tap('START',4,60);cap();b.tap('DOWN',4,20);cap();b.tap('A',4,120);cap();b.tap('A',4,60);b.tap('A',4,120);cap();b.tap('RIGHT',4,60);cap();b.tap('RIGHT',4,60);cap();b.tap('DOWN',4,60);cap()
W=Image.new('RGB',(5*240,((len(o)+4)//5)*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%5*240,i//5*160))
W.save('/tmp/fr/cubo.png');print(len(o))
