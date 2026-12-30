import sys
src=open('new.py').read().replace('"Bot(\'bot.gba\',\'u.sav\')"','"Film(\'bot.gba\',\'u.sav\')"').replace("Bot('bot.gba','u.sav')","Film('bot.gba','u.sav')")
from film import *
src=src.replace("Film('bot.gba','u.sav')\",\"Film","Film('bot.gba','u.sav')\",\"Film")
exec(src.replace(".replace('from film import *','')",".replace('from film import *','')"))
line=int(sys.argv[1]);OFF=json.load(open('off.json'))
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
ACT={int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' HandleInputChooseAction')};MV={SYM['HandleInputChooseMove']&~1}
def heal():
    for k in(0,1):
        a=SYM['gBattleMons']+k*OFF['size'];m=b.u16(a+OFF['max']) if k==0 else (60,260,650)[s];b.wr(a+OFF['max'],struct.pack('<H',m));b.wr(a+OFF['hp'],struct.pack('<H',m))
    a=SYM['gBattleMons']+OFF['size'];b.wr(a+12,struct.pack('<4H',150,150,150,150));b.wr(a+6,struct.pack('<H',1))
def until(fn,n=2500,press=True):
    for i in range(n//5):
        if f(0) in fn:return True
        b.step(5)
        if press and i%24==23:b.tap('B',2,3)
    print('TIMEOUT',hex(f(0)));return False
SHOT=[]
for i in range(8):b.flag(0x867+i,1)
def snap2(t):SHOT.append((t,np.array(b.img().convert('RGB'))))
MOVES={0:[(2,)],1:None,2:None}
names=N[line*3:line*3+3];k=(line+2)%3*3;foe=N[k:k+3]
LV=(8,34,75);USE=((2,),(1,2),((1,2,3),(0,2,3),(1,3,2))[line])
for s,n in enumerate(names):
    b.on=False;b.warp('DrescoCity_RedDoor_1F',5,5,150);b.settle();cmd(0xBEE3);cmd(0xBEE1,SP[n],LV[s])
    b.warp('LittlerootTown',29,8,200);b.settle();b.step(60);b.move('DOWN');b.on=True;b.mark(n+' walk')
    for k in('DOWN','LEFT','LEFT','DOWN','RIGHT','RIGHT','RIGHT','UP','UP','LEFT'):b.move(k)
    snap2(n);b.step(20)
    # turn round and greet it
    b.tap('RIGHT',2,24);b.mark('cry');b.tap('A',4,150);snap2(n+' talk')
    for _ in range(8):
        if not b.lock:break
        b.tap('A',4,60)
    b.on=False
    b.warp('GalaxyRoute',62,45,200);b.settle();b.step(30)
    cmd(0xBEE2,SP[foe[s]],LV[s],0);b.step(60);b.on=True;b.mark(n+' battle')
    for u in USE[s]:
        if not until(ACT):break
        heal();b.step(16);snap2(n+' ready');b.wr(SYM['gActionSelectionCursor'],b'\0');b.tap('A',3,10);until(MV,600,False)
        b.wr(SYM['gMoveSelectionCursor'],bytes([u]));b.step(26);b.tap('A',3,5);b.mark(f'move {u}')
        for i in range(14):
            b.step(16)
            if i in(5,8,11):snap2(n+f' m{u}')
    until(ACT);b.step(30);b.on=False
    heal();b.wr(SYM['gActionSelectionCursor'],b'\3');b.tap('A',3,60)
    for _ in range(60):
        if b.ow:break
        b.step(20);b.tap('A',2,3)
        if f(0) in ACT:b.wr(SYM['gActionSelectionCursor'],b'\3');b.tap('A',3,60)
    b.settle()
b.close();print(b.n/b.fps,b.sr)
W=Image.new('RGB',(6*320,(len(SHOT)+5)//6*214))
for i,(t,a) in enumerate(SHOT):W.paste(Image.fromarray(a).resize((320,213),0),(i%6*320,i//6*214))
W.save(f'/tmp/fr/v{line}.png');os.rename('f.mkv',f'v{line}.mkv');os.rename('f.pcm',f'v{line}.pcm');json.dump(dict(sr=b.sr,fps=b.fps,marks=b.marks),open(f'v{line}.json','w'))
