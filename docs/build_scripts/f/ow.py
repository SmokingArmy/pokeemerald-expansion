import sys;sys.path.insert(0,'/home/claude/w/f');sys.path.insert(1,'/home/claude/w/q')
from battle import area,sharpen,line,quant,lab
import walk as K_
from walk import *
import seg as SG
# frames he drew that had not been used yet: same materials as their neighbour
Y=SG.Y;X_=SG.X
EX={'2uj':('u2',0,'2ui'),'2ut':('u2',1,'2us'),'2lj':('l2',0,'2li')}
for k,(c,r,_) in EX.items():
    (y0,y1),(x0,x1)=Y[2][r],X_[c];SG.FR[k]=(x0,y0,x1,y1)
SHEET={0:(0,0,0),1:(24,18,36),2:(46,36,58),3:(72,58,88),4:(98,82,116),5:(168,150,186),6:(212,198,222),7:(242,236,248),8:(70,44,130),9:(98,64,168),10:(126,84,196),11:(236,64,180),12:(255,140,215),13:(38,34,92),14:(52,92,184),15:(74,206,236)}
LUT=np.array([SHEET[i] for i in range(16)],float)
MATC={}
def shade_full(k,M=None):
    if k in EX:
        a=EX[k][2];Ma,_,_,_=mat(a);g,ln,o,bg=SG.seg(k);H,W=g.shape;ga,lna,_,_=SG.seg(a);best=None
        for dy in range(-6,7):
            for dx in range(-8,9):
                Q=np.zeros(ln.shape,bool);h=min(H,lna.shape[0]);w=min(W,lna.shape[1]);A=lna[:h,:w];B=np.roll(ln,(-dy,-dx),(0,1))[:h,:w];s=(A&B).sum()
                if best is None or s>best[0]:best=(s,dy,dx)
        _,dy,dx=best;T0=np.zeros((H,W),int);yy,xx=np.mgrid[0:H,0:W];sy,sx=yy-dy,xx-dx;ok=(sy>=0)&(sy<Ma.shape[0])&(sx>=0)&(sx<Ma.shape[1]);T0[ok]=Ma[sy[ok],sx[ok]];M=np.zeros((H,W),int)
        idx=edt((T0==0),return_indices=True)[1];N=T0[idx[0],idx[1]]
        for j in range(1,o.max()+1):
            m=o==j;v=np.bincount(T0[m],minlength=12);v[0]=0
            if v.sum()==0:M[m]=N[m]
            elif v.max()>.8*v.sum():M[m]=v.argmax()
            else:M[m]=np.where(T0[m]>0,T0[m],N[m])
        # open shapes (tail tip): the part of the page the neighbour calls tail
        fill=bg&(T0==MI['T']);l,n=label(fill);z=np.bincount(l.ravel());M[fill&(np.isin(l,np.where(z>40)[0]))]=MI['T']
        hole=(T0==0)&(edt(T0==0)>1)&(M==MI['C']);
        ns['mat_'+k]=(M,ln,bg,g,dy,dx);MATC[k]=(M,ln,bg,g,dy,dx)
        return M,ln,bg,g,a,dy,dx
    M,ln,bg,g=mat(k);return M,ln,bg,g,k,0,0
def colour(k):
    M,ln,bg,g,ref,dy,dx=shade_full(k)
    keep=K_.mat;K_.__dict__['mat']=lambda kk:(M,ln,bg,g);SPk=SP.get(k);SP[k]=dict(SP[ref]);oOF=OF.get(k[1:]);OF[k[1:]]=OF[ref[1:]]
    try:a,e=K_.shade(k)
    finally:K_.__dict__['mat']=keep
    c=LUT[a];yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];n=ref[1:]
    for x,y,rx,ry,rot in SP[ref].get('o',[]):      # glowing rings
        (x,y),=cv(n,[(x,y)]);r=ell(a.shape,x+dx,y+dy,rx*K*1.02,ry*K*1.02,rot);c[r<1.02]=(236,64,180);c[(r<.92)&(r>.68)]=(255,120,208);c[r<.58]=(52,40,64)
    for x,y in e:                                   # eyes
        x+=dx;y+=dy
        if n[0]=='d':
            s=1 if x<a.shape[1]/2 else -1;u=(xx-x)*s;v=yy-y;m=(np.abs(u)<6)&(v>-2.5+u*.55)&(v<4.2+u*.2)&(u>-6);c[m]=(240,70,184);c[m&(u<-1)]=(255,170,226)
        else:u=xx-x;v=yy-y;m=(np.abs(u)<6.5)&(v>-1.5-u*.35)&(v<4.5);c[m]=(240,70,184);c[m&(u<-1)]=(255,170,226)
    if SPk is None:SP.pop(k)
    if oOF is None:OF.pop(k[1:],None)
    # his halo keeps its hole
    return c,a>0
SCL=(.252,.29,.33)
def small(k):
    c,m=colour(k);s=SCL[int(k[0])];ys,xs=np.where(m);c=c[ys.min():ys.max()+1,xs.min():xs.max()+1];m=m[ys.min():ys.max()+1,xs.min():xs.max()+1];h=int(round(m.shape[0]*s));w=int(round(m.shape[1]*s));w=min(w,32) if k[0]=='0' else w
    rgb,al=area(c,m,h,w);rgb,mm,e=line(sharpen(rgb,al,.9),al,(20,14,30));return rgb,mm
SEED=[SHEET[i] for i in range(1,16)]
if __name__=='__main__':
    import pickle;R={};W=Image.new('RGB',(1900,1130),(120,176,120));F0=Image.new('RGB',(1600,500),(120,176,120))
    for i,k in enumerate(EX):c,m=colour(k);F0.paste(Image.fromarray(np.where(m[...,None],c,(120,176,120)).astype(np.uint8)).resize((c.shape[1]*3,c.shape[0]*3),0),(i*330 if i<2 else 660,0))
    F0.save('/tmp/fr/f0.png')
    for s in range(3):
        ks=[k for k in list(SP)+list(EX) if k[0]==str(s)];q,P=quant([small(k) for k in ks],seed=SEED)
        for k,a in zip(ks,q):R[k]=a
        R[f'P{s}']=P;x=0;y=s*230 if s<2 else 460
        for k in ks:
            a=R[k];im=Image.fromarray(P[a]).resize((a.shape[1]*6,a.shape[0]*6),0)
            if x+im.width>1900:x=0;y+=230
            W.paste(im,(x,y));x+=im.width+8
        for i,k in enumerate(ks):a=R[k];W.paste(Image.fromarray(P[a]).resize((a.shape[1]*2,a.shape[0]*2),0),(i*110+(0 if s==0 else 0),930+s*70 if s<2 else 1060))
        print(s,[(k,R[k].shape) for k in ks],P.tolist())
    pickle.dump(R,open('ow.pkl','wb'));W.save('/tmp/fr/f2.png')
