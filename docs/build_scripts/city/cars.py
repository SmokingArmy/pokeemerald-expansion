import numpy as np,pickle
from PIL import Image
from scipy import ndimage as nd
A=np.array(Image.open('/mnt/user-data/uploads/a624fdb4-image.png').convert('RGB')).astype(float);bg=np.median(A.reshape(-1,3),0)
isbg=lambda p:(p[...,1]>p[...,0]+18)&(p[...,1]>p[...,2]+18)&(p[...,1]>120)&(np.abs(p-bg).sum(-1)<110)
def lines(e,lo=4,hi=7,p=5.5):                           # drawn pixels are 4-7 wide here: put the cuts where the colour changes
    n=len(e)+1;S=np.full(n+1,-1e18);B=np.zeros(n+1,int);S[0]=0;e=np.r_[0,e,0,0]/e.max()
    for i in range(1,n+1):
        for w in range(lo,hi+1):
            if i-w>=0:
                v=S[i-w]+min(e[i],.5)-.035*(w-p)**2+(.0)
                if v>S[i]:S[i]=v;B[i]=i-w
    i=max(range(n-3,n+1),key=lambda i:S[i]);c=[i]
    while i>0:i=B[i];c.append(i)
    return c[::-1]
def cut(x0,y0,x1,y1):
    c=A[y0:y1,x0:x1];k=~isbg(c);l,n=nd.label(nd.binary_dilation(k,iterations=2));q=np.bincount((l*k).ravel());q[0]=0;k&=l==q.argmax()
    ys,xs=np.nonzero(k);y2,x2=ys.min(),xs.min();c=c[y2:ys.max()+1,x2:xs.max()+1];k=k[y2:ys.max()+1,x2:xs.max()+1];c=np.where(k[...,None],c,bg)
    ex=np.abs(np.diff(c,axis=1)).sum(2);ey=np.abs(np.diff(c,axis=0)).sum(2);X=lines(np.where(ex>45,ex,0).sum(0));Y=lines(np.where(ey>45,ey,0).sum(1))
    o=np.zeros((len(Y)-1,len(X)-1,4),np.uint8)
    for j in range(len(Y)-1):
        for i in range(len(X)-1):
            a,b=Y[j],Y[j+1];u,v=X[i],X[i+1];s=(slice(a+1,b-1),slice(u+1,v-1));m=k[s].mean()>.5
            if m:o[j,i,:3]=np.median(c[s][k[s]],0);o[j,i,3]=255
    return o
R=dict(green=(80,265),black=(365,520),taxi=(620,795),van=(878,1075),hover=(1175,1308));CX=dict(front=(65,225),left=(280,535),back=(890,1055))
if __name__=='__main__':
    D={(n,v):cut(x0,y0,x1,y1) for n,(y0,y1) in R.items() for v,(x0,x1) in CX.items()};pickle.dump(D,open('cars.pkl','wb'));print({k:v.shape for k,v in D.items()})
    S=Image.new('RGB',(1600,1150),(70,60,90));y=0
    for n in R:
        x=0
        for v in CX:o=D[n,v];i=Image.fromarray(o).resize((o.shape[1]*7,o.shape[0]*7),0);S.paste(i,(x,y),i);x+=i.width+30
        y+=228
    S.save('/tmp/fr/cars.png')
