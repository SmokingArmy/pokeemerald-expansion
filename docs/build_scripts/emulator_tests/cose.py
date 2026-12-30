exec(open('new.py').read())
OFF=dict(hp=42,max=46,size=140);f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
ACT={int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' HandleInputChooseAction')};MV=SYM['HandleInputChooseMove']&~1
for i in range(8):b.flag(0x867+i,1)
for n,l in((1583,15),(1584,35)):
    b.warp('GalaxyRoute',62,45,200);b.settle();cmd(0xBEE3);cmd(0xBEE1,n,l);b.step(30);cmd(0xBEE2,242,90);b.step(60)
    for i in range(500):
        if f(0) in ACT:break
        b.step(5)
        if i%20==19:b.tap('B',2,3)
    a=SYM['gBattleMons']+140;b.wr(a+42,struct.pack('<H',1));b.wr(a+6,struct.pack('<H',1));b.wr(a+4,struct.pack('<H',1));b.wr(SYM['gBattleMons']+6,struct.pack('<H',900));b.wr(a+12,struct.pack('<4H',150,150,150,150));b.wr(SYM['gBattleMons']+12,struct.pack('<H',129))
    b.wr(SYM['gActionSelectionCursor'],b'\0');b.tap('A',3,30);b.wr(SYM['gMoveSelectionCursor'],b'\0');b.tap('A',3,10);last=None
    for i in range(900):
        b.step(12);x=np.array(b.img().convert('RGB')).astype(int)
        if i%14==13:
            if last is None or abs(x-last).mean()>6:cap();last=x;print(i,hex(b.u32(SYM['gMain']+4)))
            b.tap('A',2,3)
        if b.ow and i>60 and b.cb2 if 0 else (b.ow and i>60):
            b.step(120)
            if b.ow:break
    print(n,b.party,'->',b.objs()[-1] if b.objs() else '')
W=Image.new('RGB',(8*240,(len(o)+7)//8*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%8*240,i//8*160))
W.save('/tmp/fr/cose.png')
