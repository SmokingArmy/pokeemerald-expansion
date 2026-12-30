"""The hall under the great shell, 20 x 17 cells; the listening post that somebody built into an old altar"""
import sys;sys.path[:0]=['/home/claude/w/thal']
from PIL import Image,ImageDraw
import numpy as np,math
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
W,H=20,17;K=C('101838');MA=[C(q) for q in('e8f8f8','b8d8e0','88b0c8','5880a8','385078')];GO=[C(q) for q in('fff0b0','e8c060','b08040','684830')];TE=[C(q) for q in('c8fff0','70f0d8','30b8b8','186878')];SOL=set()
def column():
    i=Image.new('RGBA',(24,72),(0,0,0,0));d=ImageDraw.Draw(i);d.rectangle((3,6,20,62),fill=K)
    for x,c in zip(range(4,20),(MA[2],MA[0],MA[0],MA[2],MA[1],MA[0],MA[0],MA[2],MA[1],MA[1],MA[3],MA[1],MA[1],MA[3],MA[2],MA[3])):d.line((x,8,x,62),fill=c)
    d.rectangle((0,0,23,7),fill=K);d.rectangle((1,1,22,6),fill=GO[1]);d.line((1,1,22,1),fill=GO[0]);d.line((1,6,22,6),fill=GO[2]);d.rectangle((0,62,23,71),fill=K);d.rectangle((1,63,22,70),fill=MA[1]);d.line((1,63,22,63),fill=MA[0]);d.rectangle((1,68,22,70),fill=MA[3]);return i
def pool(f):                                              # 32 x 32 of glowing water
    y,x=np.mgrid[:32,:32]*2*np.pi/32;p=f/8*2*np.pi;v=np.sin(x+1.1*np.sin(y+p))+np.sin(y+1.1*np.sin(x-p)+.7)+.7*np.sin(x+y+p);k=np.digitize(np.abs(v),[.12,.4]);return np.array([C(c) for c in('a8f8f0','48b8d0','2888b0')])[k].astype(np.uint8)
def post(f):                                              # 64 x 64: rings, a screen, a pearl
    i=Image.new('RGBA',(64,64),(0,0,0,0));d=ImageDraw.Draw(i);d.polygon([(4,63),(9,42),(54,42),(59,63)],fill=K);d.polygon([(6,62),(10,43),(53,43),(57,62)],fill=MA[2]);d.line((10,43,53,43),fill=MA[0]);d.rectangle((22,47,41,58),fill=K);d.rectangle((23,48,40,57),fill=C('103848'))
    for x in range(24,40):
        h=int(3.2*math.sin(x*.8+f*math.pi/2)*math.cos(x*.31+f*math.pi/4));d.point((x,52+h),fill=TE[1])
    for x,c in((13,'f06060'),(17,'70f0a0'),(45,'f0d060'),(49,'70f0a0')):d.rectangle((x,50,x+1,51),fill=C(c) if (f+x)%4 else K)
    for r,c in((22,K),(21,GO[1]),(19,GO[2]),(18,K)):d.ellipse((32-r,20-r+2,31+r,20+r+1),fill=c)
    d.ellipse((15,5,48,38),fill=C('203870'));g=[10,11,12,13,14,13,12,11][f];d.ellipse((32-g-2,21-g-2,31+g+2,21+g+1),fill=C('385ca0'));d.ellipse((32-g,21-g,31+g,20+g),fill=C('5888c8'));d.ellipse((22,12,41,31),fill=K);d.ellipse((23,13,40,30),fill=C('c8dcf0'));d.ellipse((24,14,36,26),fill=C('f0f8f8'));d.ellipse((26,16,31,21),fill=C('f8f8f8'));return i
def mural(k):                                             # 48 x 36: pictures of pressed shell
    i=Image.new('RGB',(50,36),K);d=ImageDraw.Draw(i);d.rectangle((1,1,48,34),fill=GO[2]);d.rectangle((2,2,47,33),fill=C('306088'))
    S=C('90d0d8');L=C('d8f8f0');P=C('f0b0c0')
    if k==0:                                              # the city in the sun
        d.rectangle((2,24,47,33),fill=C('3888b0'));d.ellipse((34,5,42,13),fill=GO[0]);[d.rectangle((x,24-h,x+5,24),fill=c) for x,h,c in((6,8,S),(12,13,L),(18,10,S),(24,15,L))];d.pieslice((9,4,20,16),180,360,fill=P);d.line((2,27,47,27),fill=S)
    if k==1:                                              # the sea rises
        [d.rectangle((x,30-h,x+5,30),fill=c) for x,h,c in((6,8,S),(12,13,L),(18,10,S),(24,15,L))]
        for y in(6,12,18):d.line([(x,y+int(2*math.sin(x/3+y))) for x in range(2,48)],fill=S)
        d.arc((28,4,50,30),150,300,fill=L)
    if k==2:                                              # domes
        for x,r in((14,10),(34,12)):d.pieslice((x-r,30-r-6,x+r,30+r-6),180,360,fill=S);d.arc((x-r,30-r-6,x+r,30+r-6),180,360,fill=L);d.rectangle((x-3,18,x+3,24),fill=P)
        d.rectangle((2,24,47,33),fill=C('386890'))
    if k==3:                                              # a door in the water and somebody walking out
        d.rectangle((18,8,32,30),fill=GO[1]);d.pieslice((18,3,32,16),180,360,fill=GO[1]);d.rectangle((20,9,30,30),fill=L);d.pieslice((20,5,30,14),180,360,fill=L);d.line((25,17,25,25),fill=K);d.ellipse((23,13,27,17),fill=K);d.line((25,25,22,30),fill=K);d.line((25,25,28,30),fill=K)
    return i
