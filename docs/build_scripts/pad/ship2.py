from cuts import *
def polym(shape,p,k=4):
    i=Image.new('L',(shape[1],shape[0]));ImageDraw.Draw(i).polygon([(x/k,y/k) for x,y in p],fill=255);return np.array(i)>0
def cut(a,poly,thr,cx):
    m0=polym(a.shape,poly);dark=a.max(2)<thr;free=~dark|~m0;l,n=nd.label(free);bg=np.isin(l,np.unique(l[~m0]));m=m0&~bg
    m=nd.binary_opening(m,np.ones((2,2)))|(m&nd.binary_dilation(nd.binary_opening(m,np.ones((2,2)))));l,n=nd.label(m);k=np.bincount(l.ravel());k[0]=0;m=l==k.argmax()
    return nd.binary_fill_holes(m)
def sym(a,m,c2):                                   # take the cleaner left half, mirror it; c2 = left+right column index
    h,w=m.shape;o=a.copy();q=m.copy()
    for x in range(w):
        r=c2-x
        if x>c2/2 and 0<=r<w:o[:,x]=a[:,r];q[:,x]=m[:,r]
        elif x>c2/2:q[:,x]=0
    return o,q
A=res(P1,62,38,206,158)
def half(a,p,off,c2):
    m=polym(a.shape,[(x-off,y) for x,y in p]);dark=a.max(2)<66
    for _ in range(2):
        e=m&~nd.binary_erosion(np.pad(m,1,mode='edge'))[1:-1,1:-1];m=m&~(e&~dark&(np.arange(a.shape[1])<c2/2-3)&(np.arange(a.shape[0])[:,None]<112))
    return sym(a,m,c2)
def axis(a,lo,hi):return min((np.mean([np.abs(a[20:85,x]-a[20:85,c-x]).mean() for x in range(c//2-45,c//2-4)]),c) for c in range(lo,hi))[1]
pA=[(285,46),(248,46),(247,18),(221,18),(219,60),(212,70),(211,80),(203,75),(142,73),(125,92),(123,166),(19,238),(15,250),(17,289),(112,289),(150,307),(171,319),(178,352),(190,361),(206,365),(250,412),(250,454),(290,454)]
pH=[(878,46),(836,46),(835,15),(805,15),(804,58),(797,66),(790,72),(726,67),(707,88),(706,157),(605,236),(603,276),(694,276),(757,309),(760,330),(776,341),(797,346),(850,418),(882,418)]
H=res(P2,58,32,192,140,134/123)
cA,cH=axis(A,132,152),axis(H,138,158);print('axes',cA,cH)
A2,mA=half(A,pA,0,cA);H2,mH=half(H,pH,582,cH)
if __name__=='__main__':show([rgba(A2,mA),rgba(H2,mH)],'/tmp/fr/cut.png',5)
