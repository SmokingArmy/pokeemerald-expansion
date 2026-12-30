exec(open('new.py').read())
S2={l.split()[2]:int(l.split()[0],16) for l in open('bot.sym') if len(l.split())==3}
b.flag(0x860,1);o=[]
def door(x,y,n):
    b.warp('NeonCity',x,y+1,150);b.settle();cap();b.step(30,('UP',));b.step(150);cap();print(n,b.map,b.pos)
door(18,52,'center')
b.step(16*5,('UP',));b.step(20);cap()
cmd(0xBEE1,SP['CINDRITE'],20);b.tap('A',4,120);cap();b.tap('A',4,60);b.tap('A',4,120);b.step(120);cap();
for i in range(25):b.tap('A',4,40);
b.settle();print('free',b.lock)
b.warp('NeonCity_PokemonCenter',10,3,150);b.tap('UP',4,20);b.tap('A',4,100);cap();[b.tap('B',4,60) for _ in range(6)]
b.warp('NeonCity_PokemonCenter',6,8,150);b.step(40,('DOWN',));b.step(150);cap();print('out',b.map,b.pos)
door(41,52,'mart');b.warp('NeonCity_Mart',3,4,150);b.tap('LEFT',4,20);b.tap('A',4,100);b.tap('A',4,100);cap();[b.tap('B',4,60) for _ in range(6)]
b.warp('NeonCity_Mart',10,6,150);b.tap('UP',4,20);b.tap('A',4,120);cap();b.tap('A',4,100);b.tap('A',4,60);b.tap('A',4,120);cap();[b.tap('B',4,60) for _ in range(8)]
b.warp('NeonCity_Mart',4,7,150);b.step(40,('DOWN',));b.step(150);print('out',b.map,b.pos)
door(42,27,'arcade');b.warp('NeonCity_Arcade',4,5,150);cap();b.warp('NeonCity_Arcade',7,4,150);b.tap('UP',4,20);b.tap('A',4,160);cap();b.tap('A',4,100);b.tap('A',4,60)
g=lambda:struct.unpack('<I',b.rd(S2['sFlight'],4))[0]
for i in range(20):
    if g():break
    b.step(20)
b.step(60);print('flight',bool(g()))
import random;random.seed(1);k='LEFT'
for i in range(400):
    if not g():break
    if i%6==0:k=random.choice(('LEFT','RIGHT','UP','DOWN'))
    b.step(12,('A',k));
    if i in(3,14,28,45,70,100,140,180,240):cap()
    if i%60==59:b.tap('A',2,2)
print('ended',bool(g()),'best',b.var(0x405C));b.step(200);cap()
b.tap('A',4,100);cap();b.tap('DOWN',4,10);b.tap('A',4,120);cap();[b.tap('A',4,60) for _ in range(4)];b.settle()
b.var(0x405C,600);b.warp('NeonCity_Arcade',13,10,150);b.tap('UP',4,20);b.tap('A',4,120);cap();[b.tap('A',4,120) for _ in range(6)];cap();print('prize',b.flag(0x3D),b.lock)
b.warp('NeonCity_Arcade',7,10,150);b.step(40,('DOWN',));b.step(150);print('out',b.map,b.pos)
n=len(o);W=Image.new('RGB',(6*240,-(-n//6)*160))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%6*240,i//6*160))
W.save('/tmp/fr/nin.png')
