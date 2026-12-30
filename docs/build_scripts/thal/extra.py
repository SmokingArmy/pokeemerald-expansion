"""Air bubble, bubbles, the giant overhead, light from above; the planet; the battle background"""
import sys;sys.path[:0]=['/home/claude/w/thal','/home/claude/w/bg','/home/claude/w'];sys.argv=['x']
from PIL import Image,ImageDraw
import numpy as np,math
from scipy import ndimage as nd
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4));R='/home/claude/repo/';AP=R+'graphics/field_effects/pics/ambient/'
PALW=[(0,0,0)]+[C(c) for c in('f8f8f8','c8f0f8','88d8f0','58a8d8','102048','183060')]
def idx(w,h):i=Image.new('L',(w,h),0);return i,ImageDraw.Draw(i)
def bubble():                                             # 32 x 32, two frames, only the skin: people stay clear
    o=[]
    for f in(0,1):
        i,d=idx(32,32);a=(1+f,0,30-f,30) if f==0 else (0,1,31,30);d.ellipse(a,outline=3);x0,y0,x1,y1=a
        d.arc((x0+1,y0+1,x1-1,y1-1),100,170,fill=4);d.arc((x0+1,y0+1,x1-1,y1-1),20,75,fill=4);d.arc((x0+3,y0+3,x1-3,y1-3),195,245,fill=1);d.arc((x0+4,y0+4,x1-4,y1-4),200,238,fill=1);d.point((x0+11,y0+4),fill=1);d.arc((x0+3,y0+3,x1-3,y1-3),35,60,fill=2);o.append(np.array(i))
    return np.concatenate(o)
