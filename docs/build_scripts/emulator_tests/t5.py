import sys;sys.argv=['x'];exec(open('/home/claude/emu/warps.py').read().split("sel=sys")[0])
import ctypes
for m,x,y,d in(('LittlerootTown',19,32,'LEFT'),('LittlerootTown',33,36,'UP'),('Route101',19,2,'UP'),('OldaleTown',34,22,'UP'),('OldaleTown',33,11,'UP'),('DrescoCity',10,16,'UP'),('DrescoCity',30,28,'UP'),('DrescoCity',14,36,'UP'),('Route102',54,32,'UP')):
    b.warp(m,x,y);b.settle();b.tap(d,4,20);b.tap('A',4,110);S.append(b.img());r=lambda o:struct.unpack('<H',b.rd(0x4000000+o,2))[0];print(m,b.pos,b.lock,'BLDCNT',hex(r(0x50)),'DISP',hex(r(0)),'WININ',hex(r(0x48)));[b.tap('B',4,60) for _ in range(5)]
W=Image.new('RGB',(5*240,2*160))
for i,q in enumerate(S):W.paste(q,(i%5*240,i//5*160))
W.save('/home/claude/emu/w.png')
