from story import *
b=Bot('bot.gba');b.step(400);n=os.path.getsize('grove.st');b.h.retro_unserialize(open('grove.st','rb').read(),C.c_size_t(n));b.step(5);S=[]
b.goto((20,28));b.move('DOWN');b.step(200);b.settle()
b.tap('START',6,60);b.tap('DOWN',6,30);b.tap('DOWN',6,30);S.append(b.img());b.tap('A',6,120);S.append(b.img())
b.tap('A',6,60);b.tap('RIGHT',6,30);b.tap('A',6,200);b.tap('RIGHT',6,30);b.tap('A',6,200);S.append(b.img());b.step(400);S.append(b.img())
b.step(200);S.append(b.img())
m=b.h.retro_get_memory_data;m.restype=C.c_void_p;z=b.h.retro_get_memory_size;z.restype=C.c_size_t;d=C.string_at(m(0),z(0));open('st.sav','wb').write(d);print(len(d),sum(1 for x in d if x!=255))
b=Bot('bot.gba','st.sav');b.step(300);b.tap('START',6,90)
for _ in range(3):b.tap('A',6,200)
b.step(200);S.append(b.img());print(b.map,b.pos,b.var(0x4008));sheet('o.png',S)
