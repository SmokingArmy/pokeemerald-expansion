"""The barricade east of Willowmere is gone: the road can be walked to the edge of the map"""
import numpy as np
f='/home/claude/repo/data/layouts/Willowmere/map.bin';d=np.fromfile(f,'<u2').reshape(56,75);R={413,414,418,422,417,411,428,429,430,447,448,449,427,412}
for y in range(21,26):
    for x in range(67,75):
        if int(d[y,x])&1023 in R:d[y,x]&=0xF3FF
print(((d[19:28,62:]>>10)&3));d.tofile(f)
