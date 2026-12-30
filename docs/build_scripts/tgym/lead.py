import os;os.chdir('/home/claude/repo')
from PIL import Image
import numpy as np
C=lambda h:[int(h[i:i+2],16)//8*8 for i in(0,2,4)]
i=Image.open('graphics/trainers/front_pics/pyramid_king_brandon.png');a=np.array(i);p=np.array(i.getpalette()[:48]).reshape(-1,3)
for k,v in {5:'70b0d8',6:'3870a8',7:'284878',8:'182848',9:'e0e0e8',11:'9898a8',13:'f8c838'}.items():p[k]=C(v)
face=np.zeros_like(a,bool);face[13:20,27:36]=1;hair=np.zeros_like(a,bool);hair[0:18,22:42]=1;hair&=~face
o=a.copy()
for s,t in((2,14),(1,14),(3,9),(10,11),(12,11)):o[hair&(a==s)]=t
# a captain's cap
def row(y,x0,x1,c):o[y,x0:x1+1]=c
o[0:9,20:44]=np.where(True,0,0)
rows=[(1,29,36),(2,26,39),(3,25,40),(4,24,41),(5,24,41),(6,25,40)]
for y,x0,x1 in rows:row(y,x0,x1,14);o[y,x0]=15;o[y,x1]=15;o[y,x1-2:x1]=11 if y>3 else 9
row(0,30,35,15);row(1,28,37,15);row(1,30,35,14);row(6,27,31,9)
row(7,25,40,7);row(8,25,40,7);row(7,26,30,6);o[7:9,25]=15;o[7:9,40]=15;row(9,24,38,15);row(10,25,36,8);o[5:9,31:33]=13;o[6,30]=13;o[6,33]=13
im=Image.fromarray(o,'P');im.putpalette([int(v) for v in p.ravel()]);im.save('graphics/trainers/front_pics/tide_leader.png',bits=4)
j=Image.open('graphics/object_events/pics/people/sailor.png');b=np.array(j);q=np.array(j.getpalette()[:48]).reshape(-1,3)
for k,v in {13:'4880b8',12:'284878',14:'f8c838',5:'70b0d8'}.items():q[k]=C(v)
c=b.copy()
for f in range(9):
    z=c[:,f*32:f*32+32];s=b[:,f*32:f*32+32];top=np.nonzero(s.any(1))[0][0];B=np.zeros_like(s,bool);B[top+13:]=1
    z[B&(s==4)]=13;z[B&(s==10)]=12;z[B&(s==9)]=12
im2=Image.fromarray(c,'P');im2.putpalette([int(v) for v in q.ravel()]);im2.save('graphics/object_events/pics/people/multiverse_test/tide_leader.png',bits=4)
open('graphics/object_events/palettes/tide_leader.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(x) for x in v) for v in q))
W=Image.new('RGB',(1500,512),(115,197,164))
for im_,ar,s,pos in((im,o,8,(0,0)),(im2,c,3,(530,0))):
    z=np.array(im_.convert('RGBA'));z[ar==0,3]=0;t=Image.fromarray(z);t=t.resize((t.width*s,t.height*s),0);W.paste(t,pos,t)
W.save('/tmp/fr/bn.png')
