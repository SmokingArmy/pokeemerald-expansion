exec(open('new.py').read())
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]));b.flag(0x860,1);b.flag(0x861,1);cmd(0xBEE3)
for m in(1587,1586,1585,1576,1573):cmd(0xBEE1,m,30);b.step(20)
b.warp('GalaxyRoute',62,45,200);b.settle();b.step(60);b.tap('START',4,60);b.tap('A',4,300);
# jump to the custom Pokemon: scroll by 7 with RIGHT
for _ in range(30):b.tap('RIGHT',4,16)
for _ in range(20):b.tap('RIGHT',4,16)
b.step(60);cap()
b.tap('A',4,260);cap()
for i in range(5):b.tap('RIGHT',4,30);b.tap('A',4,240);cap()
b.tap('B',4,200);b.tap('SELECT',4,200);cap()
W=Image.new('RGB',(3*480,((len(o)+2)//3)*320))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((480,320),0),(i%3*480,i//3*320))
W.save('/tmp/fr/dex.png')
