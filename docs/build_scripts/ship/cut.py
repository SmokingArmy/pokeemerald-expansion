from board import *
from scipy.optimize import least_squares
def circle(P):
    f=lambda q:np.hypot(P[:,0]-q[0],P[:,1]-q[1])-q[2];return least_squares(f,[P[:,0].mean(),P[:,1].mean()+300,300]).x
def rot(a,c,dth):
    X,Y=xx-c[0],yy-c[1];r=np.hypot(X,Y);t=np.arctan2(Y,X)+dth;sx=np.rint(c[0]+r*np.cos(t)).astype(int);sy=np.rint(c[1]+r*np.sin(t)).astype(int)
    ok=(sx>=0)&(sx<240)&(sy>=0)&(sy<240);return sx.clip(0,239),sy.clip(0,239),ok
def fill(a,m,c,order):
    o=a.copy();left=m.copy()
    for d in order:
        sx,sy,ok=rot(a,c,d);g=left&ok&~m[sy,sx];o[g]=a[sy[g],sx[g]];left&=~g
    print('left',left.sum());return o
def shipmask(a,box,sky):
    x0,y0,x1,y1=box;b=np.zeros((240,240),bool);b[y0:y1,x0:x1]=1;d=np.abs(a-sky).sum(2);m=b&(d>60);m=nd.binary_closing(m,iterations=2)&b;l,n=nd.label(m);k=np.bincount(l.ravel());k[0]=0;m=nd.binary_fill_holes(l==k.argmax());return m
# horizon points by hand from the 3x view
PL=np.array([(0,405),(180,457),(330,515),(450,575),(560,645),(640,700)])/3
PE=np.array([(0,637),(100,550),(170,487),(250,425),(480,290),(570,240),(660,195),(719,172)])/3
cL,cE=circle(PL),circle(PE);print(cL,cE)
def roi(poly):
    from PIL import ImageDraw
    i=Image.new('L',(240,240));ImageDraw.Draw(i).polygon([tuple(v/3 for v in p) for p in poly],fill=255);return np.array(i)>0
RL=roi([(185,290),(240,215),(330,145),(450,150),(590,165),(590,215),(530,290),(400,365),(300,410),(215,445),(125,438),(150,390),(215,335)])
RE=roi([(125,315),(165,290),(75,180),(130,160),(215,205),(250,195),(300,195),(360,240),(440,350),(435,392),(330,402),(200,365),(125,345)])
# meteors in E stay
fr=[s*k/100 for k in range(4,110,2) for s in(1,-1)]
Lb,Eb=fill(L,RL,cL,fr),fill(E,RE,cE,fr)
# --- ship pixels: greys, black outline, cyan/pink lights inside a hull hull
def hull(a,bg,roi_,flame):
    s=a.max(2)-a.min(2);grey=(s<75)&(a.max(2)>95);dark=(a.max(2)<62);d=np.abs(a-bg).sum(2)
    m=roi_&(d>46);return m
mL,mE=hull(L,Lb,RL,0),hull(E,Eb,RE,0)
if __name__=='__main__':
    I=Image.new('RGB',(1450,1450));I.paste(show(Lb),(0,0));I.paste(show(Eb),(725,0))
    for k,(a,m) in enumerate(((L,mL),(E,mE))):
        q=np.where(m[...,None],a,(200,200,60));I.paste(show(q),(725*k,725))
    I.save('/tmp/fr/bd.png')
