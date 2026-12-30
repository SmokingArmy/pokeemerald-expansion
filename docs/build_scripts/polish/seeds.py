import sys;N=sys.argv[1:]
from bg4 import *
for n in N or A:
    o=A[n]();best=None
    for sd in range(1,15):
        try:save(o,n,seed=sd)
        except Exception:continue
        e=np.abs(env.rd(n)[:112,:256].astype(int)-(o[:112,:256]//8*8)).sum(2);t=e.reshape(14,8,32,8).mean((1,3));k=(float((t>20).sum()),float(t.max()),sd)
        if best is None or k<best:best=k
    print('BEST',n,best)
