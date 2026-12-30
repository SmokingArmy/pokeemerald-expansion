exec(open('new.py').read())
o=[]
for g,h in((0,'LittlerootTown_BrendansHouse_1F'),(1,'LittlerootTown_MaysHouse_1F')):
    for st,sp in enumerate(('ASTROBUD','CINDRITE','DEWLUNE')):
        if g and st:continue
        b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.flag(0x51,1);b.flag(0x860,1);b.var(0x4083,4);b.var(0x4092,7);b.var(0x4023,st);cmd(0xBEE3);cmd(0xBEE1,SP[sp],5)
        b.settle();b.warp(h,8,8,200);b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.step(16,("UP",));n=0
        for i in range(75):
            b.step(100)
            if not b.lock:break
            (i in(4,6,8,9)) and cap()
            n+=1;b.tap('A',4,16)
        print(h,sp,'steps',n,'free',not b.lock,'chapter',b.var(0x4083),b.flag(0x2F))
W=Image.new('RGB',(4*250,-(-len(o)//4)*166))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%4*250,i//4*166))
W.save('/tmp/fr/momt.png');print(len(o))
