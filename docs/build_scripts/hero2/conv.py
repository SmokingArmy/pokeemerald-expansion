from PIL import Image
import numpy as np
SRC=np.array(Image.open('/mnt/user-data/uploads/679882bb-image.png').convert('RGB')).astype(float)
OUT,H1,H2,H3,R,C1,C2,C3,T1,T2,T3,S0,S1,S2,W=range(1,16)
BOY=[(120,168,200),(16,8,16),(48,32,48),(80,56,72),(112,80,96),(216,48,56),(40,40,56),(64,64,80),(96,96,112),(16,88,120),(24,144,176),(48,216,240),(128,72,64),(216,152,112),(248,208,168),(240,240,248)]
GIRL=list(BOY);GIRL[9]=(136,24,80);GIRL[10]=(208,40,112);GIRL[11]=(248,104,160)
def lab(c):
    c=np.asarray(c,float)/255;c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92)
    x=c@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/np.array([.9505,1,1.089])
    f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116);return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
def classify(box,pal,pad=12):
    x0,y0,x1,y1=box;c=SRC[y0-pad:y1+pad,x0-pad:x1+pad];L=lab(c);P=lab(np.array(pal))
    d=((L[...,None,:]-P)**2).sum(-1);k=d.argmin(-1)
    bg=(abs(c-np.array([120,169,200])).sum(2)<62);k[bg]=0
    k[(k==0)&~bg]=d[(k==0)&~bg][:,1:].argmin(-1)+1
    return k
WT=np.ones(16);WT[OUT]=1.25;WT[W]=1.15;WT[T3]=1.15;WT[T2]=1.1;WT[R]=1.2;WT[0]=.95
def sample(k,p,ox,oy,w,h,wt=WT,core=.0):
    """vote per game pixel; pixels near the middle of the cell count more"""
    H,Wd=k.shape;g=np.zeros((h,w),int);pur=0
    ys=(np.arange(H)-oy)/p;xs=(np.arange(Wd)-ox)/p
    cy=np.floor(ys).astype(int);cx=np.floor(xs).astype(int);wy=1-1.0*abs(ys-cy-.5);wx=1-1.0*abs(xs-cx-.5)
    acc=np.zeros((h,w,16));Y,X=np.meshgrid(cy,cx,indexing='ij');ok=(Y>=0)&(Y<h)&(X>=0)&(X<w)
    np.add.at(acc,(Y[ok],X[ok],k[ok]),(wy[:,None]*wx[None])[ok])
    t=acc.sum(2);t[t==0]=1;pur=(acc.max(2)/t)[acc[...,0]<t*.9].mean()
    return (acc*wt).argmax(2),pur
B=[(452,83,631,384),(731,83,961,384),(1046,83,1313,384),(1427,83,1709,384)];G=[(437,501,628,795),(730,501,961,795),(1051,501,1318,795),(1422,501,1709,795)]
FB=(113,43,306,417);FG=(88,456,295,857)
def best(k,ps):
    r=[]
    for p in ps:
        for ox in np.arange(0,p,p/8):
            for oy in np.arange(0,p,p/8):
                w=int(k.shape[1]/p)+2;h=int(k.shape[0]/p)+2;r.append((sample(k,p,ox-p,oy-p,w,h)[1],p,ox-p,oy-p,w,h))
    return max(r)
def show(L,path,z=8,cols=4):
    m=max(max(g.shape) for g,_ in L);im=Image.new('RGB',(cols*(m*z+8),((len(L)+cols-1)//cols)*(m*z+8)),(120,168,200))
    for i,(g,p) in enumerate(L):im.paste(Image.fromarray(np.array(p,np.uint8)[g]).resize((g.shape[1]*z,g.shape[0]*z),0),(i%cols*(m*z+8),i//cols*(m*z+8)))
    im.save(path)
if __name__=='__main__':
    o=[]
    for bx,p in((B[0],BOY),(B[2],BOY),(G[0],GIRL),(G[2],GIRL)):
        k=classify(bx,p);b=best(k,np.arange(4.6,5.2,.05));print(b);o.append((sample(k,*b[1:4],b[4],b[5])[0],p))
    show(o,'/tmp/fr/cv.png',7,4)
