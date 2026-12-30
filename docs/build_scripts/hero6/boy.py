"""The boy, drawn on the game's own clean trainer bodies. 1 line, 2-4 hair, 5 red, 6-8 jacket, 9-11 trim, 12-14 skin, 15 white"""
from PIL import Image,ImageDraw
import numpy as np
PL=lambda f:[tuple(int(v) for v in l.split()) for l in open(f).read().split('\n')[3:19]]
PB=PL('boy.pal')
PG=PL('girl.pal')
# hair, jacket and skin follow the owner's sheet
for _p in(PB,PG):_p[2:5]=[(40,32,48),(72,56,72),(112,88,112)];_p[6:9]=[(32,40,48),(56,64,80),(88,96,112)];_p[12:15]=[(144,80,56),(208,144,96),(240,184,136)]
PB[9:12]=[(24,88,112),(16,144,168),(48,216,240)];PG[9:12]=[(120,24,88),(208,48,136),(248,96,176)]
ld=lambda p:np.array(Image.open(p)).astype(int)
def mp(a,m):o=np.zeros_like(a);[o.__setitem__(a==k,v) for k,v in m.items()];return o
def pline(sh,pts,w):i=Image.new('L',(sh[1],sh[0]));ImageDraw.Draw(i).line(pts,fill=1,width=w);return np.array(i)>0
def poly(sh,pts):i=Image.new('L',(sh[1],sh[0]));ImageDraw.Draw(i).polygon(pts,fill=1,outline=1);return np.array(i)>0
WAL={1:14,2:13,3:13,4:12,5:6,6:6,7:4,8:3,9:7,10:2,11:2,12:10,13:6,14:8,15:1}
S=ld('wally_b.png')
def body(k):
    a=S[k*64:k*64+64];o=mp(a,WAL);return a,o
# head anchor: first pixel of the top tuft
AN=[(30,16),(36,14),(24,15),(32,16)]
def head(o,a,k):
    ax,ay=AN[k];R=lambda x,y:(x-15+ax,y-16+ay)
    hair=np.isin(a,(7,8,10,11));yy,xx=np.mgrid[:64,:64]
    def paint(pts,w=None,sh=False):
        m=poly(a.shape,[R(*p) for p in pts]) if w is None else pline(a.shape,[R(*p) for p in pts],w)
        m&=hair
        o[m&(a==7)]=11;o[m&(a==8)]=11 if not sh else 10;o[m&(a==10)]=10;o[m&(a==11)]=9
    paint([(0,34),(5,34),(4,37),(4,39),(0,40)],sh=True);paint([(0,25),(4,26),(5,27),(0,28)],sh=True)
    paint([(20,24),(23,24),(18,31),(15,33),(15,31)]);paint([(13,29),(15,28),(11,35),(9,36)])
    # keep the outline of the hair dark
    e=hair&~(np.roll(a,1,0)>0)|hair&~(np.roll(a,-1,0)>0)|hair&~(np.roll(a,1,1)>0)|hair&~(np.roll(a,-1,1)>0)
    o[e]=1
STR=[[[(15+8,51),(12+8,56),(8+8,60),(4+8,56)],[(33+8,51),(37+8,57),(41+8,63)]],
     [[(10+7,44),(13+7,50),(20+7,48)],[(35+7,49),(35+7,56),(31+7,61),(26+7,63)]],
     [[(29+3,49),(36+3,47),(42+3,45)],[(15+3,49),(10+3,53),(6+3,59),(3+3,63)]],
     [[(11+17,51),(11+17,57),(12+17,63)]]]
HOOD=[[(13+8,50),(15+8,46),(18+8,44),(21+8,46),(27+8,47),(31+8,50),(27+8,53),(19+8,53)],
      [(20+7,49),(22+7,45),(25+7,43),(28+7,45),(33+7,45),(36+7,48),(32+7,51),(24+7,51)],
      [(11+3,51),(13+3,46),(16+3,44),(19+3,47),(25+3,50),(24+3,53),(15+3,54)],
      [(7+17,50),(9+17,46),(12+17,44),(15+17,46),(20+17,48),(20+17,51),(14+17,53),(9+17,53)]]
def back0(k):
    a,o=body(k);sh=a.shape;hd=np.isin(a,(7,8,10,11));sk=np.isin(a,(1,2,3,4));cloth=np.isin(a,(5,6,9,13,14))|(a==15)
    ay=AN[k][1]
    cloth[:ay+26]=False
    if k==2:pass
    for l in STR[k]:
        m=pline(sh,l,3)&np.isin(a,(9,14,5,13));o[m]=11;d=pline(sh,[(x-1,y+1) for x,y in l],3)&m&~pline(sh,l,1);o[d&(np.roll(m,-1,0)==0)]=10
    h=poly(sh,HOOD[k])&~hd&~(sk&(np.arange(64)[:,None]<ay+30));yy,xx=np.nonzero(h)
    o[h]=7
    up=h&~np.roll(h,1,0);o[np.roll(up,1,0)&h]=8;o[np.roll(up,2,0)&h]=8
    lo=h&~np.roll(h,-1,0);o[lo]=6;o[np.roll(lo,1,0)&~h&cloth&(o!=1)]=6
    sd=h&~np.roll(h,1,1)|h&~np.roll(h,-1,1);o[sd&~up&~lo]=6
    ed=h&((np.roll(o,1,0)==0)|(np.roll(o,-1,0)==0)|(np.roll(o,1,1)==0)|(np.roll(o,-1,1)==0));o[ed]=1
    head(o,a,k);return o
