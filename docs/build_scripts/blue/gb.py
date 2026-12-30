"""A world with four shades. Everything is drawn here, 16x16 blocks made of 8x8 tiles; every pixel has a shade (0 light .. 3 dark) and a ramp, so the same picture exists in full colour"""
import numpy as np
from PIL import Image
GB=[(224,248,208),(136,192,112),(52,104,86),(8,24,32)]
C=lambda s:[tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4)) for h in s.split()]
RAMP=dict(ground=C('f8e8c0 e0c890 a88858 382818'),grass=C('d0f0a0 78c850 389030 103818'),tree=C('b0e878 48a848 207040 082820'),water=C('d0f0f8 70b8f0 3068c0 102050'),roof=C('ffd0b0 f07848 b03838 401020'),roof2=C('e0d8ff 9890e8 5850b0 201848'),wall=C('f8f0e0 d8c8b0 907868 302028'),tower=C('f0e0f8 b8a0d8 705898 281840'),wood=C('f0d0a0 c89058 805030 301810'),stone=C('f0f0f8 b8b8c8 686880 202030'),flower=C('ffffff f878b8 d02868 501030'),floor=C('f0e8f8 c8b8e0 786098 281840'),red=C('ffe0d0 f86860 b82838 401018'),cream=C('fff8e0 f0d8a0 b09058 403018'))
RN=list(RAMP)
class Pic:
    def __init__(s,w,h,sh=0,r='ground'):s.W,s.H=w,h;s.sh=np.full((h*16,w*16),sh,np.uint8);s.rp=np.full((h*16,w*16),RN.index(r),np.uint8);s.sol=set();s.beh={}
    def px(s,x,y,art,r,solid=False,flip=False):
        """art: rows of text, '.' = leave"""
        for j,l in enumerate(art):
            for i,c in enumerate(l[::-1] if flip else l):
                if c!='.' and 0<=y+j<s.H*16 and 0<=x+i<s.W*16:s.sh[y+j,x+i]=int(c);s.rp[y+j,x+i]=RN.index(r)
    def bl(s,x,y,art,r,solid=False,**k):
        s.px(x*16,y*16,art,r,**k)
        if solid:
            for j in range((len(art)+15)//16):
                for i in range((len(art[0])+15)//16):s.sol.add((x+i,y+j))
    def rect(s,x,y,w,h,c,r=None):
        s.sh[y:y+h,x:x+w]=c
        if r:s.rp[y:y+h,x:x+w]=RN.index(r)
    def frame(s,x,y,w,h,c,fill=None,r=None):
        if r:s.rp[y:y+h,x:x+w]=RN.index(r)
        if fill is not None:s.sh[y:y+h,x:x+w]=fill
        s.sh[y,x:x+w]=c;s.sh[y+h-1,x:x+w]=c;s.sh[y:y+h,x]=c;s.sh[y:y+h,x+w-1]=c
    def solid(s,x,y,w=1,h=1):s.sol|={(i,j) for i in range(x,x+w) for j in range(y,y+h)}
    def free(s,x,y):s.sol.discard((x,y))
    def gray(s):return np.array(GB,np.uint8)[s.sh]
    def color(s):return np.array([RAMP[n] for n in RN],np.uint8)[s.rp,s.sh]
mir=lambda L:[l+l[::-1] for l in L]
TREE=mir('''......33
....3311
...31111
..311011
..310111
.3110112
.3111121
.3111212
.3211121
.3212212
..322121
..332222
...33322
.....332
......32
......33'''.split())
TUFT='''........
..1.....
.1.1....
........
......1.
.....1.1
........
........'''.split()
BLADES='''........
.2...2..
.21.212.
..212.2.
........
...2...2
2.212.21
12.2.212'''.split()
FENCE='''................
..3333....3333..
.311113..311113.
.310113..310113.
3311113333111133
1311113113111131
3311113333111133
.311113..311113.
.311113..311113.
3311113333111133
1311113113111131
3311113333111133
.311113..311113.
.322223..322223.
..3333....3333..
................'''.split()
SIGN='''................
.33333333333333.
.31111111111113.
.31000000000013.
.31033303303013.
.31000000000013.
.31033033330013.
.31000000000013.
.31111111111113.
.33333333333333.
....33....33....
....32....32....
....32....32....
....33....33....
...1331..1331...
................'''.split()
FLOWER=[[ '........','...33...','.330033.','.301103.','.330033.','...33...','...3..3.','..333.3.'],['........','....33..','..330033','..301103','..330033','....33..','...3..3.','..333.3.']]
GRAVE=mir('''........
....3333
...30000
..300111
..301111
..301333
..301111
..301133
..301111
..301333
..301111
..301111
..322222
.3333333
.3222222
.3333333'''.split())
URN=mir('''........
.....333
....3000
.....311
....3111
...31101
...31011
...31011
...31111
...32111
....3222
.....333
....3111
...33333
...32222
...33333'''.split())
STAIRU='''3333333333333333
3000000000000003
3000000000000003
3333333333333303
3222222222223303
3000000000003303
3333333333303303
3222222222303303
3000000000303303
3333333303303303
3222222303303303
3000000303303303
3333303303303303
3222303303303303
3000303303303303
3333333333333333'''.split()
STAIRD='''3333333333333333
3222222222222223
3233333333333323
3230000000000323
3231111111111323
3233333333333323
3232000000002323
3232111111112323
3233333333333323
3233200000023323
3233211111123323
3233333333333323
3233332222333323
3233333333333323
3222222222222223
3333333333333333'''.split()
PLANT=mir('''........
...33...
..3113.3
..310133
...31113
..331113
.3110133
.3111313
..333113
....3311
.....333
...33333
...31111
...31222
....3222
....3333'''.split())
def house(p,x,y,w,h,ramp,door,roofh=2,sign=None):
    """w,h in blocks; roof on top, wall below, door block at the bottom row"""
    X,Y,Wp,Hp=x*16,y*16,w*16,h*16;rh=roofh*16-4
    p.frame(X+1,Y+rh-2,Wp-2,Hp-rh+2,3,0,'wall')
    for j in range(Y+rh+6,Y+Hp-1,8):p.sh[j,X+2:X+Wp-2]=1
    p.rect(X,Y+4,Wp,rh-4,1,ramp);
    for j in range(Y+4,Y+rh,4):p.sh[j+3,X:X+Wp]=2
    for j in range(Y+4,Y+rh,8):
        for i in range(X+4+(j//8%2)*4,X+Wp,8):p.sh[j:j+3,i]=2
    p.rect(X+3,Y+1,Wp-6,3,0,ramp);p.sh[Y+1,X+3:X+Wp-3]=3;p.sh[Y+2,X+2:X+4]=3;p.sh[Y+2,X+Wp-4:X+Wp-2]=3
    p.sh[Y+3:Y+rh,X]=3;p.sh[Y+3:Y+rh,X+Wp-1]=3;p.sh[Y+rh-2,X:X+Wp]=3;p.sh[Y+rh-1,X:X+Wp]=2;p.sh[Y+rh,X+1:X+Wp-1]=3
    dx,dy=door
    for i in range(x,x+w):
        if i==dx:continue
        q=i*16;yy=(y+h-1)*16
        p.frame(q+3,yy+1,10,9,3,0,'water');p.sh[yy+2:yy+9,q+7:q+9]=3;p.sh[yy+3,q+4:q+7]=1;p.sh[yy+3,q+9:q+12]=1
    q,yy=dx*16,dy*16;p.frame(q+2,yy,12,16,3,2,'wood');p.rect(q+4,yy+2,8,6,1);p.frame(q+4,yy+2,8,6,3);p.rect(q+10,yy+10,2,2,0)
    p.solid(x,y,w,h);p.free(dx,dy);p.beh[dx,dy]='MB_NON_ANIMATED_DOOR'
    if sign:  # letters over the door
        p.frame(sign[0],sign[1],len(sign[2])*6+5,11,3,0,'cream')
        F=dict(P=['3333','3..3','3333','3...','3...'],C=['3333','3...','3...','3...','3333'],M=['3..3','3333','3333','3..3','3..3'],A=['3333','3..3','3333','3..3','3..3'],R=['3333','3..3','333.','3.3.','3..3'],T=['3333','.33.','.33.','.33.','.33.'])
        for k,c in enumerate(sign[2]):p.px(sign[0]+4+k*6,sign[1]+3,F[c],'cream')
def tower(p,x,y,w,h,dx):
    """the tall one: five storeys, narrower to the top, stripes like a honeycomb"""
    for f in range(h):
        ins=0 if f>=h-3 else 4 if f>=h-5 else 10 if f>=2 else 18
        X=x*16+ins;Wp=w*16-2*ins;Y=(y+f)*16
        p.rect(X,Y,Wp,16,1,'tower')
        for j in range(0,16,4):p.sh[Y+j+3,X:X+Wp]=2
        for j in range(0,16,8):
            for i in range(X+(j//8)*4,X+Wp,8):p.sh[Y+j:Y+j+3,i]=2
        p.sh[Y:Y+16,X:X+2]=3;p.sh[Y:Y+16,X+Wp-2:X+Wp]=3;p.sh[Y:Y+16,X+2:X+4]=0;p.sh[Y:Y+16,X+Wp-5:X+Wp-2]=2
        if f%2==1 and f<h-1:
            n=(w-1) if ins<5 else w-2;gap=Wp/(n+0.0)
            for k in range(n):
                q=int(X+gap*k+gap/2-5)
                if f==h-2 and dx*16-20<q<dx*16+26:continue
                p.frame(q,Y+2,10,13,3,3,'tower');p.rect(q+2,Y+4,6,9,2);p.rect(q+2,Y+4,3,4,1)
        if f in(0,2,h-5,h-3):
            p.rect(X-3 if f else X-2,Y-3,Wp+(6 if f else 4),6,0,'tower');p.frame(X-3 if f else X-2,Y-3,Wp+(6 if f else 4),6,3)
    # a stone bell on the roof
    cx=x*16+w*8;p.px(cx-8,y*16-19,mir('''.......3
.......3
......33
....3300
...30011
..300111
..301111
..301112
.3011122
.3333333
...32...
...32...
...32...
...32...
...32...
.3333333
.3222222'''.split()),'stone')
    q,yy=dx*16,(y+h-1)*16
    p.frame(q-6,yy-6,28,22,3,0,'stone');p.frame(q,yy,16,16,3,3);p.rect(q+2,yy+3,12,13,2);p.rect(q+5,yy+5,6,11,3);p.px(q+5,yy-5,['.3333.','330033','303303','330033'],'stone')
    p.solid(x,y,w,h);p.solid(x+1,y-1,w-2,1);p.free(dx,y+h-1);p.beh[dx,y+h-1]='MB_NON_ANIMATED_DOOR'
def water(p,cells,f):
    for x,y in cells:
        p.rect(x*16,y*16,16,16,1,'water')
        for j in range(4):
            for i in range(2):
                a=(x*16+i*8+(j%2)*4+f)%8+ (x*16+i*8);b=y*16+j*4+1
                for k,(dx,dy) in enumerate(((0,1),(1,0),(2,0),(3,1),(4,1))):
                    X=x*16+((i*8+(j%2)*4+f*1+dx)%16);p.sh[b+dy,X]=0 if k in(1,2) else 2
        for nx,ny,s in((x,y-1,'t'),(x-1,y,'l'),(x+1,y,'r'),(x,y+1,'b')):
            if (nx,ny) in cells:continue
            X,Y=x*16,y*16
            if s=='t':p.sh[Y,X:X+16]=3;p.sh[Y+1:Y+4,X:X+16]=2;p.sh[Y+4,X:X+16]=3
            if s=='b':p.sh[Y+15,X:X+16]=3
            if s=='l':p.sh[Y:Y+16,X]=3;p.sh[Y+1:Y+16,X+1]=0
            if s=='r':p.sh[Y:Y+16,X+15]=3;p.sh[Y+1:Y+16,X+14]=0
        p.solid(x,y)
