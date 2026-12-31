"""The Nexus cape with the jet pack: the cape's own flying pose, the pods of the jet pack pictures beside it"""
import numpy as np
from PIL import Image
P='/home/claude/repo/graphics/object_events/pics/people/'
c=Image.open(P+'costumes/nexus_cape_surfing.png');ca=np.array(c);cp=np.array(c.getpalette()[:48]).reshape(16,3)
j=Image.open(P+'multiverse_test/multiverse_male_jet.png');ja=np.array(j);jp=np.array(j.getpalette()[:48]).reshape(16,3)
o=np.zeros_like(ca);UP=1
near=[0]+[int(((cp[1:13]-jp[k])**2).sum(1).argmin())+1 for k in range(1,16)]
for f in range(6):
    b=ca[:,f*32:f*32+32];q=np.zeros_like(b);q[:-UP]=b[UP:]
    p=ja[:,f*32:f*32+32];m=np.zeros(p.shape,bool);X=np.arange(32)[None];Y=np.arange(32)[:,None]
    if f<4:q[((X<=8)|(X>=(23 if f<2 else 22)))&(Y>=19)]=0
    else:q[(X>=22)&(Y>=20)]=0
    if f<4:m=((X<=8)|(X>=22))&(Y>=19)&(p>0)
    else:m=(X>=21)&(Y>=20)&(p>0)
    r=np.array(near)[p];r[p==0]=0;q[m]=r[m];o[:,f*32:f*32+32]=q
i=Image.fromarray(o.astype(np.uint8));i.putpalette(c.getpalette());i.save(P+'costumes/nexus_cape_jet.png',bits=4)
W=Image.new('RGB',(192*8,32*8*3));
for k,z in enumerate((j,c,i)):W.paste(z.convert('RGB').resize((192*8,256),0),(0,k*256))
W.save('/tmp/fr/d.png')
