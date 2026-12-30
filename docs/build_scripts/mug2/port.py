import sys;sys.path.insert(0,'/home/claude/w/hero2')
from conv import lab
from PIL import Image
import numpy as np
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
F={'girl':'d5c98e2e','boy':'8f5d5b06'};N=['neutral','happy','surprised','angry','sad','determined']
def samp(a,x0,y0,p,S=5):
    xs=x0+(np.arange(64*S)+.5)*p/S;ys=y0+(np.arange(64*S)+.5)*p/S
    return a[np.clip(ys.astype(int),0,a.shape[0]-1)][:,np.clip(xs.astype(int),0,a.shape[1]-1)].reshape(64,S,64,S,-1).transpose(0,2,1,3,4).reshape(64,64,S*S,-1)
def med(q,bg):
    S=5;c=np.arange(S)-2;w=np.exp(-(c[:,None]**2+c[None]**2)/5).ravel();o=np.zeros((64,64,3));m=(bg*w).sum(-1)/w.sum()<.5;L=lab(q)
    for y,x in zip(*np.where(m)):
        k=~bg[y,x];A=L[y,x][k];o[y,x]=q[y,x][k][(np.minimum(np.sqrt(((A[:,None]-A[None])**2).sum(-1)),30)*w[k]).sum(1).argmin()]
    return o,m
def run(n,p=6.6):
    a=np.array(Image.open('/mnt/user-data/uploads/%s-image.png'%F[n]).convert('RGB')).astype(float);print(a.shape)
    r,g,b=a[...,0],a[...,1],a[...,2];G=(g>r+18)&(g>b+18)&(g>150)
    ys,xs=np.where(~G[:500,:512]);x0=(xs.min()+xs.max())/2-32*p;y0=ys.min()-p*.6
    I=[];M=None
    for i in range(6):
        q=samp(a,x0+512*(i%3),y0+512*(i//3),p);bg=samp(G[...,None],x0+512*(i%3),y0+512*(i//3),p)[...,0].astype(bool)
        o,m=med(q,bg);I.append(o)
        if i==0:M=m
    return np.array(I),M
def finish(n,I,M):
    base=I[0].copy();L0=lab(base);out=[base]
    # face window: only what the expression changes, the rest is copied from the neutral one
    y0,y1,x0,x1={'girl':(29,53,24,62),'boy':(30,54,22,56)}[n]
    for i in range(1,6):
        t=base.copy();t[y0:y1,x0:x1]=I[i][y0:y1,x0:x1];out.append(t)
    px=np.concatenate([o[M] for o in out]);L=lab(px);wt=1+3*(np.sqrt((L[:,1]**2+L[:,2]**2))>18)
    best=None
    u,cnt=np.unique((px//8).astype(int),axis=0,return_counts=True);UL=lab(u*8+4)
    for s in range(24):
        rng=np.random.default_rng(s);idx=[rng.choice(len(u),p=cnt**.6/(cnt**.6).sum())]
        for _ in range(14):
            d=((UL[:,None]-UL[idx][None])**2).sum(-1).min(1);pr=d*cnt**.55;idx.append(rng.choice(len(u),p=pr/pr.sum()))
        C=UL[idx]
        for _ in range(25):
            k=((UL[:,None]-C[None])**2).sum(-1).argmin(1);w=cnt**.7
            C=np.array([(UL[k==j]*w[k==j,None]).sum(0)/w[k==j].sum() if (k==j).any() else C[j] for j in range(15)])
        d=((UL[:,None]-C[None])**2).sum(-1);e=(d.min(1)*cnt**.7).sum()
        if best is None or e<best[0]:best=(e,d.argmin(1))
    k=best[1];P=np.array([np.average(u[k==j]*8+4,axis=0,weights=cnt[k==j]) for j in range(15)]);P=np.clip(np.round(P/8)*8,0,248).astype(int);P=P[np.argsort(P.sum(1))]
    PL=lab(P);g=[]
    for o in out:
        z=np.zeros((64,64),int);z[M]=((lab(o[M])[:,None]-PL[None])**2).sum(-1).argmin(1)+1;g.append(z)
    return g,P
if __name__=='__main__':
    W=Image.new('RGB',(6*330,660),(8,24,40));import pickle;R={}
    for r,n in enumerate(('boy','girl')):
        I,M=run(n);g,P=finish(n,I,M);R[n]=(g,P);print(n,P.tolist())
        for i,z in enumerate(g):W.paste(Image.fromarray(np.uint8(np.vstack([[(8,24,40)],P])[z])).resize((320,320),0),(i*330,r*330))
    pickle.dump(R,open('p.pkl','wb'));W.save('/tmp/fr/po.png')
