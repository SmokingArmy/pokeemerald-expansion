exec(open('trip.py').read().split("\nif __name__=='__main__'")[0])
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
ACT={int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' HandleInputChooseAction')}
cmd(0xBEE3);cmd(0xBEE1,1584,30)
def go(t):
    for _ in range(120):
        if b.pos==t or b.lock:return b.pos==t
        r=b.path(t)
        if not r:print('nopath',b.pos,t);return False
        p=b.pos
        for _ in range(20):
            b.step(1,(r[0],))
            if b.pos!=p:break
        b.step(14)
    return b.pos==t
def talk(d,n=1):
    b.tap(d,3,10);b.tap('A',4,200);cap()
    for _ in range(14):
        if not b.lock:break
        b.tap('A',4,110)
    b.settle();b.step(20)
# door of the hangar
b.warp('NebulaneBase',58,16,150);cap();b.step(70,('UP',));b.step(200);b.settle();cap();print('through door',b.map,b.pos)
b.step(60,('DOWN',));b.step(200);b.settle();cap();print('back out',b.map,b.pos)
# ship is on Nebulane: Verdant's pad is empty and the surveyor calls it
b.warp('VerdantExpanse',21,24,200);print('loc',V(0x40FD));go((22,23));cap()
b.tap('UP',3,10);b.tap('A',4,320);cap();b.tap('A',4,100);b.tap('A',4,300);cap();b.tap('A',4,300);b.settle();b.step(60);cap();print('called',b.map,b.pos,V(0x40FD))
go((22,23));talk('UP');print('drone path',go((34,28)));talk('UP');cap();print('drone flag',b.flag(0x2B))
go((22,23));talk('UP');cap();print('reward',b.flag(0x2C))
print('stone',go((11,38)));talk('UP');print('pond',go((9,16)) or b.pos);print('item1',go((28,45)) or b.pos);print('ranger',go((20,46)));talk('DOWN')
for t in((8,30),(26,42),(36,31),(31,20),(17,8),(38,8),(6,18),(37,38),(15,45)):print(t,go(t),end=' ')
print();go((8,31));n=0
while b.ow and n<60:
    for d in('RIGHT','LEFT'):b.step(16,(d,))
    n+=1
b.step(200);cap();b.step(200);cap();print('battle',not b.ow)
n=len(o);W=Image.new('RGB',(5*360,(n+4)//5*240))
for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((360,240)),(i%5*360,i//5*240))
W.save('/tmp/fr/vt.png')
