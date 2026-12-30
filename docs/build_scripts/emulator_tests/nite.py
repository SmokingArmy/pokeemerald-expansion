from story import *
b=Bot('bot.gba');b.step(400);n=os.path.getsize('grove.st');b.h.retro_unserialize(open('grove.st','rb').read(),C.c_size_t(n));b.step(5);S=[]
for hr in(23,19):
    b.wr(SYM['sHoursOverride'],struct.pack('<H',hr));b.goto((20,28));b.move('DOWN');b.step(200);b.settle();S.append(b.img());b.goto((9,6));b.move('UP');b.step(250);b.settle();S.append(b.img())
b.wr(SYM['sHoursOverride'],b'\0\0')
for k in(None,'DOWN','LEFT','RIGHT'):
    b.tap('START',6,60)
    if k:b.tap(k,6,30)
    S.append(b.img())
    b.tap('B',6,60);b.tap('B',6,60)
for k in(('DOWN',),('RIGHT','DOWN'),('LEFT','DOWN')):
    b.tap('START',6,60)
    for q in k:b.tap(q,6,30)
    b.tap('A',6,120);S.append(b.img())
    for _ in range(4):b.tap('B',6,60)
sheet('o.png',S)