def hall():
    w,h=W*16,H*16;i=Image.new('RGB',(w,h),MA[3]);d=ImageDraw.Draw(i);SOL.clear()
    for y in range(4,H):
        for x in range(W):
            X,Y=x*16,y*16;c=(x+y)%2;d.rectangle((X,Y,X+15,Y+15),fill=(C('90b8c8'),C('80a8c0'))[c]);d.line((X,Y,X+14,Y),fill=C('a8ccd8'));d.line((X,Y+15,X+15,Y+15),fill=C('6890b0'));d.line((X+15,Y,X+15,Y+15),fill=C('6890b0'))
    d.rectangle((0,0,w,66),fill=C('3c6890'))
    for x in range(0,w,16):d.line((x,8,x,54),fill=C('305880'))
    for y in range(20,54,12):d.line((0,y,w,y),fill=C('305880'))
    d.rectangle((0,0,w,7),fill=K);d.rectangle((0,0,w,5),fill=GO[1]);d.line((0,1,w,1),fill=GO[0]);d.line((0,5,w,5),fill=GO[2]);d.rectangle((0,54,w,66),fill=MA[2]);d.line((0,54,w,54),fill=MA[0]);d.line((0,53,w,53),fill=K);d.line((0,66,w,66),fill=K);d.rectangle((0,67,w,70),fill=C('587898'))
    for x in range(8,w,32):d.pieslice((x-8,8,x+8,22),0,180,fill=C('f0b8c8'));d.arc((x-8,8,x+8,22),0,180,fill=C('a86888'));d.line((x,9,x,21),fill=C('a86888'));d.line((x,9,x-5,18),fill=C('a86888'));d.line((x,9,x+5,18),fill=C('a86888'))
    for k,x in enumerate((20,76,194,250)):i.paste(mural(k),(x,22))
    [SOL.add((x,y)) for x in range(W) for y in range(5)]
    # way of dark blue stone
    d.rectangle((8*16+8,5*16,11*16+7,h),fill=K);d.rectangle((8*16+9,5*16,11*16+6,h),fill=GO[1]);d.rectangle((8*16+11,5*16,11*16+4,h),fill=C('284878'));
    for y in range(6*16,h,16):d.polygon([(160,y+1),(166,y+7),(160,y+13),(154,y+7)],fill=C('4078a8'));d.point((160,y+7),fill=TE[1])
    d.rectangle((8*16+8,h-8,11*16+7,h),fill=C('70b0d8'));d.line((8*16+8,h-8,11*16+7,h-8),fill=MA[0])
    # two long pools; steps round the altar
    for x0 in(3,13):
        d.rectangle((x0*16-4,8*16-4,x0*16+67,14*16+3),fill=K);d.rectangle((x0*16-3,8*16-3,x0*16+66,14*16+2),fill=MA[1]);d.rectangle((x0*16-3,14*16-1,x0*16+66,14*16+2),fill=MA[3]);d.rectangle((x0*16-1,8*16-1,x0*16+64,14*16),fill=K)
        SOL.update((x,y) for x in range(x0,x0+4) for y in range(8,14))
    for r,c in((0,K),(1,MA[2]),(3,MA[1])):d.ellipse((160-54+r,70-8+r,160+53-r,70+46-r),fill=c)
    def put(im,x,y,cells):
        q=np.array(i);r=q[y+im.height-4:y+im.height+3,x+2:x+im.width+4].astype(float)*.75;q[y+im.height-4:y+im.height+3,x+2:x+im.width+4]=(r//8*8).astype(np.uint8);i.paste(Image.fromarray(q));i.paste(im,(x,y),im);SOL.update(cells)
    for x in(1,17):
        for y in(9,14):put(column(),x*16+4,(y+1)*16-72,[(x,yy) for yy in(y-3,y-2,y-1,y)]+[(x+1,yy) for yy in(y-3,y-2,y-1,y)])
    SOL.update((x,y) for x in(8,9,10,11) for y in(5,6))
    return i
if __name__=='__main__':
    i=hall();q=post(3);i.paste(q,(128,48),q)
    for x0 in(3,13):
        for y in range(8,14,2):
            for x in(0,2):i.paste(Image.fromarray(pool(0)),((x0+x)*16,y*16))
    i.resize((W*48,H*48),0).save('/tmp/fr/z.png')
