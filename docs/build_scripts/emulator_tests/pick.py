from bot import *
import numpy as np
from PIL import Image
out=[]
for girl in(0,1):
    b=Bot('bot.gba');b.step(300);b.tap('START',6,150);last=None
    for i in range(60):
        im=np.array(b.img().convert('RGB')).astype(int)
        if last is None or np.abs(im-last).mean()>1.5:out.append(im);last=im
        if girl and 6<i<40 and i%2:b.tap('DOWN',6,30);im=np.array(b.img().convert('RGB')).astype(int);out.append(im) if np.abs(im-last).mean()>1.5 else 0;last=im
        b.tap('A',6,60)
        if b.ow and '_2F' in b.map:break
        if i>25 and i%7==0:b.tap('START',6,30)
n=len(out);print(n);W=Image.new('RGB',(8*240,(n+7)//8*160))
for i,a in enumerate(out):W.paste(Image.fromarray(a.astype(np.uint8)),(i%8*240,i//8*160))
W.save('pick.png')
