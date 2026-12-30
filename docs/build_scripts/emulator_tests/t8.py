import sys;sys.argv=['x'];exec(open('/home/claude/emu/warps.py').read().split("sel=sys")[0])
def say(n=40,key='A'):
    for _ in range(n):
        for _ in range(10):
            b.step(5)
            if b.ow and not b.lock:
                b.step(20)
                if b.ow and not b.lock:return
        b.tap(key,4,8)
print('party',b.party);H='Route102_OldMansHouse'
def talk():
    b.warp(H,3,4);b.settle();b.tap('RIGHT',4,20);b.tap('A',4,40)
b.flag(0x44,0);talk();say(key='B');print('said no: gift flag',b.flag(0x44),'party',b.party)
PA=SYM['gParties']
def strong():b.wr(PA+0x56,struct.pack('<7H',900,900,900,900,900,900,900));b.wr(PA+0x50,b'\0\0\0\0')
mon=b.rd(PA,100)
def strong6():
    b.wr(PA,mon);b.wr(PA+0x50,b'\0\0\0\0');strong();q=b.rd(PA,100)
    for i in range(1,6):b.wr(PA+100*i,q)
K=['A','A','B','A','A','DOWN','A']
def mash(n):
    for i in range(n):
        dead=b.u16(PA+0x56)==0
        b.tap((['DOWN','A','A','B','B','B'] if dead and i%30<6 else ['A','A','B']*2)[i%6],4,34)
        if i>20 and b.ow and not b.lock:return i
    return -1

for i in range(1,6):b.wr(PA+100*i,mon)
b.wr(SYM['gPartiesCount'],bytes([6]));b.flag(0x44,0);talk()
for _ in range(40):
    b.step(50)
    if b.ow and not b.lock:break
    S.append(b.img()) if _ in(8,11,14,17) else None;b.tap('A',4,6)
print('full party: flag',b.flag(0x44),'party',b.party,'lock',b.lock)
# wild + trainer battle to the end
strong6();b.warp('GalaxyRoute',62,42);b.settle();print('before battle',b.party)
for i in range(4):
    if not b.move('UP') or b.lock:break
t0=b.frames
print('orion',mash(700))
b.step(100);S.append(b.img());[b.tap('A',4,60) for _ in range(6)];b.settle();print('battle over after',(b.frames-t0)//60,'s',b.map,b.pos,'lock',b.lock)
# items
for c in((21,62),(31,46),(9,28),(61,62)):
    j=[o for o in JS['GalaxyRoute']['object_events'] if 'ITEM_BALL' in o['graphics_id']]
for o in j:
    for d,(dx,dy) in DV.items():
        p=(o['x']-dx,o['y']-dy);b.warp('GalaxyRoute',*p);b.settle()
        if b.pos==p and p in b.open_():
            n0=len(b.objs());b.tap(d,4,20);b.tap('A',4,120);S.append(b.img());say();ok=not any(q[1]==(o['x']+7,o['y']+7) for q in b.objs());print('item',(o['x'],o['y']),'picked up' if ok else 'STILL THERE');break
W=Image.new('RGB',(5*240,(len(S)+4)//5*160))
for i,q in enumerate(S):W.paste(q,(i%5*240,i//5*160))
W.save('w.png')

for m,sc in(('GalaxyRoute','Nova'),('GalaxyRoute','Lyra')):
    o=next(q for q in JS[m]['object_events'] if sc in q['script'])
    for d,(dx,dy) in DV.items():
        p=(o['x']-dx,o['y']-dy);strong6();b.warp(m,*p);b.settle(200)
        if b.pos==p and p in b.open_():
            b.tap(d,4,20);b.tap('A',4,60)
            i=mash(600)
            print(sc,'battle finished' if b.ow and not b.lock else 'STUCK',i);break