def show(L,path,pal,s=8,cols=5):
    W=Image.new('RGB',(cols*64*s,((len(L)+cols-1)//cols)*64*s),(120,200,120))
    for i,g in enumerate(L):p=np.array(pal,np.uint8);p[0]=(120,200,120);W.paste(Image.fromarray(p[g]).resize((64*s,64*s),0),(i%cols*64*s,i//cols*64*s))
    W.save(path)

ST=ld('steven_b.png')[192:]
def spikes(o,k):
    """more and bigger spikes, like the design: each is a leaf with a lit side, a dark side and one outline"""
    ax,ay=AN[k];R=lambda p:(p[0]-15+ax,p[1]-16+ay);sh=o.shape
    # base left, tip, base right, middle of the base
    bz=lambda a,c,b:[((1-t)**2*a[0]+2*t*(1-t)*c[0]+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*c[1]+t*t*b[1]) for t in np.linspace(0,1,9)]
    for bl,cl,tip,cr,br in SPK:
        out=poly(sh,[R(q) for q in bz(bl,cl,tip)+bz(tip,cr,br)]);g=out.copy();g[0]=0
        lit=poly(sh,[R(q) for q in bz(tip,cr,br)]+[R(((bl[0]+br[0])/2+1,(bl[1]+br[1])/2))])
        new=g&(o==0);cov=g&(o>0);o[new]=3;o[new&lit]=4;o[cov&(o==1)]=2;NEW=new
        for y,x in np.argwhere(new):                    # one outline pixel around it
            for a_,b_ in((1,0),(-1,0),(0,1),(0,-1)):
                if o[y+a_,x+b_]==0:o[y+a_,x+b_]=1
SPK=[((3,28),(6,22),(0,18),(9,17),(15,22)),((9,24),(12,18),(7,12),(17,12),(21,20)),((16,21),(20,16),(17,8),(26,12),(27,25)),((23,22),(27,21),(31,17),(30,23),(26,26))]
def back(k):
    if k==3:                                             # resting: broad back, both arms down
        a=S[192:];o=mp(a,WAL);b=np.zeros_like(a);b[6:,:62]=ST[:-6,2:];hd=np.isin(b,(9,10,11));
        o[46:]=0;m=np.zeros_like(a,bool);m[45:]=True;bb=mp(b,{7:8,8:7,15:1,1:7,2:7,3:7,4:6,9:7,10:7,11:7,14:7});t=m&(bb>0)&(o==0);o[t]=bb[t]
        cl=np.isin(o,(6,7,8));
        for l in([(20,52),(17,57),(15,63)],[(43,53),(45,58),(46,63)]):
            z=pline(o.shape,l,3)&cl;z[:48]=0;o[z]=11;d=z&~np.roll(z,-1,1);o[d]=10
        q=o==8;q[:53]=0;o[q]=7
        h=poly(o.shape,[(22,50),(25,46),(28,45),(36,46),(41,48),(43,51),(37,54),(28,54)])&~np.isin(a,(1,2,3,4,7,8,10,11));h[:45]=0
        o[h]=7;up=h&~np.roll(h,1,0);o[np.roll(up,1,0)&h]=8;o[np.roll(up,2,0)&h]=8;o[h&~np.roll(h,-1,0)]=6;o[(h&~np.roll(h,1,1))|(h&~np.roll(h,-1,1))]=6
        head(o,a,3)
    else:o=back0(k);a=S[k*64:k*64+64]
    ax,ay=AN[k];X=lambda x:x-15+ax;Y=lambda y:y-16+ay
    # the lit specks on the hair tips belong to the hair
    z=(a==1);z[:,X(8):]=0;z[Y(44):]=0;z[:Y(30)]=0;z[:,:max(0,X(-1))]=0;o[z]=11
    # one determined eye for every pose: white, iris, lash
    F=["1112", "f1bd","fbbe" if 0 else "f1ae"]
    for y,row in((35,(13,1,1,1)),(36,(13,15,1,13)),(37,(14,15,1,14)),(38,(14,15,10,14)),(39,(14,14,13,14))):
        for i,c in enumerate(row):
            yy,xx=Y(y),X(21)+i
            if y==35 and o[yy,xx] in(1,2,3):continue
            o[yy,xx]=c
    spikes(o,k)
    if k==2:                                             # the near arm swings back, sleeve only
        arm=poly(o.shape,[(17,51),(9,54),(3,60),(1,63),(15,63),(19,58),(24,55)]);o[arm]=7
        e=arm&~(np.roll(arm,1,0)&np.roll(arm,1,1)&np.roll(arm,-1,1));o[e&(np.arange(64)<18)[None]]=1;o[arm&~np.roll(arm,-1,1)]=6;o[63,1:16]=7
        q=np.isin(o,(12,13,14));q[:51]=0;q[:,30:]=0;o[q]=7
        z=pline(o.shape,[(16,54),(11,57),(8,63)],3);o[z&arm&(o!=1)]=11
    return o
if __name__=='__main__':show([back(k) for k in(3,0,1,2)],'/tmp/fr/b1.png',PB,8,4)
