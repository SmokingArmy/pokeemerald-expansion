import numpy as np,pickle
from PIL import Image
i=Image.open('/home/claude/repo/docs/build_scripts/outfits/brendan_base.png');N=np.array(i);P=np.array(i.getpalette()[:48]).reshape(16,3)
U='/mnt/user-data/uploads/'
def fit(img,cx,y0):
    ys,xs=np.nonzero((N>0)&(np.arange(64)[:,None]>16));best=None
    k=slice(None,None,7);C=P[N[ys,xs]]
    def e(s,ox,oy,st=1):
        X=(ox+(xs[::st]+.5)*s).astype(int);Y=(oy+(ys[::st]+.5)*s).astype(int)
        if X.min()<0 or Y.max()>=img.shape[0] or X.max()>=img.shape[1] or Y.min()<0:return 1e9
        return np.abs(img[Y,X].astype(int)-C[::st]).sum(1).clip(0,200).mean()
    for s in np.arange(11.8,13.5,.1):
        for ox in np.arange(cx-32*s-60,cx-32*s+60,4):
            for oy in np.arange(y0-64*s-60,y0-64*s+60,4):
                q=e(s,ox,oy,9)
                if best is None or q<best[0]:best=(q,s,ox,oy)
    q,s,ox,oy=best;q=e(s,ox,oy)
    for _ in range(4):
        for ds in(-.05,-.02,0,.02,.05):
            for dx in(-2,-1,0,1,2):
                for dy in(-2,-1,0,1,2):
                    r=e(s+ds,ox+dx,oy+dy)
                    if r<q:q,b=r,(s+ds,ox+dx,oy+dy)
        try:s,ox,oy=b
        except NameError:pass
    return q,s,ox,oy
def samp(img,s,ox,oy,y0=-12):
    o=np.zeros((64-y0,64),int)
    for y in range(y0,64):
        for x in range(64):
            X,Y=ox+(x+.5)*s,oy+(y+.5)*s
            if not(4<=X<img.shape[1]-4 and 4<=Y<img.shape[0]-4):continue
            c=np.median(img[int(Y-3):int(Y+4),int(X-3):int(X+4)].reshape(-1,3),0)
            if c[1]>c[0]+22 and c[1]>c[2]+22 and c[1]>100:continue
            o[y-y0,x]=((P[1:]-c)**2).sum(1).argmin()+1
    return o
if __name__=='__main__':
    R=[]
    for f,w,yb in(('113a1a0b-image.png',480,768),('9faa05da-image.png',512,957)):
        img=np.array(Image.open(U+f).convert('RGB'))
        for k in range(3):
            c={480:240+480*k,512:[300,790,1305][k]}[w];b=fit(img,c,yb);R.append(samp(img,*b[1:]));print(f[:4],k,[round(float(v),2) for v in b],'top row',np.nonzero(R[-1].any(1))[0][0]-12,flush=True)
    pickle.dump(R,open('hair.pkl','wb'))
    p=P.copy();p[0]=(110,165,105);z=5;W=np.concatenate([p[r[:40]] for r in R[:3]],1),np.concatenate([p[r[:40]] for r in R[3:]],1)
    W=np.concatenate(W).astype(np.uint8);Image.fromarray(W).resize((W.shape[1]*8,W.shape[0]*8),0).save('/tmp/fr/d.png')
