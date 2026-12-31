"""Hoverboard riding frames for every costume, and all costume frames cut into shared 8x8 tiles"""
import numpy as np,pickle,sys
from PIL import Image
exec(open('/home/claude/w/outfits/capeframes.py').read()) if 0 else None
R='/home/claude/repo/';HB=R+'docs/build_scripts/hb/'
def riding(g,normal,surf,P,no=()):
    s=open(HB+'hb.py').read().split("F=[frame(v)")[0];ns={};exec(s.replace('print(PAL)','pass'),ns)
    r=open(HB+'ride.py').read();i=r.index('def shift(');j=r.index('def build(s):')
    exec(r[i:j],ns)
    A=np.array(P[1:16]).astype(int)
    def nr(c):
        d=np.abs(A-np.array(c)).sum(1)
        for q in no:d[q-1]=9999
        return int(d.argmin())+1
    ns['p']={k:nr(c) for k,c in ns['COL'][g].items()}
    ns['riders']={'s':(normal[0],surf[0]),'n':(normal[1],surf[2]),'w':(normal[7],surf[4])}
    b=r[r.index("    B={v:np.vec"):r.index("    a=np.concatenate(F,1)")]
    import textwrap;ns['np']=np;exec(textwrap.dedent(b),ns);return ns['F']
