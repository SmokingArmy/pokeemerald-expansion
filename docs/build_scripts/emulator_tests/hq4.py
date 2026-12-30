exec(open('new.py').read())
gp=b.u32(SYM['gSaveBlock2Ptr'])+8
cmd(0xBEE3);cmd(0xBEE1,1579,40)
for f in(0x26,0x27,0x29):b.flag(f,1)
b.var(0x40FA,1);b.var(0x40FB,1);b.var(0x40F9,2);b.flag(0x860,1)
for m,x,y in(('LittlerootTown',29,24),('NebulaneBase_HQ',9,8)):
    for g in(0,1):b.wr(gp,bytes([g]));b.warp(m,x,y,150);b.settle();b.step(120);cap()
o.clear();b.wr(gp,bytes([0]));b.warp('NebulaneBase_HQ',9,8,150);b.settle();b.tap('START',4,90);b.tap('RIGHT',4,30);b.tap('DOWN',4,30);cap();b.tap('A',4,90);cap();b.tap('A',4,60);cap();b.tap('B',4,40);b.tap('DOWN',4,30);b.tap('A',4,60);cap()
W=Image.new('RGB',(4*480,(len(o)+3)//4*320))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((480,320),0),(i%4*480,i//4*320))
W.save('/tmp/fr/hq3.png');print(len(o))
