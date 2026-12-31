exec(open('/home/claude/emu/qol/look.py').read())
b=load('qol/h1.st');print(b.map,b.pos,b.ow,b.party);I=[];b.step(60)
def opt(b):v=b.u16(b.u32(SYM['gSaveBlock2Ptr'])+0x14);return dict(diff=v>>12&3,off=v>>14&1,asked=b.var(0x4052))
print(opt(b))
keys(b,'START RIGHT DOWN DOWN A UP UP',I,60);I=I[4:]
keys(b,'A',I,60);print(opt(b));keys(b,'UP RIGHT',I,60);print(opt(b));keys(b,'LEFT LEFT',I,60);print(opt(b));keys(b,'UP',I,60)
keys(b,'B',I,90);keys(b,'UP UP A A A RIGHT RIGHT RIGHT',I,60)
sheet(I)
