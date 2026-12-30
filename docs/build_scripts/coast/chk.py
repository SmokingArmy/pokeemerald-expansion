import re
src=open('town.py').read().split("if __name__=='__main__':")
exec(src[0]);exec(__import__('textwrap').dedent(src[1]))
print('FREE',fp)
keep=set(KEEP)|{int(v)&1023 for v in RD[-12:].ravel()}
for q in range(1,6):print(q,'prim keep',[k for k in keep if k<512 and any(int(v)>>12==q and int(v)&1023 for v in PM[k])],'sec used in town/route bottom',sorted({int(v)&1023 for a in(t.d,RD[-12:]) for v in np.asarray(a).ravel() if int(v)&1023>=512 and any(int(e)>>12==q and int(e)&1023 for e in SM[(int(v)&1023)-512])})[:12])
import core
print('----')
def uses(D,qs):
    o={}
    for y,x in np.ndindex(D.shape):
        i=int(D[y,x])&1023;m=PM[i] if i<512 else SM[i-512]
        for e in m:
            if int(e)&1023 and int(e)>>12 in qs:o.setdefault(int(e)>>12,set()).add((x,y))
    return {k:len(v) for k,v in o.items()}
print('route bottom 10 rows, own colours 1/4',uses(RD[-10:],(1,3,4)),'town top 8',uses(np.asarray(t.d)[:8],(1,3,4)))
# do the ground metas shared at the seam come out the same in both first tilesets?
s={int(v)&1023 for v in RD[-10:].ravel()}|{int(v)&1023 for v in np.asarray(t.d)[:8].ravel()}
print('prim ids changed',[k for k in s if k<512 and (PM[k]!=core.PM0[k]).any()],'prim tiles changed',{int(e)&1023 for k in s for e in (PM[k] if k<512 else SM[k-512]) if int(e)&1023<512 and (POOL.TP[int(e)&1023]!=core.TP0[int(e)&1023]).any()})
print('metas',len(pt.FS),'secs')

b=np.asarray(t.d)[:8].ravel();rr=RD[-10:].ravel()
for nm,q in(('town',b),('route',rr)):
    ids={int(v)&1023 for v in q};print(nm,'prim changed',sorted(k for k in ids if k<512 and (PM[k]!=core.PM0[k]).any()))
print([ (len(RD)-10+y,x) for y,x in np.ndindex(RD[-10:].shape) for i in[int(RD[-10+y,x])&1023] if any(int(e)&1023 and int(e)>>12 in(1,3,4) for e in (PM[i] if i<512 else SM[i-512]))])
o=TS('gTileset_EvermereTown');om=o.meta.reshape(-1,12)
for k in(615,623,885):print(k,(om[k-512]==SM[k-512]).all(),[(int(e)&1023,int(e)>>12) for e in om[k-512] if e],[(int(e)&1023>=512 and (np.asarray(o.tiles)[(int(e)&1023)-512]==POOL.T[(int(e)&1023)-512]).all()) for e in om[k-512] if e])
print('route top rows sec',sorted({int(v)&1023 for v in RD[:8].ravel() if int(v)&1023>=512}))
