from conv import *
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
PHASE=None;FORCE=None
FBx={'b':FB,'g':FG};CUT={'b':139,'g':573}     # source row where the head piece ends
def cells(w,p,mode):
    x0,y0,x1,y1=FBx[w];W_=64;cx=(x0+x1)/2
    up=int(np.ceil((CUT[w]-y0)/p))+1;dn=int(np.ceil((y1-CUT[w])/p))+1
    best=None
    global PHASE
    for ox in ([FORCE] if FORCE is not None else np.arange(0,p,p/8)):
        X=cx-32*p+ox;Y=CUT[w]-up*p;H=up+dn;S=6
        # supersample each cell on a 6x6 grid
        yy=(Y+(np.arange(H*S)+.5)*p/S);xx=(X+(np.arange(W_*S)+.5)*p/S)
        q=SRC[np.clip(yy.round().astype(int),0,886)][:,np.clip(xx.round().astype(int),0,1773)]
        q=q.reshape(H,S,W_,S,3).transpose(0,2,1,3,4).reshape(H,W_,S*S,3)
        v=q.std(2).sum(-1).mean()
        if best is None or v<best[0]:best=(v,q,up);PHASE=ox if FORCE is None else PHASE
    return best[1],best[2]
def reduce(q):
    """one source colour per game pixel: the sample closest to all the others, leaning to the middle of the cell"""
    H,W_,n,_=q.shape;S=int(n**.5);L=lab(q);c=(np.arange(S)-(S-1)/2);wt=np.exp(-(c[:,None]**2+c[None]**2)/8).ravel()
    out=np.zeros((H,W_,3))
    for y in range(H):
        for x in range(W_):
            a=L[y,x];d=np.sqrt(((a[:,None]-a[None])**2).sum(-1));s=(np.minimum(d,28)*wt[None]).sum(1);s-=0.0
            # thin dark lines survive
            out[y,x]=q[y,x,s.argmin()]
    return out
def tall(w,p):
    q,up=cells(w,p,0);im=reduce(q);bg=abs(im-np.array([120,169,200])).sum(2)<58
    l,n=nd.label(~bg);sz=nd.sum(~bg,l,range(1,n+1));fg=l==(1+int(np.argmax(sz)))
    ll,nn=nd.label(~fg)                 # holes stay cut out only if they are really background
    return im,fg,up
def quant(im,m,seed,k=15):
    px=im[m];L=lab(px)
    rng=np.random.default_rng(1);best=None
    for t in range(12):
        c,lb=kmeans2(L,k,minit='++',seed=t,iter=40);e=((L-c[lb])**2).sum(1)
        e=np.minimum(e,900).sum()+ (len(set(lb))<k)*1e9
        if best is None or e<best[0]:best=(e,c,lb)
    _,c,lb=best;pal=np.array([np.median(px[lb==i],0) for i in range(k)]);pal=np.clip(np.round(pal/8)*8,0,248).astype(int)
    d=((L[:,None]-lab(pal)[None])**2).sum(-1).argmin(1)
    o=np.argsort(pal.sum(1));r=np.argsort(o);g=np.zeros(m.shape,int);g[m]=r[d]+1
    return g,pal[o]
def make(w,p):
    im,fg,up=tall(w,p);h=fg.copy();h[up:]=0;b=fg.copy();b[:up]=0
    gh,ph=quant(im,h,0);gb,pb=quant(im,b,0);return gh,ph,gb,pb,up
def rgb(gh,ph,gb,pb,bg=(120,168,200)):
    o=np.zeros(gh.shape+(3,),np.uint8);o[:]=bg;o[gh>0]=ph[gh[gh>0]-1];o[gb>0]=pb[gb[gb>0]-1];return o
if __name__=='__main__':
    W_=Image.new('RGB',(1800,800),(120,168,200));x=0
    for w in 'bg':
        b=FBx[w];W_.paste(Image.fromarray(np.uint8(SRC)).crop((b[0]-8,b[1]-4,b[2]+8,b[3]+4)).resize(((b[2]-b[0]+16)*18//10,(b[3]-b[1]+8)*18//10)),(x,0));x+=390
        r=make(w,3.75);a=rgb(*r[:4]);print(w,r[4],np.argwhere((r[0]+r[2])>0).min(0),np.argwhere((r[0]+r[2])>0).max(0),r[1].tolist());W_.paste(Image.fromarray(a).resize((64*7,a.shape[0]*7),0),(x,0));x+=470
    W_.save('/tmp/fr/ta.png')
