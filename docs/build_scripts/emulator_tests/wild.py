exec(open('new.py').read())
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/clean']
import mapr
hit={}
for lid,name in(('LAYOUT_ROUTE101','Route101'),('LAYOUT_LITTLEROOT_TOWN','LittlerootTown')):
    m=mapr.Map(lid);at=np.concatenate([m.P.attr[:512],np.zeros(max(0,512-len(m.P.attr)),'<u2'),m.S.attr])
    g=[(x,y) for y in range(2,m.h-2) for x in range(2,m.w-3) if all((at[m.d[y,x+i]&1023]&255)==2 and not m.d[y,x+i]>>10&3 for i in(0,1,2))];print(name,'grass spots',len(g))
    if not g:continue
    x,y=g[len(g)//2];b.warp(name,x,y,150);n0=b.pos
    for i in range(160):
        b.step(18,(('RIGHT','LEFT')[i%2],))
        if b.lock:break
    b.step(500);cap();print(name,'encounter after',i,'steps')
    if len(o)==1:o1=o[0]
    Image.fromarray(o[-1]).resize((480,320)).save(f'/tmp/fr/w_{name}.png')
    break
