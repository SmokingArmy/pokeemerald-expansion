"""Observatory Gym drawn as one picture: midnight stone, brass, starlight. scene(k): 0 dark, 1 beams across, 2 beams up and down, 3 crossing, 4 crystals lit and gates open"""
import sys;sys.path[:0]=['/home/claude/w/ogym']
from level import *
from PIL import Image,ImageDraw
import numpy as np,math
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
K=C('101020');FL=[C(q) for q in('303868','283060','384078','202850')];ST=[C(q) for q in('9098c0','6870a0','485088','303868','202448')];GO=[C(q) for q in('fff0a8','f0c048','b87828','684018')];SK=[C(q) for q in('101030','181848','283068','384888')];GL=[C(q) for q in('ffffff','f8f8c0','f0e080','8890a0','505890')];CR=[C(q) for q in('e0f8ff','90d8f8','4890d8','285098')]
GX=0
def cell(k):                                              # floor tile, plain or with an inlaid star
    i=Image.new('RGB',(16,16),FL[0]);d=ImageDraw.Draw(i);d.line((0,15,15,15),fill=FL[3]);d.line((15,0,15,15),fill=FL[3]);d.line((0,0,14,0),fill=FL[2]);d.line((0,0,0,14),fill=FL[2]);d.point((4,11),fill=FL[1]);d.line((9,4,12,4),fill=FL[1])
    if k:d.polygon([(7,2),(9,6),(13,7),(9,9),(7,13),(5,9),(1,7),(5,6)],fill=C('6870a0'));d.line((7,4,7,11),fill=C('9098c0'));d.line((3,7,11,7),fill=C('9098c0'))
    return i
F0,F1=cell(0),cell(1)
def beam(i,x,y,h,v):
    d=ImageDraw.Draw(i);X,Y=x*16,y*16
    if h:
        for o,c in((3,4),(2,3),(1,2)):d.rectangle((X,Y+7-o,X+15,Y+8+o),fill=GL[c])
    if v:
        for o,c in((3,4),(2,3),(1,2)):
            d.rectangle((X+7-o,Y,X+8+o,Y+15),fill=GL[c])
            if h:d.rectangle((X,Y+7-o+1,X+15,Y+8+o-1),fill=GL[max(2,c-1)]) if o>1 else 0
    if h:d.rectangle((X,Y+7,X+15,Y+8),fill=GL[1]);d.line((X,Y+7,X+15,Y+7),fill=GL[0])
    if v:d.rectangle((X+7,Y,X+8,Y+15),fill=GL[1]);d.line((X+7,Y,X+7,Y+15),fill=GL[0])
def mirror(o,lit):
    i=(F0).copy();d=ImageDraw.Draw(i);d.ellipse((1,3,14,15),fill=K);d.ellipse((2,3,13,14),fill=GO[2]);d.ellipse((2,3,13,12),fill=GO[1]);d.ellipse((4,5,11,10),fill=GO[3])
    g=(GL[0],GL[1],GL[2]) if lit else (CR[0],CR[1],CR[2]);p=[(2,12),(12,1),(14,3),(4,14)]
    q=[(3,12),(12,2),(13,3),(4,13)]
    if o:p=[(15-x,y) for x,y in p];q=[(15-x,y) for x,y in q]
    d.polygon(p,fill=K);d.polygon(q,fill=g[1]);d.line((q[0],q[1]),fill=g[0]);d.line((q[2],q[3]),fill=g[2])
    if lit:
        for x,y in((7,0),(0,7),(15,7),(7,15)):d.point((x,y),fill=GL[1])
    return i
def crystal(lit):                                         # set into the wall, 16 x 16
    i=Image.new('RGBA',(16,16),(0,0,0,0));d=ImageDraw.Draw(i);d.rectangle((1,1,14,15),fill=K);d.rectangle((2,2,13,14),fill=GO[2]);d.rectangle((2,2,13,2),fill=GO[0]);d.rectangle((3,3,12,14),fill=GO[3]);c=(GL[0],GL[1],GL[2],GO[1]) if lit else CR
    d.polygon([(7,3),(12,8),(8,14),(7,14),(3,8)],fill=K);d.polygon([(7,4),(11,8),(7,13),(4,8)],fill=c[2]);d.polygon([(7,4),(7,12),(4,8)],fill=c[1]);d.line((7,5,5,8),fill=c[0]);return i
