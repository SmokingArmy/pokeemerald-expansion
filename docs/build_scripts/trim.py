"""Cuts the empty rows off the end of tile pictures: they cost space in the ROM"""
import glob,numpy as np
from PIL import Image
t=0
for f in glob.glob('/home/claude/repo/data/tilesets/*/*/tiles.png'):
    i=Image.open(f)
    if i.mode!='P':continue
    a=np.array(i);rows=[a[y:y+8].any() for y in range(0,a.shape[0],8)];last=max([k for k,r in enumerate(rows) if r],default=0)+1
    if len(rows)-last>=2:
        t+=(len(rows)-last)*512;b=i.crop((0,0,a.shape[1],last*8));b.save(f,bits=4)
print('saved',t)
