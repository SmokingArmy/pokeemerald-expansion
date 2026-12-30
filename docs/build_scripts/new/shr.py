from PIL import Image
import numpy as np
G='graphics/pokemon/omnexion/'
P=np.array([tuple(map(int,l.split())) for l in open(G+'overworld_normal.pal').read().replace('\r','').split('\n')[3:19]],float)
a=np.array(Image.open(G+'overworld.png'))&15
def maj(f,s):
    # area vote per target pixel, dark outline and bright energy kept
    n=int(round(64*s));o=np.zeros((n,n),int)
    for y in range(n):
        for x in range(n):
            w={}
            y0,y1,x0,x1=y/s,(y+1)/s,x/s,(x+1)/s
            for Y in range(int(y0),min(64,int(np.ceil(y1)))):
                for X in range(int(x0),min(64,int(np.ceil(x1)))):
                    k=(min(y1,Y+1)-max(y0,Y))*(min(x1,X+1)-max(x0,X));w[f[Y,X]]=w.get(f[Y,X],0)+k
            o[y,x]=max(w,key=w.get)
    return o
def seam(f,dw,dh):
    f=f.copy()
    def one(f):
        c=P[f];m=f>0
        e=np.abs(np.roll(c,1,1)-c).sum(2)+np.abs(np.roll(c,1,0)-c).sum(2)*.6+(np.roll(m,1,1)!=m)*200+m*20
        e[~m]=0
        # force seam through the body: charge empty rows less only outside bbox
        ys,xs=np.where(m);M=e.astype(float);M[:,:xs.min()]+=1e6;M[:,xs.max()+1:]+=1e6
        H,W=f.shape;D=M.copy();B=np.zeros((H,W),int)
        for y in range(1,H):
            for x in range(W):
                lo=max(0,x-1);hi=min(W,x+2);k=lo+int(np.argmin(D[y-1,lo:hi]));B[y,x]=k;D[y,x]+=D[y-1,k]
        x=int(np.argmin(D[-1]));s=[x]
        for y in range(H-1,0,-1):x=B[y,x];s.append(x)
        s=s[::-1];return np.array([np.delete(f[y],s[y]) for y in range(H)])
    for _ in range(dw):f=one(f)
    f=f.T
    for _ in range(dh):f=one(f)
    return f.T
fr=[0,3,6]
rows=[('now',[a[:,64*i:64*i+64] for i in fr]),('85%',[maj(a[:,64*i:64*i+64],.85) for i in fr]),('80%',[maj(a[:,64*i:64*i+64],.8) for i in fr]),('trim',[seam(a[:,64*i:64*i+64],7,6) for i in fr])]
W=Image.new('RGB',(3*390,4*300),(110,150,110))
for r,(n,F) in enumerate(rows):
    for c,f in enumerate(F):
        im=np.full(f.shape+(3,),(110,150,110),np.uint8);m=f>0;im[m]=P[f[m]].astype(np.uint8)
        ys,xs=np.where(m);im=im[ys.min():ys.max()+1,xs.min():xs.max()+1];print(n,c,im.shape[:2][::-1])
        im=Image.fromarray(im);W.paste(im.resize((im.width*7,im.height*7),0),(c*390+20,r*300+290-im.height*7))
W.save('/tmp/fr/shr.png')
