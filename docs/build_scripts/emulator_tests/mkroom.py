from bot import *
import sys
def mk(f,female=False):
    b=Bot('bot.gba');b.step(300);b.tap('START',6,150);G_=False
    for i in range(140):
        if female and not G_ and i>3 and b.fb:
            pass
        b.tap('A',6,60)
        if b.ow and '_2F' in b.map:break
        if i>25 and i%7==0:b.tap('START',6,30)
    b.step(100);sz=b.h.retro_serialize_size;sz.restype=C.c_size_t;n=sz();buf=C.create_string_buffer(n);b.h.retro_serialize(buf,C.c_size_t(n));open(f,'wb').write(buf.raw);print('new game ->',b.map,b.pos)
if __name__=='__main__':mk('room.st')