def window(w=24,h=34,moon=0,sd=0):
    i=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(i);r=w//2;d.pieslice((0,0,w-1,w-1),180,360,fill=K);d.rectangle((0,r,w-1,h-1),fill=K);d.pieslice((1,1,w-2,w-2),180,360,fill=GO[1]);d.rectangle((1,r,w-2,h-2),fill=GO[1]);d.rectangle((w-3,r,w-2,h-2),fill=GO[2]);d.pieslice((3,3,w-4,w-4),180,360,fill=SK[1]);d.rectangle((3,r,w-4,h-4),fill=SK[1]);d.rectangle((3,h-14,w-4,h-4),fill=SK[2]);d.rectangle((3,h-8,w-4,h-4),fill=SK[3])
    rs=np.random.RandomState(sd)
    for _ in range(9):x,y=rs.randint(5,w-5),rs.randint(7,h-6);d.point((x,y),fill=[ST[0],GO[0]][rs.randint(2)])
    if moon:d.ellipse((7,8,15,16),fill=GO[0]);d.ellipse((10,7,17,14),fill=SK[1])
    d.line((r,4,r,h-4),fill=K);d.line((3,h//2+4,w-4,h//2+4),fill=K);return i
def orrery(f,n=8):                                        # 48 x 48: planets on brass arms
    i=Image.new('RGBA',(48,48),(0,0,0,0));d=ImageDraw.Draw(i);d.rectangle((14,38,33,47),fill=K);d.rectangle((15,39,32,46),fill=GO[2]);d.line((15,39,32,39),fill=GO[0]);d.rectangle((22,22,25,39),fill=K);d.line((23,22,23,38),fill=GO[1]);cx,cy=23,19;P=[]
    for r,s,c,ph,sp in((9,2,('f0a878','c06840'),0,2),(15,3,('90d8f8','4890d8'),.35,1),(21,4,('e0a0d8','9858b0'),.7,1)):
        t=2*math.pi*(ph+sp*f/n);x,y=cx+r*math.cos(t),cy+r*.55*math.sin(t);P.append((math.sin(t),x,y,s,c));d.ellipse((cx-r,cy-r*.55,cx+r,cy+r*.55),outline=GO[3])
    def pl(q):
        _,x,y,s,c=q;d.line((cx,cy,x,y),fill=GO[1]);d.ellipse((x-s-1,y-s-1,x+s+1,y+s+1),fill=K);d.ellipse((x-s,y-s,x+s,y+s),fill=C(c[1]));d.ellipse((x-s,y-s,x+s-2,y+s-2),fill=C(c[0]))
    for q in sorted(P):
        if q[0]<0:pl(q)
    d.ellipse((cx-6,cy-6,cx+6,cy+6),fill=K);d.ellipse((cx-5,cy-5,cx+5,cy+5),fill=GO[1]);d.ellipse((cx-4,cy-4,cx+2,cy+2),fill=GO[0])
    for q in sorted(P):
        if q[0]>=0:pl(q)
    return i
def telescope():                                          # 80 x 64
    i=Image.new('RGBA',(80,64),(0,0,0,0));d=ImageDraw.Draw(i)
    d.polygon([(28,63),(36,40),(46,40),(54,63)],fill=K);d.polygon([(30,62),(37,41),(45,41),(52,62)],fill=ST[2]);d.line((37,42,31,61),fill=ST[0]);d.rectangle((24,58,58,63),fill=K);d.rectangle((25,59,57,62),fill=ST[1]);d.line((25,59,57,59),fill=ST[0])
    def seg(a,b,w,c0,c1,c2):
        ax,ay=a;bx,by=b;L=math.hypot(bx-ax,by-ay);nx,ny=-(by-ay)/L,(bx-ax)/L;q=lambda p,s:(p[0]+nx*s,p[1]+ny*s)
        d.polygon([q(a,-w-1),q(b,-w-1),q(b,w+1),q(a,w+1)],fill=K);d.polygon([q(a,-w),q(b,-w),q(b,w),q(a,w)],fill=c1);d.polygon([q(a,-w),q(b,-w),q(b,-w+w*.6),q(a,-w+w*.6)],fill=c0);d.polygon([q(a,w*.4),q(b,w*.4),q(b,w),q(a,w)],fill=c2)
    seg((12,54),(24,46),4,GO[1],GO[2],GO[3]);seg((22,48),(48,30),7,ST[0],ST[1],ST[2]);seg((46,32),(72,14),10,ST[0],ST[1],ST[2]);seg((44,33),(48,30),11,GO[0],GO[1],GO[2]);seg((68,17),(74,13),12,GO[0],GO[1],GO[2]);d.ellipse((35,34,46,45),fill=K);d.ellipse((36,35,45,44),fill=GO[1]);d.ellipse((38,37,41,40),fill=GO[0]);return i
def projector():                                          # the lamp of room one, looks to the right: 16 x 16
    i=F0.copy();d=ImageDraw.Draw(i);d.rectangle((1,2,11,14),fill=K);d.rectangle((2,3,10,13),fill=GO[1]);d.rectangle((2,3,10,4),fill=GO[0]);d.rectangle((2,11,10,13),fill=GO[2]);d.rectangle((10,4,15,11),fill=K);d.rectangle((11,5,15,10),fill=GL[1]);d.line((11,7,15,7),fill=GL[0]);d.ellipse((4,5,8,9),fill=K);return i
MI={p for R in ROOMS for p,_ in R['mir']};SOL=set();FLOOR=set()
DECO=[]
def scene(k):
    i=Image.new('RGB',(W*16,H*16),K);d=ImageDraw.Draw(i);w=W*16;FLOOR.clear();SOL.clear()
    for y in range(3,H):
        for x in range(1,W-1):i.paste(F1 if (x*3+y*5)%11==0 and (x,y) not in MI and not(y<7 and x in(2,3,4,14,15,16)) else F0,(x*16,y*16));FLOOR.add((x,y))
    # side walls
    for x0 in(0,w-16):
        d.rectangle((x0,0,x0+15,H*16),fill=ST[4]);a_,b_=(x0,x0+15);d.rectangle((x0+(0 if x0 else 12),0,x0+(3 if x0 else 15),H*16),fill=GO[2]);d.line((x0+(1 if x0 else 13),0,x0+(1 if x0 else 13),H*16),fill=GO[1]);d.line((x0+(4 if x0 else 11),0,x0+(4 if x0 else 11),H*16),fill=K);d.line((x0+(0 if x0 else 15),0,x0+(0 if x0 else 15),H*16),fill=K)
    def wall(y,gate,goal):                                # two cells high: a ledge and a face
        Y=y*16;d.rectangle((0,Y,w,Y+31),fill=K);d.rectangle((0,Y,w,Y+7),fill=ST[4]);d.rectangle((0,Y+8,w,Y+10),fill=GO[1]);d.line((0,Y+8,w,Y+8),fill=GO[0]);d.line((0,Y+10,w,Y+10),fill=GO[2]);d.line((0,Y+11,w,Y+11),fill=K);d.rectangle((0,Y+12,w,Y+30),fill=ST[2])
        for x in range(0,w,16):d.line((x,Y+12,x,Y+21),fill=ST[3]);d.line((x+8,Y+22,x+8,Y+30),fill=ST[3])
        d.line((0,Y+21,w,Y+21),fill=ST[3]);d.line((0,Y+12,w,Y+12),fill=ST[1]);d.line((0,Y+22,w,Y+22),fill=ST[1]);d.line((0,Y+31,w,Y+31),fill=K);d.rectangle((16,Y+32,w-17,Y+34),fill=FL[3])
        for x in range(W):FLOOR.discard((x,y));FLOOR.discard((x,y+1))
        gx=gate*16;i.paste(F0,(gx,Y));i.paste(F0,(gx,Y+16))
        for x in(gx-6,gx+16):d.rectangle((x,Y,x+5,Y+31),fill=K);d.rectangle((x+1,Y+1,x+4,Y+30),fill=GO[1]);d.line((x+1,Y+1,x+1,Y+30),fill=GO[0]);d.line((x+4,Y+1,x+4,Y+30),fill=GO[2])
        if k!=4:
            for x in range(gx+1,gx+15,4):d.rectangle((x,Y+4,x+1,Y+30),fill=CR[1]);d.line((x,Y+4,x,Y+30),fill=CR[0])
            d.rectangle((gx,Y+4,gx+15,Y+6),fill=CR[2]);d.line((gx,Y+4,gx+15,Y+4),fill=CR[0]);d.rectangle((gx,Y+27,gx+15,Y+29),fill=CR[2]);d.line((gx,Y+27,gx+15,Y+27),fill=CR[0])
        c=crystal(k==4);i.paste(c,(goal[0]*16,goal[1]*16),c)
        for x in range(2,W-2):
            if abs(x-gate)>1 and abs(x-goal[0])>1 and x%3==2:d.rectangle((x*16+4,Y+15,x*16+11,Y+26),fill=K);d.rectangle((x*16+5,Y+16,x*16+10,Y+25),fill=SK[1]);d.point((x*16+7,Y+18),fill=GO[0]);d.point((x*16+9,Y+22),fill=ST[0]);d.point((x*16+6,Y+23),fill=ST[0])
    for R,y in zip(ROOMS,(22,15,8)):wall(y,R['gate'],R['goal'])
    # the open dome behind the leader
    d.rectangle((0,0,w,47),fill=ST[3])
    for y in range(0,48,12):d.line((0,y,w,y),fill=ST[4])
    d.rectangle((0,40,w,43),fill=GO[1]);d.line((0,40,w,40),fill=GO[0]);d.line((0,43,w,43),fill=GO[2]);d.rectangle((0,44,w,46),fill=ST[2]);d.line((0,47,w,47),fill=K);d.line((0,39,w,39),fill=K);d.rectangle((16,48,w-17,50),fill=FL[3])
    cx=w//2;d.ellipse((cx-74,-60,cx+73,108),fill=K);d.ellipse((cx-72,-58,cx+71,106),fill=GO[1]);d.ellipse((cx-70,-56,cx+69,104),fill=K);d.ellipse((cx-69,-55,cx+68,103),fill=SK[0]);d.ellipse((cx-60,-20,cx+59,110),fill=SK[1]);d.ellipse((cx-50,10,cx+49,116),fill=SK[2])
    for y in range(3,8):
        for x in range(1,W-1):i.paste(F1 if (x*3+y*5)%11==0 and not(y<7 and (x in(2,3,4,14,15,16))) else F0,(x*16,y*16))
    rs=np.random.RandomState(5)
    for _ in range(70):
        x,y=rs.randint(cx-62,cx+62),rs.randint(1,38);d.point((x,y),fill=[ST[0],GO[0],GL[0]][rs.randint(3)])
    for x,y in((cx-44,12),(cx-20,6),(cx+48,26)):d.point((x,y),fill=GL[0]);[d.point((x+p,y+q),fill=GO[0]) for p,q in((1,0),(-1,0),(0,1),(0,-1))]
    d.rectangle((0,40,w,43),fill=GO[1]);d.line((0,40,w,40),fill=GO[0]);d.line((0,43,w,43),fill=GO[2]);d.rectangle((0,44,w,46),fill=ST[2]);d.line((0,47,w,47),fill=K);d.line((0,39,w,39),fill=K);d.rectangle((16,48,w-17,50),fill=FL[3])
    for x,m in((26,0),(54,1)):q=window(moon=0,sd=x);i.paste(q,(x-6,3),q);q=window(moon=m,sd=x+3);i.paste(q,(w-x-18,3),q)
    # dais with a round star map
    for r,c in((38,K),(37,GO[1]),(35,GO[2]),(34,SK[2]),(24,GO[2]),(23,SK[1])):d.ellipse((cx-r*1.5,98-r*.9,cx+r*1.5,98+r*.9),fill=c)
    pts=[(cx-44,96),(cx-28,88),(cx-10,82),(cx+8,86),(cx+26,80),(cx+42,94),(cx+30,110),(cx+4,116),(cx-22,112),(cx-44,96)]
    d.line(pts,fill=ST[1])
    for x,y in pts:d.rectangle((x-1,y-1,x+1,y+1),fill=GO[0])
    q=telescope();i.paste(q,(cx-40+4,0+2),q);SOL.update((x,3) for x in range(7,12))
    OP=[]
    for x in(2,14):OP.append((x*16,3*16+8));SOL.update((a,b) for a in(x,x+1,x+2) for b in(3,4,5,6) if b<7)
    if GX==0:
        for p in OP:q=orrery(0);i.paste(q,p,q)
    i.paste(projector(),(16,26*16));SOL.add((1,26))
    for R in ROOMS:
        for (x,y),_ in R['mir']:i.paste(mirror(1 if k in(2,3) else 0,k in(1,2)),(x*16,y*16));SOL.add((x,y))
    if k in(1,2,3):
        for R in ROOMS:
            x0,y0,x1,y1=R['box']
            for y in range(y0,y1+1):
                for x in range(x0,x1+1):
                    if (x,y) not in SOL:beam(i,x,y,k!=2,k!=1)
    d.rectangle((9*16-7,H*16-10,9*16+22,H*16),fill=K);d.rectangle((9*16-6,H*16-9,9*16+21,H*16),fill=GO[2]);d.rectangle((9*16-4,H*16-7,9*16+19,H*16),fill=C('803048'))
    return i
if __name__=='__main__':
    a=scene(0);x=scene(0).copy();st=[[1-0]]
    # a solved look: room two lit
    b1,b2,b4=scene(1),scene(2),scene(4)
    for r,s in enumerate(((0,0,0,0),(1,1,1,1,0),(0,0,0,1,1,0))):
        ok,B=trace(r,s);R=ROOMS[r];M=dict(zip([p for p,_ in R['mir']],s))
        for (p,q) in B:
            src=(b2 if M[p] else b1) if p in M else (b1 if q[0] else b2);bx=(p[0]*16,p[1]*16,p[0]*16+16,p[1]*16+16);x.paste(src.crop(bx),bx[:2]) if p!=(1,26) else 0
    W_=Image.new('RGB',(a.width*4+16,a.height*2));W_.paste(a.resize((a.width*2,a.height*2),0),(0,0));W_.paste(x.resize((a.width*2,a.height*2),0),(a.width*2+16,0));W_.save('/tmp/fr/z.png')
