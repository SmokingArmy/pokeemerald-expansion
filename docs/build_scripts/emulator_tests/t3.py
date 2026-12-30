from story import *
b=Bot('bot.gba');b.step(400);n=os.path.getsize('grove.st');b.h.retro_unserialize(open('grove.st','rb').read(),C.c_size_t(n));b.step(5);snap(b)
print(b.map,b.pos,'chapter',b.var(V))
import json
m=json.load(open(R+'data/maps/EvermereStarterGrove/map.json'));tr=[(c['x'],c['y']) for c in m['coord_events'] if 'Emerge' in c['script']];print(tr)
for t in tr:
    if b.goto(t):break
    if b.lock:break
b.step(200);snap(b);print('trigger',b.pos,b.lock);say(b,120);snap(b);print('objs',b.objs())
o=[q for q in b.objs() if not q[2]];x,y=o[0][1];x-=7;y-=7
for d,(dx,dy) in DV.items():
    if b.goto((x-dx,y-dy)):b.tap(d,4,20);break
b.tap('A',4,60);say(b,60);b.step(60);snap(b);print('party',b.party,'chapter',b.var(V),b.lock)
r=b.goto((20,28));b.move('DOWN');b.step(150);b.settle();print(r,b.map,b.pos);snap(b)
r=b.goto((19,32));print('home open',r,b.pos);b.move('UP');b.step(150);b.settle();print(b.map,b.pos)
r=b.goto((8,6)) ;print(r,b.pos);b.tap('UP',4,20);b.tap('A',4,60);say(b);snap(b);print('chapter',b.var(V));
b.goto((8,9));b.move('DOWN');b.step(150);b.settle();print(b.map,b.pos,'to bellin',b.goto((29,3)),b.pos)
for i in range(8):
    if b.map=='Route101':break
    b.move('UP')
print(b.map,b.pos);snap(b);sheet('o.png')
