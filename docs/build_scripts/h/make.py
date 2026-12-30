import sys;sys.path.insert(0,'/home/claude/w/g')
from dp import resize,vivid,finish
from battle import area,quant,lab
import numpy as np,pickle
from PIL import Image
from scipy.ndimage import label,binary_dilation
S=np.array(Image.open('/mnt/user-data/uploads/67386934-image.png').convert('RGB')).astype(float)
OX=[(130,243),(254,371),(372,482),(490,606),(612,729),(736,852)];OY=[(624,728),(746,850),(868,990)]
BX={'n':((1066,86,1190,190),(1322,86,1450,184)),'l':((1054,190,1198,314),(1326,182,1477,312)),'o':((1028,311,1230,500),(1272,311,1490,500))}
IX=((1090,1235),(1325,1475));IY=[(622,732),(738,855),(861,988)]
K='di ds ui us li ls'.split()
POCK=[];OPEN=set()
def cut(b,shadow=False):
    c=S[b[1]:b[3],b[0]:b[2]];mn,mx=c.min(2),c.max(2);w=(mn>226)&(mx-mn<22)
    if shadow:       # the soft ground shadow is not part of him
        sh=(mn>105)&(mx-mn<62)&(c[...,2]>=c[...,0])&(np.arange(c.shape[0])[:,None]>c.shape[0]*.86);w|=sh
    l,n=label(w);e=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);bg=np.isin(l,[v for v in e if v])
    for j in range(1,n+1):
        m=l==j
        if not bg[m].any() and m.sum()>18 and mn[m].mean()>236:
            yy,xx=np.where(m);POCK.append((b,j,int(m.sum()),int(xx.mean())+b[0],int(yy.mean())+b[1],round(float(mn[m].mean()),1),round(float(mn[m].std()),1)))
            C=(int(xx.mean())+b[0],int(yy.mean())+b[1])
            if (m.sum()>=80 and C!=(1172,368)) or C==(331,934):bg|=m
    m=~bg
    for _ in range(2):m&=~((mn>205)&binary_dilation(~m)&(mx-mn<34))
    l,n=label(m,np.ones((3,3)));z=np.bincount(l.ravel());m=np.isin(l,[j for j in range(1,n+1) if z[j]>25])
    ys,xs=np.where(m);s=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1];return c[s],m[s]
SD=[(16,12,24),(38,32,50),(62,54,78),(96,86,118),(160,142,200),(206,190,232),(250,244,254),(52,18,108),(92,34,176),(142,56,226),(190,104,250),(238,170,255),(250,206,36),(204,130,20),(255,242,150)]
def smoke(c):r,g,b=c[...,0],c[...,1],c[...,2];return (b>150)&(b-g>70)&(r>85)
def fin(o,al):       # dark line around the body only; smoke and light keep their soft edge
    r,m=finish(o,al,(16,12,24));sm=smoke(o)|((o[...,0]>190)&(o[...,1]>140)&(o[...,2]<150));r=r.copy();lt=o.mean(2)>118;r[m&(sm|lt)]=o[m&(sm|lt)]
    p=np.pad(m,1);e=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]);H,W=m.shape
    for y,x in zip(*np.where(e)):        # pale fringe on a dark edge
        v=r[y,x]
        if v.mean()>75 and v.max()-v.min()<70:
            q=np.s_[max(y-1,0):y+2,max(x-1,0):x+2];n=m[q]&~e[q];u=r[q][n] if n.any() else r[q][m[q]]
            if np.median(u.mean(1))<92:r[y,x]=(16,12,24)
    q=r;br=m&(q[...,0]>q[...,1]+8)&(q[...,1]>=q[...,2]+4)&(q.mean(2)<112);r[br]=(58,48,66);return r,m
def scale(b,f,lam=.7,mw=64,shadow=False,v=1.08):
    c,m=cut(b,shadow);h=int(round(m.shape[0]*f));w=int(round(m.shape[1]*f))
    if w>mw:f=mw/m.shape[1];h=int(round(m.shape[0]*f));w=mw
    o,al=resize(c,m,h,w,lam);return fin(vivid(o,v,1.04),al)
HT=(.36,.36,.42)
if __name__=='__main__':
    im=lambda a,P,z:Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0);R={};B={};W=Image.new('RGB',(1750,1560),(120,176,120))
    for s in range(3):
        q,P=quant([scale((*[OX[i][0]],OY[s][0],OX[i][1],OY[s][1]),HT[s]) for i in range(6)],seed=SD);R[f'P{s}']=P;x=0
        for k,a in zip(K,q):R[f'{s}{k}']=a;W.paste(im(a,P,5),(x,[0,190,390][s]));x+=a.shape[1]*5+14;print(s,k,a.shape,end=' ')
        print()
    x=0
    for n,h in(('n',50/99),('l',58/124),('o',.36)):
        c,m=cut(BX[n][0],n=='o');f={'n':46,'l':58,'o':64}[n]/m.shape[0];(F,Q),P=quant([scale(b,f,.8,64,n=='o') for b in BX[n]],seed=SD);B[n]=(F,Q,P);print(n,F.shape,Q.shape);W.paste(im(F,P,6),(x,640));W.paste(im(Q,P,6),(x,1040));x+=400
    r=[]
    for s in range(3):
        for i in(0,1):
            b=(IX[i][0],IY[s][0],IX[i][1],IY[s][1]);c,m=cut(b);r.append(scale(b,(27,30,32)[s]/m.shape[0],.8,32))
    q,P=quant(r,seed=SD);B['icons']=(q,P)
    for i,a in enumerate(q):W.paste(im(a,P,6),(1290+(i%2)*200,640+(i//2)*200))
    pickle.dump((R,B),open('all.pkl','wb'));W.save('/tmp/fr/h1.png')
