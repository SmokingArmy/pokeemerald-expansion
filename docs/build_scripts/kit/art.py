# Match battle art + portraits to the protagonist master sheet colours. Always starts from the committed originals.
import subprocess,io,numpy as np
from PIL import Image
import os;os.chdir('/home/claude/repo');T='backup-before-kit14'
def src(p):return subprocess.check_output(['git','show',f'{T}:{p}'])
def wpal(p,c):open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(x) for x in c))
def save(p,a,c):
    i=Image.fromarray(a.astype(np.uint8),'P');i.putpalette([v for x in c for v in x]);
    bits=4;i.save(p,bits=bits)
R={'brendan':[(24,88,112),(16,136,152),(40,208,224)],'may':[(120,24,88),(208,56,160),(248,88,200)]}
HAIR=[(40,32,48),(72,48,64),(104,72,88)];NAVY=[(32,40,48),(56,72,88),(80,88,96)]
HOOD={('brendan','f'):[(30,20,42,25)],('may','f'):[(29,22,43,27)],
 ('brendan','b0'):[(18,31,34,38)],('brendan','b1'):[(27,31,43,38)],('brendan','b2'):[(26,31,43,37)],('brendan','b3'):[(12,30,30,38)],
 ('may','b0'):[(22,32,38,40)],('may','b1'):[(27,32,43,40)],('may','b2'):[(26,32,43,38)],('may','b3'):[(14,32,31,39)]}
def hood(a,n,k):
    for x0,y0,x1,y1 in HOOD[n,k]:
        s=a[y0:y1,x0:x1]
        o=s.copy()
        for f,t in ((2,9),(6,9),(3,9),(7,9),(4,10),(8,10)):s[o==f]=t
for n in R:
    for q in('front','back'):
        p=f'graphics/trainers/{q}_pics/{n}.png';i=Image.open(io.BytesIO(src(p)));a=np.array(i).copy();c=np.array(i.getpalette()[:48]).reshape(-1,3).tolist()
        c[2:5]=HAIR;c[6:9]=NAVY;c[9:12]=R[n]
        if q=='front':hood(a,n,'f')
        else:
            for k in range(4):hood(a[k*64:k*64+64],n,f'b{k}')
        save(p,a,c)
        if q=='front':wpal(f'graphics/trainers/palettes/{n}.pal',c)

# portraits: hood = every hoodie pixel in the lower part; hair above keeps its place
import glob
def MUG(g,a,c):
    Y,X=np.mgrid[0:64,0:64];o=a.copy()
    if g=='boy':
        a[o==6]=9;a[o==5]=4;b=np.isin(o,(3,4,5,7,8))
        hd=(Y>=48)&(X>=12)&(X<=51)&b&~((Y>=58)&(X<=17))&~((Y>=60)&(X>=44))&~((Y>=57)&(X<=31)&(Y-57>=(X-19)*.35))
        inner=(X>=40)&(X<=46)&(Y<=55)&np.isin(o,(3,4))|(X>=22)&(X<=30)&(Y<=51)&(o==3)
        hd&=~inner
        a[hd&np.isin(o,(3,4,5))]=6;a[hd&(o==7)]=6;a[hd&(o==8)]=10
        sh=(Y>=56)&~hd&b;a[sh&np.isin(o,(5,7,8))]=5
        c[3]=(40,32,48);c[4]=(56,40,56);c[7]=(84,58,74);c[8]=(108,76,92);c[6]=(24,88,112);c[5]=(56,72,88);c[10]=(16,136,152);c[12]=(40,208,224)
    else:
        a[o==2]=3;b=np.isin(o,(2,3,4,8,9))
        L=(X>=21)&(X<=44)&(Y>=51)&(Y<=62)&(Y>=51+np.maximum(0,(24-X)))&(Y<=57+np.maximum(0,(X-26))*.33)
        Q=(X>=46)&(X<=56)&(Y>=51)&(Y<=61)&(Y>=52)
        hd=(L|Q)&b
        a[hd&np.isin(o,(2,3))]=5;a[hd&(o==4)]=7;a[hd&np.isin(o,(8,9))]=10
        sh=(Y>=57)&(X>=19)&b&~hd;a[sh&np.isin(o,(8,9))]=2
        c[2]=(56,72,88);c[3]=(40,32,48);c[4]=(60,42,60);c[8]=(84,58,76);c[9]=(112,80,98);c[5]=(80,16,64);c[7]=(136,32,96);c[10]=(208,56,160);c[12]=(248,88,200)
from scipy import ndimage as N
for g,n in(('boy','brendan'),('girl','may')):
    base=np.array(Image.open(io.BytesIO(src(f'graphics/mugshots/{g}_neutral.png'))))
    for p in sorted(glob.glob(f'graphics/mugshots/{g}_*.png')):
        i=Image.open(io.BytesIO(src(p)));a=np.array(i).copy();c=np.array(i.getpalette()[:48]).reshape(-1,3).tolist()
        MUG(g,a,c);save(p,a,c)
    wpal(f'graphics/mugshots/{g}.pal',c)
