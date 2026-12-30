exec(open('story1.py').read().split("for g in(0,1):")[0])
o=[];b.flag(0x860,1);b.flag(fl('FLAG_NEXUS_DEVICE'),1);cmd(0xBEE3);cmd(0xBEE1,1590,100);[b.flag(0x867+q,1) for q in(0,2,3,4,5,6,7)];b.step(20)
def go(k,n):
    for _ in range(n):b.tap(k,16,4)
def save(f):
    n=len(o);W=Image.new('RGB',(4*245,((n+3)//4)*165))
    for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((240,160)),((i%4)*245,(i//4)*165))
    W.resize((W.width*2,W.height*2),0).save(f)
V=lambda:b.var(v('VAR_NEON_DELIVERY'))
if 'd' in sys.argv:
    C=[(21,15),(7,14),(10,30),(48,46),(60,35),(38,16),(35,37),(9,46)]
    b.warp('NeonCity',48,39,150);go('UP',1);b.tap('A',4,120);cap();[b.tap('A',4,60) for _ in range(5)];b.settle();b.step(60);cap();print('job',V())
    st=V();T0=0
    b.step(150,('DOWN',));b.step(40);cap()
    for i in range(3):
        k=V();x,y=C[k-1];m=__import__('json').load(open('/home/claude/repo/data/maps/NeonCity/map.json'))
        for dx,dy,key in((0,1,'UP'),(1,0,'LEFT'),(-1,0,'RIGHT'),(0,-1,'DOWN')):
            b.warp('NeonCity',x+dx,y+dy,120)
            if b.pos!=(x+dx,y+dy):continue
            b.step(60);b.tap(key,3,20);b.tap('A',4,70)
            if b.lock:break
        cap();[b.tap('A',4,50) for _ in range(5)];b.settle();b.step(20);cap();print(k,'->',V())
    b.warp('NeonCity',48,39,150);go('UP',1);b.tap('A',4,120);cap();[b.tap('A',4,60) for _ in range(6)];cap();[b.tap('B',4,60) for _ in range(8)];b.settle();print('end',V(),b.flag(0x4E))
    # late
    b.tap('A',4,90);[b.tap('A',4,60) for _ in range(5)];b.settle();b.wr(S['sFrames'],b'\x50\x01') if 'sFrames' in S else 0;b.step(400);cap();[b.tap('A',4,50) for _ in range(4)];b.settle();print('late',V(),b.lock)
    save('/tmp/fr/del.png');raise SystemExit
b.warp('NeonCity',42,38,150);go('UP',3);b.step(150);print('in',b.map,b.pos);cap()
def desk(pick):
    b.warp('NeonCity_Arena',6,10,150);go('LEFT',1);b.tap('A',4,120);cap();b.tap('A',4,100);b.tap('A',4,40)
    for _ in range(3):
        b.tap('A',4,60)
    return
import time
b.warp('NeonCity_Arena',6,10,150);go('LEFT',1);b.tap('A',4,120);cap()
for i in range(12):
    b.tap('A',4,50)
    if i in(2,):cap()
n=0;r=0
for i in range(4000):
    if b.ow and not b.lock and i>30:break
    if b.ow:
        if i%25==0 and r<4:cap();r+=1
        b.tap('A',4,16)
    elif F(0) in ACT:
        if n==0:cap()
        n+=1;b.wr(S['gBattleMons']+12,struct.pack('<H',53));b.wr(S['gActionSelectionCursor'],b'\0');b.step(4);b.tap('A',3,20)
    elif F(0) in MV:b.wr(S['gMoveSelectionCursor'],b'\0');b.step(4);b.tap('A',3,30)
    else:b.step(16);b.tap('B',2,2)
cap();print('novice',i,'prize',b.flag(0x4A),'nowhite',b.flag(0x4D),b.pos,b.lock)
# lose on purpose
cmd(0xBEE3);cmd(0xBEE1,1574,2);b.warp('NeonCity_Arena',6,10,150);go('LEFT',1)
for i in range(2500):
    if b.ow and not b.lock and i>30:break
    if b.ow:b.tap('A',4,16)
    elif F(0) in ACT or F(0) in MV:b.tap('A',3,20)
    else:b.step(16);b.tap('B',2,2)
cap();print('lost',i,b.map,b.pos,b.flag(0x4D),b.lock);go('DOWN',3);b.step(150);print('out',b.map,b.pos)
save('/tmp/fr/ar.png')
