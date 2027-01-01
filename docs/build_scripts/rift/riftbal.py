import re,sys,random,subprocess,struct
from bot import *
# usage: riftbal.py LETTERS TRIALS DODGE(0..1) [leveloffset] [difficulty hook none]
import os;LS=int(os.environ.get('LOSS','0'))
W,N,DG=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);LO=int(sys.argv[4]) if len(sys.argv)>4 else 0
PK=dict(V='KINDRAKE PIKACHU GEODUDE PIDGEOTTO WOOPER RALTS'.split(),R='LUXIO KINDRAKE MACHOKE PIDGEOTTO MARSHTOMP KIRLIA'.split(),C='LUXRAY GRAVELER LUCARIO GYARADOS GARDEVOIR BRELOOM'.split(),T='LUXRAY SNORLAX GARDEVOIR GARCHOMP GYARADOS CHARIZARD'.split(),S='DRACINDER TYRANITAR GENGAR SWAMPERT LUCARIO ALAKAZAM'.split(),F='DRACINDER TYRANITAR GARDEVOIR METAGROSS SNORLAX GENGAR'.split())
SPOT=dict(V=('VerdantExpanse',22,5,18),R=('RiverRoad',25,5,23),C=('CrystalCavern',8,28,31),T=('Thalassa',10,54,40),S=('SkybreakIsles',14,39,46),F=('FrostlinePass',38,39,53))
al=sorted(set(sum(PK.values(),[])))
fn=f'/tmp/sp_{W}{DG}{LO}.c';open(fn,'w').write('#include "constants/global.h"\n#include "constants/species.h"\n'+''.join(f'int z{n}=SPECIES_{n};\n' for n in al))
r=subprocess.run(f'cd /home/claude/repo && arm-none-eabi-gcc -Iinclude -include include/config/general.h -S -o - {fn}',shell=True,capture_output=True,text=True).stdout
SP={n:int(x) for n,x in re.findall(r'^z(\w+):\s+\.\w+\s+(\d+)',r,re.M)}
s=open('/tmp/la_o.s').read();O={m[1]:int(m[2]) for m in re.finditer(r'^((?:o|f)_\w+):\n\s+\.word\s+(\d+)',s,re.M)};O.setdefault('f_u',0)
b=Bot('bot.gba');b.step(60);d0=open('room.st','rb').read()
def cmd(c,*a):b.wr(SYM['gTestBox'],struct.pack('<5H',c,*(list(a)+[0]*4)[:4]));b.step(20)
Z=b.h.retro_serialize_size;Z.restype=C.c_size_t
f8=lambda a:b.rd(a,1)[0];s16=lambda a:struct.unpack('<h',b.rd(a,2))[0];s32=lambda a:struct.unpack('<i',b.rd(a,4))[0]
DIR={'RIGHT':(1,0),'LEFT':(-1,0),'UP':(0,-1),'DOWN':(0,1)}
for w in W:
  m,x,y,lv=SPOT[w];tot=0;out=[]
  for mon in PK[w]:
    b.h.retro_unserialize(d0,C.c_size_t(len(d0)));b.step(20);cmd(0xBEE3);cmd(0xBEE1,SP[mon],lv+LO);b.step(60);b.settle();b.warp(m,x,y+1,300);[b.tap("A",4,40) for _ in range(25 if w=="S" else 0)];b.step(90);b.tap('UP',4,20)
    for _ in range(60):
        b.tap('A',4,30)
        if b.u32(SYM['sArena']):break
    else:print(w,mon,'no arena');continue
    n=Z();buf=C.create_string_buffer(n);b.h.retro_serialize(buf,C.c_size_t(n));win=0;tm=[];hps=[];left=[]
    for tr in range(N):
        b.h.retro_unserialize(buf,C.c_size_t(n));random.seed(tr*31+5);b.wr(SYM['sRiftLosses'],bytes([LS]));b.step(30+tr*3);A=b.u32(SYM['sArena']);t=0;act=None
        while t<9000:
            st=f8(A+O['o_s'])
            if st==0:b.tap('A',4,10);t+=14;continue
            if st>=3:break
            F=[A+O['o_f']+i*O['f_z'] for i in range(5)];me=(s32(F[0]+O['f_x'])>>8,s32(F[0]+O['f_y'])>>8);foes=[]
            for f in F[1:]:
                if f8(f+O['f_u']):foes.append(((s32(f+O['f_x'])>>8)-me[0],(s32(f+O['f_y'])>>8)-me[1],f8(f+O['f_st']),f8(f+O['f_b'])))
            k=[]
            if foes:
                dx,dy,q,bo=min(foes,key=lambda e:abs(e[0])+abs(e[1]));far=abs(dx)+abs(dy)
                if q in(2,3) and far<110 and t%48<6 and random.random()<DG: # sees the "!" and dodges sideways
                    side=random.choice(('UP','DOWN')) if abs(dx)>abs(dy) else random.choice(('LEFT','RIGHT'));b.step(3,[side]);b.step(3,[]);b.step(18,[side]);t+=24;continue
                tw=random.random()<.65
                if abs(dx)>6:k.append('RIGHT' if (dx>0)==(tw or far>60) else 'LEFT')
                elif abs(dy)>6:k.append('DOWN' if (dy>0)==(tw or far>60) else 'UP')
                if far<80:k.append(random.choice('ABLR'))
            b.step(6,k);t+=6
        hp=s16(A+O['o_f']+O['f_hp']);mx=s16(A+O['o_f']+O['f_mx']);win+=hp>0 and t<9000;tm.append(t/60);left.append(max(hp,0)/mx)
    tot+=win;out.append(f'{mon.lower()} {win}/{N} ({sum(tm)/N:.0f}s, {100*sum(left)/N:.0f}%)')
  print(w,f'{100*tot//(N*len(PK[w]))}% |',', '.join(out),flush=True)
