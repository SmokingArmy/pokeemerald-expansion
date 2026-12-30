"""Find the real pixel grid in the owner's sheet (cells of about 6 px, slightly uneven) and read one colour per cell"""
from PIL import Image
import numpy as np,pickle
U=np.array(Image.open('/mnt/user-data/uploads/1d69defc-image.png').convert('RGB')).astype(float);BG=np.median(U[:20,:80].reshape(-1,3),0)
B=[(95,10,311,389),(454,36,700,385),(799,39,1084,385),(1174,39,1489,385),(1604,41,1944,388),(86,400,314,789),(428,423,702,782),(793,423,1074,782),(1162,423,1493,782),(1591,425,1936,786)]
def lines(e,lo,hi,step=(4,5,6,7,8),pref=6.0,lam=.35):
    e=e/np.percentile(e,90);n=len(e);best=np.full(n,-1e9);prev=np.full(n,-1);best[lo-3:lo+4]=e[lo-3:lo+4]
    for x in range(lo+1,n):
        for s in step:
            if x-s>=0 and best[x-s]>-1e8:
                v=best[x-s]+e[x]-lam*abs(s-pref)-.45
                if v>best[x]:best[x]=v;prev[x]=x-s
    x=max(range(hi-3,min(n,hi+5)),key=lambda i:best[i]);L=[x]
    while prev[x]>=0:x=prev[x];L.append(x)
    return L[::-1]
def read(box,pad=12):
    x0,y0,x1,y1=box;yb=min(U.shape[0],y1+pad);c=U[max(0,y0-pad):yb,x0-pad:x1+pad];oy=y0-max(0,y0-pad)
    gx=np.abs(np.diff(c,axis=1)).sum(2);gy=np.abs(np.diff(c,axis=0)).sum(2)
    ex=np.r_[0,np.minimum(gx,200).sum(0)];ey=np.r_[0,np.minimum(gy,200).sum(1)]
    X=lines(ex,pad,pad+x1-x0);Y=lines(ey,oy,oy+y1-y0)
    o=np.zeros((len(Y)-1,len(X)-1,3));q=np.zeros(o.shape[:2])
    for j in range(len(Y)-1):
        for i in range(len(X)-1):
            z=c[Y[j]:Y[j+1],X[i]:X[i+1]].reshape(-1,3)
            # the most common colour in the cell, not the average
            d=((z[:,None]-z[None])**2).sum(2);k=(d<900).sum(1).argmax();m=d[k]<900;o[j,i]=z[m].mean(0);q[j,i]=m.mean()
    return o,q.mean()
if __name__=='__main__':
    O=[]
    for b in B:o,q=read(b);print(o.shape[:2],round(q,3));O.append(o)
    pickle.dump(O,open('raw.pkl','wb'));s=6;W=Image.new('RGB',(5*66*s,2*68*s),tuple(int(v) for v in BG))
    for i,o in enumerate(O):im=Image.fromarray(o.astype(np.uint8)).resize((o.shape[1]*s,o.shape[0]*s),0);W.paste(im,(i%5*66*s+6,(i//5+1)*68*s-6-im.height))
    W.save('/tmp/fr/g7.png')
