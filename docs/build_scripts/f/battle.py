import numpy as np
from PIL import Image,ImageFilter
from scipy.ndimage import label,binary_dilation
S=np.array(Image.open('/mnt/user-data/uploads/5e97e508-image.jpg').convert('RGB')).astype(float)
def lab(c):
    c=np.asarray(c,float)/255;c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92);x=c@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/np.array([.9505,1,1.089]);f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116);return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
def cut(b):
    c=S[b[1]:b[3],b[0]:b[2]];w=c.min(2)>240;l,n=label(w);e=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);bg=np.isin(l,[v for v in e if v])
    for j in range(1,n+1):
        m=l==j
        if not bg[m].any() and m.sum()>25 and c[m].mean()>250.5:bg|=m
    m=~bg;l,n=label(m,np.ones((3,3)));z=np.bincount(l.ravel());m=np.isin(l,[j for j in range(1,n+1) if z[j]>25])
    for _ in range(2):m&=~((c.min(2)>190)&binary_dilation(~m)&(c.max(2)-c.min(2)<16))
    ys,xs=np.where(m);s=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1];return c[s],m[s]
def area(c,m,h,w):   # exact area average of the figure only
    H,W=m.shape
    def mat(n,N):
        A=np.zeros((n,N));s=N/n
        for i in range(n):
            a,b=i*s,(i+1)*s
            for j in range(int(a),min(N,int(np.ceil(b-1e-9)))):A[i,j]=min(b,j+1)-max(a,j)
        return A/s
    A,B=mat(h,H),mat(w,W).T;al=A@m@B;rgb=np.stack([A@(c[...,i]*m)@B for i in range(3)],2)/np.maximum(al,1e-6)[...,None];return rgb,al
def sharpen(rgb,al,k):
    m=al>.5;p=np.pad(rgb,((1,1),(1,1),(0,0)),mode='edge');mp=np.pad(m,1).astype(float);s=0;w=0
    for dy in(0,1,2):
        for dx in(0,1,2):
            g=[1,2,1][dy]*[1,2,1][dx];H,W=m.shape;s=s+g*p[dy:dy+H,dx:dx+W]*mp[dy:dy+H,dx:dx+W,None];w=w+g*mp[dy:dy+H,dx:dx+W]
    b=s/np.maximum(w,1e-6)[...,None];return np.clip(rgb+k*(rgb-b),0,255)
def line(rgb,al,ink=(22,16,34)):      # his outer line, kept solid
    m=al>.5;p=np.pad(m,1);e=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]);o=rgb.copy();L=o.mean(2);d=e&(L<150);o[d]=o[d]*.35+np.array(ink)*.65;x=e&~d
    # pale fringe pixels take the colour of what they belong to
    H,W=m.shape;src=o.copy()
    for y,xx in zip(*np.where(x)):
        y0,y1,x0,x1=max(y-1,0),y+2,max(xx-1,0),xx+2;q=(m&~e)[y0:y1,x0:x1]
        if not q.any():q=(m[y0:y1,x0:x1]&(np.abs(src[y0:y1,x0:x1]-src[y,xx]).sum(2)>1))
        if q.any():
            c=src[y0:y1,x0:x1][q].mean(0)
            if np.linalg.norm(lab(c)-lab(src[y,xx]))>26:o[y,xx]=c if (c[1]>130 and c[2]>150 and c[0]<150) else c*.35+np.array(ink)*.65
    return o,m,e
def quant(imgs,n=15,seed=None,it=60):
    px=np.concatenate([i[m] for i,m in imgs]);P=lab(px);rng=np.random.RandomState(3);C=lab(np.array(seed,float)) if seed is not None else P[rng.choice(len(P),n,False)]
    # weigh saturated colours up so rings and eyes keep theirs
    sat=px.max(1)-px.min(1);w=1+(sat>90)*2.0
    for _ in range(it):
        d=((P[:,None]-C[None])**2).sum(2);a=d.argmin(1)
        for j in range(len(C)):
            if (a==j).any():C[j]=(P[a==j]*w[a==j,None]).sum(0)/w[a==j].sum()
    d=((P[:,None]-C[None])**2).sum(2);a=d.argmin(1);pal=np.array([(px[a==j]*w[a==j,None]).sum(0)/w[a==j].sum() if (a==j).any() else (0,0,0) for j in range(len(C))]);pal=np.minimum(np.round(pal/8)*8,248)
    LP=lab(pal);out=[]
    for i,m in imgs:
        o=np.zeros(m.shape,np.uint8);o[m]=1+((lab(i[m])[:,None]-LP[None])**2).sum(2).argmin(1);out.append(o)
    return out,np.vstack([(120,176,120),pal]).astype(np.uint8)
SEED=[(20,14,32),(44,34,56),(70,56,86),(98,82,116),(150,134,170),(200,186,214),(240,234,246),(240,70,180),(255,150,220),(150,36,116),(28,26,76),(48,84,176),(72,200,235),(80,48,140),(240,180,60)]
def stage(fb,bb,h,k=.7,seed=SEED):
    r=[]
    for b in(fb,bb):
        c,m=cut(b);H=h;W=int(round(m.shape[1]*H/m.shape[0]))
        if W>64:W=64;H=int(round(m.shape[0]*64/m.shape[1]))
        rgb,al=area(c,m,H,W);rgb,mm,e=line(sharpen(rgb,al,k),al);r.append((rgb,mm))
    return quant(r,seed=seed)
if __name__=='__main__':
    im=lambda a,P,z:Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0)
    W=Image.new('RGB',(1700,900),(120,176,120));import pickle;R={}
    for r,(n,f,b,h,sd) in enumerate((('nexspark',(385,150,560,300),(860,150,1035,300),50,SEED),('luminex',(370,308,595,503),(835,308,1075,503),58,SEED[:-1]+[(110,70,180)]))):
        (F,B),P=stage(f,b,h,seed=sd);R[n]=(F,B,P);print(n,F.shape,B.shape,P.tolist());W.paste(im(F,P,7),(0,r*430));W.paste(im(B[:,::-1],P,7),(460,r*430));W.paste(im(F,P,3),(930,r*430))
        s=Image.open('/mnt/user-data/uploads/5e97e508-image.jpg').crop(f);W.paste(s.resize((s.width*2,s.height*2)),(1180,r*430))
    pickle.dump(R,open('battle.pkl','wb'));W.save('/tmp/fr/f1.png')
