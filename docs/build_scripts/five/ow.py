from fin import *
def quantcan(q,i):
    P=np.array([({0:SRC0,1:SRC1}.get(i,CAN[i]))[k] for k in BASE[i]]);d=((q[:,:,None]-P[None,None])**2*np.array([2,4,2])).sum(-1).argmin(-1);nm=[ix(i,k) for k in BASE[i]];return np.array(nm)[d]
def frames(i):
    a=sheet(i,1);m=mask(a);l,n=label(m,np.ones((3,3)));H,W=m.shape
    # rows by thirds, columns by sixths, taken from blob centres
    B={}
    for j in range(1,n+1):
        ys,xs=np.where(l==j)
        if len(ys)<60:continue
        cy,cx=ys.mean(),xs.mean();c=min(5,int((cx-20)/((W-40)/6)));r=0 if cy<H*.31 else 1 if cy<H*.62 else 2
        B.setdefault((r,c),[]).append(j)
    o={}
    for k,j in B.items():
        z=np.isin(l,j);ys,xs=np.where(z);s=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));o[k]=(quantcan(a[s],i),z[s])
    return o
def down(q,z,p,i):                                     # vote per cell; ink counts a little less, bright accents a little more
    h,w=z.shape;H,W=int(np.ceil(h/p)),int(np.ceil(w/p));o=np.zeros((H,W),np.uint8);ox=(W*p-w)/2;oy=H*p-h;ink=ix(i,'ink')
    acc=[ix(i,k) for k in {0:['w'],1:[],2:['y','m'],3:['v','c'],4:['c']}[i]]
    for y in range(H):
        for x in range(W):
            y0,y1=max(0,int(round(y*p-oy))),int(round((y+1)*p-oy));x0,x1=max(0,int(round(x*p-ox))),int(round((x+1)*p-ox))
            if y1<=0 or x1<=0:continue
            m=z[y0:y1,x0:x1]
            if m.size==0 or m.sum()<.45*p*p:continue
            c=np.bincount(q[y0:y1,x0:x1][m],minlength=20).astype(float)
            edge=~(z[max(0,y0-int(p)):y1+int(p),max(0,x0-int(p)):x1+int(p)].all()) or y0-int(p)<0 or x0-int(p)<0 or y1+int(p)>h or x1+int(p)>w
            c[ink]*=1.7 if edge else .62
            for k in acc:c[k]*=1.8
            o[y,x]=c.argmax()
    return o
if __name__=='__main__':
    T=[(22,27,31),(22,27,31),(23,27,31),(23,27,31),(23,27,31)];Z=[]
    for i in range(5):
        F_=frames(i);print(F[i],sorted(F_)==[(r,c) for r in range(3) for c in range(6)])
        for r in range(3):
            h=max(F_[r,c][1].shape[0] for c in range(6));w=max(F_[r,c][1].shape[1] for c in range(6));p=max(h/T[i][r],w/32)
            for c in range(6):Z.append((down(*F_[r,c],p,i),np.array(list(CAN[i].values()))))
    S=32*5;W=Image.new('RGB',(6*S*1,15*S),(150,190,140))
    for k,(o,pal) in enumerate(Z):
        r=np.zeros(o.shape+(4,),np.uint8);r[...,:3]=np.concatenate([[[0,0,0]],pal])[o];r[...,3]=(o>0)*255;im=Image.fromarray(r);im=im.resize((im.width*5,im.height*5),0);W.paste(im,(k%6*S+(S-im.width)//2,k//6*S+S-im.height),im)
    a=W.crop((0,0,960,1440));b=W.crop((0,1440,960,2400));V=Image.new('RGB',(1930,1440));V.paste(a,(0,0));V.paste(b,(970,0));V.save('/tmp/fr/ow2.png');pickle.dump(Z,open('ow.pkl','wb'))
