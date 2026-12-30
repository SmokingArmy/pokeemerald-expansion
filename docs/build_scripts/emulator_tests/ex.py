exec(open('new.py').read())
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]))
for m,x,y in(('OldaleTown',23,35),('OldaleTown',24,6),('OldaleTown',5,22),('OldaleTown',44,22),('OldaleTown',43,32),('Route101',23,6)):
    b.warp(m,x,y,100);b.step(150);cap();print(m,b.map,b.pos)
b.warp('OldaleTown',24,7,150);b.step(40,('UP',));b.step(200);b.settle();print('N->',b.map,b.pos);b.step(30,('DOWN',));b.step(200);b.settle();print('back',b.map,b.pos)
b.warp('Route101',23,7,150);b.step(40,('UP',));b.step(200);b.settle();print('101->',b.map,b.pos);b.step(30,('DOWN',));b.step(200);b.settle();print('back',b.map,b.pos)
b.step(160);cap()
cmd(0xBEE3);cmd(0xBEE1,1584,100);b.step(60);b.wr(SYM['gTestBox'],struct.pack('<5H',0xBEE2,16,3,0,0));
for k in range(9):b.step(14);cap()
W=Image.new('RGB',(4*242,4*162))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%4*242,i//4*162))
W.resize((1452,972),0).save('/tmp/fr/ex.png')
