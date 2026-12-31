"""Pictures for the second cut of the opening film: six more worlds"""
import re
src=open('/home/claude/repo/docs/build_scripts/pad/op_art.py').read()
exec(src[:src.index("S=[pic(")])
from PIL import ImageEnhance
def ren(l,x,y,w,h):
    A=Map(l);x0,y0,x1,y1=x//16,y//16,(x+w+15)//16,(y+h+15)//16
    im=Image.fromarray(np.vstack([np.hstack([A.metat(A.d[j,i]&1023) for i in range(x0,x1)]) for j in range(y0,y1)]));return im.crop((x-x0*16,y-y0*16,x-x0*16+w,y-y0*16+h))
S=[pic(ren('LAYOUT_NEON_CITY',33*16-120,3*16,240,320),'neon',144,240,320),
   pic(ren('LAYOUT_THALASSA',20*16,8*16+4,384,160),'thalassa',144,384,160),
   pic(ren('LAYOUT_SKYBREAK_ISLES',17*16,20*16,240,320),'skybreak',160,240,320),
   pic(ren('LAYOUT_NORTHVEIL',18*16,13*16+8,384,160),'northveil',128,384,160),
   pic(ren('LAYOUT_CROWNREACH',30*16,2*16,240,320),'crownreach',160,240,320),
   pic(ren('LAYOUT_BLUE_TOWN',11*16,0,240,320),'blue',16,240,320)]
