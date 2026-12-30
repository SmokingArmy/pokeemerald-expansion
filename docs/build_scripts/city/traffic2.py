import numpy as np,pickle
from PIL import Image
R='/home/claude/repo/graphics/field_effects/pics/ambient/';D=pickle.load(open('/home/claude/w/city/cars.pkl','rb'));o=D['hover','left'].copy();p=o[...,:3].astype(int);k=o[...,3]>0
gr=k&(p[...,1]>p[...,0]+6)&(p[...,1]>p[...,2]+6);o[gr,:3]=(30,30,44)
C=lambda h:np.array([int(h[i:i+2],16) for i in(0,2,4)])
FX=['181828','383860','585888','38c8e0','90f8f8','f04898'];BODY=[['7878a0','a8a8d0','e0d8e8'],['a02878','e058a8','ffc0e0'],['b06820','f0b038','fff0a0']]
p=o[...,:3].astype(int);lum=p.sum(2)/3;I=np.zeros(k.shape,int)
cy=(p[...,1]>p[...,0]+60)&(p[...,2]>p[...,0]+60)
pk=(p[...,0]>p[...,1]+60)
for y,x in np.argwhere(k):
    c=p[y,x]
    if cy[y,x]:I[y,x]=5 if lum[y,x]>205 else 4
    elif pk[y,x]:I[y,x]=6
    else:
        L=lum[y,x];I[y,x]=1 if L<50 else 2 if L<84 else 3 if L<112 else 7 if L<152 else 8 if L<200 else 9
_I=I.copy()
for y in range(1,13):
    for x in range(1,I.shape[1]-1):
        n=_I[y-1:y+2,x-1:x+2].ravel()
        if _I[y,x]>=7 and np.isin(np.delete(n,4),(1,2,3)).sum()>=5:I[y,x]=3
h,w=k.shape;sh=np.zeros((96,64),np.uint8)
for n in range(3):
    q=I.copy();q[q>=7]+=3*n;sh[n*32+4:n*32+4+h,(64-w)//2:(64-w)//2+w]=q[:,::-1]     # nose to the right
P=['000000']+FX+sum(BODY,[]);pal=[int(v) for c in P for v in C(c)]
i=Image.fromarray(sh,'P');i.putpalette(pal);i.save(R+'hover_cars.png',bits=4);open(R+'hover_cars.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(pal[j*3:j*3+3]) for j in range(16)))
i.convert('RGB').resize((512,768),0).save('/tmp/fr/cars.png');np.save('/home/claude/w/city/hover_idx.npy',I)
f='/home/claude/repo/src/multiverse_ambient.c';s=open(f).read()
s=s.replace('hover_cars.png", ".4bpp", "-mwidth 4 -mheight 2")','hover_cars.png", ".4bpp", "-mwidth 8 -mheight 4")')
if 'sOam_64x32' not in s:s=s.replace('static const struct OamData sOam_Shadow','static const struct OamData sOam_64x32 = {.shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 1};\nstatic const struct OamData sOam_Shadow',1)
s=s.replace('CreateAmbientSprite(&sOam_32x16, TAG_CAR','CreateAmbientSprite(&sOam_64x32, TAG_CAR').replace('dir > 0 ? -24 : DISPLAY_WIDTH + 24, sLaneY[lane], 1)','dir > 0 ? -34 : DISPLAY_WIDTH + 34, sLaneY[lane], 1)').replace('Random() % HOVER_CARS * 8','Random() % HOVER_CARS * 32')
if 'behind the text' not in s:s=s.replace("    x = ScreenX(sprite);\n    if (sprite->data[1] > 0 ? x","    x = ScreenX(sprite);\n    sprite->invisible = ArePlayerFieldControlsLocked() && ScreenY(sprite) > 100; // stay out from behind the text box\n    if (sprite->data[1] > 0 ? x")
s=s.replace('{10, 34, 126, 148}','{12, 38, 122, 148}')
if '#include "script.h"' not in s:s=s.replace('#include "rtc.h"\n','#include "rtc.h"\n#include "script.h"\n')
open(f,'w').write(s)
c=open('city.py').read()
if 'hover_idx' not in c:
    a=c.index("def car():");b=c.index("CAR=car()")
    c=c[:a]+'''def car():                                             # the user's hover car, parked
    I=np.load('/home/claude/w/city/hover_idx.npy');h,w=I.shape;o=np.zeros((24,48,4),np.uint8);q=o[:h,3:3+w];mp={1:G_(0),2:G_(2),3:G_(4),4:N_(3),5:N_(4),6:N_(2),7:G_(7),8:G_(8),9:G_(9)}
    for k,v in mp.items():q[I==k,:3]=v
    q[I>0,3]=255;o[22:24,10:38,:3]=G_(1);o[22:24,10:38,3]=255;return o
'''+c[b:];open('city.py','w').write(c)
