"""Thalassa, the sunken city: things drawn for it"""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/mount']
from kit import *
from kit import _a,_b
import math
q8=lambda a:(np.clip(np.asarray(a),0,255).astype(int)//8*8).astype(np.uint8)
K=C('101838');GO=[C(q) for q in('fff0b0','e8c060','b08040','684830')];MA=[C(q) for q in('e8f8f8','b8d8e0','88b0c8','5880a8','385078')]
def sea(v,f=.34):                                         # the colour things take on down here
    a,m=v;a=a.astype(float);L=(a@[.3,.55,.15])[...,None];a=a*.92+L*.08;return q8(a*(1-f)+np.array([40,136,176])*f*(.35+.65*L/255+.25)),m
def floor(f,n=8):                                         # sea floor with moving light: 32 x 32
    y,x=np.mgrid[:32,:32]*2*np.pi/32;p=f/n*2*np.pi
    v=np.sin(x+1.2*np.sin(y+p))+np.sin(y+1.2*np.sin(x-p)+.7)+.8*np.sin(x+y+1.1*np.sin(x-y+p));w=np.abs(v);k=np.digitize(w,[.07,.24]);k[(k==2)&(np.sin(3*x+2*y)*np.sin(2*x-3*y+1)>.80)]=3
    return np.array([C(c) for c in('70b8d0','509cc0','4090b8','3888b0')])[k].astype(np.uint8)
def flow(f,n=8):                                          # current going up: 16 x 16, over the deep
    a=np.zeros((16,16,3),np.uint8);a[:]=C('183870')
    for x,s,l,c in((1,0,7,'3870b8'),(4,9,5,'68b0e0'),(7,4,8,'3870b8'),(10,13,6,'a0e0f8'),(13,6,7,'3870b8')):
        for q in range(l):a[(s+q-2*f)%16,x]=C(c);a[(s+q-2*f)%16,(x+1)%16]=C('28549c')
    a[(12-2*f)%16,6]=C('e8f8f8');a[(3-2*f)%16,14]=C('e8f8f8');return a
def dome(inner,w=112,h=100,base=1):                       # a glass dome with something inside
    i=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(i);cx=w//2;R=w//2-2;top=2;by=h-18
    d.ellipse((2,by-20,w-3,by+17),fill=K);d.ellipse((3,by-20,w-4,by+16),fill=MA[3]);d.ellipse((3,by-22,w-4,by+12),fill=MA[1]);d.ellipse((7,by-20,w-8,by+8),fill=MA[3])
    g=Image.new('L',(w,h),0);dg=ImageDraw.Draw(g);dg.ellipse((6,top,w-7,by*2-top-22),fill=255);dg.rectangle((0,by-4,w,h),fill=0);dg.ellipse((6,by-20,w-7,by+8),fill=255);gm=np.array(g)>0
    a=np.array(i);yy,xx=np.mgrid[:h,:w];r=np.hypot((xx-cx)/(w/2-6),(yy-by*.62)/(by*.7));col=np.where((r<.55)[...,None],C('90e0e8'),np.where((r<.82)[...,None],C('70c8e0'),C('50a8d0')));a[gm,:3]=col[gm];a[gm,3]=255
    fl=gm&(((xx-cx)/(w/2-9.))**2+((yy-(by-6))/13.)**2<1);a[fl,:3]=C('98d8a0');i=Image.fromarray(a)
    for im,x,y in inner:
        z=np.array(Image.fromarray(np.dstack([im[0],(im[1]*255).astype(np.uint8)]).astype(np.uint8),'RGBA'));z[...,:3]=q8(z[...,:3]*.92+np.array([128,216,232])*.08);z=Image.fromarray(z);i.paste(z,(x,y),z)
    d=ImageDraw.Draw(i);e=gm&~nd.binary_erosion(gm);e2=nd.binary_erosion(gm)&~nd.binary_erosion(gm,iterations=2);a=np.array(i);a[e2,:3]=C('b8f0f8');a[e,:3]=C('2870a0');i=Image.fromarray(a);d=ImageDraw.Draw(i)
    d.arc((cx-R*.55,top,cx+R*.55,by*2-top-24),180,360,fill=C('a8e8f0'));d.arc((6,by-20,w-7,by+8),0,180,fill=C('2870a0'))
    for q in range(3):d.arc((13+q,top+9+q,w-14,by*2-top-34),196,238,fill=C('f8f8f8'))
    d.arc((13,top+9,w-14,by*2-top-34),245,254,fill=C('f8f8f8'));d.arc((14,top+10,w-14,by*2-top-34),310,326,fill=C('d0f8f8'))
    # the lock: a short tunnel with a round door
    d.rounded_rectangle((cx-15,by-16,cx+14,h-1),9,fill=K);d.rounded_rectangle((cx-14,by-15,cx+13,h-1),8,fill=GO[1]);d.rounded_rectangle((cx-14,by-13,cx+13,h-1),8,fill=GO[2]);d.rounded_rectangle((cx-11,by-11,cx+10,h),7,fill=K);d.rounded_rectangle((cx-9,by-9,cx+8,h),6,fill=C('203868'));d.rectangle((cx-9,by+6,cx+8,h-1),fill=C('305090'));d.rectangle((cx-1,by-8,cx,h-1),fill=C('5880c0'))
    d.line((cx-7,by-6,cx-7,by+10),fill=C('88b8e8'));d.rectangle((cx-3,by-15,cx+2,by-13),fill=C('90f8d8'));return i
def shell(d,cx,by,w,h,c):                                 # open scallop, ribs from the hinge
    n=11;P=[(cx,by)]
    for k in range(n+1):
        t=math.pi*(1+k/n);P.append((cx+w*math.cos(t),by-10+h*math.sin(t)*1.0))
    q=[]
    for k in range(n):
        t0,t1=math.pi*(1+k/n),math.pi*(1+(k+1)/n);tm=(t0+t1)/2
        x,y=cx+w*math.cos(tm),by-10+h*math.sin(tm);rr=max(5,w*math.sin(math.pi/n/2)+1.5);q.append((x,y,rr,k))
    for x,y,rr,k in q:d.ellipse((x-rr-1,y-rr-1,x+rr+1,y+rr+1),fill=K);
    d.polygon([(cx-w-1,by-8),(cx+w+1,by-8),(cx+14,by+3),(cx-14,by+3)],fill=K)
    for x,y,rr,k in q:
        cc=c[1] if k%2 else c[0]
        d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=cc)
    for x,y,rr,k in q:
        cc=c[1] if k%2 else c[0];dx,dy=(x-cx),(y-by);L=math.hypot(dx,dy);nx,ny=-dy/L*rr,dx/L*rr;d.polygon([(x-nx,y-ny),(x+nx,y+ny),(cx+3,by),(cx-3,by)],fill=cc)
    for x,y,rr,k in q[:-1]:
        t=math.pi*(1+(k+1)/n);d.line((cx+(w)*math.cos(t),by-10+h*math.sin(t),cx,by),fill=c[2])
    for s in(.45,.72):d.arc((cx-w*s,by-10-h*s,cx+w*s,by-10+h*s),182,358,fill=c[2])
