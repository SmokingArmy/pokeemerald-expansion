from cut2 import *
from PIL import ImageDraw
def poly(sh,pts):
    im=Image.new('L',(sh[1],sh[0]));ImageDraw.Draw(im).polygon(pts,fill=1);return np.array(im)>0
HP=dict(lum=[(38,0),(112,3),(111,46),(105,57),(80,57),(68,42),(38,10)],b34=[(98,0),(172,0),(172,42),(158,55),(133,55),(116,40),(98,22)],
 side=[(112,0),(195,0),(195,40),(180,51),(155,51),(130,36),(112,10)],back=[(40,0),(122,0),(122,30),(100,52),(92,57),(72,57),(64,50),(40,30)],front=[(66,0),(152,0),(152,32),(125,52),(113,60),(100,60),(90,52),(66,32)])
def head(k,z,mirror=False,rot=0,lit=1):
    c,m=cut2(k);q=m&poly(m.shape,HP[k]);l,n=label(q,np.ones((3,3)));t=np.bincount(l.ravel());t[0]=0;q=l==t.argmax()
    ys,xs=np.where(q);s=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1];c,q=c[s],q[s]
    h,w=int(round(q.shape[0]*z)),int(round(q.shape[1]*z));pm=c*q[...,None]
    A=np.array(Image.fromarray((q*255).astype('uint8')).resize((w,h),1)).astype(float)/255
    C=np.stack([np.array(Image.fromarray(pm[...,i].astype('float32'),mode='F').resize((w,h),1)) for i in range(3)],-1)/np.maximum(A,.01)[...,None];A=A>.5
    if mirror:C,A=C[:,::-1],A[:,::-1]
    if lit!=1:C=np.where((C.mean(2)<110)[...,None],np.clip((C-22)*lit+26,0,255),C)
    if rot:
        from scipy.ndimage import rotate
        p=C*A[...,None];a=rotate(A.astype(float),rot,order=1);C=np.stack([rotate(p[...,i],rot,order=1) for i in range(3)],-1)/np.maximum(a,.01)[...,None];A=a>.5
        ys=np.where(A.any(1))[0];xs=np.where(A.any(0))[0];q=np.s_[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];C,A=C[q],A[q]
    return np.clip(C,0,255),A
def paste(c,m,h,x,y,erase=None,pad=40):    # x,y = where the bottom middle of the lowest rows of the head goes
    H,A=h;c=np.pad(c,((pad,0),(pad,pad),(0,0)));e=poly(m.shape,erase) if erase else np.zeros(m.shape,bool);m=np.pad(m&~e,((pad,0),(pad,pad)))
    if erase:l,n=label(m,np.ones((3,3)));z=np.bincount(l.ravel());m=np.isin(l,[j for j in range(1,n+1) if z[j]>60])
    bx=int(np.where(A[-3:].any(0))[0].mean());y0=y+pad-A.shape[0];x0=x+pad-bx;s=np.s_[y0:y0+A.shape[0],x0:x0+A.shape[1]];halo=binary_dilation(A,np.ones((3,3)),2)&~A&m[s];sel=c[s];sel[halo&(sel.max(2)>150)]=(16,12,24);sel[A]=H[A];m[s]|=A
    ys,xs=np.where(m);s=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1];return c[s].copy(),m[s].copy()
def lumi():
    o={};f=M.BX['l']
    c,m=M.cut(f[0]);o['F']=paste(c,m,head('lum',1.04,True,16),36,72,[(0,0),(80,0),(72,25),(52,50),(48,62),(38,69),(14,69),(6,50),(0,30)])
    c,m=M.cut(f[1]);o['B']=paste(c,m,head('b34',1.02,True,0,1.5),31,68,[(0,0),(65,0),(65,25),(50,45),(44,60),(36,68),(20,66),(10,50),(0,30)])
    E=dict(d=[(0,0),(59,0),(59,20),(47,45),(44,52),(38,57),(20,57),(10,50),(0,30)],u=[(0,0),(59,0),(59,20),(50,50),(40,55),(20,55),(8,48),(0,30)],l=[(0,0),(48,0),(48,20),(31,48),(28,54),(18,57),(6,55),(0,50)])
    for i,k,h,x,y in((0,'d',head('front',.92),29,59),(2,'u',head('back',.92,False,0,1.5),29,57),(4,'l',head('side',.92,True,12),23,58)):
        c,m=M.cut((OX[i][0],OY[1][0],OX[i][1],OY[1][1]));o[k]=paste(c,m,h,x,y,E[k])
    return o
