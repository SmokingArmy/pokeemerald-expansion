import sys;sys.path.insert(0,'/home/claude/w/hero2')
from conv import lab
from PIL import Image
import numpy as np
from scipy.cluster.vq import kmeans2
D="/mnt/user-data/uploads/Users/Al3ct/OneDrive/Desktop/Poke Tile Images/"
A=[np.array(Image.open(D+f).convert('RGB')).astype(float) for f in('male_approved_sheet.png','female_approved_sheet.png')]
def cell(a,x0,y0,p,n=64,S=5):
    xs=x0+(np.arange(n*S)+.5)*p/S;ys=y0+(np.arange(n*S)+.5)*p/S
    q=a[np.clip(ys.astype(int),0,a.shape[0]-1)][:,np.clip(xs.astype(int),0,a.shape[1]-1)].reshape(n,S,n,S,3).transpose(0,2,1,3,4).reshape(n,n,S*S,3)
    c=np.arange(S)-(S-1)/2;w=np.exp(-(c[:,None]**2+c[None]**2)/5).ravel();L=lab(q);o=np.zeros((n,n,3))
    for y in range(n):
        d=np.sqrt(((L[y][:,:,None]-L[y][:,None])**2).sum(-1));o[y]=q[y][np.arange(n),(np.minimum(d,30)*w).sum(-1).argmin(1)]
    return o
def q15(im,force=()):
    px=im.reshape(-1,3);L=lab(px);best=None
    for s in range(10):
        c,k=kmeans2(L[L[:,0]>3],15-len(force)-1,minit='++',seed=s,iter=40);d=((L[L[:,0]>3]-c[k])**2).sum(1);e=np.minimum(d,600).sum()
        if len(set(k))==14-len(force) and (best is None or e<best[0]):best=(e,k)
    P=np.array([(8,8,16)]+[np.median(px[L[:,0]>3][best[1]==i],0) for i in range(14-len(force))]+list(force));P=np.clip(np.round(P/8)*8,0,248).astype(int)
    return ((L[:,None]-lab(P)[None])**2).sum(-1).argmin(1).reshape(im.shape[:2]),P
if __name__=='__main__':
    W=Image.new('RGB',(1300,1290),(8,24,40))
    for i,(x0,y0,p) in enumerate(((640,14,2.5),(600,8,2.6))):
        im=cell(A[i],x0,y0,p);g,P=q15(im);np.savez('b%d.npz'%i,g=g,P=P)
        W.paste(Image.fromarray(np.uint8(P[g])).resize((640,640),0),(i*655,0))
        s=Image.fromarray(np.uint8(A[i])).crop((x0,y0,int(x0+64*p),int(y0+64*p))).resize((640,640),Image.LANCZOS);W.paste(s,(i*655,650))
    W.save('/tmp/fr/mm.png')