def temple(f=0):                                          # 144 x 152
    i=Image.new('RGBA',(144,152),(0,0,0,0));d=ImageDraw.Draw(i);cx=72
    shell(d,cx,86,58,58,[C('f8d8d8'),C('f0b0c0'),C('b87098')])
    for r,c in((17,K),(16,C('b8c8e8')),(15,C('e0ecf8'))):d.ellipse((cx-r,56-r,cx+r-1,56+r-1),fill=c)
    d.ellipse((cx-12,43,cx+5,60),fill=C('f8f8f8'));d.arc((cx-13,43,cx+12,68),20,110,fill=C('f0c0e0'));d.arc((cx-12,44,cx+11,67),25,100,fill=C('f0c0e0'))
    # the house of columns under it
    d.polygon([(8,92),(cx,70),(135,92)],fill=K);d.polygon([(12,91),(cx,72),(131,91)],fill=MA[1]);d.polygon([(24,90),(cx,76),(119,90)],fill=MA[3]);d.ellipse((cx-6,79,cx+5,90),fill=GO[1]);d.ellipse((cx-4,81,cx+2,87),fill=GO[0])
    d.rectangle((6,92,137,100),fill=K);d.rectangle((7,93,136,99),fill=MA[0]);d.rectangle((7,97,136,99),fill=MA[2])
    for x in range(11,134,12):d.rectangle((x,94,x+4,96),fill=GO[1])
    d.rectangle((10,100,133,138),fill=K);d.rectangle((11,101,132,137),fill=C('284878'));
    d.rectangle((cx-14,104,cx+13,138),fill=K);d.pieslice((cx-14,100,cx+13,127),180,360,fill=GO[2]);d.rectangle((cx-14,113,cx+13,138),fill=GO[2]);d.pieslice((cx-11,103,cx+10,124),180,360,fill=K);d.rectangle((cx-11,113,cx+10,138),fill=K);d.rectangle((cx-10,113,cx+9,138),fill=C('182850'))
    for x in(13,30,47,cx+18,cx+35,cx+52):
        d.rectangle((x-1,100,x+8,138),fill=K)
        for q,c in zip(range(8),(MA[2],MA[0],MA[0],MA[2],MA[0],MA[1],MA[2],MA[3])):d.line((x+q,101,x+q,137),fill=c)
        d.rectangle((x-2,100,x+9,103),fill=K);d.rectangle((x-1,101,x+8,102),fill=GO[1]);d.rectangle((x-2,134,x+9,138),fill=K);d.rectangle((x-1,135,x+8,137),fill=MA[1])
    for k,y in enumerate((138,142,146)):d.rectangle((8-k*3,y,135+k*3,y+5),fill=K);d.rectangle((9-k*3,y+1,134+k*3,y+4),fill=MA[1]);d.line((9-k*3,y+1,134+k*3,y+1),fill=MA[0])
    return i
