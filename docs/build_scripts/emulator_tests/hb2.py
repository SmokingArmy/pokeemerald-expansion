exec(open('new.py').read())
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
ACT={int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' HandleInputChooseAction')}
av=lambda:b.rd(SYM['gPlayerAvatar'],1)[0]
cmd(0xBEE3);cmd(0xBEE1,1584,100);cmd(0xBEE6)
def fight():
    cmd(0xBEE2,16,3,0);b.step(60)
    for i in range(400):
        if f(0) in ACT:break
        b.step(5);b.tap('B',2,3) if i%20==19 else 0
    b.step(20);cap();b.wr(SYM['gActionSelectionCursor'],b'\3');b.tap('A',3,60)
    for _ in range(80):
        if b.ow:break
        b.step(20);b.tap('A',2,3)
    b.settle();b.step(60);cap()
b.warp('Route102',33,16,200);b.settle();b.tap('SELECT',4,40);print('land',av());fight();print('after battle',av())
b.step(70,('RIGHT',));b.step(20);print('water',b.pos,av());fight();print('after water battle',av())
b.tap('START',4,60);b.tap('B',4,60)
b.step(110,('LEFT',));b.step(30);print('ashore',b.pos,av());cap()
b.warp('LittlerootTown',19,34,150);print('town',av());
if not av()&4:b.tap('SELECT',4,40)
b.step(60,('UP',));b.step(150);b.settle();print('indoors',b.map,av());cap();b.step(40,('DOWN',));b.step(150);b.settle();print(b.map,av());cap()
b.warp('Route101',20,46,150);b.step(120,('DOWN',));b.step(40);print('101->town',b.map,b.pos);cap()
b.warp('Route101',18,2,150);b.step(60,('UP',));b.step(200);b.settle();print('101->Bellin',b.map,b.pos);cap()
b.warp('OldaleTown',27,3,150);b.step(60,('UP',));b.step(200);b.settle();print('Bellin->102',b.map,b.pos);cap()
W=Image.new('RGB',(5*240,(len(o)+4)//5*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%5*240,i//5*160))
W.save('/tmp/fr/hb2.png')
