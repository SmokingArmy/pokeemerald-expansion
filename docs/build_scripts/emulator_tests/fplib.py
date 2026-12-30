"""A real new game, on foot: bedroom, Mom, errand, first portal, starter, Dresco, hidden lab, Galaxy Route"""
from story import *
import time,json
b=room();C1=lambda:b.var(0x4083);T0=time.time()
def load(f):n=os.path.getsize(f);b.h.retro_unserialize(open(f,'rb').read(),C.c_size_t(n));b.step(5)
def save(f):
    sz=b.h.retro_serialize_size;sz.restype=C.c_size_t;n=sz();buf=C.create_string_buffer(n);b.h.retro_serialize(buf,C.c_size_t(n));open(f,'wb').write(buf.raw)
def log(*a):SHOTS.append(b.img());print('%3ds'%(time.time()-T0),*a,b.map,b.pos,'ch',C1(),'mon',b.flag(0x860),flush=True)
FACE={'UP':(0,1),'DOWN':(0,-1),'LEFT':(1,0),'RIGHT':(-1,0)}
def to(x,y,n=6):
    m=b.map
    for _ in range(n):
        if b.goto((x,y)) and (b.pos==(x,y) or b.map!=m):return True
        fight();b.talk(80)
    print('  CANNOT REACH',(x,y),'from',b.map,b.pos,'lock',b.lock);return False
def fight():
    if not b.ow:
        for i in range(900):
            if b.ow:break
            b.tap('A',4,14)
            if i%5==4:b.tap(['DOWN','RIGHT','UP','LEFT'][i//5%4],3,4);b.tap('A',4,14)
        log('fought')
def leave(x,y,k,n=4):
    m=b.map;to(x,y)
    for _ in range(n):
        b.step(20,(k,));b.step(30)
        if b.map!=m:break
    b.step(150);b.talk(80);log('->')
def talk(k,n=80):b.tap(k,4,16);b.tap('A',4,40);b.talk(n);log('talked')
