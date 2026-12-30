from scene import *
def cutp(box,pts,mirror=None,thr=70,peel=1,s=1.):return poly_obj(P6,box,[(x-box[0]*4,y-box[1]*4) for x,y in pts],mirror=mirror,thr=thr,peel=peel)
def green_key(box,extra=(),keep=None):
    """small plants: drop the lawn, which is the light yellow-green"""
    a=res(P6,*box);r,g,b=a[...,0],a[...,1],a[...,2];lawn=(g>150)&(r>75)&(b<115)&(g-b>60);m=~lawn;m=nd.binary_opening(m,np.ones((2,2)));l,n=nd.label(m,np.ones((3,3)));k=np.bincount(l.ravel());k[0]=0
    return a,np.isin(l,np.nonzero(k>12)[0])&m
if __name__=='__main__':
    o=[]
    for box in((180,20,240,86),(0,66,40,118),(50,195,96,235),(130,0,174,42),(105,26,128,44),(12,118,34,139),(202,82,223,98),(218,94,240,116),(2,202,20,218),(40,195,54,212),(44,181,62,196),(146,196,166,213),(205,108,238,172),(0,142,36,197),(10,38,60,66),(104,192,142,240)):
        a=res(P6,*box);o.append(rgba(a,np.ones(a.shape[:2],bool)))
        a,m=green_key(box);o.append(rgba(a,m))
    show(o,'/tmp/fr/vc.png',4,1500)
    q=res(P6,140,42,156,50).astype(int);print('\n'.join(' '.join('%02x%02x%02x'%tuple(v) for v in r) for r in q))
