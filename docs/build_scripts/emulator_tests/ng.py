exec(open('story1.py').read().split("for g in(0,1):")[0])
from PIL import Image
import sys
o=[];b.flag(0x860,1);b.flag(fl('FLAG_NEXUS_DEVICE'),1)
def fight(who):
    for n in range(500):
        if not b.ow and F(0) in ACT:cap();break
        b.tap('A',4,16) if b.ow else b.step(10)
    mash(200);cap();print(who,b.map,b.pos,n,'lock',b.lock)
def go(k,n):
    for _ in range(n):b.tap(k,16,4)
b.warp('NeonCity',32,15,200);cap();go('UP',2);b.step(200);print('in',b.map,b.pos);cap()
cmd(0xBEE3);cmd(0xBEE1,1590,100);[b.flag(0x867+q,1) for q in(0,2,3,4,5,6,7)];b.step(20)
b.warp('NeonCity_Gym',4,17,150);go('UP',3);go('LEFT',1);fight('axel')
b.warp('NeonCity_Gym',6,12,120);go('RIGHT',4);cap();print('past gate1',b.pos);b.tap('A',4,30);fight('nilo')
b.warp('NeonCity_Gym',12,10,120);go('UP',4);cap();print('past gate2',b.pos);fight('coral')
b.warp('NeonCity_Gym',8,6,120);go('UP',1);b.tap('A',4,30);fight('ziva')
mash(60)
b.settle();cap();print('badge',b.flag(0x868),b.flag(0x49),b.lock)
b.warp('NeonCity_Gym',7,18,120);go('DOWN',3);b.step(200);print('out',b.map,b.pos);cap()
n=len(o);W=Image.new('RGB',(4*245,((n+3)//4)*165))
for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((240,160)),((i%4)*245,(i//4)*165))
W.resize((W.width*2,W.height*2),0).save('/tmp/fr/ng.png')
