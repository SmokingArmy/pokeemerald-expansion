exec(open('new.py').read())
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]));b.flag(0x860,1)
for i in range(8):b.flag(0x867+i,1)
ic=[]
for k in range(3):
    cmd(0xBEE3)
    for m in range(5):cmd(0xBEE1,1588+m*3+k,30);b.step(16)
    b.warp('GalaxyRoute',62,45,200);b.settle();b.step(40);b.tap('START',4,60);b.tap('A',4,170);cap()
    if k==2:b.tap('A',4,60);b.tap('A',4,200);cap();b.tap('B',4,100)
    b.tap('B',4,120);b.tap('B',4,60);b.settle()
for m in(0,3,6,9,12,2,5,8,11,14):
    cmd(0xBEE3);cmd(0xBEE1,1588+m,30);b.warp('GalaxyRoute',62,45,150);b.settle();b.step(34,('LEFT',));b.step(34,('RIGHT',));b.step(30);cap()
W=Image.new('RGB',(5*360,((len(o)+4)//5)*240))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((360,240),0),(i%5*360,i//5*240))
W.save('/tmp/fr/fv.png')
