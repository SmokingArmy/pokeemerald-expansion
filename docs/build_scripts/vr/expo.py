import sys;sys.argv=['inst.py','x']
try:exec(open('inst.py').read())
except SystemExit:pass
from PIL import Image as I
a=I.open('hw.png').convert('RGB');s=a.size[0]//W
for c,p in ONC.items():a.paste(a.crop((p[0]*s,p[1]*s,p[0]*s+s,p[1]*s+s)),(c[0]*s,c[1]*s))
a=a.crop((0,0,W*s,MH*s));a.save('/mnt/user-data/outputs/corrupted_world_map.png');print(a.size)
