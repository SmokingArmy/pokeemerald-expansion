"""LEADER of the Flying Gym: a flyer in a sky-blue suit, goggles and a red scarf, never on the ground"""
import os;os.chdir('/home/claude/repo')
from PIL import Image
import numpy as np
C=lambda h:[int(h[i:i+2],16)//8*8 for i in(0,2,4)]
i=Image.open('graphics/trainers/front_pics/battle_girl.png');a=np.array(i);p=np.array(i.getpalette()[:48]).reshape(-1,3)
for k,v in {5:'f8d870',6:'d09838',7:'805028',8:'403038',9:'d8e8f0',10:'78c0f0',11:'3880d0',12:'d84040',13:'285090'}.items():p[k]=C(v)
Y,X=np.mgrid[0:64,0:64];o=a.copy();leg=(Y>=30)&(Y<49)&((X<29)|(X>=30)&(Y>=36)|(X>=29)&(X<36)&(Y<37))
leg&=~((Y<36)&(X>=36))
for s,t in((1,10),(2,10),(3,11),(4,13)):o[leg&(a==s)]=t
def px(s,y,x):
    for j,r in enumerate(s.split('/')):
        for k,c in enumerate(r):
            if c!='.':o[y+j,x+k]=int(c,16)
e=np.zeros_like(a,bool);e[14:19,31:41]=1
for t in(5,6):o[e&(a==t)]=8
o[(Y>50)&(a==6)]=8
# goggles, pushed up into the hair
px('.88888888888./8EE98EE9888./89EE89EE8.../.888.888....',9,33)
# the scarf: round the neck and out behind her
px('FCCCCF................./.FCCCCFF..FFFFF......../..FFCCCCFFCCCCCFF..FFF./....FFCCCCC7FCCCCFFCCF./......FFFFF..FFCCCCCCF./..............FFFCCFF../.................FF....',20,34)
im=Image.fromarray(o.astype(np.uint8),'P');im.putpalette([int(v) for v in p.ravel()]);im.save('graphics/trainers/front_pics/sky_leader.png',bits=4)
W=Image.new('RGB',(1500,700),(200,210,190))
def show(im,ar,s,pos):z=np.array(im.convert('RGBA'));z[ar==0,3]=0;t=Image.fromarray(z);t=t.resize((t.width*s,t.height*s),0);W.paste(t,pos,t)
show(im,o,8,(0,0));
j=Image.open('graphics/object_events/pics/people/girl_3.png');b=np.array(j);q=np.array(j.getpalette()[:48]).reshape(-1,3).copy();print([(n,tuple(v),int((b==n).sum())) for n,v in enumerate(q)])
import colorsys
c=b.copy()
OR=[n for n in range(1,16) if q[n][0]>180 and 90<q[n][1]<175 and q[n][2]<90 or tuple(q[n])==(0,0,0) and 0]
BL=[n for n in range(1,16) if q[n][2]>q[n][0]+40 and q[n][2]>120]
print('orange',OR,'blue',BL)
for n in OR:h,l,z=colorsys.rgb_to_hls(*(q[n]/255.));q[n]=np.array(colorsys.hls_to_rgb(.575,l*1.05,.75))*255//8*8
q[15]=C('d84040')
for f in range(9):
    z_=c[:,f*32:f*32+32];s_=b[:,f*32:f*32+32];top=np.nonzero(s_.any(1))[0][0];m_=np.isin(s_,(2,6,15));m_[top+9:]=0;z_[m_]=15
    n_=np.isin(s_,(4,7,10));  # a scarf under the chin
    r=top+18;z_[r][(s_[r]==13)|(s_[r]==14)]=15
im2=Image.fromarray(c,'P');im2.putpalette([int(v) for v in q.ravel()]);im2.save('graphics/object_events/pics/people/multiverse_test/sky_leader.png',bits=4)
open('graphics/object_events/palettes/sky_leader.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(x) for x in v) for v in q))
show(im2,c,3,(530,0));show(im2,c,6,(530,200));W.save('/tmp/fr/bg.png')
