import sys;sys.path.insert(0,'/home/claude/w/five');sys.path.insert(0,'/home/claude/w/cubi')
from fin import *
NAMES=[('Kindrake','Pyremane','Dracinder'),('Abyssion','Tidevoid','Nerolith'),('Murklume','Mourilume','Requilume'),('Loomi','Synarel','Noovara'),('Fizli','Arcore','Voltaris')]
G='/home/claude/repo/graphics/pokemon/';GREEN=(120,176,120)
C5=lambda c:tuple(int(v)//8*8 for v in c)
def pal16(i):p=[GREEN]+[C5(v) for v in CAN[i].values()];return p+[(0,0,0)]*(16-len(p))
SH={0:dict(ink=(24,16,40),b=(200,200,224),r=(144,56,216),o=(248,128,208),bh=(240,240,248),bl=(152,152,184),rh=(192,120,248),rl=(96,24,152),oh=(255,200,240),ol=(208,72,168),t=(240,136,168),ro=(64,16,104),cl=(88,64,128)),
1:dict(ink=(8,16,40),b=(32,64,128),bh=(64,120,192),bl=(20,40,88),g=(56,184,216),gl=(32,120,168),w=(224,248,255),wl=(152,224,248),wd=(96,176,224),wo=(24,80,136),e=(255,216,96)),
2:dict(ink=(24,0,24),q=(56,8,56),b=(104,32,104),bh=(144,64,144),bl=(72,16,72),n=(232,120,40),nl=(176,80,32),nh=(255,168,80),m=(255,224,136),ml=(232,176,80),y=(200,208,224),yl=(136,144,168),mo=(168,96,40),yo=(80,88,112)),
3:dict(ink=(0,16,32),k2=(32,56,80),s=(255,248,216),l=(248,208,136),v=(0,152,152),p=(80,216,200),d=(216,168,96),c=(255,160,176),u=(200,56,88),c2=(240,120,144),pl=(128,224,208),y=(136,184,255),yl=(88,136,216),so=(152,112,72)),
4:dict(y=(64,168,248),yh=(200,240,255),yl=(32,112,200),yd=(16,72,144),w=(80,80,104),wl=(64,64,88),g=(48,48,72),gd=(32,32,56),c=(255,96,200),co=(152,32,112),ink=(8,8,16),n=(136,144,176),n2=(184,192,216))}
def shiny(i):p=[GREEN]+[C5(SH[i].get(k,v)) for k,v in CAN[i].items()];return p+[(0,0,0)]*(16-len(p))
def fit64(o,back):
    while o.shape[1]>64:                               # drop the column that differs least from its neighbour
        d=[(o[:,x]!=o[:,x+1]).sum() for x in range(3,o.shape[1]-4)];o=np.delete(o,3+int(np.argmin(d)),1)
    if o.shape[0]>64:o=o[:64]
    z=np.zeros((64,64),np.uint8);h,w=o.shape;z[64-h:,(64-w)//2:(64-w)//2+w]=o;return z
def second(o,i):
    z=np.zeros_like(o);ys=np.where(o.any(1))[0];t,b=ys.min(),ys.max()
    if i==0:                                           # breathes: chest sinks a pixel, flame leans
        hip=int(t+(b-t)*.66);z[hip+1:]=o[hip+1:];z[t+1:hip+1]=o[t:hip]
        f=np.isin(z,[ix(0,k) for k in('r','o','rh','rl','oh','ol')]);l,k=label(f)
        for j in range(1,k+1):
            yy,xx=np.where(l==j)
            if xx.min()>32 and yy.min()>20 and len(yy)>20 and (z[yy.max()+1 if yy.max()<63 else 63,xx]!=0).any() and np.isin(z[l==j],[ix(0,'o'),ix(0,'oh')]).any():
                lim=yy.min()+(yy.max()-yy.min())//2
                for y in range(yy.min(),lim):
                    r=np.where(l[y]==j)[0]
                    if len(r) and r.max()<62 and z[y,r.max()+1]==0:v=z[y,r].copy();z[y,r]=0;z[y,r+1]=v
        return z
    if i==4:                                           # the ring parts open by a pixel
        z[max(0,t-1):b]=o[max(0,t-1)+1:b+1] if t>0 else o[:b];cx=np.where(o.any(0))[0];L,Rr=cx.min(),cx.max();q=z.copy();a=int(L+(Rr-L)*.27);c=int(L+(Rr-L)*.73)+1
        if L>0:q[:,L-1:a-1]=z[:,L:a];q[:,a-1]=z[:,a-1]
        if Rr<63:q[:,c+1:Rr+2]=z[:,c:Rr+1];q[:,c]=z[:,c]
        return q
    up=min(2,t);z[t-up:b-up+1]=o[t:b+1]                # floats up, the tail trails behind
    n=(b-t)//4;s=b-up-n
    for y in range(s,b-up+1):
        r=z[y].copy();z[y]=0;z[y,1:]=r[:-1]
    return z
def tidy(o,i):                                         # tiny ink dots inside a face or body
    m=(o==ix(i,'ink'))|(o==ix(i,'k2'));l,k=label(m)
    for j in range(1,k+1):
        w=l==j
        if w.sum()<=2:
            yy,xx=np.where(w)
            if yy.min()>0 and xx.min()>0 and yy.max()<o.shape[0]-1 and xx.max()<o.shape[1]-1 and o[yy.min()-1:yy.max()+2,xx.min()-1:xx.max()+2].all():o[w]=ix(i,'s')
    return o
def ows():
    Z=[z.copy() for z,_ in pickle.load(open('/home/claude/w/five/ow.pkl','rb'))]
    def P(j,x,y,r):
        for a,row in enumerate(r):
            for b,v in enumerate(row):
                if v:Z[j][y+a,x+b]=v
    P(18,1,8,[[2,2,1,1,2,2,2,1,1,2],[2,2,11,1,2,2,2,11,1,2],[2,4,1,1,2,2,2,1,1,4]])
    P(24,6,9,[[1,1,2,2,2,2,2,1,1],[2,11,1,2,2,2,1,11,2],[4,1,1,4,2,4,1,1,4]]);P(30,8,10,[[1,11,1,2,2,2,2,1,11,1],[4,1,1,4,2,2,4,1,1,4]])
    V,Pk,S,K_=ix(3,'v'),ix(3,'p'),ix(3,'s'),1
    gem=[[S,V,S],[V,S,V],[S,V,S]]
    P(54,8,4,gem);P(54,6,7,[[K_,K_],[K_,Pk],[K_,V]]);P(54,11,7,[[K_,K_],[Pk,K_],[V,K_]])
    P(60,11,4,gem);P(60,9,7,[[K_,K_],[K_,Pk],[K_,V]]);P(60,14,7,[[K_,K_],[Pk,K_],[V,K_]])
    P(66,13,7,gem);P(66,10,10,[[K_,K_],[K_,V]]);P(66,17,10,[[K_,K_],[V,K_]])
    for j in(56,62,68,58,64,70):Z[j]=tidy(Z[j],3)
    out={}
    cen=lambda o:np.where(o[-3:].any(0))[0].mean() if True else 0
    for i in range(5):
        for s in range(3):
            F_=[Z[(i*3+s)*6+c] for c in range(6)]     # down 0/1, left 0/1, up 0/1
            can=[]
            def place(o,cx=None,lift=0):
                z=np.zeros((32,32),np.uint8);h,w=o.shape;o=o[:,:32]
                x=int(round(15.5-cx)) if cx is not None else (32-w)//2;x=max(0,min(32-min(w,32),x));h=min(h,32-lift);z[32-h-lift:32-lift,x:x+o.shape[1]]=o[-h:];return z
            if i==0:
                d0,d1,l0,l1,u0,u1=F_;y0=[14,17,21][s];x0,x1=[(3,11),(5,11),(13,19)][s];u=u0.copy();r=u[y0:,x0:x1];r[(r==ix(0,'r'))|(r==ix(0,'o'))]=ix(0,'b')
                cd=cen(d0);cu=cen(u);T=place(d0,cd);U=place(u,cu);off=[6,7,7][s];yt=32-d0.shape[0]+[9,13,17][s];sh=int(round(15.5-cd))
                tail=np.zeros((32,32),np.uint8)
                for y in range(yt,32):
                    for x in range(32):
                        if x-15.5>=off and T[y,x]:
                            q=31-x
                            if 0<=q<32:tail[y,q]=T[y,x]
                # the tail joins the hip
                yy=[y for y in range(28,yt,-1) if tail[y].any()]
                U2=np.where(U>0,U,tail)
                def step(a):
                    b=a.copy();hy=28;b[hy-1:31,:16]=a[hy:32,:16];b[31,:16]=0;return b
                can=[place(d0,cd),place(d1),U2,step(U2),place(l0),place(l1)]
            else:
                d0,_,l0,_,u0,_=F_;n=lambda o:place(o,None,0)
                def fl(a):
                    z=np.zeros_like(a);z[:-1]=a[1:]
                    if a[0].any():z=a.copy()
                    return z
                can=[n(d0),fl(n(d0)),n(u0),fl(n(u0)),n(l0),fl(n(l0))]
            out[i,s]=np.concatenate([line(c,i,None,True) for c in can],1)
    return out
def back3(O):                                          # Nerolith seen from behind: tail on the other side, head still looks away from us
    o=O[1,1,2];h,w=o.shape;head=np.zeros_like(o);head[:23,12:40]=o[:23,12:40];tail=o.copy();tail[:23,12:40]=0
    f=tail[:,::-1];z=f.copy();neck=np.where(o[23]>0)[0];nx=25;dx=(w-1-nx)-nx
    dx=int(dx)-3
    for y in range(23):
        for x in range(12,40):
            if head[y,x] and 0<=x+dx<w:z[y,x+dx]=head[y,x]
    return z
def allart():
    O=build();O[1,1,2]=back3(O)
    b=O[3,1,1];b[np.isin(b,[ix(3,'c'),ix(3,'u'),ix(3,'c2')])]=ix(3,'l');m=b[24:38,14:32];m[np.isin(m,[ix(3,'p'),ix(3,'d'),ix(3,'pl')])]=ix(3,'s')
    b=O[3,1,2];m=b[22:34,27:34];m[np.isin(m,[ix(3,'y'),ix(3,'yl')])]=ix(3,'l')
    for k in list(O):
        i,r,c=k;kp=None
        if r==0:                                       # eyes and gems keep their drawn pixels
            kp=np.zeros(O[k].shape,bool);E={(0,0):[(7,8,11,13)],(0,1):[],(0,2):[(17,12,21,15)],(1,0):[(1,12,11,20)],(1,1):[(8,15,21,23)],(1,2):[(12,20,28,30)],(2,0):[(3,8,14,17)],(2,1):[(6,9,20,19)],(2,2):[(15,15,33,27)],(3,0):[(10,14,26,19),(15,7,21,12),(16,20,19,21)],(3,1):[(16,13,30,18),(20,7,26,12),(21,19,25,20)],(3,2):[(24,17,36,22),(27,12,33,17)],(4,0):[(10,16,20,21)],(4,1):[(13,19,25,25)],(4,2):[(23,25,31,31)]}[i,c]
            for x0,y0,x1,y1 in E:kp[y0:y1,x0:x1]=True
        O[k]=line(O[k],i,kp)
    A={}
    for i in range(5):
        for s in range(3):f=fit64(O[i,0,s],0);A[i,s]=(f,second(f,i),fit64(O[i,1,s],1))
    return A,ows()
if __name__=='__main__':
    A,W=allart();pickle.dump((A,W),open('/home/claude/w/five/art.pkl','wb'))
    I=Image.new('RGB',(1960,15*0+5*3*0+5*420),(150,190,140))
    def im(a,p,z):
        c=np.array([tuple(q)+(255,) for q in p],np.uint8);c[0]=0;x=Image.fromarray(c[a]);return x.resize((x.width*z,x.height*z),0)
    for i in range(5):
        for s in range(3):
            f,g,b=A[i,s];x=s*655
            for k,(a,p) in enumerate(((f,pal16(i)),(g,pal16(i)),(b,pal16(i)),(f,shiny(i)),(b,shiny(i)))):
                q=im(a,p,3);I.paste(q,(x+[0,195,390,0,195][k],i*420+[0,0,0,196,196][k]),q)
            q=im(W[i,s][:,:96],pal16(i),2);I.paste(q,(x+400,i*420+230),q);q=im(W[i,s][:,96:],pal16(i),2);I.paste(q,(x+400,i*420+310),q)
    I.save('/tmp/fr/five.png')
