from film import *
b=Film('bot.gba','u.sav');b.step(300);b.tap('START',6,90)
for _ in range(3):b.tap('A',6,200)
b.step(300);b.var(0x4083,5);b.var(0x4092,7);b.flag(0x860,1);b.var(0x40F9,2)
NB=json.load(open('nb.json' if os.path.exists('nb.json') else '/home/claude/w/nb/nb.json'));P={k:tuple(v) for k,v in NB['P'].items()};D={k:tuple(v) for k,v in NB['D'].items()};PS=set()
for v in P.values():PS|={v,(v[0]+1,v[1])}
def cut(m,x,y,t):
    b.on=False;b.warp(m,x,y,200);b.settle();b.step(150);b.on=True;b.mark(t);b.step(20)
def to(p,n=80):
    for _ in range(4):
        if b.goto(p,avoid=PS if 'Neb' in b.map else (),tries=n):return
        if not b.ow:
            for _ in range(60):
                b.tap('A',4,40)
                if b.ow and not b.lock:break
cut('DrescoCity_RedDoor_Lab',7,7,'portal');b.goto((7,5)) or 0
for _ in range(4):
    if 'Lab' not in b.map or b.lock:break
    b.move('UP')
if 'Lab' in b.map and not b.lock:b.tap('UP',4,20);b.tap('A',4,30)
b.say(8)
b.step(150);b.settle();print(b.map,b.pos);b.mark('galaxy');to((24,56),11)
cut('GalaxyRoute',14,37,'islands');to((14,31))
cut('GalaxyRoute',62,42,'orion')
t=b.n
for _ in range(6):
    if b.lock or not b.ow:break
    b.move('UP');print(b.pos,b.lock)
while b.n-t<60*24:
    b.step(100);b.tap('A',4,6)
cut('GalaxyRoute',56,14,'gate') if 0 else None
b.close();json.dump(dict(sr=b.sr,fps=b.fps,marks=b.marks),open('p2.json','w'));os.rename('f.mkv','p2.mkv');os.rename('f.pcm','p2.pcm')
