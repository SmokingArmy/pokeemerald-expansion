exec(open('new.py').read())
import sys
SPX=int(sys.argv[1])
b.warp('DrescoCity_RedDoor_1F',5,5,150);b.settle();cmd(0xBEE3);cmd(0xBEE1,SPX,30);b.warp('LittlerootTown',29,8,200);b.settle();b.step(40)
for k in('DOWN','DOWN','DOWN','LEFT','LEFT','LEFT','UP','UP','RIGHT','RIGHT'):b.move(k);cap();b.step(5);cap()
b.step(20);cap();b.step(30);cap();b.step(30);cap();cap()
W=Image.new('RGB',(6*240,4*160))
for i,s in enumerate(o[:24]):W.paste(Image.fromarray(s),(i%6*240,i//6*160))
W.save('/tmp/fr/omt%d.png'%SPX)
