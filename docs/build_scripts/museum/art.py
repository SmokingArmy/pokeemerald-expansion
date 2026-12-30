"""Meridian Museum, 24 x 19 cells, drawn as one picture; the globe turns, the star stone glows"""
from PIL import Image,ImageDraw
import numpy as np,math,sys
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
W,H=24,19;K=C('302830')
ST=[C(q) for q in('f8f0e0','e0d0b8','c0a888','988068','685448')];GO=[C(q) for q in('fff0a0','f0c040','b87820','704010')];RE=[C(q) for q in('e06060','b83040','802038','501830')];WO=[C(q) for q in('c89060','986038','683c28','442420')];GR=[C(q) for q in('f0f4f8','c8d0dc','98a4b8','687088','404860')];BL=[C(q) for q in('a8d8f0','5890d0','3058a0','203068','181840')];NV=[C(q) for q in('282858','181838','383878')]
def floor():
    a=np.zeros((H*16,W*16,3),np.uint8);yy,xx=np.mgrid[:H*16,:W*16];u,v=(xx+yy)//16,(xx-yy)//16;ch=(u+v)%2
    a[:]=C('e8e4dc');a[(u%2==1)&(v%2==1)]=C('c8d0d8');a[(u%2==0)&(v%2==0)]=C('f0ece4');a[((xx+yy)%16==0)|((xx-yy)%16==0)]=C('c0b8b0');return a
def frame(d,x0,y0,x1,y1):
    d.rectangle((x0,y0,x1,y1),fill=K);d.rectangle((x0+1,y0+1,x1-1,y1-1),fill=GO[1]);d.rectangle((x0+2,y0+2,x1-2,y1-2),fill=GO[2]);d.line((x0+1,y0+1,x1-1,y0+1),fill=GO[0]);d.line((x0+1,y0+1,x0+1,y1-1),fill=GO[0]);d.rectangle((x0+3,y0+3,x1-3,y1-3),fill=K)
