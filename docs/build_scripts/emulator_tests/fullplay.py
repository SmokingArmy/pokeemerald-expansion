"""A real new game, on foot: bedroom, Mom, errand, first portal, starter, Dresco, hidden lab, Galaxy Route"""
from story import *
import time,json
b=room();C1=lambda:b.var(0x4083);T0=time.time()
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
            b.tap('A',4,12)
        log('fought')
def leave(x,y,k,n=4):
    m=b.map;to(x,y)
    for _ in range(n):
        b.step(20,(k,));b.step(30)
        if b.map!=m:break
    b.step(150);b.talk(80);log('->')
def talk(k,n=80):b.tap(k,4,16);b.tap('A',4,40);b.talk(n);log('talked')
clock(b);down(b);b.talk(80);log('mom')
b.step(10);leave(8,8,'DOWN') if 'BrendansHouse' in b.map else None
if b.map!='LittlerootTown':leave(9,8,'DOWN')
leave(29,2,'UP')
leave(24,1,'UP') if b.map=='Route101' else None
if b.map=='OldaleTown':
    to(11,28);b.step(24,('UP',));b.step(200);log('mart')
    j=json.load(open(R+'data/maps/OldaleTown_Mart/map.json'))['object_events'][0];to(j['x']+2,j['y']);talk('LEFT')
    leave(3,6,'DOWN');leave(25,46,'DOWN')
if b.map=='Route101':leave(19,48,'DOWN')
sheet('/tmp/fr/fp1.png')
n=1<<20
sz=b.h.retro_serialize_size;sz.restype=C.c_size_t;n=sz();buf=C.create_string_buffer(n);b.h.retro_serialize(buf,C.c_size_t(n));open('fp1.st','wb').write(buf.raw)
