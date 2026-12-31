from cut import *
SM=(9,10,11,12)
def clean(a,body=2,holes=0):
    a=a.copy();h,w=a.shape
    p=np.pad(a,1);nb=lambda f:sum(np.roll(np.roll(f,i,0),j,1) for i in(-1,0,1) for j in(-1,0,1) if i or j)[1:-1,1:-1]
    v=nb(np.isin(p,SM).astype(int));a[(a==4)&(v<2)]=body                      # violet spots in the fur
    t=a[-3:];t[np.isin(t,(5,4,12))&(nb((p==1).astype(int))[-3:]<3)]=0          # floor shadow
    # paint: single odd pixels take the colour around them, holes and loose crumbs go
    for _ in range(2):
        p=np.pad(a,1);n=nb((p>0).astype(int));a[(a>0)&(n<2)]=0;p=np.pad(a,1);n=nb((p>0).astype(int));a[(a==0)&(n>=7+holes)]=1
    l,k=nd.label(a>0,np.ones((3,3)));s=nd.sum(a>0,l,range(1,k+1));a[l!=int(np.argmax(s))+1]=0
    q=np.argwhere(a>0);return a[q.min(0)[0]:q.max(0)[0]+1,q.min(0)[1]:q.max(0)[1]+1]
def one(j,i,like=None):
    a=reduce(cell(j,i),*( (4.6,None) if like is None else like.shape[::-1]));return clean(a)
def join(b,l,cut,win=4):                        # idle body, other legs
    h=max(b.shape[0],l.shape[0]);W=b.shape[1]+8;B=np.zeros((h+2,W),int);B[h+2-b.shape[0]:,4:4+b.shape[1]]=b;c=h+2-b.shape[0]+cut;best=None
    for dx in range(-4,9):
        for dy in(0,1):
            L=np.zeros_like(B);w=min(l.shape[1],W-max(dx,0));
            if dx<0:continue
            y=h+2-l.shape[0]-dy
            if y<0:continue
            L[y:y+l.shape[0],dx:dx+w]=l[:,:w];d=((L[c-win:c+2]>0)!=(B[c-win:c+2]>0)).sum()*3+(L[c-win:c+2]!=B[c-win:c+2]).sum()
            if best is None or d<best[0]:best=(d,L)
    o=B.copy();o[c:]=best[1][c:];return o
if __name__=='__main__':
    G=[[one(j,i) for i in range(8)] for j in range(3)]
    for j in(1,2):
        for i in(1,3,5):G[j][i]=one(j,i,G[j][i-1])
    show(G,6,'/tmp/his.png')
