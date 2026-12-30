exec(open('sig.py').read())
b.var(0x40FB,1);cmd(0xBEE3);cmd(0xBEE1,65,60)
for i in range(8):b.flag(0x867+i,1)
b.warp('DrescoCity',32,48,300);b.tap('UP',6,20);b.tap('A',6,30)
for k in range(120):
    if k%6==0:cap()
    b.tap('A',4,30)
    if k>9 and b.ow and not b.lock:break
st('trey done %d'%k);b.step(60);cap();b.settle();b.step(60);st('closed')
b.warp('DrescoCity',10,17,300);go('UP',2);b.step(150);go('UP',4);b.tap('UP',6,20);b.tap('A',6,30);say(60,every=8);st('nurse')
b.warp('DrescoCity_Mart',2,3,240);b.tap('LEFT',6,20);b.tap('A',6,120);b.tap('A',6,200);cap()
sheet('/tmp/fr/dres2.png',c=7,z=1)
