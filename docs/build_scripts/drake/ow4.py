from ow3 import *
a=np.array(Image.open('/mnt/user-data/uploads/b9f6b705-image.png').convert('RGB')).astype(int);print(a.shape)
g=(a[...,1]>a[...,0]+12)&(a[...,1]>a[...,2]+12)&(a[...,1]>130)
l,n=label(~g,np.ones((3,3)));c=np.bincount(l.ravel())
B=[]
for j in range(1,n+1):
    if c[j]>4000:ys,xs=np.where(l==j);B.append((ys.min(),ys.max()+1,xs.min(),xs.max()+1,j))
B.sort(key=lambda b:(b[1]//200,b[2]));print(len(B),B)
P0=np.array([(24,14,24),(66,54,66),(56,44,56),(236,34,36),(190,24,36),(248,146,10),(255,255,255),(244,120,124)])
k=((a[:,:,None]-P0)**2).sum(3).argmin(2)
def fr(r,q,W_,ti=.42):
    y0,y1,x0,x1,j=B[r*6+q];p=(W_[0]);h=int(round((y1-y0)/p));w=int(round((x1-x0)/p));bg=~np.isin(l,[j]);
    return cells(k,bg,(x0,y0,x1,y1),w,h,ti)[0]
if __name__=='__main__':
    R=[]
    for ti in(.45,.6):
        for r,p in enumerate((8.2,8.2,7.9)):R.append([fr(r,q,(p,),ti) for q in range(6)])
    P=np.array([(150,190,140)]+[CAN[0][n] for n in names],np.uint8);W=Image.new('RGB',(6*34*7,6*33*7),(150,190,140))
    for y,rr in enumerate(R):
        for x,o in enumerate(rr):q=Image.fromarray(P[o]);W.paste(q.resize((q.width*7,q.height*7),0),(x*34*7,(y*33+32-o.shape[0])*7))
    W.save('/tmp/fr/o3.png')
