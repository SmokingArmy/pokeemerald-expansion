exec(open('new.py').read())
b.wr(b.u32(SYM['gSaveBlock2Ptr']),bytes([0xC5,0xBB,0xC3,0xFF]+[0xFF]*4));b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]))
import subprocess
P=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 240x160 -r 30 -i - -vf scale=1200:800:flags=neighbor -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart /mnt/user-data/outputs/evermere_lake_rift.mp4'.split(),stdin=subprocess.PIPE)
_s=b.step;REC=[0,0]
def step(n=1,keys=()):
    for _ in range(n):
        _s(1,keys)
        if REC[0]:
            REC[1]+=1
            if REC[1]%2==0:P.stdin.write(np.array(b.img().convert('RGB')).tobytes())
b.step=step
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
ACT={int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' HandleInputChooseAction')}
for i in range(8):b.flag(0x867+i,1)
for q in(0x26,0x27,0x29,0x860):b.flag(q,1)
cmd(0xBEE3);cmd(0xBEE1,1574,24);b.var(0x4083,5);b.var(0x40FA,1);b.var(0x40FB,1)
b.warp('LittlerootTown',29,44);b.settle();b.step(60);REC[0]=1
def walk(t):
    for _ in range(80):
        if b.pos==t or b.lock:return
        r=b.path(t)
        if not r:print('nopath',b.pos,t);return
        p=b.pos
        for _ in range(20):
            b.step(1,(r[0],))
            if b.pos!=p:break
        b.step(14,(r[0],) if len(r)>1 else ())
for i in range(11):
    p=b.pos
    for _ in range(20):
        b.step(1,('DOWN',))
        if b.pos!=p:break
    b.step(14,('DOWN',))
walk((22,17));walk((29,18));walk((29,11));b.step(20)
def ow():return (b.u32(SYM['gMain']+4)&~1)==SYM['CB2_Overworld']
t=0
while ow() and t<3000:
    b.step(10);t+=10
    if t%150==0:b.tap('A',4,2)
t=0
while f(0) not in ACT and t<1500:
    b.step(10);t+=10
    if t%120==0:b.tap('A',3,3)
def hit():
    b.tap('A',3,24);b.wr(SYM['gMoveSelectionCursor'],b'\1');b.step(16);b.tap('A',3,10)
b.step(40);hit();t=0
while not ow() and t<4000:
    b.step(10);t+=10
    if t%80==0 and f(0) not in ACT:b.tap('B',3,3)
    if f(0) in ACT:b.step(20);hit()
t=0
while t<4200:
    b.step(10);t+=10
    if t%160==0:b.tap('A',4,2)
    if t>900 and b.ow and not b.lock:break
b.step(60);REC[0]=0;P.stdin.close();print(P.wait(),b.map,b.var(0x40FC),REC[1]/60)