def omni():
    o={k:cut2(k) for k in('bf','bb')}
    for k,n,x,y in(('d','front',106,61),('u','back',82,58),('l','side',166,52)):c,m=cut2(n);o[k]=paste(c,m,head(n,1.22,False,0,1.4 if n=='back' else 1),x,y)
    c,m=o['l'];o['l']=(c[:,::-1],m[:,::-1]);return o
def clean(a,P):    # blue belongs to the smoke only
    P=np.asarray(P).astype(int);bl=np.array([i>0 and P[i][2]>170 and P[i][1]>P[i][0]+12 for i in range(len(P))]);sm=np.array([i>0 and P[i][2]>140 and P[i][2]-P[i][1]>60 for i in range(len(P))])|bl
    b=a.copy()
    for y,x in zip(*np.where(bl[a])):
        q=a[max(y-1,0):y+2,max(x-1,0):x+2]
        if sm[q].sum()<5:u=q[(q>0)&~bl[q]];b[y,x]=np.bincount(u).argmax() if len(u) else 0
    return b
SL=M.SD
def eyes(a,P,top):
    P=np.asarray(P).astype(int);bl=[i for i in range(1,16) if P[i][2]>150 and P[i][1]>P[i][0]-40 and P[i].min()<200 and P[i][2]-P[i][1]>30 and P[i][0]<200];v=1+np.argmin(((P[1:]-(226,176,252))**2).sum(1));b=a.copy()
    b[:top][np.isin(b[:top],bl)&((np.abs(np.arange(a.shape[1])-np.where(a[2]>0)[0].mean())<9)[None,:])]=v;return b
def build():
    L,O=lumi(),omni();R={}
    f=58/L['F'][1].shape[0];q,P=quant([shr(*L['F'],58),shr(*L['B'],60)],seed=SL);R['lB']=(q,P)
    q,P=quant([shr(*L[k],h) for k,h in(('d',36),('u',36),('l',36))],seed=SL);R['lO']=(q,P)
    q,P=quant([shr(*O['bf'],63),shr(*O['bb'],64)],seed=SO);q=[clean(a,P) for a in q];q[0]=eyes(q[0],P,22);R['oB']=(q,P)
    q,P=quant([shr(*O[k],h) for k,h in(('d',48),('u',48),('l',48))],seed=SO);q=[clean(a,P) for a in q];q[0]=eyes(q[0],P,17);R['oO']=(q,P)
    ic=[]
    for i in(0,1):
        b=(IX[i][0],IY[0][0],IX[i][1],IY[0][1]);c,m=M.cut(b);ic.append(M.scale(b,27/m.shape[0],.8,32))
    ic+=[shr(*L['F'],30,.8,32),shr(*cut2('ico'),29,.8,32),shr(*O['bf'],32,.8,32)]
    q,P=quant(ic,seed=SL);R['I']=(q,P);return R
if __name__=='__main__':
    R=build();pickle.dump(R,open('r.pkl','wb'));W=Image.new('RGB',(1500,1250),(120,176,120));im=lambda a,P,z:Image.fromarray(np.asarray(P).astype('uint8')[a]).resize((a.shape[1]*z,a.shape[0]*z),0)
    for y,k,z,st in((0,'lB',5,340),(330,'lO',5,300),(560,'oB',5,340),(900,'oO',5,340)):
        q,P=R[k]
        for i,a in enumerate(q):W.paste(im(a,P,z),(i*st,y));print(k,a.shape,end=' ')
    q,P=R['I']
    for i,a in enumerate(q):W.paste(im(a,P,5),(1050+(i%2)*200,(i//2)*180))
    W.save('/tmp/fr/k3.png')
