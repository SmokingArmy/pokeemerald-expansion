from PIL import Image,ImageEnhance,ImageFilter
import numpy as np,sys
sys.path.insert(0,'/home/claude/w/hero2')
def lab(c):
    c=np.asarray(c,float)/255;c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92)
    x=c@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/np.array([.9505,1,1.089])
    f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116);return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
NP=10
def load(dim=1.0):
    a=Image.open('/mnt/user-data/uploads/005eb183-image.jpg').convert('RGB').crop((22,24,1240,824))   # inside the picture's own frame
    a=a.resize((240,160),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.6,60,2));return np.clip(np.array(a).astype(float)*dim,0,255)
def quant(im):
    from scipy.cluster.vq import kmeans2
    L=lab(im);T=L.reshape(20,8,30,8,3).transpose(0,2,1,3,4).reshape(600,64,3);R=im.reshape(20,8,30,8,3).transpose(0,2,1,3,4).reshape(600,64,3)
    f=np.concatenate([T.mean(1),T.std(1)*.7],1);np.random.seed(3);_,a=kmeans2(f,NP,minit='++',seed=3,iter=50)
    P=[None]*NP
    for it in range(14):
        for k in range(NP):
            px=T[a==k].reshape(-1,3);rp=R[a==k].reshape(-1,3)
            if len(px)<64:
                w=np.argsort(-err.min(1))[:20];px=T[w].reshape(-1,3);rp=R[w].reshape(-1,3)
            c,l=kmeans2(px,15,minit='++',seed=it,iter=12);q=np.array([rp[l==i].mean(0) if (l==i).any() else rp[0] for i in range(15)]);P[k]=np.clip(np.round(q/8)*8,0,248)
        err=np.stack([((T[:,:,None]-lab(P[k])[None,None])**2).sum(-1).min(-1).sum(-1) for k in range(NP)],1);a=err.argmin(1)
    idx=np.stack([((T[i][:,None]-lab(P[a[i]])[None])**2).sum(-1).argmin(-1) for i in range(600)])
    print('mean dE',np.sqrt(err.min(1).sum()/38400));return P,a,idx
def render(P,a,idx):
    o=np.stack([P[a[i]][idx[i]] for i in range(600)]).reshape(20,30,8,8,3).transpose(0,2,1,3,4).reshape(160,240,3);return np.uint8(o)
if __name__=='__main__':
    im=load();r=quant(im);o=render(*r);Image.fromarray(o).resize((1200,800),0).save('/tmp/fr/bg.png')
