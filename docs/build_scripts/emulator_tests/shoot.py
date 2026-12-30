from film import *
b=Film('bot.gba');print(b.sr,b.fps);NS=SYM['CB2_NamingScreen'];V=0x4083
b.step(300);b.tap('START',6,150);b.on=True;b.mark('new game')
for i in range(200):
    if b.cb2()==NS:
        b.step(60);b.tap('START',4,40);b.tap('A',4,120);continue
    b.tap('A',4,100)
    if b.ow and '_2F' in b.map:break
b.step(90);b.mark('woke up')
b.goto((3,4));b.move('LEFT');b.step(20);b.say(6);print('after stairs',b.pos,b.lock)
b.goto((3,4));b.tap('UP',4,20);b.tap('A',4,150);b.tap('A',4,120);b.tap('A',4,150)
for _ in range(8):
    b.tap('A',4,70);b.tap('LEFT',4,20);b.tap('A',4,120)
    if b.flag(0x51):break
print('clock',b.flag(0x51),round(b.n/b.fps))
b.say(12);assert b.flag(0x51) and not b.lock,(b.lock,b.pos)
b.goto((3,4));b.move('LEFT')
for k in('LEFT','DOWN','UP'):
    if '2F' in b.map:b.step(24,(k,));b.step(90)
assert '1F' in b.map
b.mark('mom');b.step(60);b.say();b.goto((8,9));b.move('DOWN');b.step(110);b.settle();b.mark('evermere');b.goto((29,4))
b.on=False
for _ in range(12):
    if b.map!='LittlerootTown':break
    b.move('UP')
assert b.map=='Route101',b.pos
b.goto((22,0));b.step(150);b.settle();b.goto((11,23));b.on=True;b.mark('bellin store');b.goto((11,21));b.move('UP');b.step(110);b.settle();b.goto((3,3));b.tap('LEFT',4,20);b.tap('A',4,30);b.say()
b.on=False;b.goto((3,7));b.move('DOWN');b.step(120);b.settle();b.goto((23,36));b.step(150);b.settle();b.goto((19,48))
for _ in range(12):
    if b.map=='LittlerootTown':break
    b.move('DOWN')
assert b.map=='LittlerootTown'
b.goto((29,7));b.step(200);b.on=True;b.mark('blocker');b.goto((29,12));b.say();b.step(30);b.mark('portal walk');b.goto((12,6));b.mark('portal')
for _ in range(4):
    if b.lock or not b.move('LEFT'):break
b.say();b.goto((9,6))
b.move('UP');b.step(200);b.settle();b.mark('grove')
for t in((17,13),(18,13)):
    if b.goto(t) or b.lock:break
b.say(120);b.mark('pick');o=[q for q in b.objs() if not q[2]];x,y=o[1][1];x-=7;y-=7
for d,(dx,dy) in DV.items():
    if b.goto((x-dx,y-dy)):b.tap(d,4,20);break
b.tap('A',4,30);b.say();b.step(60);print('party',b.party,'ch',b.var(V))
def cut(m,x,y,t,w=200):
    b.on=False;b.warp(m,x,y,w);b.settle();b.on=True;b.mark(t);b.step(30)
b.var(V,5)
cut('Route102',51,24,'route 102');b.goto((57,7));b.move('UP');b.step(100);b.settle();b.goto((3,4));b.tap('RIGHT',4,20);b.tap('A',4,30)
for _ in range(60):
    b.step(105)
    if b.flag(0x44) or (b.ow and not b.lock):break
    if b.party>1:b.tap('B',4,10)
    else:b.tap('A',4,10)
b.say()
cut('DrescoCity',52,40,'dresco');b.goto((38,41));w=[q for q in json.load(open(R+'data/maps/DrescoCity/map.json'))['warp_events']][0]
cut('DrescoCity',w['x'],w['y']+4,'red door');b.goto((w['x'],w['y']+1));b.move('UP');b.step(110);b.settle()
b.var(0x40F9,0);cut('DrescoCity_RedDoor_2F',6,5,'bookcase');b.goto((6,3));b.tap('UP',4,20)
for _ in range(20):
    b.tap('A',4,95)
    if b.var(0x40F9)==1 and b.ow and not b.lock:break
b.goto((5,2));b.move('UP');b.step(130);b.settle();b.mark('lab')
for _ in range(6):
    if not b.move('UP') or b.lock:break
b.say();b.goto((7,6));b.move('UP');b.move('UP');b.step(200);b.settle();b.mark('galaxy '+b.map)
import json as j_
b.close();json.dump(dict(sr=b.sr,fps=b.fps,marks=b.marks),open('film.json','w'))
