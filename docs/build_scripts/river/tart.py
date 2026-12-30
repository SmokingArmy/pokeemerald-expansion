"""Art that only Willowmere needs: buildings and farm things from the two sheets, the greenhouse and the windmill drawn here"""
from art import *
from art import _q
c8=lambda h:C(h)
ART['farm']=B(1449,1524,1586,1616);ART['gold']=B(742,1540,857,1633);ART['cabin']=B(2082,1386,2160,1474);ART['barn']=B(860,1389,948,1474)
ART['pc']=B(560,1088,640,1186);ART['mart']=B(1024,1112,1089,1186);ART['cottage']=B(1852,1227,1950,1330)
ART['wheat9']=(lambda a:(a[...,:3].copy(),np.ones(a.shape[:2],bool)))(_q[336:384,208:256])
ART['wheat']=A(1020,320,1068,368);ART['corn']=A(969,320,1018,368);ART['cabb']=A(1052,297,1068,313);ART['sprout']=A(1014,299,1031,313);ART['berry']=A(1021,428,1050,452);ART['bales']=A(1383,476,1436,531);ART['hay']=A(1447,440,1476,472);ART['hay0']=A(1413,440,1443,467)
ART['bed1']=A(1239,674,1288,705);ART['bed2']=A(1291,674,1340,705);ART['stall']=A(5136,568,5202,622);ART['well']=A(4560,800,4600,850);ART['crates']=A(5080+0,770+0,5120,812) if 0 else A(4838+0,290,4860,316)
ART['fence']=B(1185,1040,1285,1090)
K=C('283038')
def greenhouse():
    W,H=144,118;i=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(i);w1,w2,w3=C('f8f8f8'),C('c8d8d8'),C('88a8a8');g=[C('b8f0e0'),C('88d8c8'),C('58b0a8'),C('387870')];br=[C('d08858'),C('a86040'),C('784030')];lf=[C('78d058'),C('409848'),C('286838')];pk=C('f088a8')
    def glass(x0,y0,x1,y1,seed=0):                       # panes with plants behind them and a shine across
        d.rectangle((x0,y0,x1,y1),fill=g[1]);r=np.random.RandomState(seed)
        for x in range(x0+2,x1-1,6):
            h=r.randint(5,max(6,(y1-y0)*2//3));X=x+r.randint(3);d.line((X,y1,X,y1-h),fill=lf[2]);
            for q in range(2,h,3):d.line((X-2,y1-q,X,y1-q+1),fill=lf[1]);d.line((X+1,y1-q-1,X+2,y1-q-2),fill=lf[0])
            if r.rand()<.5:d.rectangle((X-1,y1-h-1,X+1,y1-h),fill=pk)
        for x in range(x0-(y1-y0),x1,26):
            for k in range(4):
                for t in range(y1-y0+1):
                    X=x+k+t+6;Y=y1-t
                    if x0<=X<=x1 and Y<y0+(y1-y0)*.75:i.putpixel((X,Y),g[0]+(255,))
    def frame(x0,y0,x1,y1,step):
        for x in range(x0,x1+1,step):d.line((x,y0,x,y1),fill=w1);d.line((x+1,y0,x+1,y1),fill=w3)
        for y in(y0,y1):d.line((x0,y,x1+1,y),fill=w1);d.line((x0,y+1,x1+1,y+1),fill=w3)
    def wing(x0,x1,seed):
        y0,y1=50,106
        d.polygon([(x0+6,y0),(x1-6,y0),(x1,y0+24),(x0,y0+24)],fill=K);d.polygon([(x0+7,y0+1),(x1-7,y0+1),(x1-2,y0+23),(x0+2,y0+23)],fill=g[2])
        for t in range(0,x1-x0-8,11):d.line((x0+10+t*(x1-x0-20)//(x1-x0-8),y0+1,x0+4+t,y0+23),fill=w1)
        d.line((x0+7,y0+1,x1-7,y0+1),fill=w1);d.line((x0+4,y0+12,x1-4,y0+12),fill=w2);d.rectangle((x0,y0+22,x1,y0+25),fill=K);d.rectangle((x0+1,y0+23,x1-1,y0+24),fill=w2)
        for k in range(3):d.line((x0+14+k*20,y0+10,x0+20+k*20,y0+4),fill=g[0]);d.line((x0+15+k*20,y0+10,x0+21+k*20,y0+4),fill=g[0])
        d.rectangle((x0+2,y0+25,x1-2,y1),fill=K);glass(x0+3,y0+26,x1-3,y1-9,seed);frame(x0+3,y0+26,x1-4,y1-10,11)
        d.rectangle((x0+3,y1-8,x1-3,y1-1),fill=br[1]);d.line((x0+3,y1-8,x1-3,y1-8),fill=br[0]);d.line((x0+3,y1-4,x1-3,y1-4),fill=br[2])
        for x in range(x0+6,x1-3,8):d.line((x,y1-7,x,y1-5),fill=br[2]);d.line((x+4,y1-3,x+4,y1-1),fill=br[2])
    wing(0,52,3);wing(W-53,W-1,8)
    # the round hall in the middle
    x0,x1=42,101;cx=(x0+x1)/2
    d.pieslice((x0,8,x1,72),180,360,fill=K);d.pieslice((x0+1,9,x1-1,71),180,360,fill=g[1]);d.pieslice((x0+1,9,x1-1,71),270,360,fill=g[2])
    for r in(28,14):d.arc((cx-r,9,cx+r,71),180,360,fill=w1)
    d.line((cx,9,cx,40),fill=w1);d.arc((x0+1,9,x1-1,71),180,360,fill=w2);d.arc((x0+3,26,x1-3,54),180,360,fill=w1)
    for k in range(3):d.line((x0+10+k,30,x0+20+k,16),fill=g[0])
    d.rectangle((cx-4,1,cx+4,9),fill=K);d.rectangle((cx-3,2,cx+3,8),fill=lf[1]);d.rectangle((cx-3,2,cx+1,4),fill=lf[0]);d.line((cx-6,9,cx+6,9),fill=K)
    d.rectangle((x0-1,38,x1+1,43),fill=K);d.rectangle((x0,39,x1,42),fill=w1);d.line((x0,42,x1,42),fill=w3)
    d.rectangle((x0,43,x1,H-3),fill=K);glass(x0+1,44,x1-1,H-14,5);frame(x0+1,44,x1-2,H-14,14);d.line((x0+1,62,x1-1,62),fill=w1);d.line((x0+1,63,x1-1,63),fill=w3)
    d.rectangle((x0+1,H-13,x1-1,H-4),fill=br[1]);d.line((x0+1,H-13,x1-1,H-13),fill=br[0]);d.line((x0+1,H-8,x1-1,H-8),fill=br[2])
    # sign and door
    d.rectangle((cx-19,64,cx+20,79),fill=K);d.rectangle((cx-18,65,cx+19,78),fill=lf[1]);d.line((cx-18,65,cx+19,65),fill=lf[0]);d.line((cx-18,78,cx+19,78),fill=lf[2])
    F={'G':('###','#..','#.#','#.#','###'),'Y':('#.#','#.#','.#.','.#.','.#.'),'M':('#...#','##.##','#.#.#','#...#','#...#')};X=int(cx-9)
    for ch in 'GYM':
        for r,l in enumerate(F[ch]):
            for q,v in enumerate(l):
                if v=='#':d.rectangle((X+q*1,68+r*1+r//1*0,X+q,68+r),fill=w1)
        X+=len(F[ch][0])+2
    d.ellipse((cx-17,67,cx-11,75),fill=lf[0]);d.line((cx-16,74,cx-12,69),fill=lf[2]);d.ellipse((cx+12,67,cx+18,75),fill=lf[0]);d.line((cx+13,74,cx+17,69),fill=lf[2])
    d.rectangle((cx-9,86,cx+10,H-1),fill=K);d.rectangle((cx-8,87,cx+9,H-2),fill=w2);d.rectangle((cx-6,89,cx,H-4),fill=g[2]);d.rectangle((cx+2,89,cx+8,H-4),fill=g[2])
    for o in(-6,2):d.line((cx+o+1,98,cx+o+5,91),fill=g[0])
    d.rectangle((cx-1,102,cx-1,106),fill=K);d.rectangle((cx+2,102,cx+2,106),fill=K);d.rectangle((cx-10,84,cx+11,86),fill=br[1]);d.line((cx-10,84,cx+11,84),fill=br[0])
    a=np.array(i);return a[...,:3],a[...,3]>0
ART['green']=greenhouse()
def tower():
    W,H=64,104;i=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(i);s=[C('f8f0d8'),C('e0d0b0'),C('b8a088'),C('887060')];o=[C('f89058'),C('e06838'),C('a84028')];w=[C('b07848'),C('805030')];cx=32
    d.polygon([(16,34),(47,34),(54,100),(9,100)],fill=K);d.polygon([(17,35),(46,35),(53,99),(10,99)],fill=s[1]);d.polygon([(17,35),(26,35),(22,99),(10,99)],fill=s[0]);d.polygon([(40,35),(46,35),(53,99),(43,99)],fill=s[2])
    for y in range(40,99,8):
        w_=(y-35)*7/64.;
        for x in range(int(18-w_),int(46+w_),9):
            X=x+(4 if (y//8)%2 else 0);d.line((X,y,X+3,y),fill=s[2] if X<42 else s[3])
    d.rectangle((9,97,54,102),fill=K);d.rectangle((10,98,53,101),fill=s[3]);d.line((10,98,53,98),fill=s[2])
    d.pieslice((10,6,53,62),180,360,fill=K);d.pieslice((11,7,52,61),180,360,fill=o[1]);d.pieslice((14,8,38,58),180,290,fill=o[0]);d.pieslice((40,12,52,58),270,360,fill=o[2])
    for y in(16,23,30):d.arc((10,y-6,53,y+14),200,340,fill=o[2])
    d.rectangle((8,33,55,38),fill=K);d.rectangle((9,34,54,37),fill=w[0]);d.line((9,37,54,37),fill=w[1])
    d.rectangle((24,80,39,99),fill=K);d.pieslice((24,72,39,88),180,360,fill=K);d.pieslice((25,73,38,87),180,360,fill=w[0]);d.rectangle((25,80,38,99),fill=w[0]);[d.line((x,76,x,99),fill=w[1]) for x in(29,34)];d.point((36,90),fill=s[0])
    for x,y in((28,58),):d.rectangle((x,y,x+8,y+10),fill=K);d.rectangle((x+1,y+1,x+7,y+9),fill=C('88c8e8'));d.line((x+4,y+1,x+4,y+9),fill=s[0]);d.line((x+1,y+5,x+7,y+5),fill=s[0])
    a=np.array(i);return a[...,:3],a[...,3]>0
ART['tower']=tower()
def sails(k,n=6):                                      # one quarter turn in n steps; 80 x 80
    S=80;i=Image.new('RGBA',(S*3,S*3),(0,0,0,0));d=ImageDraw.Draw(i);c=S*1.5;cl=[C('f8f8f8'),C('d8d0c0'),C('a89880')];w=C('805030');wl=C('b07848')
    for q in range(4):
        t=(q+k/n)*np.pi/2+.26;u=np.array([np.cos(t),np.sin(t)]);v=np.array([-u[1],u[0]]);P=lambda a,b:tuple((c+(u*a+v*b)*3).tolist())
        d.polygon([P(8,-1),P(38,-1),P(38,11),P(8,11)],fill=K);d.polygon([P(9.4,0),P(36.8,0),P(36.8,9.8),P(9.4,9.8)],fill=cl[0] if q%2==0 else cl[0]);d.polygon([P(9.4,6),P(36.8,6),P(36.8,9.8),P(9.4,9.8)],fill=cl[1])
        for a in(16,23,30):d.line([P(a,0),P(a,10)],fill=cl[2],width=3)
        d.line([P(9,5),P(37,5)],fill=cl[2],width=3);d.line([P(0,0),P(38,0)],fill=K,width=10);d.line([P(0,0),P(37.4,0)],fill=wl,width=4)
    d.ellipse((c-15,c-15,c+15,c+15),fill=K);d.ellipse((c-11,c-11,c+11,c+11),fill=wl);d.ellipse((c-6,c-7,c+2,c+1),fill=C('f8d078'))
    a=np.array(i);b=a[1::3,1::3];return b[...,:3],b[...,3]>0
ART['sail0']=sails(0)
if __name__=='__main__':
    X={**{k:v for k,v in ART.items() if k not in('palm','pier','bridge','willow','willow2','reeds','reeds2','lily','blanket')},**{f'sail{k}':sails(k) for k in range(6)}}
    W=Image.new('RGB',(1500,1300),(150,205,130));d=ImageDraw.Draw(W);x=y=mh=0
    for k,(a,m) in X.items():
        h,w=m.shape
        if x+w*2>1490:x=0;y+=mh+16;mh=0
        q=np.full((h,w,3),(150,205,130),np.uint8);q[m]=a[m];W.paste(Image.fromarray(q).resize((w*2,h*2),0),(x,y+12));d.text((x,y),f'{k} {w}x{h}',fill='black');x+=w*2+10;mh=max(mh,h*2)
    W.save('/tmp/fr/art.png')
