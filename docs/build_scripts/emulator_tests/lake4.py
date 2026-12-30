exec(open('new.py').read())
import os;G_=int(os.environ.get("G","1"));b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([G_]))
for q in(0x26,0x27,0x28,0x29,0x860):b.flag(q,1)
cmd(0xBEE3);cmd(0xBEE1,1580,14);b.var(0x4083,5);b.var(0x40FC,1);b.var(0x40FB,1);b.var(0x40FA,2)
def face(k):b.tap(k,2,14)
def say_():
    b.tap('A',4,110);cap()
    for _ in range(40):
        if not b.lock:break
        b.tap('B',4,24)
    b.step(20)
b.warp('LittlerootTown',29,50);b.settle();cap()
for i in range(16):b.move('DOWN')
cap();print(b.map,b.pos)
def at(x,y,k):
    r=b.goto((x,y));face(k);print((x,y),r,b.pos);say_()
at(31,8,'UP')
at(26,15,'LEFT')
at(35,21,'UP')
at(36,21,'UP')
at(34,18,'UP')
at(14,15,'UP')
at(17,20,'LEFT')
at(24,21,'LEFT')
b.goto((20,34));
b.goto((18,35));b.move('DOWN');b.step(60);cap()
for _ in range(20):
    if not b.lock:break
    b.tap('B',4,24)
print('south',b.map,b.pos)
b.goto((22,3))
for i in range(8):b.move('UP')
b.step(60);cap();print('back',b.map,b.pos,'weather',b.rd(SYM['gWeather']+0x6d0,1) if 0 else '')
c=5;W=Image.new('RGB',(c*384,((len(o)+c-1)//c)*256))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((384,256),0),(i%c*384,i//c*256))
W.save('/tmp/fr/lk4.png')
