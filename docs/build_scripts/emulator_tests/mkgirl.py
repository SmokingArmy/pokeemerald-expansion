from bot import *
b=Bot('bot.gba');b.step(300);b.tap('START',6,150);G2=SYM['gSaveBlock2Ptr'];S=[]
for i in range(150):
    b.tap('A',6,60)
    if b.ow and '_2F' in b.map:break
    try:
        if i<34:
            p=b.u32(G2)
            if 0x2000000<=p<0x2040000:b.wr(p+8,b'\x01')
    except KeyError:pass
    if i>25 and i%7==0:b.tap('START',6,30)
b.step(100);sz=b.h.retro_serialize_size;sz.restype=C.c_size_t;n=sz();buf=C.create_string_buffer(n);b.h.retro_serialize(buf,C.c_size_t(n));open('room.st','wb').write(buf.raw);print('girl new game ->',b.map,b.pos)
