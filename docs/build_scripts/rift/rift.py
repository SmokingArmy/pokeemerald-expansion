import os,sys,random
from bot import *
import subprocess,re
W=sys.argv[1].split(',') if len(sys.argv)>1 else ['V','R','C','T','S','F'];HOW=sys.argv[2] if len(sys.argv)>2 else 'live'
open('/tmp/sp.c','w').write('#include "constants/global.h"\n#include "constants/species.h"\n'+''.join(f'int z{n}=SPECIES_{n};\n' for n in('LOOMI','DRACINDER','LUXRAY','KINDRAKE')))
r=subprocess.run('cd /home/claude/repo && arm-none-eabi-gcc -Iinclude -include include/config/general.h -S -o - /tmp/sp.c',shell=True,capture_output=True,text=True).stdout
SP={n:int(x) for n,x in re.findall(r'^z(\w+):\s+\.\w+\s+(\d+)',r,re.M)}
SPOT=dict(V=('VerdantExpanse',22,5,18,'KINDRAKE'),R=('RiverRoad',25,5,23,'LUXRAY'),C=('CrystalCavern',8,28,31,'LUXRAY'),T=('Thalassa',10,54,40,'LUXRAY'),S=('SkybreakIsles',14,39,46,'DRACINDER'),F=('FrostlinePass',38,39,53,'DRACINDER'))
b=Bot('bot.gba');b.step(60);d=open('room.st','rb').read()
def cmd(c,*a):b.wr(SYM['gTestBox'],struct.pack('<5H',c,*(list(a)+[0]*4)[:4]));b.step(20)
random.seed(3)
for w in W:
    m,x,y,lv,mon=SPOT[w];b.h.retro_unserialize(d,C.c_size_t(len(d)));b.step(20)
    cmd(0xBEE3);cmd(0xBEE1,SP[mon],lv);b.step(60);b.settle();b.warp(m,x,y+1,300);[b.tap("A",4,40) for _ in range(25 if w=="S" else 0)];b.step(60)
    S=[b.img()];b.step(30);b.tap('UP',4,20);b.tap('A',4,160);S.append(b.img());b.tap('A',4,120);b.tap('A',4,120);S.append(b.img())
    for _ in range(6):
        b.tap('A',4,60)
    S.append(b.img())
    open(f'/tmp/r_{w}.st','wb');Z=b.h.retro_serialize_size;Z.restype=C.c_size_t;n=Z();buf=C.create_string_buffer(n);b.h.retro_serialize(buf,C.c_size_t(n));open(f'/tmp/r_{w}.st','wb').write(buf.raw)
    print(w,b.map,b.pos,'arena',b.u32(SYM['sArena']) if 'sArena' in SYM else '?')
    O=Image.new('RGB',(4*480,320))
    for i,s in enumerate(S):O.paste(s.resize((480,320),0),(i*480,0))
    O.save(f'/tmp/fr/rift_{w}.png')
