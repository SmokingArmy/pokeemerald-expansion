from PIL import Image,ImageDraw
import numpy as np
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
from conv import lab
SRC=np.array(Image.open('/mnt/user-data/uploads/79ca779a-image.png').convert('RGB')).astype(float)
d=abs(SRC-np.array([120,169,200]));bm=(d.sum(2)<75)|((d.max(2)<48)&(SRC[...,2]>SRC[...,0]+40)&(SRC[...,0]>70))
l,n=nd.label(bm);sz=nd.sum(bm,l,range(1,n+1));ok=np.zeros(n+1,bool);ok[1:]=sz>120;BG=ok[l]
def mug(cx,y0,p,skip=None):
    S=5;xs=cx-32*p+(np.arange(64*S)+.5)*p/S;ys=y0+(np.arange(64*S)+.5)*p/S
    ix=np.clip(xs.round().astype(int),0,1773);iy=np.clip(ys.round().astype(int),0,886)
    B=BG[iy][:,ix].copy()
    if skip:B|=(xs<skip[0])[None]&(ys>skip[1])[:,None]
    q=SRC[iy][:,ix].reshape(64,S,64,S,3).transpose(0,2,1,3,4).reshape(64,64,25,3);b=B.reshape(64,S,64,S).transpose(0,2,1,3).reshape(64,64,25)
    out=np.zeros((64,64,3));m=b.mean(2)<.5
    for y,x in zip(*np.where(m)):
        a=q[y,x][~b[y,x]];L=lab(a);out[y,x]=a[np.sqrt(((L[:,None]-L[None])**2).sum(-1)).sum(1).argmin()]
    px=out[m];L=lab(px);best=None
    for s in range(14):
        c,k=kmeans2(L,15,minit='++',seed=s,iter=40);e=np.minimum(((L-c[k])**2).sum(1),700).sum()
        if len(set(k))==15 and (best is None or e<best[0]):best=(e,k)
    k=best[1];P=np.clip(np.round(np.array([np.median(px[k==i],0) for i in range(15)])/8)*8,0,248)
    g=np.zeros((64,64),int);g[m]=((L[:,None]-lab(P)[None])**2).sum(-1).argmin(1)+1;return g,P.astype(int)
if __name__=='__main__':
    W=Image.new('RGB',(1300,640),(8,24,40))
    for i,a in enumerate(((217,38,2.45,(165,140)),(217,452,2.6,(140,570)))):
        g,P=mug(*a);np.savez('mug%d.npz'%i,g=g,P=P);o=np.array([(8,24,40)]+P.tolist(),np.uint8)[g];W.paste(Image.fromarray(o).resize((640,640),0),(i*655,0))
    W.save('/tmp/fr/mug.png')
