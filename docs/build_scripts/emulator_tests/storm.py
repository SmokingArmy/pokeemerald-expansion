exec(open('new.py').read())
import re
H=open('/home/claude/repo/include/constants/vars.h').read();v=lambda n:int(re.search(n+r'\s+(0x\w+)',H)[1],16)
b.flag(0x51,1);b.var(0x4083,3);b.var(v('VAR_EVERMERE_BRIDGE_WARNED'),1);b.var(0x4092,7);o=[]
b.warp('LittlerootTown',13,5,150);b.step(16*2+4,('LEFT',))
for i in range(35):
    b.step(24);cap();b.tap('A',3,3)
print(b.map,b.pos,b.lock,b.var(v('VAR_EVERMERE_BRIDGE_WARNED')))
W=Image.new('RGB',(7*240,5*160))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%7*240,i//7*160))
W.save('/tmp/fr/storm.png')
b.settle()if 0 else None
