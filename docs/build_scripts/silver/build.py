"""Pictures -> tiles for the lake village; the gate hangs over people"""
import sys,os,types;sys.path[:0]=['/home/claude/w/silver','/home/claude/w/blue','/home/claude/w/tunnel']
import maps as M,gb,picmap
from gb import RN
import numpy as np
from picmap import EN
BM=types.ModuleType('bluemaps');src=open('/home/claude/w/blue/maps.py').read();exec(compile(src,'bluemaps','exec'),BM.__dict__)
q8=lambda a:np.array(a).astype(np.uint8)
def lakeframes(calm):
    o=[]
    for f in range(8):
        p=gb.Pic(2,2,1,'water')
        for x in(0,1):
            for y in(0,1):(M.calmw if calm else M.ripple)(p,x,y,f,x+y*2)
        o.append(q8(p.color()))
    return o
def make(p,pats=(),dark=(24,16,24)):
    H,W=p.H*16,p.W*16;ks=np.zeros((H,W),int);P=[];OR=[]
    for cells,fr in pats:
        P.append(fr);OR.append(cells)
        for x,y in cells:ks[y*16:y*16+16,x*16:x*16+16]=len(P)
    return picmap.make([(q8(p.color()),ks)],P,lambda s,i,x,y:((x-OR[i].get((x,y),(0,0))[0])*16,(y-OR[i].get((x,y),(0,0))[1])*16),lambda s,x,y:(x,y) not in p.sol,lambda s,x,y:p.beh.get((x,y),'MB_NORMAL'),dark)
def lake():
    a,b=M.town(gate=True),M.town(gate=False)
    # the gate alone: draw it on a blank sheet to know which pixels are its own
    c=gb.Pic(a.W,a.H,0,'grass');c.sh[:]=9;M.torii(c,20,15);own=c.sh!=9;top=np.zeros_like(own);top[:,19*16:21*16]=own[:,19*16:21*16]
    pic=q8(a.color());low=q8(b.color());cells={(x,y) for x in(19,20) for y in range(14,21) if top[y*16:y*16+16,x*16:x*16+16].any()}
    for x,y in cells:                                     # flat picture first: only the pier
        r=(slice(y*16,y*16+16),slice(x*16,x*16+16));a.sh[r]=b.sh[r];a.rp[r]=b.rp[r]
    both=lakeframes(0)
    z=make(a,[(a.INS,both)]);PL=z['PALS'];TS=z['TS'];calm=lakeframes(1)
    pal=lambda s:next((k for k,p in enumerate(PL) if s<={tuple(int(v) for v in c) for c in p}),None)
    if any(True for _ in cells):
        for x,y in cells:
            e=list(z['PM'][int(z['g'][y,x])&1023])
            for i in range(4):
                r=(slice(y*16+i//2*8,y*16+i//2*8+8),slice(x*16+i%2*8,x*16+i%2*8+8));m=top[r]
                if not m.any():continue
                s={tuple(int(v) for v in c) for c in pic[r][m]};k=pal(s)
                if k is None:k=len(PL);PL.append(sorted({tuple(int(v) for v in c) for c in q8(a.color()).reshape(-1,3)[:0]}|{tuple(int(v) for v in c) for rn in('gate','cream','stone') for c in np.array(gb.RAMP[rn])}));assert s<=set(PL[k])
                L={tuple(int(v) for v in c):j+1 for j,c in enumerate(PL[k])};t=np.zeros((8,8),np.uint8)
                for yy in range(8):
                    for xx in range(8):
                        if m[yy,xx]:t[yy,xx]=L[tuple(int(v) for v in pic[r][yy,xx])]
                TS.append(t);e[8+i]=len(TS)-1|k<<12
            z['PM'].append(e);z['A'].append(EN['MB_NORMAL']);z['g'][y,x]=(int(z['g'][y,x])&~1023)|(len(z['PM'])-1)
    # calm water uses the same tiles later on
    F=[[] for _ in calm];base=z['base'][0]
    k=pal({tuple(int(v) for v in c) for c in np.array(gb.RAMP['water'])});L={tuple(int(v) for v in c):j+1 for j,c in enumerate(PL[k])}
    n=0
    for r in range(0,32,8):
        for c in range(0,32,8):
            for j,f in enumerate(calm):F[j].append(np.array([[L[tuple(int(v) for v in t)] for t in q] for q in f[r:r+8,c:c+8]],np.uint8))
    z['calm']=F
    for x,y in a.cells:                                   # the hoverboard may go out on the lake
        if (x,y) not in a.sol and a.beh.get((x,y))=='MB_OCEAN_WATER':z['g'][y,x]=(int(z['g'][y,x])&1023)|1<<12
    print('lake',len(TS),len(z['PM']),len(PL));return a,z
if __name__=='__main__':
    a,z=lake();g=z['g']
    for y in range(a.H):print('%2d '%y+''.join('.' if (int(v)>>10&3)==0 and int(v)>>12==3 else '~' if (int(v)>>10&3)==0 else '#' for v in g[y]))
    for f in(BM.center,BM.oldman):p=f();make(p)
