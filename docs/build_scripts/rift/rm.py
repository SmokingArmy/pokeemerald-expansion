import sys;sys.path.insert(0,'/home/claude/repo/docs/build_scripts')
from mapr import *
import json
from PIL import ImageDraw
def full(m):
    j=json.load(open(R+f'data/maps/{m}/map.json'));M=Map(j['layout']);I=np.zeros((M.h*16,M.w*16,3),np.uint8);C=(M.d>>10)&3
    for y in range(M.h):
        for x in range(M.w):I[y*16:y*16+16,x*16:x*16+16]=M.metat(M.d[y,x]&1023)
    return I,C,M,j
if __name__=='__main__':
    for m in sys.argv[1:]:
        I,C,M,j=full(m);im=Image.fromarray(I);d=ImageDraw.Draw(im,'RGBA')
        for y in range(M.h):
            for x in range(M.w):
                if C[y,x]:d.rectangle((x*16,y*16,x*16+15,y*16+15),fill=(255,0,0,50))
        for x in range(0,M.w,5):
            for y in range(0,M.h,5):d.text((x*16+1,y*16+1),f'{x},{y}',fill=(255,255,255))
        for o in j['object_events']:d.rectangle((o['x']*16,o['y']*16,o['x']*16+15,o['y']*16+15),outline=(255,255,0))
        for o in j['warp_events']:d.rectangle((o['x']*16,o['y']*16,o['x']*16+15,o['y']*16+15),outline=(0,255,255))
        for o in j['coord_events']:d.rectangle((o['x']*16,o['y']*16,o['x']*16+15,o['y']*16+15),outline=(255,0,255))
        im.save(f'/tmp/M_{m}.png');print(m,im.size)
