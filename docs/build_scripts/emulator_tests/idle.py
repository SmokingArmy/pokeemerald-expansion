exec(open('new.py').read())
b.h.retro_reset();CB=lambda:b.u32(SYM['gMain']+4)&~1;last=None;rv={}
for n,a in SYM.items():
    if 'CB2' in n:rv.setdefault(a&~1,n)
for i in range(9000):
    b.step(1);c=rv.get(CB(),hex(CB()))
    if c!=last:print(i,c,end=' | ');last=c
