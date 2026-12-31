exec(open('/home/claude/emu/qol/la.py').read())
import collections
sp=open(R+'include/constants/species.h').read();nm={}
import re
for a,v in re.findall(r'SPECIES_(\w+)\s*=\s*(\d+)',sp):nm.setdefault(int(v),a)
GP=SYM['gParties'];GM=SYM['gBattleMons']
b=load('qol/h1.st');b.step(30);st=None
for h in(13,24):
    c=collections.Counter();I=[]
    b=load('qol/h1.st');b.step(30);b.wr(SYM['sLightingPreview'],bytes([h]))
    b.warp('EvermereLakeside',*map(int,sys.argv[1:3]),200);b.step(60)
    n=b.h.retro_serialize_size;n.restype=C.c_size_t;n=n();buf=C.create_string_buffer(n);b.h.retro_serialize(buf,C.c_size_t(n))
    for t in range(16):
        b.h.retro_unserialize(buf.raw,C.c_size_t(n));b.step(3+t*7)
        for i in range(160):
            b.step(16,(('LEFT','RIGHT')[i%2],))
            if not b.ow:break
        b.step(260);v=struct.unpack('<H',b.rd(GM+140,2))[0]
        if not b.ow:c[nm.get(v,v)]+=1
    print(h-1,'h',c,b.map,b.pos)
