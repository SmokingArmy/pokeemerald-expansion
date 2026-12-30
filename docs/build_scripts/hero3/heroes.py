from conv import *
from scipy import ndimage as nd
P=4.65
def headshift(a,b):
    """integer source offset of the head in box b relative to box a"""
    A=SRC[a[1]:a[1]+130,a[0]+20:a[0]+165].sum(2);best=None
    for dy in range(-4,5):
        for x in range(b[0]-10,b[2]-130):
            y=b[1]+dy;C=SRC[y:y+130,x:x+145]
            if C.shape[:2]!=(130,145):continue
            e=abs(C.sum(2)-A)[::3,::3].mean()
            if best is None or e<best[0]:best=(e,x-(a[0]+20),y-a[1])
    return best
HOOD={'b':31,'g':28}
def regions(g,who,hx):
    """hair keeps hair colours, cloth keeps cloth colours"""
    g=g.copy();n=g.copy()
    lb=np.isin(g,(T1,T2,T3))
    for y in range(g.shape[0]):
        for x in range(g.shape[1]):
            v=g[y,x];head=y<29 and hx-1<=x<=hx+37
            if head and (x>hx+4 or y<24):
                n[y,x]={C1:H1,C2:H2,C3:H3}.get(v,v)
            elif not head or y>=31:
                n[y,x]={H1:C1,H2:C2,H3:C3}.get(v,v)
    return n
def specks(g,keep):
    """single odd pixels on the jacket join their neighbours"""
    n=g.copy()
    for y in range(1,g.shape[0]-1):
        for x in range(1,g.shape[1]-1):
            v=g[y,x]
            if v in(W,R,T1,T2,T3) and y>31 and not keep(x,y):
                q=g[y-1:y+2,x-1:x+2]
                same=np.isin(q,(v,) if v in(W,R) else (T1,T2,T3)).sum()-1
                if same==0 or (v==W and same<2):
                    c=[t for t in q.ravel() if t in(C1,C2,C3)]
                    if c:n[y,x]=max(set(c),key=c.count)
    return n
def backs(BX,pal,who):
    k0=classify(BX[0],pal);r=[]
    for oy in np.arange(-P,0,P/10):
        for ox in np.arange(-P,0,P/10):r.append((sample(k0,P,ox+12,oy+12,44,66)[1],ox+12,oy+12))
    _,ox,oy=max(r);L=[]
    for i,bx in enumerate(BX):
        sx,sy=(0,0) if i==0 else headshift(BX[0],bx)[1:]
        k=classify(bx,pal)
        # head offset inside this box, split into whole game pixels + phase
        rx=sx-(bx[0]-BX[0][0]);ry=sy-(bx[1]-BX[0][1])
        nx=int(np.floor((rx+ox)/P));ny=int(np.floor((ry+oy)/P))
        n0=int(np.floor(ox/P));m0=int(np.floor(oy/P))
        g,pu=sample(k,P,rx+ox-(nx+1)*P,ry+oy-(ny+1)*P if ny>=0 else ry+oy,66,68)
        L.append((g,nx+1-0,ny));print(i,(sx,sy),(rx,ry),nx,ny,round(pu,3),g.shape,np.argwhere(g>0).min(0),np.argwhere(g>0).max(0))
    return L
if __name__=='__main__':
    o=[]
    for BX,p,w in((B,BOY,'b'),(G,GIRL,'g')):
        for g,nx,ny in backs(BX,p,w):o.append((g,p))
    for bx,p in((FB,BOY),(FG,GIRL)):
        k=classify(bx,p);q=(bx[3]-bx[1])/63.6;b=best(k,[q]);o.append((sample(k,*b[1:4],b[4],b[5])[0],p));print(b)
    show(o,'/tmp/fr/cv.png',7,4)