def mural(cover=0):                                        # 128 x 52: a road of doors from sky to sky, faded
    i=Image.new('RGB',(128,54),K);d=ImageDraw.Draw(i);frame(d,0,0,127,53)
    if cover:                                              # still under a cloth
        d.rectangle((4,4,123,49),fill=GR[1])
        for x in range(4,124,12):d.polygon([(x,4),(x+5,4),(x+3,49),(x-0,49)],fill=GR[0]);d.line((x+8,4,x+7,49),fill=GR[2])
        for x in range(4,123,24):d.arc((x,-8,x+24,14),0,180,fill=GR[2])
        return i
    SK=[C(q) for q in('283060','384078','505898','7078a8')]
    for y in range(4,50):d.line((4,y,123,y),fill=SK[min(3,(y-4)//12)])
    rs=np.random.RandomState(4)
    for _ in range(60):x,y=rs.randint(6,122),rs.randint(6,38);d.point((x,y),fill=[C('b8b8d0'),C('e8e0c0')][rs.randint(2)])
    d.polygon([(4,49),(4,42),(20,38),(36,44),(56,40),(80,45),(104,39),(123,43),(123,49)],fill=C('484060'));d.line([(4,42),(20,38),(36,44),(56,40),(80,45),(104,39),(123,43)],fill=C('786890'))
    P=[(14,33,5),(32,24,6),(50,18,7)];P+=[(127-x,y,s) for x,y,s in P]
    pts=[(8+k,42-29*math.sin((k)/111*math.pi)**.8) for k in range(0,112,2)]
    for q in pts:x,y=q;d.ellipse((x-1,y-1,x+1,y+1),fill=C('b8a878'))
    for q in pts[::3]:x,y=q;d.point((x,y),fill=C('f0e0a8'))
    for x,y,s in P:                                         # doors standing in the sky
        d.rectangle((x-s,y-s,x+s,y+s+3),fill=C('a88858'));d.pieslice((x-s,y-2*s,x+s,y),180,360,fill=C('a88858'));d.rectangle((x-s+2,y-s,x+s-2,y+s+3),fill=C('e8d8a0'));d.pieslice((x-s+2,y-2*s+2,x+s-2,y),180,360,fill=C('e8d8a0'));d.line((x,y-s,x,y+s+2),fill=C('f8f0d0'))
    x,y=63,20;d.ellipse((x-9,y-9,x+9,y+9),fill=C('7078a8'));d.ellipse((x-6,y-6,x+6,y+6),fill=C('a8a0c0'))                                        # the walker: only a shape of light, too faded to know
    d.polygon([(x,y-13),(x+3,y-3),(x+14,y),(x+3,y+3),(x,y+13),(x-3,y+3),(x-14,y),(x-3,y-3)],fill=C('e8d8a0'));d.polygon([(x,y-8),(x+2,y-2),(x+8,y),(x+2,y+2),(x,y+8),(x-2,y+2),(x-8,y),(x-2,y-2)],fill=C('f8f0d0'))
    for x in(46,55,72,81):d.ellipse((x-1,40,x+1,42),fill=C('302848'));d.line((x,42,x,46),fill=C('302848'));d.line((x,43,x+(2 if x<64 else -2),40),fill=C('302848'))
    for a,b in(((4,18),(12,24)),((12,24),(10,32)),((112,49),(118,36)),((118,36),(123,33))):d.line((*a,*b),fill=C('585878'))
    return i
def paint(k):                                              # small paintings: 32 x 24
    i=Image.new('RGB',(34,28),K);d=ImageDraw.Draw(i);frame(d,0,0,33,27);r=(4,4,29,23)
    if k==0:d.rectangle(r,fill=C('f0b070'));d.ellipse((13,8,21,16),fill=C('f8e8a0'));d.rectangle((4,16,29,23),fill=C('4080a0'));d.line((12,18,22,18),fill=C('f8e8a0'));d.line((14,20,20,20),fill=C('f8e8a0'));d.polygon([(6,16),(10,9),(14,16)],fill=C('704870'))
    if k==1:d.rectangle(r,fill=C('88c0e0'));d.polygon([(4,20),(12,8),(18,16),(23,10),(29,18),(29,23),(4,23)],fill=C('607090'));d.polygon([(12,8),(9,12),(15,12)],fill=C('f8f8f8'));d.rectangle((4,20,29,23),fill=C('589048'))
    if k==2:d.rectangle(r,fill=C('684830'));d.ellipse((11,7,22,20),fill=C('e8c0a0'));d.pieslice((9,5,24,17),180,360,fill=C('503020'));d.rectangle((9,19,24,23),fill=C('a03848'));d.point((14,13),fill=K);d.point((19,13),fill=K)
    if k==3:d.rectangle(r,fill=C('304828'));[d.ellipse((x-3,y-3,x+3,y+3),fill=c) for x,y,c in((11,11,C('e06060')),(18,9,C('f0c040')),(23,13,C('e890b0')),(15,15,C('f8f0e0')))];d.polygon([(13,17),(21,17),(19,23),(15,23)],fill=C('5890d0'))
    return i
def column():                                              # 24 x 80
    i=Image.new('RGBA',(24,66),(0,0,0,0));d=ImageDraw.Draw(i);d.rectangle((0,0,23,7),fill=K);d.rectangle((1,1,22,6),fill=GO[1]);d.line((1,1,22,1),fill=GO[0]);d.line((1,6,22,6),fill=GO[2])
    d.rectangle((3,8,20,54),fill=K)
    for x,c in zip(range(4,20),(ST[2],ST[1],ST[0],ST[0],ST[2],ST[0],ST[0],ST[0],ST[2],ST[1],ST[1],ST[1],ST[3],ST[2],ST[2],ST[3])):d.line((x,8,x,54),fill=c)
    d.rectangle((1,53,22,58),fill=K);d.rectangle((2,54,21,57),fill=ST[1]);d.line((2,54,21,54),fill=ST[0]);d.rectangle((0,59,23,65),fill=K);d.rectangle((1,59,22,64),fill=ST[2]);d.line((1,59,22,59),fill=ST[0]);d.line((1,64,22,64),fill=ST[3]);return i
def case(k):                                               # glass case on a wooden foot, 32 x 40
    i=Image.new('RGBA',(32,40),(0,0,0,0));d=ImageDraw.Draw(i);d.rectangle((0,20,31,39),fill=K);d.rectangle((1,21,30,38),fill=WO[1]);d.line((1,21,30,21),fill=WO[0]);d.rectangle((4,25,27,35),fill=WO[2]);d.rectangle((5,26,26,34),fill=WO[1]);d.rectangle((11,28,20,32),fill=GO[1]);d.line((13,30,18,30),fill=GO[3])
    d.rectangle((1,0,30,20),fill=K);d.rectangle((2,1,29,19),fill=C('c8e0e8'));d.rectangle((2,14,29,19),fill=RE[1]);d.line((2,14,29,14),fill=RE[0])
    if k==0:d.polygon([(9,14),(9,7),(13,10),(16,5),(19,10),(23,7),(23,14)],fill=K);d.polygon([(10,13),(10,9),(13,12),(16,7),(19,12),(22,9),(22,13)],fill=GO[1]);d.point((16,10),fill=RE[0]);d.line((10,13,22,13),fill=GO[2])
    if k==1:d.ellipse((8,5,22,15),fill=K);d.ellipse((9,6,21,14),fill=ST[1]);d.ellipse((11,8,14,11),fill=K);d.rectangle((15,11,24,15),fill=K);d.rectangle((16,12,23,14),fill=ST[0]);[d.point((x,14),fill=K) for x in(17,19,21)]
    if k==2:d.rectangle((6,5,26,14),fill=K);d.rectangle((7,6,25,9),fill=ST[0]);d.rectangle((7,10,25,13),fill=RE[1]);[d.rectangle((x,7,x+2,8),fill=BL[1]) for x in(9,13,17,21)];d.ellipse((8,12,12,16),fill=K);d.ellipse((20,12,24,16),fill=K)
    if k==3:
        for x,t in((9,0),(16,1),(23,0)):d.ellipse((x-2,4,x+2,9),fill=K);d.ellipse((x-1,5,x+1,8),fill=GR[1]);d.line((x,9,x+t,16),fill=K)
    d.line((5,12,12,2),fill=C('f0f8f8'));d.line((7,12,14,2),fill=C('f0f8f8'));return i
def globe(f,n=8):                                          # 48 x 56: a star globe in brass rings
    i=Image.new('RGBA',(48,64),(0,0,0,0));d=ImageDraw.Draw(i)
    d.polygon([(8,63),(12,50),(36,50),(40,63)],fill=K);d.polygon([(10,62),(13,51),(35,51),(38,62)],fill=WO[1]);d.line((13,51,35,51),fill=WO[0]);d.line((11,60,37,60),fill=WO[2]);d.rectangle((21,44,27,52),fill=K);d.rectangle((22,44,26,51),fill=GO[1]);d.line((25,44,25,51),fill=GO[2])
    cx,cy,r=24,24,18;yy,xx=np.mgrid[:64,:48];m=(xx-cx)**2+(yy-cy)**2<=r*r;a=np.array(i);v=np.array(BL[3]);sh=((xx-cx+5)**2+(yy-cy+5)**2);a[m]=(*BL[4],255);a[m&(sh<330)]=(*BL[3],255);a[m&(sh<110)]=(*BL[2],255);rs=np.random.RandomState(9)
    for _ in range(46):
        th,ph=rs.rand()*2*math.pi+f*2*math.pi/n/2 if 0 else rs.rand()*2*math.pi,math.asin(rs.rand()*1.9-.95);big=rs.rand()<.25;t=th+f*2*math.pi/n
        if math.cos(t)*math.cos(ph)>.1:
            x,y=int(round(cx+(r-1)*math.sin(t)*math.cos(ph))),int(round(cy-(r-1)*math.sin(ph)));a[y,x]=(*GO[0],255)
            if big:
                for p,q in((1,0),(-1,0),(0,1),(0,-1)):
                    if m[y+q,x+p]:a[y+q,x+p]=(*GO[1],255)
    e=m&~np.roll(m,1,0)|m&~np.roll(m,-1,0)|m&~np.roll(m,1,1)|m&~np.roll(m,-1,1);a[e]=(*K,255);i=Image.fromarray(a);d=ImageDraw.Draw(i)
    d.ellipse((1,1,47,47),outline=K);d.ellipse((2,2,46,46),outline=GO[1]);d.ellipse((3,3,45,45),outline=GO[2]);d.ellipse((4,4,44,44),outline=K);d.arc((0,15,48,33),0,180,fill=K);d.arc((0,16,48,34),0,180,fill=GO[1]);d.arc((0,17,48,35),0,180,fill=GO[2]);d.arc((0,18,48,36),0,180,fill=K);d.rectangle((22,0,26,3),fill=K);d.rectangle((23,1,25,2),fill=GO[0]);return i
def stone(f,n=8):                                          # 48 x 56: the star stone on its base
    i=Image.new('RGBA',(48,56),(0,0,0,0));d=ImageDraw.Draw(i);d.rectangle((2,34,45,55),fill=K);d.rectangle((3,35,44,54),fill=GR[1]);d.line((3,35,44,35),fill=GR[0]);d.rectangle((3,49,44,54),fill=GR[2]);d.rectangle((17,41,30,46),fill=GO[1]);d.line((19,43,28,43),fill=GO[3]);d.ellipse((5,28,42,38),fill=GR[3])
    P=[(8,30),(6,20),(13,10),(22,5),(33,8),(41,18),(40,29),(31,35),(16,35)];d.polygon(P,fill=K);q=[(10,29),(8,20),(14,12),(22,7),(32,10),(39,19),(38,28),(30,33),(17,33)];d.polygon(q,fill=C('504860'));d.polygon([(14,12),(22,7),(32,10),(28,17),(17,18)],fill=C('786c88'));d.polygon([(8,20),(14,12),(17,18),(13,27)],fill=C('605870'));d.polygon([(38,28),(30,33),(28,26),(39,19)],fill=C('383048'))
    g=[C(v) for v in('5828a0','8048d0','b078f0','e0b8f8')];lv=(0,0,1,2,3,2,1,0)
    for k,(p,s) in enumerate((((13,24),(20,20)),((20,20),(24,27)),((24,27),(31,23)),((31,23),(35,16)),((20,20),(23,12)),((23,12),(29,14)))):d.line((*p,*s),fill=g[lv[(f+k)%n]],width=1);d.line((p[0],p[1]+1,s[0],s[1]+1),fill=g[max(0,lv[(f+k)%n]-1)])
    return i
def bench():
    i=Image.new('RGBA',(48,24),(0,0,0,0));d=ImageDraw.Draw(i);d.rectangle((0,2,47,17),fill=K);d.rectangle((1,3,46,11),fill=RE[1]);d.line((1,3,46,3),fill=RE[0]);d.rectangle((1,12,46,16),fill=RE[2]);[d.point((x,7),fill=RE[3]) for x in range(6,46,7)]
    for x in(2,41):d.rectangle((x,17,x+4,23),fill=K);d.rectangle((x+1,18,x+3,22),fill=GO[1])
    return i
def rope(w):                                               # brass posts with a red rope
    i=Image.new('RGBA',(w,24),(0,0,0,0));d=ImageDraw.Draw(i)
    for x in range(3,w-8,(w-10)//max(1,round((w-10)/38))):
        e=x+(w-10)//max(1,round((w-10)/38))
        if e<w-3:d.arc((x+2,-2,e+2,12),0,180,fill=RE[2]);d.arc((x+2,-3,e+2,11),0,180,fill=RE[0]);d.arc((x+2,-4,e+2,10),0,180,fill=K)
    for x in range(3,w-3,(w-10)//max(1,round((w-10)/38))):d.rectangle((x,1,x+4,21),fill=K);d.rectangle((x+1,2,x+3,20),fill=GO[1]);d.line((x+3,2,x+3,20),fill=GO[2]);d.rectangle((x-2,20,x+6,23),fill=K);d.rectangle((x-1,21,x+5,22),fill=GO[2]);d.rectangle((x,0,x+4,3),fill=K);d.rectangle((x+1,1,x+3,2),fill=GO[0])
    return i
def desk():                                                # 64 x 32
    i=Image.new('RGBA',(64,36),(0,0,0,0));d=ImageDraw.Draw(i);d.rectangle((0,6,63,35),fill=K);d.rectangle((1,7,62,14),fill=WO[0]);d.line((1,7,62,7),fill=C('e8b888'));d.rectangle((1,15,62,34),fill=WO[1])
    for x in range(4,62,15):d.rectangle((x,18,x+11,31),fill=WO[2]);d.rectangle((x+1,19,x+10,30),fill=WO[1])
    d.rectangle((8,2,22,11),fill=K);d.polygon([(9,3),(15,4),(21,3),(21,10),(15,11),(9,10)],fill=ST[0]);d.line((15,4,15,11),fill=ST[2]);d.line((11,6,13,6),fill=ST[3]);d.line((17,6,19,6),fill=ST[3]);d.ellipse((44,3,52,11),fill=K);d.ellipse((45,4,51,9),fill=GO[1]);d.point((48,3),fill=GO[0]);return i
def plant():
    i=Image.new('RGBA',(32,48),(0,0,0,0));d=ImageDraw.Draw(i);G=[C('88d068'),C('489848'),C('286840')]
    for k,(x,y) in enumerate(((3,14),(10,3),(20,2),(28,12),(2,26),(29,25),(15,8))):d.polygon([(15,32),(x,y),(x+3,y+4),(18,32)],fill=K);d.line((16,31,x+1,y+2),fill=G[k%3],width=3);d.line((16,30,x+1,y+2),fill=G[0])
    d.polygon([(6,31),(26,31),(23,47),(9,47)],fill=K);d.polygon([(8,33),(24,33),(22,46),(10,46)],fill=BL[1]);d.rectangle((6,30,26,34),fill=K);d.rectangle((7,31,25,33),fill=BL[0]);d.line((20,35,20,45),fill=BL[2]);return i
SOL=set()
def hall(cover=0):
    a=floor();i=Image.fromarray(a);d=ImageDraw.Draw(i);w=W*16
    # back wall
    d.rectangle((0,0,w,71),fill=C('b8c8c0'));
    for x in range(0,w,16):d.line((x,10,x,54),fill=C('a8b8b0'))
    d.rectangle((0,0,w,9),fill=K);d.rectangle((0,0,w,7),fill=ST[1]);d.line((0,1,w,1),fill=ST[0]);d.line((0,5,w,5),fill=GO[1]);d.line((0,6,w,6),fill=GO[2]);d.rectangle((0,55,w,71),fill=WO[2]);d.line((0,54,w,54),fill=K);d.rectangle((0,55,w,57),fill=WO[0])
    for x in range(0,w,16):d.rectangle((x+2,60,x+13,68),fill=WO[3]);d.rectangle((x+3,61,x+13,68),fill=WO[1])
    d.line((0,71,w,71),fill=K);d.rectangle((0,72,w,75),fill=C('b8b0b0'))
    for x in(4,w-20,7*16-16,16*16+8):                             # pilasters
        d.rectangle((x,8,x+15,71),fill=K);d.rectangle((x+1,8,x+14,70),fill=ST[1]);d.line((x+3,14,x+3,66),fill=ST[0]);d.line((x+4,14,x+4,66),fill=ST[2]);d.line((x+10,14,x+10,66),fill=ST[0]);d.line((x+11,14,x+11,66),fill=ST[2]);d.rectangle((x+1,8,x+14,12),fill=GO[1]);d.line((x+1,8,x+14,8),fill=GO[0]);d.rectangle((x+1,66,x+14,70),fill=ST[2])
    i.paste(mural(cover),(8*16,10))
    for k,x in enumerate((23,59,283,321)):i.paste(paint(k),(x,20))
    # frame of the room, carpet
    cx=12*16
    d.rectangle((cx-24,88,cx+23,H*16),fill=K);d.rectangle((cx-23,89,cx+22,H*16),fill=RE[1]);d.rectangle((cx-20,92,cx+19,H*16),fill=GO[1]);d.rectangle((cx-19,93,cx+18,H*16),fill=RE[1])
    for y in range(96,H*16,16):d.polygon([(cx,y+2),(cx+6,y+8),(cx,y+14),(cx-6,y+8)],fill=RE[2]);d.polygon([(cx,y+5),(cx+3,y+8),(cx,y+11),(cx-3,y+8)],fill=RE[0])
    d.rectangle((cx-16,H*16-14,cx+15,H*16),fill=K);d.rectangle((cx-15,H*16-13,cx+14,H*16),fill=GR[2]);d.line((cx-13,H*16-9,cx+12,H*16-9),fill=GR[0]);d.line((cx-13,H*16-5,cx+12,H*16-5),fill=GR[0])
    SOL.clear()
    def sh(x0,y0,x1,y1):
        q=np.array(i);r=q[y0:y1,x0:x1].astype(float)*.72;q[y0:y1,x0:x1]=(r//8*8).astype(np.uint8);i.paste(Image.fromarray(q))
    def put(im,x,y,cells):sh(x+2,y+im.height-3,x+im.width+4,y+im.height+3);i.paste(im,(x,y),im);SOL.update(cells)
    for x in range(W):[SOL.add((x,y)) for y in range(5)]
    put(rope(144),7*16+8,5*16+8-0,[(x,6) for x in range(7,17)]+[(x,5) for x in range(7,17)])
    for x in(7,15):
        for y in(9,14):put(column(),x*16+4 if x==7 else x*16+4,y*16-50,[(x,y),(x+1,y)])
    put(case(0),2*16,8*16-8,[(2,8),(3,8),(2,9),(3,9)]);put(case(1),5*16-8+0,8*16-8,[(4,8),(5,8),(6,8) if 0 else (5,9),(4,9)])
    put(case(2),19*16,13*16-8,[(19,13),(20,13),(19,14),(20,14)]);put(case(3),21*16+8,13*16-8,[(21,13),(22,13),(21,14),(22,14)])
    put(bench(),18*16+8 if 0 else 19*16,10*16+8 if 0 else 11*16-8 if 0 else 16*16,[(19,16),(20,16),(21,16)])
    put(desk(),2*16,15*16,[(x,y) for x in range(2,6) for y in(15,16)])
    put(plant(),0,5*16-4,[(0,6),(1,6),(0,7),(1,7)]);put(plant(),22*16,5*16-4,[(22,6),(23,6),(22,7),(23,7)]);put(plant(),0,16*16-4,[(0,17),(1,17),(0,18),(1,18)]);put(plant(),22*16,16*16-4,[(22,17),(23,17),(22,18),(23,18)])
    put(rope(64),18*16+0,10*16,[(x,y) for x in range(18,22) for y in(7,8,9,10)])
    S0=(2*16+8,11*16-8);sh(S0[0]+3,S0[1]+53,S0[0]+51,S0[1]+59);SOL.update((x,y) for x in(2,3,4,5) for y in(11,12,13));US=np.array(i)[S0[1]:S0[1]+56,S0[0]:S0[0]+48].copy();q_=stone(0);i.paste(q_,S0,q_)
    im=globe(0);sh(18*16+12,6*16+8+60,18*16+56,6*16+8+68);G0=(18*16+8,6*16+8-8);UND0=np.array(i)[G0[1]:G0[1]+64,G0[0]:G0[0]+48].copy();i.paste(im,G0,im)
    return i,G0,UND0,S0,US
if __name__=='__main__':
    i=hall()[0];i=i.convert('RGB');b=Image.new('RGB',(i.width*3,i.height*3+10));b=i.resize((i.width*3,i.height*3),0);b.save('/tmp/fr/z.png');s=stone(4);w=Image.new('RGB',(400,60),(200,200,200))
