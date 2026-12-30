from PIL import Image
import numpy as np,subprocess,io,sys
from scipy.ndimage import label
def orig(p):return subprocess.run(['git','show','afe8a2c1b:'+p],capture_output=True).stdout
def wpal(p,P):open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in P))
def rpal(p):return [tuple(map(int,l.split())) for l in orig(p).decode().split('\n')[3:19]]
def save(p,a,P):
    im=Image.fromarray(a.astype(np.uint8),'P');im.putpalette([v for c in P for v in c]);im.save(p,bits=4)
T='graphics/trainers/'
CH={'brendan':[(16,88,136),(40,176,224),(56,208,248)],'may':[(136,32,88),(200,48,128),(232,72,168)]}
GRAY={('brendan','front',0):[7,8],('brendan','back',0):[8],('brendan','back',1):[8],('brendan','back',2):[10],('brendan','back',3):[10],
 ('may','front',0):[3],('may','back',0):[5],('may','back',1):[5],('may','back',2):[6],('may','back',3):[6,7]}
for n in CH:
    P=rpal(T+f'palettes/{n}.pal');P[2:5]=[(40,32,40),(64,56,64),(96,80,96)];P[6:9]=[(40,32,48),(64,56,72),(88,80,96)];P[9:12]=CH[n]
    for w in('front','back'):
        A=np.array(Image.open(io.BytesIO(orig(T+f'{w}_pics/{n}.png'))))&15
        for k in range(A.shape[0]//64):
            a=A[64*k:64*k+64];l,_=label((a>=9)&(a<=11),np.ones((3,3)));m=np.isin(l,GRAY[n,w,k])
            y,x=np.mgrid[:64,:64]
            if n=='brendan' and k==3:m&=(y<38)
            for s,t in((9,2),(10,3),(11,4)):a[m&(a==s)]=t
        save(T+f'{w}_pics/{n}.png',A,P)
    wpal(T+f'palettes/{n}.pal',P)
C={(104,72,88):(88,72,88),(104,72,96):(88,72,88),(72,48,64):(64,56,64),(80,56,72):(64,56,64),(40,32,48):(40,32,40),(56,32,56):(40,32,40),(144,112,128):(112,96,112),
(16,136,152):(40,176,224),(24,88,112):(24,104,152),(40,208,224):(56,208,248),(208,56,160):(208,56,144),(248,88,200):(232,80,176),(120,24,88):(136,32,88),
(248,208,184):(232,176,128),(216,160,120):(200,136,96),(184,120,80):(152,96,64),(56,72,88):(64,56,72),(32,40,48):(32,32,40),(80,88,96):(88,80,96),(88,96,104):(88,80,96),(104,112,120):(112,104,120),(120,128,136):(120,112,128)}
M='graphics/object_events/'
O={'normal':'duldduulldulddullx'[:0]+'dul'+'dduull'+'dul'+'dduull','machbike':'dulddu'+'ull','surfing':'dduull','fieldmove':'ddddd','fishing':'lllluuuudddd'}
for g in('male','female'):
    for s in O:
        p=M+f'pics/people/multiverse_test/multiverse_{g}_{s}.png';q=M+f'palettes/multiverse_{g}_{s}.pal'
        P=rpal(q);A=np.array(Image.open(io.BytesIO(orig(p))))&15;ix={c:i for i,c in enumerate(P)}
        br=[ix[c] for c in((40,208,224),(16,136,152),(24,88,112),(248,88,200),(208,56,160),(120,24,88)) if c in ix]
        h=[ix.get((104,72,88),ix.get((104,72,96))),ix.get((72,48,64),ix.get((80,56,72)))]
        dk=ix.get((24,88,112),ix.get((120,24,88)))
        print(g,s,A.shape[1]//32,O[s])
        for k in range(A.shape[1]//32):
            a=A[:,32*k:32*k+32];v=O[s][k];y,x=np.mgrid[:32,:32]
            hair=np.isin(a,h);top=np.where(hair.sum(1)>=2)[0].min();d=y-top;b=np.isin(a,br)
            if g=='male':m=b&(d>=14)&(d<=18)
            else:
                m=b&(d>=(16 if v=='u' else 15))&(d<=19)
                if v=='l':m|=b&(d>=14)&(d<=19)&(x>=(14 if s=='machbike' else 17))&(x<=(18 if s=='machbike' else 21))
            for i in br:a[m&(a==i)]=h[1] if i==dk else h[0]
        P=[C.get(c,c) for c in P];save(p,A,P);wpal(q,P)
