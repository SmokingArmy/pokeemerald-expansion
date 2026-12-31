"""HOTEL ORBIT (capsules in the wall, a window in the floor) and the KARAOKE BAR (stage, screen, light floor). Neon City."""
import sys;ARG=sys.argv[:];sys.argv=['x'];sys.path[:0]=['/home/claude/w/neonin']
from rooms import *
sys.argv=ARG
import random
K=C('10101a');PK,CY,YE,GN,VI=[C(v) for v in('f048a8','48d8f8','f0c048','48f098','b070f8')];ST=[C(v) for v in('282834','40405a','585c7c','7884a4','a4b0cc','d4dcf0')];WH=(255,255,255)
dim=lambda c,f:tuple(int(v*f) for v in c)
def room(w,h,wall,edge):
    r=Room.__new__(Room);r.w,r.h=w,h;a=np.tile(DARK,(h,w,1))[:h*16,:w*16].copy();I=Image.fromarray(a);d=ImageDraw.Draw(I);W=w*16
    d.rectangle((0,0,W,47),fill=C(wall));d.rectangle((0,0,W,4),fill=C('181828'));d.line((0,5,W,5),fill=ST[2]);d.rectangle((0,43,W,47),fill=C('181828'));d.line((0,43,W,43),fill=C(edge));d.line((0,44,W,44),fill=dim(C(edge),.5))
    d.rectangle((0,48,W,50),fill=C('1c1c2c'));r.top=np.zeros((h*16,W,4),np.uint8);return r,I,d
def done(r,I):r.a=np.array(I);return r
def pasteover(r,x0,y0,x1,y1):r.top[y0:y1,x0:x1,:3]=r.a[y0:y1,x0:x1];r.top[y0:y1,x0:x1,3]=255
# ================= the hotel
random.seed(4)
H_,I,d=room(15,11,'283050','f0c048')
lite=Image.fromarray(np.tile(LITE,(11,15,1))[:176,:240]);mk=Image.new('L',(240,176),0);q=ImageDraw.Draw(mk);q.rounded_rectangle((56,60,183,190),8,fill=255);I.paste(lite,(0,0),mk);d=ImageDraw.Draw(I)
ed=np.array(mk)>0;ed&=~nd.binary_erosion(ed,border_value=1);a=np.array(I);a[ed]=YE;I=Image.fromarray(a);d=ImageDraw.Draw(I)
def capsule(x,n,kind):                                 # 28 wide, 34 high
    y=8;d.rounded_rectangle((x,y,x+27,y+33),5,fill=K);d.rounded_rectangle((x+1,y+1,x+26,y+32),4,fill=ST[4]);d.rounded_rectangle((x+2,y+3,x+26,y+32),4,fill=ST[3]);d.rounded_rectangle((x+4,y+5,x+23,y+25),4,fill=K)
    if kind=='shut':
        d.rounded_rectangle((x+5,y+6,x+22,y+24),3,fill=C('304068'))
        for q in range(y+8,y+24,3):d.line((x+6,q,x+21,q),fill=C('4860a0'))
    else:
        d.rounded_rectangle((x+5,y+6,x+22,y+24),3,fill=C('e8b858'));d.rectangle((x+6,y+7,x+21,y+10),fill=C('f8e0a0'));d.rectangle((x+6,y+18,x+21,y+23),fill=C('e8ecf8'));d.rectangle((x+11,y+17,x+21,y+22),fill=C('3868b0'));d.line((x+11,y+17,x+21,y+17),fill=C('78b8f0'))
        d.rectangle((x+7,y+16,x+10,y+18),fill=WH)
        if kind=='sleep':d.ellipse((x+7,y+12,x+12,y+17),fill=C('684028'));d.rectangle((x+9,y+15,x+12,y+17),fill=C('f0c098'))
    d.rectangle((x+5,y+28,x+12,y+30),fill=K);d.point((x+6,y+29),fill=GN if kind=='open' else C('e83850'));d.point((x+7,y+29),fill=GN if kind=='open' else C('e83850'))
    for q in range(n):d.point((x+17+q*2,y+29),fill=YE)
