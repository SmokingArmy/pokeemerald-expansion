"""Route 103: the woods close the back of both plateaus instead of a hair line"""
import numpy as np
F='/home/claude/repo/data/layouts/Route103Coast/map.bin';m=np.fromfile(F,'<u2').reshape(62,60);s=lambda v,c=1:v|c<<10|3<<12
for x in range(11,19,2):m[15:18,x:x+2]=[[s(33,0),s(34,0)],[s(41),s(42)],[s(49),s(50)]]
m[16,19]=s(39)
for x in range(39,47,2):m[3:6,x:x+2]=[[s(268),s(418)],[s(41),s(42)],[s(49),s(50)]]
m.astype('<u2').tofile(F)
