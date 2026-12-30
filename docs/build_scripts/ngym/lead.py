from PIL import Image
import numpy as np
C=lambda h:[int(h[i:i+2],16)//8*8 for i in(0,2,4)]
i=Image.open('graphics/trainers/front_pics/cool_trainer_f_frlg.png');a=np.array(i);p=np.array(i.getpalette()[:48]).reshape(-1,3)
for k,v in {5:'e8e8f8',6:'f8c838',7:'304878',8:'f8b0d8',9:'f060a8',10:'a82870',11:'585890',12:'383860',13:'202040'}.items():p[k]=C(v)
# a bolt of yellow through the ponytail and down the sleeve
for y,x0,x1 in((8,38,39),(9,39,40),(10,40,42),(11,40,41),(12,41,42),(13,41,43),(14,43,44),(15,43,43)):
    for x in range(x0,x1+1):
        if a[y,x] in(8,9,10):a[y,x]=6
o=Image.fromarray(a,'P');o.putpalette([int(v) for v in p.ravel()]);o.save('graphics/trainers/front_pics/neon_leader.png',bits=4)
i=Image.open('graphics/object_events/pics/people/cooltrainer_f.png');b=np.array(i);q=np.array(i.getpalette()[:48]).reshape(-1,3)
for k,v in {1:'f060a8',2:'682050',4:'b83880',8:'f8a8d0',11:'686898',5:'404070',10:'202040',12:'f8c838',14:'f8e078',9:'885050'}.items():q[k]=C(v)
o2=Image.fromarray(b,'P');o2.putpalette([int(v) for v in q.ravel()]);o2.save('graphics/object_events/pics/people/multiverse_test/neon_leader.png',bits=4)
open('graphics/object_events/palettes/neon_leader.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(v) for v in q))
W=Image.new('RGB',(1100,520),(160,203,140));t=o.convert('RGBA');z=np.array(t);z[a==0,3]=0;t=Image.fromarray(z).resize((512,512),0);W.paste(t,(0,0),t)
t=o2.convert('RGBA');z=np.array(t);z[b==0,3]=0;t=Image.fromarray(z).crop((0,0,96,32)).resize((576,192),0);W.paste(t,(515,0),t);W.save('/tmp/fr/cf.png')