def clam(f):                                              # 32 x 24: 0 shut, 1 ajar, 2 open with a pearl, 3 open and empty
    i=Image.new('RGBA',(32,24),(0,0,0,0));d=ImageDraw.Draw(i);A_,B_,D_=C('b888d8'),C('8858b0'),C('583880');L=C('e0c0f0')
    d.ellipse((1,10,30,23),fill=K);d.ellipse((2,11,29,22),fill=B_)
    for x in(7,12,17,22):d.line((x,14,16+(x-15)//2,22),fill=D_)
    if f==0:
        d.ellipse((1,5,30,18),fill=K);d.ellipse((2,6,29,17),fill=A_)
        for x in(6,11,16,21,26):d.line((x,8 if 8<x<24 else 10,16+(x-16)//3,16),fill=B_)
        d.arc((3,7,28,16),190,300,fill=L);d.line((3,14,28,14),fill=K)
    else:
        t=(4,0,0)[f-1];d.ellipse((2,t,29,t+15),fill=K);d.ellipse((3,t+1,28,t+14),fill=A_);d.ellipse((5,t+4,26,t+15),fill=C('f0a8c0'))
        d.ellipse((3,12,28,20),fill=K);d.ellipse((4,12,27,18),fill=C('f8d0d8'))
        if f==2:d.ellipse((11,8,20,17),fill=K);d.ellipse((12,9,19,16),fill=C('e0ecf8'));d.ellipse((13,10,16,13),fill=C('f8f8f8'))
    return i
def lift():                                               # 80 x 88: the capsule that came down the cable
    i=Image.new('RGBA',(80,88),(0,0,0,0));d=ImageDraw.Draw(i);cx=40
    d.ellipse((1,48,78,87),fill=K);d.ellipse((2,48,77,84),fill=MA[3]);d.ellipse((2,46,77,80),fill=C('485888'));d.ellipse((6,49,73,77),fill=C('6878a8'));d.arc((6,49,73,77),0,360,fill=C('58e8f0'))
    d.rectangle((cx-3,0,cx+2,20),fill=K);d.rectangle((cx-2,0,cx+1,20),fill=MA[2]);d.line((cx-2,0,cx-2,20),fill=MA[0])
    d.rounded_rectangle((cx-19,12,cx+18,68),12,fill=K);d.rounded_rectangle((cx-18,13,cx+17,67),11,fill=MA[1]);d.rounded_rectangle((cx+8,13,cx+17,67),8,fill=MA[2]);d.rectangle((cx-18,22,cx+17,25),fill=C('38c8e0'));d.rectangle((cx-18,59,cx+17,62),fill=C('38c8e0'))
    d.rounded_rectangle((cx-12,30,cx+11,68),6,fill=K);d.rounded_rectangle((cx-10,32,cx+9,68),5,fill=C('204070'));d.rectangle((cx-1,33,cx,67),fill=C('4878b0'));d.line((cx-8,36,cx-8,60),fill=C('88c0e8'));d.rectangle((cx-10,66,cx+9,67),fill=C('88c0e8'));d.ellipse((cx-5,15,cx+4,20),fill=C('58e8f0'));return i
def statue(sp='lugia'):                                   # the guardian of the city in stone, 64 x 88
    p='/home/claude/repo/graphics/pokemon/'+sp+'/';q=Image.open(p+'anim_front.png' if os.path.exists(p+'anim_front.png') else p+'front.png').crop((0,0,64,64));L=open(p+'normal.pal').read().split('\n')[3:19];pl=np.array([[int(v) for v in l.split()] for l in L if l.strip()],float);z=np.array(q)
    g=(pl@[.3,.59,.11]);S=np.array([C(c) for c in('182840','30506c','4c7890','6c98ac','90b8c4','b8d8dc','e0f0f0')]);lv=np.clip(np.digitize(g,[24,64,104,144,184,224]),0,6);a=np.zeros((92,64,4),np.uint8);m=z>0;a[:64][m,:3]=S[lv[z]][m];a[:64][m,3]=255
    ys=np.nonzero(m.any(1))[0];sh=64-ys.max()-1;a[:64]=np.roll(a[:64],sh,0);i=Image.new('RGBA',(64,92),(0,0,0,0));d=ImageDraw.Draw(i);d.rectangle((6,58,57,91),fill=K);d.rectangle((7,59,56,90),fill=C('6c98ac'));d.rectangle((7,59,56,66),fill=C('b8d8dc'));d.line((7,66,56,66),fill=C('4c7890'));d.rectangle((7,84,56,90),fill=C('4c7890'));d.rectangle((22,71,41,78),fill=GO[2]);d.rectangle((23,72,40,77),fill=GO[1]);d.line((26,75,37,75),fill=GO[3]);t=Image.fromarray(a);i.paste(t,(0,0),t);return i
def weed(f=0):                                            # tall sea grass, 16 x 16, full
    a=np.zeros((16,16,3),np.uint8);a[:]=C('186878')
    G=[C(q) for q in('207868','30987c','58c090','a0e8a8')]
    for k,(x,h) in enumerate(((1,13),(4,15),(7,12),(10,15),(13,13),(15,11),(2,8),(6,7),(11,8))):
        for q in range(h):
            y=15-q if k<6 else (15-q+8)%16;xx=(x+int(round(math.sin(q*.55+k+f*math.pi/2)*1.2)))%16;c=G[min(3,q*4//h)];a[y,xx]=c;a[y,(xx+1)%16]=G[max(0,min(3,q*4//h)-1)]
    return a
def main_():
    H_=B(1312,803,1346,830);hs=lambda *r:sea(B(*r),.0)
    W_=Image.new('RGB',(1500,900),(64,144,184));fl=np.tile(floor(0),(8,40,1))
    W_.paste(Image.fromarray(np.tile(floor(0),(10,16,1))).resize((1024,640),0),(0,0))
    pc=B(930,1112,1010,1190);hm=B(1258,1555,1330,1640);x=4
    L=[dome([(pc,16,8)]),dome([(hm,10,18)]),temple(),clam(0),clam(1),clam(2),lift(),statue()]
    for im in L[:3]:
        im=im.resize((im.width*3,im.height*3),0);W_.paste(im,(x,4),im);x+=im.width+8
    x=4
    for im in L[3:]:im=im.resize((im.width*3,im.height*3),0);W_.paste(im,(x,480),im);x+=im.width+12
    W_.paste(Image.fromarray(np.tile(weed(),(4,5,1))).resize((240,192),0),(x,480));W_.paste(Image.fromarray(np.tile(flow(1),(4,3,1))).resize((144,192),0),(x+260,480));W_.save('/tmp/fr/z.png')
def kelp(h=80,sd=0):                                      # 32 x h: ribbons of kelp
    i=Image.new('RGBA',(32,h),(0,0,0,0));d=ImageDraw.Draw(i);G=[C(q) for q in('184858','287860','40a878','80d898')];r=np.random.RandomState(sd)
    for s,(x0,top,ph) in enumerate(((9,14,0),(23,22,2),(16,1,1))):
        P=[(x0+3.2*math.sin(y/9.+ph)*(1-(y-top)/(h*1.4)),y) for y in range(h-3,top,-1)]
        for n_,(x,y) in enumerate(P[4::7]):
            sd_=1 if n_%2 else -1;L=9 if n_<7 else 6
            d.polygon([(x,y),(x+sd_*L,y-7),(x+sd_*(L-2),y-1),(x,y+3)],fill=G[0]);d.polygon([(x,y),(x+sd_*(L-1),y-6),(x+sd_*(L-3),y-2),(x,y+1)],fill=G[2 if sd_<0 else 1]);d.line((x,y,x+sd_*(L-2),y-5),fill=G[3 if sd_<0 else 2])
        d.line(P,fill=G[0],width=4);d.line(P,fill=G[1],width=2);d.line([(x-1,y) for x,y in P],fill=G[3])
    d.ellipse((4,h-7,27,h-1),fill=G[0]);d.ellipse((7,h-7,24,h-3),fill=C('305868'));return i
def ribs():                                               # 96 x 64: what a very old giant left behind
    i=Image.new('RGBA',(112,64),(0,0,0,0));d=ImageDraw.Draw(i);W_,S_,D_=C('e8f0e8'),C('b0c8d0'),C('7090a8')
    for k,x in enumerate((38,52,66,80,94)):
        h=(30,34,33,28,21)[k]
        for q,c,w in((0,K,6),(0,S_,4),(-1,W_,2)):d.arc((x-10+q,42-h,x+12+q,42+h),180,300,fill=c,width=w) if 0 else d.line([(x+12*math.sin(t*math.pi)*-1+q,42-h*t) for t in np.arange(0,1.05,.1)],fill=c,width=w)
    d.line((28,43,106,44),fill=K,width=8);d.line((28,42,106,43),fill=S_,width=5);d.line((28,41,106,42),fill=W_,width=2)
    for x in range(32,106,7):d.line((x,40,x,46),fill=D_)
    for k,x in enumerate((38,52,66,80,94)):
        h=(16,18,17,14,10)[k]
        for q,c,w in((0,K,6),(0,S_,4),(-1,W_,2)):d.line([(x+9*math.sin(t*math.pi)*-1+q,45+h*t) for t in np.arange(0,1.05,.1)],fill=c,width=w)
    d.polygon([(2,44),(8,30),(22,26),(32,34),(33,48),(24,54),(6,53)],fill=K);d.polygon([(4,44),(9,32),(22,28),(30,35),(31,47),(23,52),(7,51)],fill=S_);d.polygon([(6,43),(10,33),(22,29),(29,35),(27,40),(12,42)],fill=W_);d.ellipse((16,36,24,44),fill=K);d.ellipse((17,37,22,42),fill=C('305880'));[d.line((x,49,x,53),fill=K) for x in(9,13,17,21)];return i
def lamp():                                               # 16 x 40: a glowing pearl on a marble post
    i=Image.new('RGBA',(16,42),(0,0,0,0));d=ImageDraw.Draw(i);d.rectangle((5,14,10,37),fill=K);d.rectangle((6,14,9,36),fill=MA[1]);d.line((6,14,6,36),fill=MA[0]);d.line((9,14,9,36),fill=MA[2]);d.rectangle((2,35,13,41),fill=K);d.rectangle((3,36,12,40),fill=MA[2]);d.line((3,36,12,36),fill=MA[0]);d.rectangle((3,12,12,15),fill=K);d.rectangle((4,13,11,14),fill=GO[1]);d.ellipse((2,0,13,12),fill=K);d.ellipse((3,1,12,11),fill=C('90f0e0'));d.ellipse((4,2,10,8),fill=C('e0fff0'));return i
def coral(k):                                             # 32 x 32 heads of coral
    i=Image.new('RGBA',(32,32),(0,0,0,0));d=ImageDraw.Draw(i)
    if k==0:                                              # branches
        c=[C(q) for q in('f8b088','f07860','b84058')]
        def br(x,y,a,L,w):
            x1,y1=x+L*math.cos(a),y-L*math.sin(a);S.append((x,y,x1,y1,w))
            if w>2:
                for s in(.45,-.5):br(x1,y1,a+s,L*.76,w-1)
        S=[];br(15,30,math.pi/2,9,5);br(12,30,math.pi/2+.75,7,4);br(19,30,math.pi/2-.8,7,4)
        for x,y,x1,y1,w in S:d.line((x,y,x1,y1),fill=K,width=w+2);d.ellipse((x1-w/2-1,y1-w/2-1,x1+w/2+1,y1+w/2+1),fill=K)
        for x,y,x1,y1,w in S:d.line((x,y,x1,y1),fill=c[1],width=w);d.ellipse((x1-w/2,y1-w/2,x1+w/2,y1+w/2),fill=c[1] if w>2 else c[0]);d.line((x-1,y,x1-1,y1),fill=c[0])
    else:                                                 # a fan and two round heads
        c=[C(q) for q in('f0a8e0','c868c0','783890')];d.pieslice((3,0,29,34),190,350,fill=K);d.pieslice((4,1,28,33),190,350,fill=c[1])
        for t in np.linspace(3.45,5.97,9):d.line((16,24,16+12*math.cos(t),18+15*math.sin(t)),fill=c[0])
        for r in(6,10):d.arc((16-r,18-r*1.2,16+r,18+r*1.2),195,345,fill=c[2])
        o=[C(q) for q in('f8e098','e8b048','a86830')]
        for x,y,r in((8,25,6),(23,26,5)):d.ellipse((x-r-1,y-r,x+r+1,y+r),fill=K);d.ellipse((x-r,y-r+1,x+r,y+r-1),fill=o[1]);d.arc((x-r+1,y-r+2,x+r-2,y+r-2),180,280,fill=o[0]);d.arc((x-r+3,y-r+4,x+r-3,y+r-3),20,200,fill=o[2])
    return i
