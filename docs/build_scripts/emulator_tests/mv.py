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
        a=SYM['gBattleMons']+k*OFF['size'];m=b.u16(a+OFF['max']) if k==0 else (400,400,900)[LVx];b.wr(a+OFF['max'],struct.pack('<H',m));b.wr(a+OFF['hp'],struct.pack('<H',m))
    a=SYM['gBattleMons']+OFF['size'];b.wr(a+12,struct.pack('<4H',150,150,150,150));b.wr(a+6,struct.pack('<H',1))
def until(fn,n=2500,press=True):
    for i in range(n//5):
        if f(0) in fn:return True
        b.step(5)
        if press and i%24==23:b.tap('B',2,3)
    print('TIMEOUT',hex(f(0)));return False
SHOT=[];LVx=0
for i in range(8):b.flag(0x867+i,1)
def snap2(t):SHOT.append((t,np.array(b.img().convert('RGB'))))
MOVES={0:[(2,)],1:None,2:None}
names=N[line*3:line*3+3];k=(line+2)%3*3;foe=N[k:k+3]
LV=(8,34,75);USE=((2,),(1,2),((1,2,3),(0,2,3),(1,3,2))[line])

MVS=open('/home/claude/repo/include/constants/moves.h').read()
base=848+4
for s,(n,l) in enumerate(((names[0],20),(names[2],60))):
    b.on=False;b.warp('GalaxyRoute',62,45,200);b.settle();cmd(0xBEE3);cmd(0xBEE1,SP[n],l);b.step(30);cmd(0xBEE2,SP[foe[0 if s==0 else 2]],l,0);b.step(60);b.on=True
    until(ACT);LVx=s;
    a=SYM['gBattleMons'];b.wr(a+12,struct.pack('<H',base+line*2+s))
    heal();b.step(10);b.wr(SYM['gActionSelectionCursor'],b'\0');b.tap('A',3,10);until(MV,600,False);b.wr(SYM['gMoveSelectionCursor'],b'\0');b.step(20);b.tap('A',3,5)
    for i in range(24):b.step(10);snap2(n)
    if s==0:
        # now the same move from the other side
        until(ACT);heal();b.wr(SYM['gBattleMons']+140+12,struct.pack('<4H',*[base+line*2]*4));b.wr(SYM['gActionSelectionCursor'],b'\0');b.tap('A',3,10);until(MV,600,False);b.wr(SYM['gBattleMons']+12,struct.pack('<H',150));b.wr(SYM['gBattleMons']+6,struct.pack('<H',900));b.wr(SYM['gMoveSelectionCursor'],b'\0');b.step(20);b.tap('A',3,5)
        for i in range(36):
            b.step(10)
            if i>11:snap2('foe')
b.close();print(b.n/b.fps,len(SHOT))
W=Image.new('RGB',(12*240,(len(SHOT)+11)//12*160))
for i,(t,a) in enumerate(SHOT):W.paste(Image.fromarray(a),(i%12*240,i//12*160))
W.resize((W.width*2//3,W.height*2//3)).save(f'/tmp/fr/m{line}.png')
