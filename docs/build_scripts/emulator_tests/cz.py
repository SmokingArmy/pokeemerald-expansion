exec(open('new.py').read())
import sys;q=sys.argv[1]
OFF=json.load(open('off.json')) if 'json' in globals() else __import__('json').load(open('off.json'))
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
ACT={int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' HandleInputChooseAction')};MV={SYM['HandleInputChooseMove']&~1}
for i in range(8):b.flag(0x867+i,1)
def until(fn,n=500,press=True):
    for i in range(n):
        if f(0) in fn:return True
        b.step(5)
        if press and i%24==23:b.tap('B',2,3)
    print('TIMEOUT');return False
def heal():
    for k in(0,1):
        a=SYM['gBattleMons']+k*OFF['size'];m=b.u16(a+OFF['max']) if k==0 else 900;b.wr(a+OFF['max'],struct.pack('<H',m));b.wr(a+OFF['hp'],struct.pack('<H',m))
    a=SYM['gBattleMons']+OFF['size'];b.wr(a+12,struct.pack('<4H',150,150,150,150))
def save(n,c=6):
    W=Image.new('RGB',(c*240,(len(o)+c-1)//c*160))
    for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%c*240,i//c*160))
    W.save(f'/tmp/fr/cz{n}.png')
if q=='evo':
    b.warp('GalaxyRoute',62,45,200);b.settle();cmd(0xBEE3);cmd(0xBEE1,1584,40);b.step(30);cmd(0xBEE5)
    for i in range(40):
        b.step(40);cap()
        if i%2 and i>24:b.tap('A',3,3)
    save(q,8)
else:
    m,foe,me,ev,steps=dict(wl=(851,1579,1573,16,30),ri=(848,1579,1573,16,16),ec=(849,1579,1573,16,18),ve=(850,1579,1573,16,18),ne=(858,1574,1583,10,24),nv=(853,1574,1576,16,24),blk=(247,1579,1573,14,16))[q]
    b.warp('GalaxyRoute',62,45,200);b.settle();cmd(0xBEE3);cmd(0xBEE1,me,60);b.step(30);cmd(0xBEE2,foe,60,0);b.step(60);until(ACT)
    a=SYM['gBattleMons'];b.wr(a+12,struct.pack('<H',m));heal();b.step(16);cap();b.wr(SYM['gActionSelectionCursor'],b'\0');b.tap('A',3,10);until(MV,100,False);b.step(30);cap();b.tap('A',3,40)
    for i in range(steps):b.step(ev);cap()
    save(q)
