import sys;sys.path[:0]=['/home/claude/w/five','/home/claude/w/cubi']
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import label,distance_transform_edt as edt
import fin
from fin import ix,CAN,shade,line
con=np.array(Image.open('/tmp/fr/con.png')).astype(int)
CLS=[('ink',(30,14,24)),('b',(74,60,74)),('bl',(56,42,54)),('r',(246,30,40)),('rl',(200,24,40)),('o',(254,148,0)),('w',(255,255,255)),('t',(248,112,128))]
def classes(a):
    P=np.array([c for _,c in CLS]);d=((a[:,:,None]-P)**2).sum(3);k=d.argmin(2)
    bg=a.min(2)>225;l,n=label(bg);e=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0}
    c=np.bincount(l.ravel());big={i for i in range(1,n+1) if c[i]>700};
    return k,l,c
def cells(k,bg,box,w,h,ti=.36):
    """k: class per source pixel, bg: outside mask -> index grid"""
    x0,y0,x1,y1=box;Y=np.linspace(y0,y1,h+1);X=np.linspace(x0,x1,w+1);o=np.zeros((h,w),int);names=[n for n,_ in CLS];F=np.zeros((h,w,len(CLS)))
    for j in range(h):
        for i in range(w):
            s=np.s_[int(Y[j]):int(Y[j+1]),int(X[i]):int(X[i+1])];q=k[s];b=bg[s]
            if b.mean()>.5:continue
            v=np.bincount(q[~b],minlength=len(CLS))/q.size;F[j,i]=v
            m=v.copy();m[0]=0;o[j,i]=ix(0,'ink') if v[0]>=ti or m.max()<.08 else ix(0,names[int(m.argmax())])
    return o,F
