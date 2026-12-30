import sys
from story import *
exec(open('shoot2.py').read().split("NB=json")[0].replace("Film('bot.gba','u.sav')","Bot('bot.gba','u.sav')").replace('from film import *',''))
g=int(sys.argv[1]);import numpy as np
def G():b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]))
G();o=[]
def cap(t):o.append(b.img().convert('RGB'));print(t,b.map,b.pos,b.lock)
def text():b.step(150)
def adv(n,t):
    for i in range(n):b.tap('A',4,110);cap(t)
b.var(0x4083,3);b.flag(0x860,0)
import re
def V_(n):
    m=re.search(r'#define\s+'+n+r'\s+(0x[0-9A-Fa-f]+)',open('/home/claude/repo/include/constants/vars.h').read());return int(m[1],16)
W_=V_('VAR_EVERMERE_BRIDGE_WARNED');b.var(W_,0)
b.warp('LittlerootTown',29,7,200);G();b.settle()
for _ in range(6):
    if b.lock:break
    b.move('UP')
text();cap('bridge');adv(1,'bridge2');adv(1,'done');b.step(60);cap('after')

b.settle()
def scene(tag,n=60):
    for i in range(n):
        b.step(110)
        if not b.lock:break
        cap(tag);b.tap('A',4,16)
    print(tag,'finished' if not b.lock else 'STUCK')
last_t=None
def go(tag,m,x,y,k,**v):
    global last_t
    last_t=None;b.warp(m,x,y,200);G();b.step(60);print(tag,b.pos,b.lock)
    b.move(k)
    if not b.lock:b.move(k)
    scene(tag)
b.var(W_,1);go('portal','LittlerootTown',12,7,'LEFT')
b.settle();b.var(0x4083,3);go('grove','EvermereStarterGrove',18,14,'UP');cap('groveend')
b.goto((17,13));b.tap('UP',2,12);b.tap('A',4,60);last_t=None;scene('choose',90);cap('groveend2')
b.settle();b.var(0x40F9,1);go('lab','DrescoCity_RedDoor_Lab',7,9,'UP');cap('labend')
S=o;n=len(S);W=Image.new('RGB',(6*240,(n+5)//6*160))
for i,s in enumerate(S):W.paste(s,(i%6*240,i//6*160))
W.save('/tmp/fr/mug%d.png'%g);pickle=__import__('pickle');pickle.dump([np.array(s) for s in S],open('/tmp/fr/mug%d.pkl'%g,'wb'))
