exec(open('amf.py').read().split("scene('corrupted'")[0])
def talk(n):
    for i in range(n):
        q=0
        while True:
            a=b.img().tobytes();b.step(22);q+=1
            if b.img().crop((0,110,225,160)).tobytes()==Image.frombuffer('RGB',(240,160),a).crop((0,110,225,160)).tobytes() and q>3 or q>16:break
        if not b.lock:return
        b.step(26);b.tap('A',4,6)
cmd(0xBEE3);cmd(0xBEE1,1576,40);b.flag(0x860,1);b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]));b.warp('NebulaneBase',40,22,150);b.settle();b.step(60)
b.on=True;b.mark('door');b.step(20)
for _ in range(60):
    b.step(2,('UP',))
    if b.map!='NebulaneBase':break
talk(60)
b.step(20);b.tap('START',4,110);b.tap('RIGHT',4,24);b.tap('DOWN',4,40);b.tap('A',4,150);b.tap('START',4,80);b.tap('B',4,40)
b.settle();b.goto((19,9));b.goto((21,7));b.step(60);b.goto((7,7));b.step(20);b.move('UP');b.step(100)
b.on=False;b.close();print(b.n/b.fps,b.map,b.pos);os.rename('f.mkv','vq.mkv');os.rename('f.pcm','vq.pcm');print(b.sr)
