# readable EXP and HP labels in the battle boxes (the EXP strip grows by two rows)
from PIL import Image
import numpy as np
G='/home/claude/repo/graphics/battle_interface/'
F={'E':('111','1..','11.','1..','111'),'X':('1.1','1.1','.1.','1.1','1.1'),'P':('111','1.1','111','1..','1..')}
H4={'H':('1.1','111','1.1','1.1'),'P':('111','1.1','111','1..')}
def rd(n):im=Image.open(G+n);return im,np.array(im)
def wr(n,im,a):o=Image.fromarray(a.astype(np.uint8),'P');o.putpalette(im.getpalette());o.save(G+n,bits=4)
def put(a,f,s,x,y,c):
    for ch in s:
        for j,r in enumerate(f[ch]):
            for i,v in enumerate(r):
                if v=='1':a[y+j,x+i]=c
        x+=4
im,a=rd('healthbox_singles_player.png');bar=a[35,32:96].copy()
a[34:40]=0
for y,(l,r) in enumerate(((4,103),(3,103),(2,102),(1,101),(1,100),(1,99))):
    a[34+y,l:r]=6;a[34+y,l-1]=5;a[34+y,r]=5
put(a,F,'EXP',18,34,9);a[36:38,32:96]=bar;a[36:38,31]=6
wr('healthbox_singles_player.png',im,a)
im,e=rd('expbar.png');n=e.copy();n[3]=6;n[4]=e[3];n[5]=e[4];n[6]=6;n[7]=6;wr('expbar.png',im,n)
im,h=rd('hpbar.png');h[2:6,10:22]=6;put(h,H4,'HP',13,2,7);wr('hpbar.png',im,h)
for r in h[:8,:32]:print(''.join('%x'%v if v else '.' for v in r))
for r in a[30:41]:print(''.join('%x'%v if v else '.' for v in r))