for i,k in enumerate(('shut','sleep','open','shut','sleep')):capsule(8+i*30,i+1,k)
# reception, with the keys on the wall
d.rectangle((166,9,231,33),fill=K);d.rectangle((167,10,230,32),fill=C('181828'));d.rectangle((167,10,230,11),fill=YE)
for i,ch in enumerate(('0110100110011001100110010110','1110100110011110110010101001','1110100110011110100110011110','0111001000100010001000100111','1111010001000100010001000100')):
    for q,v in enumerate(ch):
        if v=='1':d.rectangle((172+i*11+q%4,16+q//4,172+i*11+q%4,16+q//4),fill=CY);
for i in range(9):d.rectangle((171+i*6,26,173+i*6,29),fill=ST[2]);d.point((172+i*6,27),fill=YE)
# the window in the floor
X0,Y0,X1,Y1=74,82,165,133
d.rounded_rectangle((X0-6,Y0-6,X1+6,Y1+7),9,fill=K);d.rounded_rectangle((X0-5,Y0-5,X1+5,Y1+5),8,fill=YE);d.rounded_rectangle((X0-4,Y0-3,X1+4,Y1+5),8,fill=C('a87020'));d.rounded_rectangle((X0-2,Y0-2,X1+2,Y1+2),6,fill=K)
g=Image.new('RGB',(X1-X0+1,Y1-Y0+1),C('080820'));q=ImageDraw.Draw(g)
for i in range(46):q.point((random.randrange(92),random.randrange(52)),fill=(WH,C('8890d0'),C('5058a0'),C('b8a8f0'))[random.randrange(4)])
q.ellipse((-30,16,74,120),fill=C('104078'));q.ellipse((-28,18,72,118),fill=C('1868b0'));q.ellipse((-25,21,66,112),fill=C('2890d0'))
for b in((-6,30,18,42),(22,24,46,32),(30,38,58,50),(4,44,24,54)):q.ellipse(b,fill=C('40a868'));q.ellipse((b[0]+3,b[1]+2,b[2]-4,b[3]-3),fill=C('60c878'))
for b in((8,36,34,39),(-8,26,12,28),(40,34,62,36)):q.ellipse(b,fill=C('e8f4ff'))
q.arc((-30,16,74,120),200,340,fill=C('90d8f8'));q.ellipse((74,6,84,16),fill=C('a898c8'));q.ellipse((75,7,82,14),fill=C('d8c8f0'));q.point((79,10),fill=C('a898c8'))
m=Image.new('L',g.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,91,51),5,fill=255);I.paste(g,(X0,Y0),m);d=ImageDraw.Draw(I)
for x in(104,135):d.line((x,Y0,x,Y1),fill=C('2c3860'));d.line((x+1,Y0,x+1,Y1),fill=C('5870a8'))
for x in(80,111,142):d.line((x+12,Y0+3,x+2,Y0+13),fill=C('5870a8'));d.line((x+16,Y0+3,x+2,Y0+17),fill=C('38487c'))
d.rectangle((112,166,143,175),fill=C('583818'));d.rectangle((114,168,141,175),fill=C('b87010'));d.line((114,168,141,168),fill=YE)
H_=done(H_,I)
sm=nd.binary_opening(SOFA[1],np.ones((5,5)));SF=(SOFA[0],sm)
gc=neon(gl[0],'f0c048','a87020')
desk=gc[36:56,0:32].copy();desk[0]=K;desk[1:3]=ST[5]
H_.put(*solid(np.concatenate([desk[:,:16]]+[desk[:,8:24]]*2+[desk[:,16:32]],1)),168,58,over=0)
H_.put(*SF,6,66,over=8);H_.put(*SF,6,112,over=8);H_.put(*TREE,204,128,over=20);H_.put(*PLANT,8,148);H_.put(VEND[...,:3],VEND[...,3]>0,184,132);H_.put(*PLANT,172,146) if 0 else None
# ================= the karaoke bar
random.seed(9)
B_,I,d=room(15,11,'2c1840','f048a8')
fl=np.array(I).astype(int);fl[51:]=(fl[51:]*np.array([1.0,.78,1.18])).clip(0,255);I=Image.fromarray(fl.astype(np.uint8));d=ImageDraw.Draw(I)
# screen
d.rectangle((64,6,175,36),fill=K);d.rectangle((65,7,174,35),fill=ST[3]);d.rectangle((67,9,172,33),fill=C('180830'))
for i in range(25):
    h=3+int(8*abs(np.sin(i*.7))+random.random()*7);c=(PK,VI,CY)[min(2,i//9)];d.rectangle((70+i*4,31-h,72+i*4,31),fill=c);d.line((70+i*4,31-h,72+i*4,31-h),fill=WH)
for x,y in((76,12),(154,13)):d.line((x+3,y,x+3,y+6),fill=WH);d.line((x+3,y,x+6,y+1),fill=WH);d.rectangle((x+1,y+5,x+3,y+6),fill=WH)
# speakers
for x in(38,182):
    d.rectangle((x,4,x+19,43),fill=K);d.rectangle((x+1,5,x+18,42),fill=ST[1]);d.line((x+1,5,x+1,42),fill=ST[3])
    for y,r in((9,4),(19,7)):d.ellipse((x+10-r,y,x+10+r,y+2*r),fill=K);d.ellipse((x+11-r,y+1,x+9+r,y+2*r-1),fill=ST[0]);d.ellipse((x+8,y+r-2,x+12,y+r+2),fill=PK if r==7 else CY)
    d.rectangle((x+4,36,x+15,39),fill=K)
    for k in range(4):d.point((x+5+k*3,37),fill=(GN,GN,YE,PK)[k])
# neon signs left and right
d.line((8,14,28,14),fill=PK);d.line((8,15,28,15),fill=dim(PK,.5));d.ellipse((13,18,21,26),outline=CY);d.line((20,25,26,33),fill=CY);d.line((19,25,25,33),fill=CY)
d.polygon([(212,11),(236,11),(224,20)],outline=YE);d.line((224,20,224,26),fill=YE);d.line((219,27,229,27),fill=YE);d.point((224,14),fill=PK);d.point((225,14),fill=PK)
# stage
d.rectangle((60,48,179,84),fill=K);d.rectangle((61,48,178,75),fill=C('704030'))
for y in range(50,76,5):d.line((61,y,178,y),fill=C('583028'))
for i in range(12):x=61+i*10+(3 if i%2 else 0);d.line((x,50+(i%5)*5,x,54+(i%5)*5),fill=C('583028'))
d.rectangle((61,48,178,49),fill=C('402020'));d.rectangle((61,76,178,83),fill=ST[0]);d.line((61,75,178,75),fill=C('d09060'))
for i in range(15):x=64+i*8;d.rectangle((x,78,x+3,81),fill=(PK,CY,YE)[i%3]);d.point((x,78),fill=WH)
d.rectangle((104,72,135,90),fill=K)
for k,y in enumerate((73,79,85)):d.rectangle((105,y,134,y+5),fill=ST[3-k]);d.line((105,y,134,y),fill=ST[5-k])
# spot lights on the boards
a=np.array(I).astype(float)
for cx,c in((86,PK),(119,YE),(153,CY)):
    yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];e=((xx-cx)/17.)**2+((yy-62)/9.)**2<1;e&=(yy<75);a[e]=a[e]*.62+np.array(c)*.38
I=Image.fromarray(a.clip(0,255).astype(np.uint8));d=ImageDraw.Draw(I)
# light floor
cs=[C(v) for v in('702068','284888','685020','402878')];hs=[C(v) for v in('d048b0','40a0e0','d8a838','8858e0')]
for j in range(3):
    for i in range(7):
        x,y=64+i*16,96+j*16;k=(i*2+j*3)%4;d.rectangle((x,y,x+15,y+15),fill=K);d.rectangle((x+1,y+1,x+14,y+14),fill=cs[k])
        if (i+j)%2==0:d.rectangle((x+3,y+3,x+12,y+12),fill=hs[k]);d.line((x+3,y+3,x+12,y+3),fill=WH) if (i*j)%3==0 else None
d.rectangle((63,95,176,144),outline=PK)
d.rectangle((112,166,143,175),fill=C('481838'));d.rectangle((114,168,141,175),fill=C('a02870'));d.line((114,168,141,168),fill=PK)
B_=done(B_,I)
def tint(p,c):q=p.astype(float);l=(q@[.3,.55,.15])/255;return (np.array(c)[None,None]*(.25+l[...,None]*1.25)).clip(0,255).astype(np.uint8)
s2=tint(SOFA[0],(176,48,112));B_.put(s2,sm,6,66,over=8);B_.put(s2,sm,6,114,over=8)
def table():
    o=Image.new('RGBA',(18,16),(0,0,0,0));q=ImageDraw.Draw(o);q.ellipse((0,3,17,12),fill=K);q.ellipse((1,3,16,10),fill=ST[2]);q.ellipse((2,4,15,9),fill=ST[3]);q.rectangle((7,11,10,15),fill=K)
    q.rectangle((5,1,7,6),fill=PK);q.point((6,0),fill=WH);q.rectangle((10,2,12,7),fill=CY);q.point((11,1),fill=YE);a=np.array(o);return a[...,:3],a[...,3]>0
B_.put(*table(),18,97)
# bar
bc=neon(gl[0],'f048a8','901860')[36:56,0:32].copy();bc[0]=K;bc[1:3]=PK;B_.put(*solid(np.concatenate([bc[:,:16],bc[:,8:24],bc[:,16:32]],1)),188,88)
def shelf():
    o=Image.new('RGB',(40,26),K);q=ImageDraw.Draw(o);q.rectangle((1,1,38,24),fill=C('301838'))
    for r in(0,1):
        q.line((1,12+r*11,38,12+r*11),fill=ST[3])
        for i in range(8):c=(PK,CY,YE,GN,VI)[(i*3+r)%5];x=3+i*4+(i>3);q.rectangle((x,6+r*11,x+2,11+r*11),fill=c);q.point((x+1,4+r*11),fill=ST[5]);q.point((x+1,5+r*11),fill=c);q.point((x,7+r*11),fill=WH)
    return solid(np.array(o))
B_.put(*shelf(),200,32)
def juke():
    o=Image.new('RGBA',(24,34),(0,0,0,0));q=ImageDraw.Draw(o);q.rounded_rectangle((0,0,23,33),8,fill=K);q.rounded_rectangle((1,1,22,32),7,fill=C('b87010'));q.rounded_rectangle((3,3,20,32),6,fill=PK);q.rounded_rectangle((5,5,18,32),5,fill=C('5828a8'))
    q.rounded_rectangle((6,6,17,16),4,fill=C('f8e0a0'));q.ellipse((8,8,15,15),fill=K);q.ellipse((11,11,12,12),fill=PK);q.rectangle((6,18,17,20),fill=CY)
    for i in range(4):q.rectangle((6+i*3,22,7+i*3,23),fill=(GN,YE,WH,GN)[i])
    for y in(26,28,30):q.line((6,y,17,y),fill=YE)
    a=np.array(o);return a[...,:3],a[...,3]>0
B_.put(*juke(),206,134,over=10);B_.put(*PLANT,52,148)
def mic():
    o=Image.new('RGBA',(10,22),(0,0,0,0));q=ImageDraw.Draw(o);q.ellipse((2,0,7,5),fill=K);q.ellipse((3,1,6,4),fill=ST[5]);q.point((4,1),fill=WH);q.line((4,6,4,18),fill=K);q.line((5,6,5,18),fill=ST[4]);q.ellipse((0,17,9,21),fill=K);q.ellipse((1,17,8,20),fill=ST[2]);a=np.array(o);return a[...,:3],a[...,3]>0
B_.put(*mic(),115,50)
ROOMS2=[H_,B_]
if __name__=='__main__':
    W=Image.new('RGB',(15*16*2+16,176),(200,60,60))
    for i,r in enumerate(ROOMS2):
        q=Image.fromarray(r.a);t=Image.fromarray(r.top);q.paste(t,(0,0),t);W.paste(q,(i*256,0))
    W.resize((W.width*3,W.height*3),0).save('/tmp/fr/d.png')
