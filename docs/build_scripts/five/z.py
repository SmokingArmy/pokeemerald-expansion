import pickle,sys;from PIL import Image,ImageDraw;import numpy as np
Z=pickle.load(open('ow.pkl','rb'));L=[18,24,30,54,60,66,4,10,16];z=18
W=Image.new('RGB',(3*620,3*620),(150,190,140));g=ImageDraw.Draw(W)
for k,j in enumerate(L):
    o,p=Z[j];ox,oy=k%3*620+20,k//3*620+20
    for y in range(o.shape[0]):
        for x in range(o.shape[1]):
            if o[y,x]:g.rectangle((ox+x*z,oy+y*z,ox+x*z+z-1,oy+y*z+z-1),fill=tuple(int(v) for v in p[o[y,x]-1]));g.text((ox+x*z+3,oy+y*z+3),str(o[y,x]),fill=(255,0,200))
    for x in range(0,o.shape[1],2):g.text((ox+x*z+2,oy-14),str(x),fill=(0,0,0))
    for y in range(0,o.shape[0],2):g.text((ox-16,oy+y*z+2),str(y),fill=(0,0,0))
W.save('/tmp/fr/z4.png')
