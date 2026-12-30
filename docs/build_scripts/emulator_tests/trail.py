exec(open('new.py').read())
import sys
for n in('CINDEROID','ABYSLUNE','FLORASTRA'):
    b.warp('DrescoCity_RedDoor_1F',5,5,150);b.settle();cmd(0xBEE3);cmd(0xBEE1,SP[n],30);b.warp('LittlerootTown',29,8,200);b.settle();b.step(40)
    for k in('DOWN','DOWN','DOWN','LEFT','LEFT','UP','UP','RIGHT'):b.move(k);cap()
W=Image.new('RGB',(8*240,3*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%8*240,i//8*160))
W.save('/tmp/fr/tr.png')
