from tall2 import *
import tall as TL
def build(w,p=3.75):
    q,up=cells(w,p,0);ph=cells.__globals__['PHASE'];keep=TL.SRC
    TL.SRC=np.repeat(BGM[...,None],3,2).astype(float);TL.FORCE=ph;m,_=cells(w,p,0);TL.FORCE=None;TL.SRC=keep;m=m[...,0]>.5
    H,W_,n,_=q.shape;c=np.arange(6)-2.5;wt=np.exp(-(c[:,None]**2+c[None]**2)/7).ravel()
    L=lab(q);cov=((~m)*wt).sum(-1)/wt.sum();hp,bp=pals(w);g=np.zeros((H,W_),int)
    for y in range(H):
        P=lab(np.array(hp if y<up else bp))
        for x in range(W_):
            if cov[y,x]<.5:continue
            k=~m[y,x];a=L[y,x][k];ww=wt[k]
            # bright piping is thin: if the cell clearly holds some, let it win
            C=np.hypot(a[:,1],a[:,2]);acc=(C>26)&((a[:,2]<-8) if w=='b' else ((a[:,1]>24)&(a[:,2]<12)));f=(ww*acc).sum()/ww.sum()
            if y>=up and f>.30:a=a[acc];ww=ww[acc]
            d=np.sqrt(((a[:,None]-a[None])**2).sum(-1));s=(np.minimum(d,30)*ww[None]).sum(1);v=a[s.argmin()]
            g[y,x]=((P-v)**2).sum(1).argmin()+1
    return g,up
if __name__=='__main__':
    for w in 'bg':
        g,up=build(w);np.save(w+'u.npy',g)
        b=FBx[w];S=Image.fromarray(np.uint8(SRC)).crop((b[0]-6,b[1]-6,b[2]+6,b[1]+260 if w=='b' else b[1]+280));z=11
        old=np.load(w+'t.npy');W_=Image.new('RGB',(1800,900),(120,168,200));W_.paste(S.resize((S.width*3,S.height*3),0),(0,0))
        for i,a in enumerate((old,faces(tidy(g.copy()),w))):
            r=Image.fromarray(rgb2(a,up,w)[:75]).resize((640,750),0);W_.paste(r,(590+i*610,20))
        W_.save('/tmp/fr/c%s.png'%w)
