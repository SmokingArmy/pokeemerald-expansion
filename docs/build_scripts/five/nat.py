from grid import *
from sklearn.cluster import KMeans
CUT=[(474,442,860),(488,425,846),(492,450,882),(486,477,912),(470,441,860)]
def cells(i):
    a=sheet(i,0);m=mask(a);yc,x1,x2=CUT[i];o={}
    for r,(ya,yb) in enumerate(((0,yc),(yc,1024))):
        for c,(xa,xb) in enumerate(((0,x1),(x1,x2),(x2,1536))):
            q,n=a[ya:yb,xa:xb],m[ya:yb,xa:xb]
            from scipy.ndimage import label
            l,k=label(n,np.ones((3,3)));cnt=np.bincount(l.ravel());cnt[0]=0;n=np.isin(l,np.where(cnt>150)[0])
            ys,xs=np.where(n);o[r,c]=(q[ys.min():ys.max()+1,xs.min():xs.max()+1],n[ys.min():ys.max()+1,xs.min():xs.max()+1])
    return o
def palette(px,k=15,seed=0):                           # k colours, small bright accents kept
    px=px//8*8;u,c=np.unique(px,axis=0,return_counts=True);km=KMeans(k,n_init=6,random_state=seed).fit(u*np.array([1.4,2,1.2]),sample_weight=np.sqrt(c))
    out=[]
    for j in range(k):
        w=km.labels_==j;out.append(u[w][c[w].argmax()])
    return np.array(out)
def sample(q,n,p,pal,py=None):
    h,w=n.shape;W=int(round(w/p));H=int(round(h/(py or p)));o=np.zeros((H,W),np.uint8);lum=pal@np.array([.3,.59,.11]);dark=lum.argmin()
    d=((q[:,:,None]-pal[None,None])**2*np.array([2,4,2])).sum(-1).argmin(-1)
    X=np.linspace(0,w,W+1);Y=np.linspace(0,h,H+1)
    for y in range(H):
        for x in range(W):
            # the middle of the cell decides, its border is blurred
            y0,y1,x0,x1=Y[y],Y[y+1],X[x],X[x+1];my,mx=(y1-y0)*.18,(x1-x0)*.18;s=(slice(int(round(y0+my)),max(int(round(y0+my))+1,int(round(y1-my)))),slice(int(round(x0+mx)),max(int(round(x0+mx))+1,int(round(x1-mx)))))
            z=n[s]
            if z.mean()<.5:continue
            o[y,x]=np.bincount(d[s][z],minlength=len(pal)).argmax()+1
    return o
def show(ims,path,z=4,cols=6,bg=(150,190,140)):
    S=66*z;W=Image.new('RGB',(cols*S,(len(ims)+cols-1)//cols*S),bg)
    for k,(o,pal) in enumerate(ims):
        r=np.zeros(o.shape+(4,),np.uint8);r[...,:3]=np.concatenate([[[0,0,0]],pal])[o];r[...,3]=(o>0)*255;i=Image.fromarray(r);i=i.resize((i.width*z,i.height*z),0);W.paste(i,(k%cols*S+(S-i.width)//2,k//cols*S+S-i.height-2*z),i)
    W.save(path)
if __name__=='__main__':
    PT=[(8,8),(8.6,7.6),(7.4,7.4),(6.2,6.2),(8,8)]
    for i in range(5):
        o=cells(i);ims=[]
        for alt in((PT[i],) if i not in(1,3) else (PT[i],(8.7,8.2) if i==3 else (7.9,7.2))):
            for r in(0,1):
                for c in range(3):
                    px=np.concatenate([o[k,c][0][o[k,c][1]] for k in(0,1)]);pal=palette(px);s=sample(*o[r,c],alt[0],pal,alt[1]);ims.append((s,pal));print(F[i],r,c,s.shape)
        show(ims,f'/tmp/fr/n{i}.png')
