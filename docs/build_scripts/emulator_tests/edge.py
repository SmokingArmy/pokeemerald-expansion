from story import *
b=Bot('bot.gba');b.step(400);n=os.path.getsize('grove.st');b.h.retro_unserialize(open('grove.st','rb').read(),C.c_size_t(n));b.step(5);S=[]
def sn(t):S.append(b.img());print(len(S)-1,t,b.map,b.pos,'lvl',b.var(0x4008),b.lock)
b.step(60);sn('arrive')
b.tap('START',6,60);sn('menu');
b.tap('B',6,60);b.step(60);sn('menu closed')
b.goto((20,28));b.move('DOWN');b.step(200);b.settle();sn('left forest, town')
b.goto((29,5));b.move('UP');b.step(30);b.talk();b.step(30);sn('north msg')
b.goto((29,12));b.talk();sn('south msg')
b.goto((9,6));b.move('UP');b.step(250);b.settle();sn('back in')
b.warp('LittlerootTown',29,2,200);b.settle();sn('town top')
b.var(0x4083,3)
for i in range(6):
    b.step(20,('UP',));b.step(10);sn('north walk')
b.step(200);sn('r101 later')
for i in range(6):b.step(24,('DOWN',));b.step(8)
b.step(150);sn('back town')
sheet('o.png',S)
