import numpy as np
from PIL import Image,ImageDraw
z=np.load('native.npz');ent=z['ent'];t=ent&1023;im=Image.open('final.png').convert('RGB')
a=np.array(im).astype(int)
HH,WW=61,48
import subprocess
_o=np.frombuffer(subprocess.run(['git','-C','/home/claude/repo','show','HEAD:data/layouts/DrescoCity/map.bin'],capture_output=True).stdout,'<u2').reshape(-1,48)[:HH]
walk=((_o>>10)&3)==0
walk[27:31,42:46]=True;walk[27:31,43:46]=False;walk[27,42]=False;walk[30,41]=False
q=np.zeros((HH,WW),int)
# court floor, gym path and door cells are set by hand from the art
def R(x0,y0,x1,y1,v=True):walk[y0:y1+1,x0:x1+1]=v
if __name__=='__main__':
    o=im.resize((WW*32,HH*32),0);D=ImageDraw.Draw(o,'RGBA')
    for y in range(HH):
        for x in range(WW):
            if not walk[y,x]:D.rectangle((x*32,y*32,x*32+31,y*32+31),fill=(255,0,0,80),outline=(255,0,0,110))
            if q[y,x]==3:D.rectangle((x*32+8,y*32+8,x*32+23,y*32+23),fill=(255,255,0,140))
        D.text((2,y*32+8),str(y),fill='white')
    for x in range(WW):D.text((x*32+8,2),str(x),fill='white')
    o.crop((0,0,1536,1000)).save('c1.png');o.crop((0,960,1536,1952)).save('c2.png')
