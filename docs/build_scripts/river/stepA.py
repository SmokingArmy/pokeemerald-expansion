import os;os.environ['STEP']='A'
from cpaint import *
b=np.fromfile(R+'data/layouts/Route103Coast/map.bin','<u2').reshape(62,60).astype(int)
import subprocess;b=np.frombuffer(subprocess.run(['git','-C',R,'show','backup-before-river-road:data/layouts/Route103Coast/map.bin'],capture_output=True).stdout,'<u2').reshape(62,60).astype(int)
m=Map('LAYOUT_ROUTE103_COAST');m.d=b
T=[t for t in trees_in(m)];print(len(T));L=sorted({t for t in T if t[0]>=44 and t[1]<20});print(L)
print([[hex(v) for v in ENT(int(b[y,x])&1023)] for y,x in((13,47),(13,48),(14,48),(15,48))])
print(np.array2string(b[10:22,40:]&1023,max_line_width=250));print('free',len(FS))
