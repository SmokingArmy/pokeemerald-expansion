import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/rd']
import rooms as RM
from rooms import *
rng=np.random.default_rng(11)
W_,H_=27,18
import os
FR=int(os.environ.get('FR','0'))                     # animation frame 0-7
CY=(72,216,248,255);CD=(24,136,168,255);K=(16,16,24,255);S0=(32,36,52,255);S1=(52,56,76,255);S2=(72,78,102,255);S3=(96,104,130,255);S4=(126,136,162,255);S5=(160,172,196,255);NV=(28,40,80,255);MG=(208,48,120,255)
def window():                                         # 160x50 view over the home world
    w,h=160,50;Y,X=np.mgrid[0:h,0:w];a=np.zeros((h,w,3),float)
    neb=np.zeros((h,w));
    for s,g in((26,1.),(13,.5),(7,.25)):
        n=rng.random((h//s+3,w//s+3));yy,xx=Y/s,X/s;i,j=yy.astype(int),xx.astype(int);fy,fx=yy-i,xx-j;fy=fy*fy*(3-2*fy);fx=fx*fx*(3-2*fx)
        neb+=g*((n[i,j]*(1-fx)+n[i,j+1]*fx)*(1-fy)+(n[i+1,j]*(1-fx)+n[i+1,j+1]*fx)*fy)
    neb/=1.75;bay=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[Y%4,X%4]/16-.5
    lv=np.clip(((neb-.36)*9+bay*.9),0,3).astype(int);a=np.array([(8,8,24),(16,16,48),(32,24,72),(56,32,96)],float)[lv]
    for _ in range(46):
        x,y=rng.integers(0,w),rng.integers(0,h);a[y,x]=(136,152,200)
    for x,y in((14,9),(37,30),(140,12),(118,6),(150,33),(58,7)):
        a[y,x]=(248,248,248)
        for d in((1,0),(-1,0),(0,1),(0,-1)):
            if 0<=y+d[1]<h and 0<=x+d[0]<w:a[y+d[1],x+d[0]]=(120,160,224)
    # home planet: sea, land, cloud, light from the upper left
    cx,cy,r=80,62,43;dx,dy=(X-cx)/r,(Y-cy)/r;q=dx*dx+dy*dy;z=np.sqrt(np.clip(1-q,0,1));lon=np.arctan2(dx,z+1e-6);lat=np.arcsin(np.clip(dy,-1,1))
    def nz(k,sd):
        g=np.random.default_rng(sd).random((14,24));u=(lon+2)*k;v=(lat+2)*k;i,j=v.astype(int)%13,u.astype(int)%23;fv,fu=v%1,u%1;fv=fv*fv*(3-2*fv);fu=fu*fu*(3-2*fu)
        return (g[i,j]*(1-fu)+g[i,j+1]*fu)*(1-fv)+(g[i+1,j]*(1-fu)+g[i+1,j+1]*fu)*fv
    land=nz(2.6,4)*.65+nz(6.,5)*.35;cl=nz(3.6,8)*.5+nz(9.,9)*.5
    lit=np.clip(-dx*.45-dy*.75+z*.62,0,1)*4.2+bay*.8
    sea=np.array([(16,32,88),(24,64,144),(40,104,192),(72,152,224),(120,200,248)],float);gr=np.array([(16,48,56),(24,88,72),(48,136,80),(96,176,96),(160,208,128)],float);wh=np.array([(56,72,120),(104,128,176),(160,184,216),(208,224,240),(248,248,248)],float)
    k=np.clip(lit,0,4).astype(int);p=np.where((land>.53)[...,None],gr[k],sea[k]);p=np.where((cl>.60)[...,None],wh[k],p);m=q<=1;a[m]=p[m]
    rim=(q>1)&(q<1.10)&(dy<.4);a[rim]=(56,120,216);rim2=(q>1.10)&(q<1.2)&((X+Y)%2==0);a[rim2]=(32,56,136)
    o=Image.fromarray((a//8*8).astype(np.uint8)).convert('RGBA');d=ImageDraw.Draw(o)
    for x in(31,63,95,127):d.rectangle((x,0,x+1,h),fill=S1);d.line((x+2,0,x+2,h),fill=K);d.line((x-1,0,x-1,h),fill=K)
    f=Image.new('RGBA',(w+8,h+8),S2);d=ImageDraw.Draw(f);d.rectangle((0,0,w+7,h+7),outline=K);d.line((1,1,w+6,1),fill=S4);d.line((1,1,1,h+6),fill=S3);d.rectangle((3,3,w+4,h+4),outline=K);f.paste(o,(4,4))
    d.rectangle((1,h+5,w+6,h+6),fill=S1)
    return f
def desk(n,seed=0):                                   # a run of control desks, screens facing the crew
    w=n*24;o=Image.new('RGBA',(w,30),(0,0,0,0));d=ImageDraw.Draw(o)
    d.rectangle((0,8,w-1,29),fill=S1,outline=K);d.rectangle((1,9,w-2,15),fill=S3);d.line((1,9,w-2,9),fill=S5);d.line((1,16,w-2,16),fill=K);d.rectangle((1,24,w-2,28),fill=NV);d.line((1,24,w-2,24),fill=(48,80,144,255))
    for i in range(n):
        x=i*24;d.rectangle((x+3,0,x+20,10),fill=S2,outline=K);d.rectangle((x+5,2,x+18,8),fill=(16,40,72,255));t=(i+seed)%3
        if t==0:
            for q,v in enumerate((5,3,6,4,7,5)):d.line((x+6+q*2,8-v//1+1,x+6+q*2,8),fill=CY if q%2 else CD)
        elif t==1:
            for q in range(3):d.line((x+6,3+q*2,x+10+(q*5)%7,3+q*2),fill=CY)
            d.rectangle((x+15,3,x+17,5),fill=MG)
        else:
            for q in range(12):d.point((x+6+q,5+[0,1,2,1,0,-1,-2,-1,0,1,0,-1][q]),fill=CY)
        for q in range(5):d.point((x+4+q*3,13),fill=(CY,MG,S5,CD,S5)[(q+i)%5]);d.point((x+4+q*3,12),fill=S1)
        d.rectangle((x+6,18,x+17,22),fill=S2,outline=S0);d.line((x,17,x,28),fill=K) if i else 0
    d.point((w-5,26),fill=CY);d.point((w-8,26),fill=MG);return o
def table():                                          # round holo table 64x40
    o=Image.new('RGBA',(64,42),(0,0,0,0));d=ImageDraw.Draw(o)
    d.ellipse((0,10,63,41),fill=K);d.ellipse((1,9,62,39),fill=NV);d.ellipse((1,6,62,36),fill=K);d.ellipse((2,5,61,34),fill=S2);d.ellipse((4,6,59,32),fill=S4);d.ellipse((6,8,57,31),fill=S1);d.ellipse((10,10,53,29),fill=K);d.ellipse((11,11,52,28),fill=(16,40,72,255));d.ellipse((17,14,46,25),outline=CD);d.ellipse((24,17,39,22),fill=CY)
    for x,c in((8,MG),(16,CY),(47,CY),(55,MG)):d.point((x,33),fill=c)
    return o
def globe():                                          # hologram of the home world, 34x44, with the beam under it
    o=Image.new('RGBA',(38,46),(0,0,0,0));p=o.load();r=16.4;cx,cy=18.5,17
    for y in range(46):
        for x in range(38):
            dx,dy=(x-cx)/r,(y-cy)/r;q=dx*dx+dy*dy
            if q<=1:
                z=np.sqrt(1-q);lo,la=np.arctan2(dx,z),np.arcsin(dy);ln=np.sin(lo*2.7+la*1.6+1)+np.sin(la*4.1-lo*1.7)*.8+np.sin(lo*6+la*5)*.4
                c=(144,232,248,255) if ln>.45 else (24,120,184,255)
                if q>.86:c=(144,232,248,255) if dx+dy<.2 else (64,184,232,255)
                elif abs((la*180/np.pi)%30-15)<1.9 and ln<=.45:c=(64,184,232,255)
                if y%3==2:c=tuple(int(v*.72)//8*8 for v in c[:3])+(255,)
                p[x,y]=c
            elif y>=33 and abs(x-cx)<5+(33-y)*.18+ (y-33)*0 and (x+y)%2==0:p[x,y]=(64,184,232,255)
    d=ImageDraw.Draw(o);d.arc((0,9,37,25),10,170,fill=(208,48,120,255));p[8,24]=p[7,23]=(248,144,192,255);return o

def tube(kind,h=74,w=30):                             # original specimen tube: steel base, glass, glowing fluid
    o=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(o);F0,F1,F2,F3,F4=(8,64,96,255),(16,104,136,255),(32,152,176,255),(72,208,224,255),(176,248,248,255)
    y0,y1=12,h-20
    d.ellipse((2,h-15,w-3,h-1),fill=K);d.rectangle((2,h-20,w-3,h-8),fill=K);d.rectangle((3,h-20,w-4,h-8),fill=S3);d.ellipse((3,h-14,w-4,h-2),fill=S2);d.ellipse((3,h-26,w-4,h-14),fill=S4);d.line((4,h-9,w-5,h-9),fill=S1)
    for q,x in enumerate(range(7,w-7,4)):d.rectangle((x,h-10+(1 if 1<q<4 else 0),x+1,h-9+(1 if 1<q<4 else 0)),fill=(CY,MG,CY,(232,192,88,255),CY)[q%5])
    d.rectangle((4,y0,w-5,y1),fill=F1);d.ellipse((4,y1-5,w-5,y1+4),fill=F1);d.rectangle((4,y0,6,y1),fill=F0);d.rectangle((w-7,y0,w-5,y1),fill=F0);d.rectangle((9,y0,w-10,y1),fill=F2)
    for y in range(y0,y1):
        for x in(8,w-9):
            if (x+y)%2:d.point((x,y),fill=F2)
    cx=w//2;cy=(y0+y1)//2+2
    if kind==0:                                       # rift crystal
        d.polygon([(cx,cy-14),(cx+6,cy-3),(cx+4,cy+10),(cx-4,cy+10),(cx-6,cy-3)],fill=(120,56,184,255),outline=(48,16,88,255));d.polygon([(cx,cy-12),(cx+1,cy+8),(cx-4,cy-2)],fill=(208,136,240,255));d.line((cx+3,cy-3,cx+2,cy+7),fill=(160,88,216,255))
        d.polygon([(cx+5,cy+2),(cx+8,cy+7),(cx+4,cy+11)],fill=(160,88,216,255))
    elif kind==1:                                     # plant from the galaxy route
        d.line((cx,cy+14,cx,cy-6),fill=(24,88,72,255));d.line((cx+1,cy+14,cx+1,cy-4),fill=(48,136,80,255))
        for sy,dx in((-8,0),(-2,-5),(1,6),(7,-6),(9,5)):
            d.ellipse((cx+dx-4,cy+sy-3,cx+dx+4,cy+sy+3),fill=(24,88,72,255));d.ellipse((cx+dx-3,cy+sy-3,cx+dx+2,cy+sy+1),fill=(96,176,96,255));d.point((cx+dx,cy+sy-1),fill=(248,248,248,255))
    else:                                             # star core
        e=(0,0,1,1,1,1,0,0)[FR]
        for r,c in((9+e,(40,80,192,255)),(7+e,(72,152,224,255)),(5,(176,248,248,255)),(2,(248,248,248,255))):d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=c)
        for q in range(-12,13,2):d.point((cx+q,cy),fill=F4);d.point((cx,cy+q),fill=F4)
    for x,ph in((9,0+kind*3),(w-11,7+kind*5)):          # bubbles rise 14px per loop
        for b in range(4):
            y=y1-3-b*14-(ph+FR*14//8)%14
            if y0+7<y<y1-1:d.point((x,y),fill=F4);d.point((x+(b%2),y-1),fill=F4)
    d.line((7,y0+6,7,y1-6),fill=F4);d.line((7,y1-3,7,y1-2),fill=F3);d.line((w-8,y0+10,w-8,y0+22),fill=F3)
    d.line((3,y0,3,y1),fill=K);d.line((w-4,y0,w-4,y1),fill=K)
    d.ellipse((2,6,w-3,17),fill=K);d.ellipse((3,5,w-4,15),fill=S2);d.rectangle((3,5,w-4,10),fill=S3);d.ellipse((3,0,w-4,10),fill=S4,outline=K);d.ellipse((9,2,w-10,7),fill=S5);d.point((cx,4),fill=MG);d.line((5,12,w-6,12),fill=S1)
    return o
def ring():                                           # the professor's own gate, 80x84
    w,h=80,84;o=np.zeros((h,w,4),np.uint8);Y,X=np.mgrid[0:h,0:w];cx,cy=39.5,36.5;r=np.hypot(X-cx,Y-cy);an=np.arctan2(Y-cy,X-cx)
    # platform
    im=Image.fromarray(o);d=ImageDraw.Draw(im)
    d.ellipse((0,58,79,83),fill=K);d.ellipse((1,57,78,81),fill=S0);d.ellipse((1,54,78,77),fill=K);d.ellipse((2,53,77,75),fill=S3);d.ellipse((5,55,74,73),fill=S2);d.ellipse((10,57,69,71),outline=CD)
    d.rectangle((26,72,53,82),fill=K);d.rectangle((27,72,52,75),fill=S4);d.rectangle((27,76,52,78),fill=S3);d.rectangle((27,79,52,81),fill=S2);d.line((27,72,52,72),fill=CY)
    o=np.array(im);m=r<=27;v=(an/(2*np.pi)*3+r/9.5+FR/8)%1;b=np.array([[0,2],[3,1]])[Y%2,X%2]/4*.16
    pal_=np.array([(8,16,56),(16,40,104),(24,88,168),(40,152,216),(120,224,248)]);k=np.clip(((1-r/27)*2.2+np.abs(v-.5)*4.6-1.0+b*2),0,4).astype(int)
    o[m]=np.concatenate([pal_[k[m]],np.full((m.sum(),1),255)],1);core=r<=4;o[core]=(248,248,248,255)
    for lo,hi,c in((27,28,K),(28,29.4,CY),(29.4,31,S0),(31,34.2,S3),(34.2,35.2,S4),(35.2,36.6,K)):
        q=(r>lo)&(r<=hi);o[q]=c
    q=(r>29.4)&(r<=35.2)&(Y>cy+6);o[q]=np.where((r[q]>33.6)[:,None],np.array(S1),np.array(S2))
    im=Image.fromarray(o);d=ImageDraw.Draw(im)
    for a in range(0,360,45):
        x,y=cx+32.4*np.cos(np.radians(a+22.5)),cy+32.4*np.sin(np.radians(a+22.5));d.rectangle((x-3,y-3,x+3,y+3),fill=S1,outline=K);d.rectangle((x-1,y-1,x+1,y+1),fill=CY if a%90 else MG)
    d.rectangle((33,0,46,7),fill=S3,outline=K);d.rectangle((36,2,43,4),fill=CY)
    for sx in(4,62):d.rectangle((sx,50,sx+13,68),fill=S2,outline=K);d.line((sx+1,51,sx+12,51),fill=S5);d.rectangle((sx+3,55,sx+10,60),fill=(16,40,72,255));d.line((sx+4,57,sx+9,57),fill=CY);d.point((sx+4,64),fill=MG);d.point((sx+7,64),fill=CY)
    return im

class R3(Rm):
    def __init__(s,b):super().__init__(b);s.t=Image.new('RGBA',b.size,(0,0,0,0))
    def convert(s,m):o=s.b.copy();o.alpha_composite(s.o);o.alpha_composite(s.t);return o.convert(m)
    def over(s,box):                                  # this part of the furniture hides whoever stands behind it
        c=s.o.crop(box);s.t.alpha_composite(c,box[:2]);s.o.paste((0,0,0,0),box)
s=R3(Image.new('RGBA',(W_*16,H_*16),BLACK))
MX=13                                                  # middle column
for x in range(W_):
    P(s,cap,x*16,0)
    for q in range(16,64,16):P(s,Image.new('RGBA',(16,16),(40,40,56,255)),x*16,q)
    P(s,wall,x*16,48)
    for y in range(5,H_):P(s,light if (11<=x<=15) or (y in(9,10,11,12) and 9<=x<=17) or (y in(9,10) and x>17 and x<24) or (y in(7,8) and 20<=x<=23) else dark,x*16,y*16)
D=ImageDraw.Draw(s.b)
for x in range(0,W_*16,32):D.line((x,16,x,52),fill=(24,24,40,255));D.line((x+1,16,x+1,52),fill=(56,56,80,255))
c=(72,200,232,255);L_=lambda *p:D.line(p,fill=c)
L_((175,80),(175,143),(143,143),(143,208),(175,208),(175,287));L_((256,287),(256,208),(288,208),(288,176),(384,176),(384,112));L_((319,112),(319,143),(256,143),(256,80))
exec(open('/home/claude/w/hq/deco.py').read())
P(s,window(),132,6);P(s,desk(2),130,66);P(s,desk(2,1),254,66)
# specimen bank on the left wall
b=Image.new('RGBA',(116,20),(0,0,0,0));d=ImageDraw.Draw(b);d.rectangle((0,0,115,19),fill=NV,outline=K);d.line((1,1,114,1),fill=(48,80,144,255));d.line((1,14,114,14),fill=K)
for q in range(4,112,9):d.point((q,17),fill=(CY,MG,S5)[q%3])
P(s,b,4,76)
for q,k in enumerate((0,1,2)):P(s,tube(k),10+q*36,14)
for q in(42,78):
    d=ImageDraw.Draw(s.o);d.rectangle((q,22,q+3,26),fill=S3,outline=K)
P(s,ring(),312,30)
P(s,table(),184,154);s.over((184,154,248,160));s.t.alpha_composite(globe(),(197,122))
# machines on the left
P(s,RM.BIG,4,132);s.over((0,130,146,144))
P(s,shelfA,392,42)
# private corner, lower right
P(s,rug.transpose(Image.ROTATE_90),330,238);P(s,RM.SOFA,336,206);s.over((330,200,380,208))
P(s,RM.TREE,304,196);s.over((300,190,340,224));P(s,deskU,388,234);s.over((386,230,432,240));P(s,RM.ROBOT,316,243);s.over((312,240,332,256))
exec(open('/home/claude/w/hq/deco2.py').read())
IM=s
if __name__=='__main__':
    i=s.convert('RGB');i.resize((i.size[0]*3,i.size[1]*3),0).save('/tmp/fr/hq.png')
