"""Aerie Town: the first bridge ended in the cliff; three more cells of planks bring it up to the grass.
Only pieces that the tileset already has, and the back post of its new end. Runs once (it looks whether it has run)"""
import struct,numpy as np,sys
from PIL import Image
R='/home/claude/repo/data/';W=90
PA,PB=R+'tilesets/primary/aerie/',R+'tilesets/secondary/aerie_b/'
A=bytearray(open(PA+'metatiles.bin','rb').read());B=bytearray(open(PB+'metatiles.bin','rb').read())
aa,ab=bytearray(open(PA+'metatile_attributes.bin','rb').read()),bytearray(open(PB+'metatile_attributes.bin','rb').read())
D=bytearray(open(R+'layouts/Aerie/map.bin','rb').read())
IM={0:Image.open(PA+'tiles.png'),1:Image.open(PB+'tiles.png')};AR={k:np.array(v) for k,v in IM.items()}
def T(t):
    a=AR[t>>9];t&=511;return a[t//16*8:t//16*8+8,t%16*8:t%16*8+8]
def pal(n):return [tuple(map(int,l.split())) for l in open((PA if n<6 else PB)+'palettes/%02d.pal'%n).read().split('\n')[3:19]]
get=lambda x,y:struct.unpack_from('<H',D,2*(y*W+x))[0]
def mt(i):
    b,i=(A,i) if i<512 else (B,i-512);return list(struct.unpack_from('<12H',b,i*24))
if get(34,26)&1023==445:sys.exit('done before')
def new(e,like):
    global B,ab
    n=512+len(B)//24;assert n<1023;B+=struct.pack('<12H',*e);k=len(ab)*24//len(B[:-24]);src,i=(aa,like) if like<512 else (ab,like-512);ab+=src[i*k:i*k+k];return n
def cell(x,y,m):struct.pack_into('<H',D,2*(y*W+x),0x3000|m)
def cellblk(x,y,m):struct.pack_into('<H',D,2*(y*W+x),get(x,y)&0xFC00|m)
def shut(x,y,m):struct.pack_into('<H',D,2*(y*W+x),0x3400|m)
# the old back post goes: cliff over it (these tiles are used nowhere else)
for t,a,b in((0x30b,5,8),(0x30d,5,8),(0x32a,5,8)):
    q=T(t);r=slice(4,8) if t==0x30b else slice(0,4) if t==0x30d else slice(0,3);q[r,a:b]=q[r,a-4:b-4] if t==0x30b else q[r,1:4]
    if t==0x30d:
        for y in range(4,8):q[y,5:8]=q[y,0]
for t,r in((0x30e,slice(4,8)),(0x310,slice(0,8)),(0x32b,slice(0,3))):
    q=T(t);q[r,0:2]=q[r,2:4]
T(0x310)[7,0:3]=13
# the new back post, six free tiles
P0,P5=pal(0),pal(5);near=lambda c:1+min(range(15),key=lambda i:sum((u-v)**2 for u,v in zip(P0[1+i],c)))
F=iter(range(0x81,0x91));z=lambda:np.zeros((8,8),np.uint8)
def put(a):
    t=next(F);T(t)[:]=a;return t
rail=[np.array([[near(P5[v]) if v else 0 for v in r] for r in T(t)],np.uint8) for t in(0x22b,0x22c)]
def post(a,r,left):
    if left:a[r,5]=12;a[r,6:8]=5
    else:a[r,0]=5;a[r,1]=1
    return a
a=post(z(),slice(6,8),1);a[4:6,5:8]=12;t1=put(a);a=post(z(),slice(6,8),0);a[4:6,0:2]=12;t2=put(a)
t3=put(post(rail[1].copy(),slice(0,8),1));t4=put(post(z(),slice(0,8),0))
a=T(0x277).copy();print(open(PA+'palettes/00.pal').read()==open(PB+'palettes/00.pal').read());t5=put(post(a,slice(0,3),1));t6=put(post(z(),slice(0,3),0))
# rail over the cliff
def over(x,y,e1,**k):
    m=get(x,y)&1023;e=mt(m);e[4:8]=[v or w for v,w in zip(e1,e[4:8])];return new(e,m)
R1=[0,0,0x522b,0x522c]
for x in(32,33):shut(x,24,over(x,24,R1))
shut(34,24,over(34,24,[0,t1,0x522b,t3]));m=over(35,24,[t2,0,t4,0]);cell(35,24,m)
for x in(32,33,34):
    m=get(x,25)&1023;e=mt(m);e[2:4]=[0x272,0x273];e[4:8]=[0x276,t5 if x==34 else 0x277,0,0];e[8:]=[0]*4;cell(x,25,new(e,589))
cell(35,25,over(35,25,[t6,0,0,0]))
# the front: planks, front rope, the front post at the new end
cell(31,26,444);cell(32,26,444);cell(33,26,444);cell(34,26,445)
m=get(35,26)&1023;e=mt(m);e[8:]=[0x2b3,0,0x2b4,0];cell(35,26,new(e,m))
# the shade under the planks
for x in(32,33,34):
    m=get(x,27)&1023;e=mt(m);e[8:]=[0x2c8,0,0,0];e[4:6]=[0x52cf,0x52cf];shut(x,27,new(e,m))
for k,p in((0,PA),(1,PB)):
    im=Image.fromarray(AR[k],'P');im.putpalette(IM[k].getpalette());im.save(p+'tiles.png',bits=4)
open(PB+'metatiles.bin','wb').write(B);open(PB+'metatile_attributes.bin','wb').write(ab);open(R+'layouts/Aerie/map.bin','wb').write(D);print(512+len(B)//24)
