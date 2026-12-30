from nat import *
def palette(px,n=15):
    np.random.seed(2);L=px*np.array([1.4,2,1.4])**.5;c,l=kmeans2(L[np.random.permutation(len(L))[:12000]],n,minit='++',seed=3,iter=40);c=c/np.array([1.4,2,1.4])**.5
    return np.round(c/8).clip(0,31)*8
def seg(k):
    x0,y0,x1,y1=BOX[k];q=im[y0:y1,x0:x1];m=fg(q);l,n=nd.label(nd.binary_dilation(m,iterations=11));s=np.bincount(l.ravel());s[0]=0;m&=l==s.argmax()
    if k[1]=='c':m|=fg(q)&(np.arange(q.shape[1])[None]>6)&(np.arange(q.shape[0])[:,None]>6)
    # closed holes that are background stay open; light pixels fenced in by outline belong to the body
    yy,xx=np.nonzero(m);return q[yy.min():yy.max()+1,xx.min():xx.max()+1],m[yy.min():yy.max()+1,xx.min():xx.max()+1]
def sample(q,m,p,pal):
    h,w=m.shape;H,W=int(np.ceil(h/p)),int(np.ceil(w/p));d=((q[:,:,None]-pal[None,None])**2*np.array([1.4,2,1.4])).sum(-1).argmin(-1);lum=pal@np.array([.3,.59,.11]);dark=np.argsort(lum)[:2];best=None
    for ox in np.arange(0,p,.7):
        for oy in np.arange(0,p,.7):
            X=np.arange(W+2)*p-ox;Y=np.arange(H+2)*p-oy;xi,yi=np.clip(np.floor((np.arange(w)+ox)/p).astype(int),0,W+1),np.clip(np.floor((np.arange(h)+oy)/p).astype(int),0,H+1)
            cell=(yi[:,None]*(W+2)+xi[None]);K=len(pal)+1;v=np.where(m,d+1,0);cnt=np.bincount((cell*K+v).ravel(),minlength=(H+2)*(W+2)*K).reshape(H+2,W+2,K);sc=(cnt.max(2)).sum()
            if best is None or sc>best[0]:best=(sc,cnt)
    c=best[1].astype(float);t=c.sum(2,keepdims=True)+1e-6;f=c/t;op=np.where(c.sum(2)>0,1-f[...,0],0);o=np.where(op>.5,f[...,1:].argmax(2)+1,0)
    for k in dark:o=np.where((op>.5)&(f[...,k+1]>.40),k+1,o)
    o[(op>.5)&(o==0)]=dark[0]+1
    lb,k=nd.label(o>0,np.ones((3,3)));z=np.bincount(lb.ravel());o[z[lb]<3]=0
    for y in range(1,o.shape[0]-1):
        for x in range(1,o.shape[1]-1):
            if o[y,x]==0 and (o[y-1:y+2,x-1:x+2]>0).sum()==8:o[y,x]=np.bincount(np.r_[o[y-1,x],o[y+1,x],o[y,x-1],o[y,x+1]]).argmax()
    ys,xs=np.nonzero(o);return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
if __name__=='__main__':
    R={}
    for n in N:
        S=[seg((n,v)) for v in 'nc'];p=max([4.65]+[max(s[1].shape[0]/62.5,s[1].shape[1]/62.5) for s in S])
        for v,(q,m) in zip('nc',S):pal=palette(q[nd.binary_erosion(m)]);o=sample(q,m,p,pal);R[n,v]=(o,pal);print(n,v,o.shape,round(p,2))
    pickle.dump(R,open('r.pkl','wb'))
    W=Image.new('RGB',(12*66*2+10,2*70*4),(160,203,140));Z=4
    W=Image.new('RGB',(6*66*Z,2*66*Z),(160,203,140))
    for i,((n,v),(o,pal)) in enumerate(R.items()):
        a=np.zeros(o.shape+(4,),np.uint8);a[o>0,:3]=pal[o[o>0]-1];a[o>0,3]=255;I=Image.fromarray(a).resize((o.shape[1]*Z,o.shape[0]*Z),0);W.paste(I,((i%6)*66*Z+(66*Z-I.width)//2,(i//6)*66*Z+66*Z-4-I.height),I)
    W.save('/tmp/fr/cf.png')
