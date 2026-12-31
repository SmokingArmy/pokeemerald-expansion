import sys;sys.path.insert(0,'/home/claude/w/sf')
from ow_build import rp,lab,R
import numpy as np
from PIL import Image
from scipy import ndimage as nd
P=rp(R+'omnexion/normal.pal');LP=lab(P);LP[0]=1e6
def mask(c):                                   # paper and floor shadow, reached from the border
    r=c.astype(int);mx=r.max(2);mn=r.min(2)
    paper=mn>225
    sh=(np.abs(r-np.array([138,126,180])).sum(2)<75)|(np.abs(r-np.array([190,184,214])).sum(2)<70)
    f=paper|sh;l,n=nd.label(f);e=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);e.discard(0)
    fg=~np.isin(l,list(e));w,k=nd.label((mn>236)&fg)          # paper seen through rings and legs
    for i in range(1,k+1):
        q=w==i;n=q.sum()
        if n>290:
            v=c[q].mean(0)
            if v.max()-v.min()<3.2:fg&=~nd.binary_dilation(q,iterations=2)|(mn<200)
    return fg
def biggest(m,keep=40):
    l,n=nd.label(m,np.ones((3,3)));s=nd.sum(m,l,range(1,n+1));return np.isin(l,[i+1 for i,v in enumerate(s) if v>keep])
def idx(c):
    u,inv=np.unique(c.reshape(-1,3),axis=0,return_inverse=True);L=lab(u)
    return ((L[:,None]-LP[None])**2).sum(2).argmin(1)[inv.ravel()].reshape(c.shape[:2])
def reduce(c,w,h,dark=1.25):
    m=biggest(mask(c));q=np.argwhere(m);y0,x0=q.min(0);y1,x1=q.max(0)+1
    c=c[y0:y1,x0:x1];m=m[y0:y1,x0:x1];I=np.where(m,idx(c),0);H,W=I.shape
    if h is None:h=round(H/w);w=round(W/w)
    lum=c.sum(2);o=np.zeros((h,w),int)
    # gradient snapped grid lines: every line may move a little to the strongest edge
    def lines(n,ax):
        d=np.abs(np.diff(c.astype(int),axis=ax)).sum(2).sum(1-ax);L=len(d)+1;p=L/n;g=[0]
        for k in range(1,n):
            t=k*p;a=int(max(g[-1]+max(2,p*.55),t-p*.45));b=int(min(L-1,t+p*.45))+1
            s=[(d[j-1]*(1-abs(j-t)/p*.8),j) for j in range(a,max(b,a+1)) if j-1<len(d)]
            g.append(max(s)[1])
        return g+[L]
    gy=lines(h,0);gx=lines(w,1)
    for y in range(h):
        for x in range(w):
            s=I[gy[y]:gy[y+1],gx[x]:gx[x+1]];b=s.shape
            W_=np.outer(1-.5*np.abs(np.linspace(-1,1,b[0])),1-.5*np.abs(np.linspace(-1,1,b[1])))
            v=np.bincount(s.ravel(),W_.ravel(),16);v[1]*=dark;v[0]*=1.0;o[y,x]=v.argmax()
    return o
def show(L,z,out,bg=(120,190,110)):
    PA=np.array([bg]+list(P[1:]),np.uint8);w=max(a.shape[1] for r in L for a in r)+3;h=max(a.shape[0] for r in L for a in r)+3
    O=np.zeros((len(L)*h,max(map(len,L))*w),int)
    for j,r in enumerate(L):
        for i,a in enumerate(r):O[(j+1)*h-1-a.shape[0]:(j+1)*h-1,i*w+(w-a.shape[1])//2:i*w+(w-a.shape[1])//2+a.shape[1]]=a
    Image.fromarray(PA[O]).resize((O.shape[1]*z,O.shape[0]*z),0).save(out)
A_=np.array(Image.open('/home/claude/w/sf/his/a.png').convert('RGB'));B_=np.array(Image.open('/home/claude/w/sf/his/b.png').convert('RGB'))
XS=[(203,354),(360,513),(521,673),(679,827),(835,993),(999,1160),(1168,1343),(1349,1515)];YS=[(202,438),(450,683),(694,946)]
def cell(j,i):return A_[YS[j][0]:YS[j][1],XS[i][0]:XS[i][1]]
if __name__=='__main__':
    L=[[reduce(cell(j,i),4.6,None) for i in range(8)] for j in range(3)]
    print([[a.shape for a in r] for r in L]);show(L,5,'/tmp/his.png')
