exec(open('new.py').read())
import sys;g=int(sys.argv[1])
import numpy as _n
_d=_n.fromfile(R+'data/layouts/Route102/map.bin','<u2').reshape(45,77);_c=None
for _y in range(6,38):
    for _x in range(10,66):
        if _d[_y,_x]>>10==(3<<2) and _d[_y,_x+1]>>10==(1<<2) and all(_d[_y+q,_x+1+r]>>10==4 for q in(0,1,2) for r in range(4)):_c=(_x,_y);break
    if _c:break
SP0=_c;print('spot',SP0)
b.flag(0x25,1);cmd(0xBEE3);cmd(0xBEE1,1584,30)
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]))
b.warp('Route102',*SP0,200);b.settle();cap()
import json as _j
w,h,gd=b.grid();print(w,h,b.map,b.pos)
best=(*SP0,'RIGHT')
print('water edge',best)
if best:
    b.goto(best[:2]);b.step(20,(best[2],));b.step(10);cap();b.tap('A',4,60);cap();b.step(90);b.tap('A',4,60);b.tap('A',4,4)
    for _ in range(6):cap();b.step(12)
    b.step(60);cap();b.step(60)
    for k in('RIGHT','DOWN','DOWN','RIGHT','UP','UP','LEFT','LEFT'):b.step(18,(k,));cap()
W=Image.new('RGB',(5*240,(len(o)+4)//5*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%5*240,i//5*160))
W.save(f'/tmp/fr/hv{g}.png')
