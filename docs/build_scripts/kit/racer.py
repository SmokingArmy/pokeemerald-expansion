import numpy as np
from PIL import Image
R='/home/claude/repo/graphics/object_events/'
a0=np.array(Image.open(R+'pics/people/man_2.png'))
SK=[(247,214,189),(214,156,115),(115,58,66)]
def make(suit,suit2,stripe=None):
    a=a0.copy();a[a==9]=15;a[a==14]=13;o=a.copy()
    for f in range(9):
        s=a[:,f*32:f*32+32];p=s.copy();ys,xs=np.nonzero(p);t=ys.min();side=f in(2,7,8);c=(xs.min()+xs.max())//2
        dx=[x for x in range(32) if p[t+6,x]];c=(dx[0]+dx[-1])//2
        for y in range(t,32):
            r=y-t
            for x in range(32):
                v=p[y,x]
                if v not in(5,7):
                    if r>=19 and r<=20 and v==4 and not side and abs(x-c)>=4:s[y,x]=5     # white shoulders
                    continue
                if r<=10:                                   # shell with a stripe over the middle
                    if not side and abs(x-c)<=1:s[y,x]=4 if v==5 else 6
                    if side:
                        col=[q for q in range(t,t+11) if p[q,x] in(5,7)]
                        if col and y-col[0]<2 and r<8:s[y,x]=4 if v==5 else 6
                elif r<=15:
                    if side and r<=12:
                        bs=[q for q in range(32) if p[y,q]==11]
                        if bs and x>max(bs) and r<=12 and x>16:continue
                    s[y,x]=((13 if r==12 and (x-c)%5==0 else 14) if r<=13 else 9) if (f in(0,3,4) and abs(x-c)<=6) or (side and x<=c) else (4 if r<=12 else 6)
                elif r>=19:s[y,x]=11 if v==5 else 12        # dark trousers
    for f in range(9):                                      # lower dome
        b=a[:,f*32:f*32+32];t=np.nonzero(b)[0].min();n=b.copy();n[t+2:t+7]=b[t:t+5];n[t:t+2]=0;b[:]=n
    pal=[(120,170,120)]+SK+[suit,(236,238,248),suit2,(172,180,208),(99,74,66),(16,112,168),(74,74,90),(56,60,88),(40,40,60),(181,173,189),(64,216,248),(0,0,0)]
    return a,pal
def save(p,a,c):
    i=Image.fromarray(a.astype(np.uint8));i.putpalette([v for x in c for v in x]);i.save(p,bits=4)
M,P=make((224,48,64),(144,24,56));save(R+'pics/people/multiverse_test/racer.png',M,P)
open(R+'palettes/multiverse_racer.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%x for x in P))
for n,s,d in(('amber',(248,168,40),(176,96,16)),('green',(72,208,104),(24,128,72)),('violet',(176,96,248),(104,40,168))):
    q,c=make(s,d);save(f'/home/claude/w/race/racer_{n}.png',q,c)
W=Image.new('RGB',(9*160,4*160),(110,150,110))
import glob
for j,f in enumerate([R+'pics/people/multiverse_test/racer.png']+sorted(glob.glob('/home/claude/w/race/racer_*.png'))):
    i=Image.open(f);a=np.array(i);r=np.array(i.convert('RGB'));r[a==0]=(110,150,110);W.paste(Image.fromarray(r).resize((288*5,160),0),(0,j*160))
W.save('/tmp/fr/racer.png')
