"""The user's cleaned-up heroes (30 Dec) at game size, in the 16 colours the Outfit Box can change"""
from PIL import Image
import numpy as np
U=np.array(Image.open('/mnt/user-data/uploads/0bf736d9-image.png').convert('RGB')).astype(float)
# 1 outline, 2-4 hair, 5 red, 6-8 jacket, 9-11 trim, 12-14 skin, 15 white
P5=lambda *a:[tuple(v*8 for v in c) for c in a]
BOY=P5((15,21,25),(2,1,2),(5,4,5),(9,8,9),(14,12,14),(28,6,6),(5,5,7),(8,8,10),(12,12,14),(3,11,14),(4,20,25),(6,27,31),(19,11,8),(26,17,11),(30,22,15),(30,30,31))
GIRL=list(BOY);GIRL[9:12]=P5((15,3,10),(26,6,17),(31,12,22))
def lab(c):
    c=np.asarray(c,float)/255;c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92);x=c@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/np.array([.9505,1,1.089]);f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116);return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
BG=np.array([152,195,139.])
B=[(95,10,311,389),(454,36,700,385),(799,39,1084,385),(1174,39,1489,385),(1604,41,1944,388)];G=[(86,400,314,789),(428,423,702,782),(793,423,1074,782),(1162,423,1493,782),(1591,425,1936,786)]
NECK=[153,214,216,216,213,560,613,613,613,612]
def classes(k,box,pal,pad=18):
    x0,y0,x1,y1=box;c=U[y0-pad if y0>=pad else 0:y1+pad,x0-pad:x1+pad];oy=y0-pad if y0>=pad else 0;ox=x0-pad
    if c.shape[0]<y1+pad-oy:c=np.concatenate([c,np.tile(BG,(y1+pad-oy-c.shape[0],c.shape[1],1))])
    L=lab(c);d=((L[...,None,:]-lab(np.array(pal,float)))**2).sum(-1);bg=np.abs(c-BG).sum(2)<70
    yy,xx=np.mgrid[:c.shape[0],:c.shape[1]];jac=yy+oy>=NECK[k]
    if k==5:jac&=~((xx+ox<172)&(yy+oy<578))
    d[...,0]=1e9;d[...,6:9][~jac]=1e9;d[...,2:5][jac]=1e9
    q=d.argmin(-1)
    if k==9:                                           # her hood is dark in the other four pictures
        h=(xx+ox>1660)&(xx+ox<1764)&(yy+oy>612)&(yy+oy<672)&(q>=9)&(q<=11);q[h]-=3
    q[bg]=0;return q,ox,oy
def sample(q,p,ph,pv,w,h):
    H,W=q.shape;ys=(np.arange(H)-pv)/p;xs=(np.arange(W)-ph)/p;cy,cx=np.floor(ys).astype(int),np.floor(xs).astype(int);wy=1-abs(ys-cy-.5);wx=1-abs(xs-cx-.5);A=np.zeros((h,w,16));Y,X=np.meshgrid(cy,cx,indexing='ij');ok=(Y>=0)&(Y<h)&(X>=0)&(X<w);np.add.at(A,(Y[ok],X[ok],q[ok]),(wy[:,None]*wx[None])[ok])
    t=np.maximum(A.sum(2),1e-6);return A,((A.max(2)/t)[A[...,0]<t*.9]).mean()
WT=np.ones(16);WT[1]=1.2;WT[15]=1.25;WT[11]=1.15;WT[10]=1.05;WT[5]=1.2
def conv(k,box,pal,p):
    q,ox,oy=classes(k,box,pal);b=None
    for a in np.arange(0,p,p/8):
        for v in np.arange(0,p,p/8):
            w=int(q.shape[1]/p)+3;h=int(q.shape[0]/p)+3;A,s=sample(q,p,a-p,v-p,w,h)
            if b is None or s>b[0]:b=(s,A)
    g=(b[1]*WT).argmax(2);yy,xx=np.nonzero(g);print(k,round(b[0],3),yy.max()-yy.min()+1,xx.max()-xx.min()+1);return g[yy.min():yy.max()+1,xx.min():xx.max()+1]
if __name__=='__main__':
    import pickle
    O=[conv(i,b,BOY,6.0) for i,b in enumerate(B)]+[conv(5+i,b,GIRL,6.1) for i,b in enumerate(G)];pickle.dump(O,open('raw.pkl','wb'))
    W=Image.new('RGB',(5*390,2*400),tuple(int(v) for v in BG))
    for i,g in enumerate(O):
        pal=np.array(BOY if i<5 else GIRL,np.uint8).copy();pal[0]=BG;im=Image.fromarray(pal[g]).resize((g.shape[1]*6,g.shape[0]*6),0);W.paste(im,(i%5*390+8,i//5*400+390-im.height))
    W.save('/tmp/fr/h5.png')