def small():
    o=[]
    for r in(0,1,2):
        i,d=idx(8,8)
        if r==0:d.rectangle((3,3,4,4),fill=2)
        else:d.ellipse((4-r-1,4-r-1,3+r,3+r),outline=3);d.point((3-r//2,3-r//2),fill=1)
        o.append(np.array(i))
    return np.concatenate(o)
def giant():                                              # 128 x 64 seen from below: a whale's shape, head to the right
    i=Image.new('L',(512,256),0);d=ImageDraw.Draw(i);P=[]
    for k in range(101):
        t=k/100;x=60+400*t;w=60*math.sin(math.pi*min(1,t*.97)**1.5)**.75;P.append((x,w))
    d.polygon([(x,128-w) for x,w in P]+[(x,128+w) for x,w in P[::-1]],fill=1)
    d.polygon([(82,120),(20,62),(8,70),(40,128),(8,186),(20,194),(82,136)],fill=1)
    for s in(-1,1):d.polygon([(350,128+s*50),(318,128+s*112),(290,128+s*124),(284,128+s*110),(298,128+s*50)],fill=1)
    a=np.array(i.resize((64,32),Image.BOX if 0 else Image.NEAREST));m=a>0;o=np.zeros((32,64),np.uint8);o[m]=5;return o
def shaft():                                              # 64 x 64: a slanting ray that fades at both ends
    a=np.zeros((64,64),np.uint8);y,x=np.mgrid[:64,:64];u=x-(63-y)*.24
    for x0,w in((2,8),(13,3)):
        b=(u>=x0)&(u<x0+w);a[b]=2
    a=a[:,16:48] if 0 else a
    n=np.random.RandomState(2).rand(64,64);fade=np.minimum(y/14.,(63-y)/22.);a[(n>fade)]=0;return a[:,:32]
def keep_(a,n,pal=None):
    e=Image.fromarray(a.astype(np.uint8),'P');q=PALW+[(0,0,0)]*(16-len(PALW));e.putpalette([v for c in q for v in c]);e.save(AP+n+'.png',bits=4)
def planet():
    y,x=np.mgrid[:64,:64]-31.5;r=np.hypot(x,y);m=r<30;z=np.sqrt(np.clip(1-(r/30)**2,0,1));N=np.random.RandomState(5).rand(9,14);n=nd.zoom(N,8,order=3)[:64,:80]
    X=(x+31.5+10*(1-z)*np.sign(x)*-1).astype(int).clip(0,79);v=n[(y+31.5).astype(int),X]+.35*np.sin(y*.42+3*n[(y+31.5).astype(int),X]);sh=(-x*.55-y*.6)/30+z*.7
    P=[C(c) for c in('102058','18408c','2068b8','3098d8','68c8f0','b8f0f8','f8f8f8','f0b0c8')];k=np.digitize(sh+v*.25-.1,[.15,.45,.75,1.0]);k[(v>1.02)&(sh>.1)]=5;k[(v>1.14)&(sh>.45)]=6
    a=np.zeros((64,64),np.uint8);a[m]=k[m]+1;e=m&(r>28.6);a[e]=5
    for ox,oy,s in((8,14,3),(14,8,2),(-12,16,2)):          # lights of the city under the water
        for q in range(s):a[31+oy,31+ox+q*2]=8
    pal=[(248,0,248)]+P+[(0,0,0)]*7;e=Image.fromarray(a,'P');e.putpalette([v for c in pal for v in c]);D=R+'graphics/ship_flight/planet_thalassa';e.save(D+'.png',bits=4);open(D+'.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in pal));return e
def sky():                                                # the green world's sky, all sea
    L=open(R+'graphics/ship_flight/enter.pal').read().split('\n');o=L[:3];import colorsys
    for l in L[3:]:
        if not l.strip():continue
        r,g,b=[int(v)/255 for v in l.split()];h,li,s=colorsys.rgb_to_hls(r,g,b)
        if s>.15 and .15<h<.56:h=.545+(h-.35)*.12;li=li*.92;s=min(1,s*1.05)
        o.append('%d %d %d\r'%tuple(int(v*255)//8*8 for v in colorsys.hls_to_rgb(h,li,s)))
    open(R+'graphics/ship_flight/enter_thalassa.pal','w',newline='').write('\n'.join(o)+'\n')
from arenas import *
import env
c8=lambda h:tuple(v//8*8 for v in C(h))
def reef():
    I=Image.new('RGB',(W,H),c8('184888'));d=ImageDraw.Draw(I);K=c8('101838')
    for y,c in((0,'70c8e0'),(6,'50a8d0'),(14,'3888b8'),(24,'2870a8'),(36,'205890')):d.rectangle((0,y,W,H),fill=c8(c))
    M_=[c8(q) for q in('e8f8f8','b8d8e0','88b0c8','5880a8','385078')]
    for bx in(-256,0,256):
        for x,w in((30,10),(80,16),(150,12),(214,14)):d.polygon([(bx+x,0),(bx+x+w,0),(bx+x+w-16,44),(bx+x-24,44)],fill=c8('60b8d8')) if 0 else [d.line((bx+x+q-int(y*.5),y,bx+x+q-int(y*.5),y),fill=tuple(min(248,v+16) for v in I.getpixel(((bx+x+q-int(y*.5))%W,y)))) for y in range(0,46) for q in range(w) if 0<=bx+x+q-int(y*.5)<W]
        for x,h,w in((12,20,18),(46,30,14),(196,26,16),(232,18,20)):    # far towers of the city
            d.rectangle((bx+x,46-h,bx+x+w,46),fill=c8('2060a0'));d.line((bx+x,46-h,bx+x,46),fill=c8('3880b8'));[d.rectangle((bx+x+q,46-h+5,bx+x+q+1,46-h+8),fill=c8('90e0e0')) for q in range(3,w-2,5)]
        cx=bx+122;d.pieslice((cx-46,2,cx+46,86),180,360,fill=c8('48a0d0'));d.arc((cx-46,2,cx+46,86),180,360,fill=c8('b0e8f8'));d.arc((cx-24,2,cx+24,86),180,360,fill=c8('80c8e8'));d.arc((cx-38,9,cx+38,86),200,235,fill=c8('f0f8f8'))
        sx=cx;                                            # the shell temple inside
        for k in range(9):
            t=math.pi*(1+(k+.5)/9);x,y=sx+22*math.cos(t),30+20*math.sin(t);d.ellipse((x-5,y-5,x+5,y+5),fill=c8('a86888'))
        for k in range(9):
            t=math.pi*(1+(k+.5)/9);x,y=sx+22*math.cos(t),30+20*math.sin(t);d.polygon([(x-4,y),(x+4,y),(sx+1,33),(sx-1,33)],fill=c8(('f0c0d0','e098b0')[k%2]));d.ellipse((x-4,y-4,x+4,y+4),fill=c8(('f0c0d0','e098b0')[k%2]))
        d.ellipse((sx-6,17,sx+6,29),fill=c8('f0f8f8'));d.polygon([(sx-28,34),(sx,24),(sx+28,34)],fill=M_[1]);d.rectangle((sx-26,34,sx+26,46),fill=M_[4])
        for x in range(-24,25,8):d.rectangle((sx+x-1,34,sx+x+2,46),fill=M_[1]);d.line((sx+x-1,34,sx+x-1,46),fill=M_[0])
        for x,h,s in((20,30,1),(66,24,-1),(178,26,1),(246,32,-1)):      # kelp in front
            for q in range(h):
                X=bx+x+int(2.5*math.sin(q/5.+x));d.rectangle((X,48-q,X+1,48-q),fill=c8('206858'))
                if q%4==0:d.line((X,48-q,X+s*(4 if q%8 else -4),45-q),fill=c8('38a078'))
    d.rectangle((0,46,W,48),fill=c8('90c8d8'));a=np.array(I);yy,xx=np.mgrid[:H,:W]
    for y in range(49,H):
        t=(y-49)/63;f=9-5*t
        for x in range(W):
            X=x*2*math.pi/256;v=math.sin(X*round(f)+1.3*math.sin(y*.5/(.4+t)))+math.sin(y*.9/(.35+t)+1.2*math.sin(X*3));a[y,x]=c8('78c0d8') if abs(v)<.10+.05*t else c8('4898c0') if v>.9 else c8('3f8cb8')
    I=Image.fromarray(a);d=ImageDraw.Draw(I)
    for cx,cy,rx,ry in((176,67,62,13),(62,114,68,16)):
        ell(d,cx,cy+5,rx,ry,c8('306890'));ell(d,cx,cy+3,rx,ry,M_[4]);ell(d,cx,cy,rx,ry,M_[3]);ell(d,cx,cy,rx-1,ry-1,M_[1]);ell(d,cx,cy-1,rx-4,ry-2,M_[0]);ell(d,cx,cy,rx-5,ry-2,M_[2]);ell(d,cx,cy,rx-20,ry-6,M_[1]);ell(d,cx,cy,rx-23,ry-7,M_[2])
    return np.array(I)
if __name__=='__main__':
    for a,n in((bubble(),'air_bubble'),(small(),'bubbles'),(giant(),'giant'),(shaft(),'light_shaft')):keep_(a,n)
    open(AP+'water.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in PALW+[(0,0,0)]*(16-len(PALW))))
    p=planet();sky();save_=save
    save_(reef(),'thalassa')
    X=Image.new('RGB',(1200,620),(64,144,184));X.paste(Image.fromarray(env.rd('thalassa')[:112,:240]).resize((720,336),0),(0,0));X.paste(p.convert('RGB').resize((256,256),0),(740,0))
    q=np.array(PALW+[(64,144,184)])
    for a,x,y,z in((bubble(),0,345,4),(small(),140,345,8),(giant(),220,345,3),(shaft(),620,345,4)):a=a.copy();b=q[np.where(a==0,len(PALW),a)].astype(np.uint8);X.paste(Image.fromarray(b).resize((b.shape[1]*z,b.shape[0]*z),0),(x,y))
    X.save('/tmp/fr/z.png')
