from story import *
b=room();clock(b);down(b);say(b);b.step(200);snap(b);print('after mom: chapter',b.var(V),b.map,b.pos,'locked',b.lock)
print('leave house',b.goto((8,9)),b.map,b.pos)
if '1F' in b.map:b.move('DOWN');b.step(100)
b.settle();b.step(60);snap(b);print(b.map,b.pos)
r=b.goto((29,4));print('to north bridge',r,b.map,b.pos,b.lock)
for i in range(60):
    if b.map!='LittlerootTown':break
    if not b.move('UP'):print('stuck',b.pos,b.lock);say(b);break
b.step(60);snap(b);print(b.map,b.pos)
r=b.goto((22,0));b.step(150);b.settle();print('r101 top',r,b.map,b.pos);snap(b)
r=b.goto((11,21));print('mart front',r,b.pos);b.move('UP');b.step(120);b.settle();print(b.map,b.pos);snap(b)
print(b.objs());r=b.goto((3,3));b.tap('LEFT',4,20);b.tap('A',4,60);say(b);print('mart: chapter',b.var(V));snap(b)
b.goto((3,7));b.move('DOWN');b.step(120);b.settle();print(b.map,b.pos)
r=b.goto((23,36));b.step(150);b.settle();print('back r101',r,b.map,b.pos)
r=b.goto((19,48));print(r,b.pos)
for i in range(30):
    if b.map=='LittlerootTown':break
    if not b.move('DOWN'):break
b.step(60);print(b.map,b.pos);snap(b)
for i in range(20):
    if b.lock or not b.move('DOWN'):break
print('blocked at',b.pos,'lock',b.lock);say(b);print('pushed back to',b.pos);snap(b)
r=b.goto((29,12));say(b);snap(b);print('second try',b.pos)
print('path home exists?',b.path((19,32)) is not None)
r=b.goto((29,5));b.move('UP');say(b);print('north retry',b.pos,b.lock);snap(b)
b.goto((14,6));b.step(20);snap(b)
for i in range(8):
    if b.lock or not b.move('LEFT'):break
print('portal trigger',b.pos,b.lock)
for i in range(14):b.step(10);snap(b)
say(b);snap(b);print('seen var',b.var(0x408B),'temp5',b.var(0x4005))
b.goto((9,6));snap(b);b.step(4,('UP',));
for i in range(10):b.step(4,('UP',) if i<3 else ());snap(b)
b.step(200);b.settle();print('portal ->',b.map,b.pos);snap(b)
n=b.h.retro_serialize_size();buf=C.create_string_buffer(n);b.h.retro_serialize(buf,C.c_size_t(n));open('grove.st','wb').write(buf.raw)
sheet('o.png')
