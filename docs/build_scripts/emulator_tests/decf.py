exec(open('amf.py').read().split("scene('corrupted'")[0])
def talk(n):
    for i in range(n):
        q=0
        while True:
            a=b.img().tobytes();b.step(22);q+=1
            if b.img().crop((0,110,225,160)).tobytes()==Image.frombuffer('RGB',(240,160),a).crop((0,110,225,160)).tobytes() and q>3 or q>16:break
        if not b.lock:return
        b.step(26);b.tap('A',4,6)
cmd(0xBEE3);cmd(0xBEE1,1576,40);b.flag(0x860,1);b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]))
for f in(0x26,0x27,0x29):b.flag(f,1)
b.var(0x40FA,1);b.var(0x40FB,1);b.var(0x40F9,2)
import re as _r
P0=SYM['gParties'];h=lambda:[int.from_bytes(bytes(b.u32(P0+80+k).to_bytes(4,'little')),'little') for k in(0,4,8,12)]

b.warp('NebulaneBase_HQ',13,16,150);b.settle();b.step(40)
b.on=True;b.mark('in');b.step(40)
b.goto((13,13));b.goto((10,12));b.goto((9,8));b.goto((4,7));b.step(150)
b.goto((9,8));b.goto((13,8));b.goto((21,8));b.step(170)
b.goto((25,6));b.move('UP');b.tap('UP',4,20);b.tap('A',4,6);talk(6)
b.step(20);b.goto((21,12));b.step(20);b.goto((16,13));b.goto((16,15));b.tap('RIGHT',4,20)
hp=P0+86
b.wr(hp,bytes([1,0]));print('hp before',b.u32(P0+84)>>16)
b.tap('A',4,190);b.tap('A',4,4)
for _ in range(40):
    b.step(20)
    if not b.lock:break
    if _>22:b.tap('A',4,10)
print('hp after',b.u32(P0+84)>>16,'lock',b.lock);b.step(50)
b.on=False;b.close();print(b.n/b.fps,b.map,b.pos);os.rename('f.mkv','vd.mkv');os.rename('f.pcm','vd.pcm')
