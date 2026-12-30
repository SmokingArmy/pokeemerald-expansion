import numpy as np
from PIL import Image
from scipy.ndimage import label
U='/mnt/user-data/uploads/'
S1,S2,S3=[np.array(Image.open(U+f).convert('RGB')).astype(int) for f in('e7d4e3ba-image.png','113487d2-image.png','51c70af4-image.png')]
def mask(a):
    g=(a[...,1]>a[...,0]+18)&(a[...,1]>a[...,2]+18)&(a[...,0]>110);l,n=label(g);c=np.bincount(l.ravel());c[0]=0
    e=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0};return ~np.isin(l,list(e|{i for i in range(1,n+1) if c[i]>50}))
def boxes(m,mn=5000):
    l,n=label(m,np.ones((3,3)));o=[]
    for j in range(1,n+1):
        ys,xs=np.where(l==j)
        if len(ys)>mn:o.append((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    return o
def pitch(b,lo=3,hi=9):
    out=[]
    for ax in(0,1):
        e=(np.abs(np.diff(b.astype(float),axis=ax)).sum(2)>70).sum(1-ax).astype(float);n=len(e);t=np.arange(n);e-=np.convolve(e,np.ones(15)/15,'same');P=np.arange(lo,hi,.005)
        v=np.array([abs((e*np.exp(-2j*np.pi*t/q)).sum()) for q in P]);q=P[v.argmax()];ph=np.angle((e*np.exp(-2j*np.pi*t/q)).sum());out.append((round(q,3),round(float(-ph/(2*np.pi)*q%q),2),int(v.max()),int(np.median(v))))
    return out
if __name__=='__main__':
    for n,a in(('dirs',S1),('states',S2)):
        for b in boxes(mask(a)):x0,y0,x1,y1=b;print(n,b,x1-x0,y1-y0,pitch(a[y0:y1,x0:x1]))
    print('splash',S3.shape,pitch(S3),pitch(S3[140:760,90:1560]))
