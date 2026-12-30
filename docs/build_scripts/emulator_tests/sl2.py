exec(open('new.py').read())
import ctypes as C
o=[];b.flag(0x860,1);b.var(0x405B,0x1323);b.var(0x405C,777);cmd(0xBEE1,SP['CINDRITE'],5)
b.warp('Tidehaven_PokemonCenter',7,5,150)
cmd(0xBEE3);cmd(0xBEE1,SP['CINDRITE'],5);cmd(0xBEE2,SP['DEWLUNE'],70,0);b.step(700)
for i in range(140):
    if b.ow:break
    b.tap('A',4,30)
b.step(260);cap();print('blackout ->',b.map,b.pos)
for i in range(12):b.tap('A',4,60)
b.settle();print('lock',b.lock)
S2={l.split()[2]:int(l.split()[0],16) for l in open('bot.sym') if len(l.split())==3}
b.warp('Tidehaven',28,31,150);b.settle()
b.tap('START',6,90);cap()
for k in range(5):
    b.tap('DOWN' if k<3 else 'A',6,120);cap()
b.step(900);cap()
for k in range(3):b.tap('A',6,120)
b.step(600);cap()
m=b.h.retro_get_memory_data;m.restype=C.c_void_p;z=b.h.retro_get_memory_size;z.restype=C.c_size_t;d=C.string_at(m(0),z(0));open('sl.sav','wb').write(d);print(len(d),sum(1 for x in d if x!=255))
b=Bot('bot.gba','sl.sav');b.step(300);b.tap('START',6,90)
for _ in range(3):b.tap('A',6,200)
b.step(300);cap();print('loaded',b.map,b.pos,hex(b.var(0x405B)),b.var(0x405C))
n=len(o);W=Image.new('RGB',(6*240,-(-n//6)*160))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%6*240,i//6*160))
W.save('/tmp/fr/sl.png')
