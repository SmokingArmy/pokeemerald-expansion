from mug import *
ACC=[[(16,96,128),(16,160,192),(32,224,240)],[(136,24,80),(216,48,120),(248,112,168)]]
def pal(i):return [(16,8,16),(44,32,44),(68,48,64),(96,68,86),(124,88,110)]+ACC[i]+[(160,88,72),(224,152,120),(248,208,168),(48,50,64),(80,84,102),(40,72,136),(240,240,248)]
def mk(i,cx,y0,p,skip,eyes):
    P=[tuple(int(min(248,round(v/8)*8)) for v in c) for c in pal(i)];PL=lab(np.array(P));S=5
    xs=cx-32*p+(np.arange(64*S)+.5)*p/S;ys=y0+(np.arange(64*S)+.5)*p/S;ix=np.clip(xs.round().astype(int),0,1773);iy=np.clip(ys.round().astype(int),0,886)
    B=BG[iy][:,ix].copy()
    if skip:B|=(xs<skip[0])[None]&(ys>skip[1])[:,None]
    q=SRC[iy][:,ix].reshape(64,S,64,S,3).transpose(0,2,1,3,4).reshape(64,64,25,3);b=B.reshape(64,S,64,S).transpose(0,2,1,3).reshape(64,64,25)
    D=((lab(q)[...,None,:]-PL)**2).sum(-1);ex0,ex1,ey0,ey1=eyes
    yy,xx=np.mgrid[:64,:64];ey=(xx*p+cx-32*p>ex0)&(xx*p+cx-32*p<ex1)&(yy*p+y0>ey0)&(yy*p+y0<ey1)
    D[~ey,:,13]=1e9                               # iris blue only inside the eyes
    neck=yy*p+y0>(142 if i==0 else 575);hair=yy*p+y0<(132 if i==0 else 560)
    D[hair,:,11]+=250;D[hair,:,12]+=500;D[neck,:,1]+=300;D[neck,:,2]+=300;D[neck,:,3]+=500;D[neck,:,4]+=600
    k=D.argmin(-1)+1;k[b]=0;w=np.ones(16);w[1]=1.15;w[14]=1.5;w[15]=1.1;w[6:9]=1.15
    c=np.stack([(k==j).sum(-1) for j in range(16)],-1);g=(c[...,1:]*w[1:]).argmax(-1)+1;g[c[...,0]>12]=0
    for _ in range(2):                            # crisp dark silhouette, no sky bleeding in
        pz=np.pad(g>0,1);nb=pz[:-2,1:-1].astype(int)+pz[2:,1:-1]+pz[1:-1,:-2]+pz[1:-1,2:]
        g[(nb<=1)]=0;pz=np.pad(g>0,1);e=(g>0)&~(pz[:-2,1:-1]&pz[2:,1:-1]&pz[1:-1,:-2]&pz[1:-1,2:]);e[63]=False;e[:,0]=False;e[:,63]=False
        near=np.pad(g==1,1);h1=near[:-2,1:-1]|near[2:,1:-1]|near[1:-1,:-2]|near[1:-1,2:]
        g[e&(g!=1)&~np.isin(g,(6,7,8))]=1
    return g,P
if __name__=='__main__':
    M=[mk(0,217,38,2.45,(165,140),(178,262,112,140)),mk(1,217,452,2.6,(140,570),(178,240,530,556))]
    import pickle;pickle.dump(M,open('mugs.pkl','wb'))
    W=Image.new('RGB',(1300,640),(8,24,40))
    for i,(g,P) in enumerate(M):W.paste(Image.fromarray(np.array([(8,24,40)]+P,np.uint8)[g]).resize((640,640),0),(i*655,0))
    W.save('/tmp/fr/mug.png')
