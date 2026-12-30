import numpy as np
from PIL import Image
Y,X=np.mgrid[0:24,0:24];x=X-11.5;y=Y-11.5;a=np.radians(-35);u=x*np.cos(a)+y*np.sin(a);v=-x*np.sin(a)+y*np.cos(a)
deck=lambda d:(np.abs(x*np.cos(a)+(y-d)*np.sin(a))/11.3)**3+(np.abs(-x*np.sin(a)+(y-d)*np.cos(a))/4.3)**2.4<=1
t=deck(-2);s=(deck(-1)|deck(0)|deck(1))&~t;g=(deck(2)|deck(3))&~t&~s;v2=v+2*np.cos(a);u2=u+2*np.sin(a)
o=np.zeros((24,24),np.uint8);o[g&((X+Y)%2==0)]=5;o[s]=6;o[s&~np.pad(s|t,((0,1),(0,0)))[1:]]=5
o[t]=2;e=np.pad(t,1);r=t&~(e[:-2,1:-1]&e[2:,1:-1]&e[1:-1,:-2]&e[1:-1,2:]);o[r]=1
i=t&~r;o[i&(v2<-1.6)]=3;o[i&(np.abs(v2)<.8)]=5;o[i&(np.abs(v2)<.8)&(np.abs(u2)<5)]=2;o[i&(u2<-7.6)]=4
p=[(248,0,248),(16,0,0),(40,32,40),(112,104,120),(232,232,224),(56,208,248),(24,104,152)]+[(0,0,0)]*9
im=Image.fromarray(o);im.putpalette([c for q in p for c in q]);R='/home/claude/repo/graphics/items/'
im.save(R+'icons/hoverboard.png',bits=4)
open(R+'icon_palettes/hoverboard.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%q for q in p))
im.convert('RGB').resize((240,240),0).save('/tmp/fr/icon.png')
