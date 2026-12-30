import numpy as np
from PIL import Image
from scipy.ndimage import label, binary_dilation, binary_erosion
U='/mnt/user-data/uploads/'
SH={'b':U+'323a0cca-image.jpg','i':U+'2e85a893-image.jpg','o':U+'8c02c1c9-image.jpg'}
SRC={k:np.array(Image.open(v).convert('RGB')).astype(float) for k,v in SH.items()}
PAL=np.array([(0,248,0),(24,16,40),(56,44,72),(82,66,104),(110,92,136),(150,132,176),(204,190,224),(244,238,250),(150,28,120),(240,64,196),(255,150,232),(32,36,112),(40,84,184),(72,208,240),(84,44,156),(150,96,220)],float)
PAL=np.round(PAL/8)*8;PAL=np.minimum(PAL,248)
def lab(c):
    c=np.asarray(c,float)/255;c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92);x=c@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/np.array([.9505,1,1.089]);f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116);return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
LP=lab(PAL)
def cut(k,box):     # figure and mask
    x0,y0,x1,y1=box;c=SRC[k][y0:y1,x0:x1];w=(c.min(2)>243)
    l,n=label(w);edge=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);bg=np.isin(l,[e for e in edge if e])
    for j in range(1,n+1):   # pockets of page between limbs
        m=l==j
        if not bg[m].any() and m.sum()>25 and c[m].mean()>250.5:bg|=m
    m=~bg;l,n=label(m,np.ones((3,3)));s=np.bincount(l.ravel());m=np.isin(l,[j for j in range(1,n+1) if s[j]>25])
    # pale fringe left by the JPEG
    for _ in range(2):m&=~((c.min(2)>205)&binary_dilation(~m)&(c.max(2)-c.min(2)<14))
    ys,xs=np.where(m);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return c[y0:y1,x0:x1],m[y0:y1,x0:x1]
def index(c,m):
    L=lab(c);d=((L[:,:,None]-LP[None,None,1:])**2*np.array([1,1.0,1.0])).sum(3);o=d.argmin(2)+1;o[~m]=0;return o
WT=np.ones(16);WT[0]=.95;WT[1]=1.15;WT[[8,9,10]]=1.5;WT[13]=1.5;WT[7]=1.05
def reduce(c,m,h,wt=WT,mix=.45):
    H,W=m.shape;s=h/H;w=int(round(W*s));sx=w/W;o=index(c,m);r=np.zeros((h,w),np.uint8);L=lab(c)
    for y in range(h):
        ya=np.arange(int(y/s),min(H,int(np.ceil((y+1)/s-1e-9))));wy=np.minimum(ya+1,(y+1)/s)-np.maximum(ya,y/s)
        for x in range(w):
            xa=np.arange(int(x/sx),min(W,int(np.ceil((x+1)/sx-1e-9))));wx=np.minimum(xa+1,(x+1)/sx)-np.maximum(xa,x/sx);k=np.outer(wy,wx);b=o[np.ix_(ya,xa)]
            if k[b==0].sum()>.52*k.sum():continue
            v=np.bincount(b.ravel(),(k*(b>0)).ravel(),16)*wt;v/=v.sum()
            kk=k*(b>0);mean=(L[np.ix_(ya,xa)]*kk[...,None]).sum((0,1))/kk.sum();dd=np.sqrt(((LP[1:]-mean)**2).sum(1));q=np.exp(-dd/12);q/=q.sum()
            v[1:]+=mix*q;r[y,x]=1+v[1:].argmax()
    return r
def outline(r,grow=False):
    p=np.pad(r,1) if grow else r.copy();q=np.pad(p,1);z=(q[:-2,1:-1]==0)|(q[2:,1:-1]==0)|(q[1:-1,:-2]==0)|(q[1:-1,2:]==0);o=p.copy()
    e=z&(p>0)&~np.isin(p,(13,));o[e]=1;return o
def img(a,z,bg=(120,176,120),P=PAL):
    P=P.astype(np.uint8).copy();P[0]=bg;return Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0)
def on(W,H,a,by=None,cx=None):
    o=np.zeros((H,W),np.uint8);h,w=a.shape;y=(H if by is None else by)-h;x=(W-w)//2 if cx is None else cx;o[max(y,0):y+h,max(x,0):x+w]=a[max(-y,0):,max(-x,0):];return o
OC=[(195,365),(383,570),(575,752),(765,945),(955,1125),(1140,1320)];OR=[(190,335),(345,528),(535,740)]
