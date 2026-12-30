from dp import *
import pickle
HT=(29,36,45);LAM=.7
SD=[(20,14,32),(44,34,56),(74,54,88),(98,76,116),(130,110,150),(168,150,190),(206,192,224),(242,236,250),(240,64,150),(255,150,205),(150,36,100),(26,34,70),(38,74,140),(80,150,210),(70,220,240)]
def fin(o,al):
    m=al>.5;l,n=label(m,np.ones((3,3)));z=np.bincount(l.ravel());z[0]=0;main=l==z.argmax();r,mm=finish(o,al)
    loose=mm&~main;r[loose]=o[loose]                       # his crystal and halo keep their own light
    return r,mm
def frames(s):
    f={k:fig(s,k) for k in K};sc=HT[s]/f['di'][1].shape[0]
    def lower(a,b,cut):         # body of the standing frame on the feet of the step frame
        (c,m),(c2,m2)=a,b;H,W=m.shape;c=c.copy();m=m.copy();y=int(H*cut);n=H-y;c[y:]=255;m[y:]=False;h2,w2=m2.shape;x=np.where(m2[-n:])[1];xa=np.where(a[1][-n:])[1];dx=int(round((xa.min()+xa.max()-x.min()-x.max())/2))
        for yy in range(n):
            for xx in range(w2):
                if m2[h2-n+yy,xx] and 0<=xx+dx<W:m[y+yy,xx+dx]=True;c[y+yy,xx+dx]=c2[h2-n+yy,xx]
        return c,m
    if s==0:f['ds']=lower(f['di'],f['ds'],.80)
    if s==2:f['ds']=lower(f['di'],f['ds'],.79)
    o={}
    for k in K:
        c,m=f[k];h=int(round(m.shape[0]*sc));w=int(round(m.shape[1]*sc));r,al=resize(c,m,h,w,LAM);o[k]=fin(vivid(r),al)
    if s:o['us']=None
    return o
def lift(a,side,n=8,up=2):      # one hind leg off the ground
    H,W=a.shape;b=a.copy();xs=np.where(a[-3:]>0)[1];c=int(round((xs.min()+xs.max())/2));x0,x1=(xs.min()-1,c) if side==0 else (c+1,xs.max()+2);x0=max(x0,0)
    q=a[H-n:,x0:x1].copy();b[H-n:,x0:x1]=0;t=b[H-n:,x0:x1];t[:n-up]=q[up:];
    b[H-n-0:H-n+1,x0:x1]=np.where(b[H-n:H-n+1,x0:x1]>0,b[H-n:H-n+1,x0:x1],q[:1]);return b
if __name__=='__main__':
    R={};im=lambda a,P,z:Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0);W=Image.new('RGB',(1700,1500),(120,176,120))
    for s in range(3):
        o=frames(s);ks=[k for k in K if o[k] is not None];q,P=quant([o[k] for k in ks],seed=SD)
        for k,a in zip(ks,q):R[f'{s}{k}']=a
        if s:R[f'{s}us']=lift(R[f'{s}ui'],0)
        R[f'P{s}']=P;x=0
        for k in K:a=R[f'{s}{k}'];W.paste(im(a,P,5),(x,s*240));x+=a.shape[1]*5+12
        print(s,[R[f'{s}{k}'].shape for k in K])
    BT.S=np.array(Image.open('/mnt/user-data/uploads/3f8af646-image.jpg').convert('RGB')).astype(float);B={}
    for i,(n,fb,bb,h) in enumerate((('nexspark',(385,150,560,300),(860,150,1035,300),52),('luminex',(370,308,595,503),(835,308,1075,503),58))):
        r=[]
        for b in(fb,bb):
            c,m=cut(b);hh=h;w=int(round(m.shape[1]*h/m.shape[0]))
            if w>64:w=64;hh=int(round(m.shape[0]*64/m.shape[1]))
            o,al=resize(c,m,hh,w,.8);r.append(fin(vivid(o,1.15,1.08),al))
        sd=SD[:-1]+([(250,186,50)] if i==0 else [(70,220,240)]);sd[11:14]=[(32,28,76),(60,50,140),(70,130,220)];(F,Q),P=quant(r,seed=sd);B[n]=(F,Q,P);W.paste(im(F,P,6),(i*850,760));W.paste(im(Q[:,::-1],P,6),(i*850+420,760));W.paste(im(F,P,3),(i*850+60,1180));print(n,F.shape,Q.shape,P.tolist())
    pickle.dump((R,B),open('all.pkl','wb'));W.save('/tmp/fr/m1.png')
