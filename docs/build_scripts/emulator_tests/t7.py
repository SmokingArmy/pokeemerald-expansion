import sys;sys.argv=['x'];exec(open('/home/claude/emu/warps.py').read().split("sel=sys")[0])
g=b.u32(SYM['gSaveBlock2Ptr'])+8
for sex in(0,1):
    b.wr(g,bytes([sex]))
    for x,y in((19,32),(39,27)):
        b.warp('LittlerootTown',x,y);b.settle();b.step(30,('UP',));b.step(170);a=(b.map,b.pos,[o[0] for o in b.objs()]);b.step(30,('DOWN',));b.step(180)
        if '1F' in b.map:b.step(30,('DOWN',));b.step(180)
        print('girl' if sex else 'boy','door',(x,y),'->',a,'-> back',b.map,b.pos)
