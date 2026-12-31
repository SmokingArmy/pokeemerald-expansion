"""Water lies one step below land, so nobody walks onto it on foot. Route 102 and the pond on the coast road had flat heights."""
import sys,struct
sys.path.insert(0,'/home/claude/emu')
from world import load,LAY,WAT
for m in('Route102','Route103Coast'):
    M=load(m);f='data/layouts/%s/map.bin'%m;d=list(struct.unpack('<%dH'%len(M['d']),open(f,'rb').read()[:2*len(M['d'])]));n=0
    for i,v in enumerate(d):
        if v>>10&3:continue
        e=1 if M['b'][i] in WAT else 3
        if v>>12!=e:d[i]=v&0xfff|e<<12;n+=1
    open(f,'wb').write(struct.pack('<%dH'%len(d),*d));print(m,n)
