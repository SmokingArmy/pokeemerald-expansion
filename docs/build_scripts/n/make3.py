import sys;sys.path.insert(0,'/home/claude/w/g');sys.path.insert(0,'/home/claude/w/h')
import make as M
from make import *
U='/mnt/user-data/uploads/';ld=lambda f:np.array(Image.open(U+f).convert('RGB')).astype(float)
SB,SO,SI=ld('b127887c-image.png'),ld('fe682dd5-image.png'),ld('9469e843-image.png')
BB={'n':((325,212,566,428),(784,212,1016,424)),'l':((296,474,634,778),(718,478,1044,778)),'o':((226,812,666,1236),(686,812,1122,1236))}
CX=[(203,353),(361,511),(521,671),(680,825),(835,991),(999,1158),(1170,1341),(1350,1513)];CY=[(203,437),(448,682),(696,944)]
IX=[(370,700),(745,1075)];IY=[(122,374),(410,664),(710,986)]
def cut(S,b,shadow=True,pock=14):
    c=S[b[1]:b[3],b[0]:b[2]];mn,mx=c.min(2),c.max(2);H=c.shape[0];w=(mn>228)&(mx-mn<20)
    r,g,bl=c[...,0],c[...,1],c[...,2]
    ys=np.where((~w).any(1))[0];bot=ys.max()
    sh=(mn>100)&(mn<172)&(mx-mn<80)&(mx-mn>18)&(bl>r)&(r>=g-4)&(np.abs(r-g)<34)&(np.arange(H)[:,None]>bot-.17*(bot-ys.min()))
    if shadow:w=w|sh
    l,n=label(w);e=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);bg=np.isin(l,[v for v in e if v])
    for j in range(1,n+1):
        m=l==j
        if not bg[m].any() and m.sum()>=pock:
            ring=binary_dilation(m,np.ones((3,3)),2)&~m
            POCK.append((b,int(m.sum()),int(np.where(m)[1].mean())+b[0],int(np.where(m)[0].mean())+b[1],round(float(mn[m].mean())),round(float(c[ring].mean()))))
            if keep(b,POCK[-1]):continue
            bg|=m
    m=~bg
    if shadow:
        low=np.arange(H)[:,None]>bot-.2*(bot-ys.min());hue=(np.abs(r-g)<42)&(bl-r>12)&(bl-r<80)&(mn>70)&(mn<205);m&=~(low&hue)
    for _ in range(2):m&=~((mn>200)&binary_dilation(~m)&(mx-mn<34))
    if shadow:
        for _ in range(3):m&=~(sh2(c,bot,ys.min())&binary_dilation(~m))
    l,n=label(m,np.ones((3,3)));z=np.bincount(l.ravel());m=np.isin(l,[j for j in range(1,n+1) if z[j]>40])
    if b[0]==226:m[:240,:16]=0
    ys,xs=np.where(m);s=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1];return c[s],m[s]
def sh2(c,bot,top):
    mn,mx=c.min(2),c.max(2);r,g,b=c[...,0],c[...,1],c[...,2];return (mn>70)&(mn<215)&(mx-mn<85)&(mx-mn>14)&(b>r)&(np.abs(r-g)<30)&(np.arange(c.shape[0])[:,None]>bot-.13*(bot-top))
POCK=[]
def keep(b,p):
    _,n,x,y,mn,rg=p
    if mn<200:return False
    if b in [v for k in BB.values() for v in k]:return not(rg<100 or (rg<126 and mn>=246 and n>=250))
    return rg>=(112 if b[3]-b[1]>250 else 100)
def trim(a):        # the little stalk under Nexspark
    a=a.copy();w=(a>0).sum(1);y=len(w)-1
    while w[y]<8:a[y]=0;y-=1
    return a[:y+1]
def feetclean(a,P):
    a=a.copy();H=len(a);b=a[H-6:];pass
    l,n=label(a>0,np.ones((3,3)));z=np.bincount(l.ravel());a[np.isin(l,[j for j in range(1,n+1) if z[j]<5])]=0;ys=np.where((a>0).any(1))[0];return a[:ys.max()+1]
def sc(cm,hh,lam=.8,mw=64,v=1.06):
    c,m=cm;f=hh/m.shape[0];w=int(round(m.shape[1]*f))
    if w>mw:f=mw/m.shape[1];w=mw
    o,al=resize(c,m,int(round(m.shape[0]*f)),w,lam);return fin(vivid(o,v,1.04),al)
SD=[(16,12,24),(38,30,54),(62,50,82),(108,88,140),(176,146,206),(226,186,244),(252,244,254),(50,16,116),(88,30,182),(132,52,222),(182,84,242),(234,150,252),(250,196,52),(196,116,28),(255,236,150)]
OH=(30,35,46)
if __name__=='__main__':
    R={};W=Image.new('RGB',(1700,1650),(120,176,120));im=lambda a,P,z:Image.fromarray(np.asarray(P).astype('uint8')[a]).resize((a.shape[1]*z,a.shape[0]*z),0)
    dbg=Image.new('RGB',(1400,900),(0,200,0));x=0
    for j,(k,h) in enumerate((('n',46),('l',59),('o',62))):
        cm=[cut(SB,b) for b in BB[k]]
        for c,m in cm:q=c.copy();q[~m]=(0,200,0);dbg.paste(Image.fromarray(q.astype('uint8')),(x%1400,0 if x<1400 else 450));x+=c.shape[1]+20
        q,P=quant([sc(a,h) for a in cm],seed=SD);R[k+'B']=(q,P)
        for i,a in enumerate(q):W.paste(im(a,P,5),(j*560*0+i*330+(j%2)*700,(j//2)*320));print(k,a.shape,end=' ')
    print()
    for s in range(3):
        cs=[cut(SO,(CX[i][0],CY[s][0],CX[i][1],CY[s][1])) for i in range(8)];f=OH[s]/cs[0][1].shape[0]
        q,P=quant([sc(c,round(c[1].shape[0]*f)) for c in cs],seed=SD);q=[trim(a) if s==0 else feetclean(a,P) for a in q];R['nlo'[s]+'O']=(q,P);print(np.asarray(P).tolist())
        for i,a in enumerate(q):W.paste(im(a,P,4),(i*205,640+s*195))
        print([a.shape for a in q])
    ic=[sc(cut(SI,(IX[i][0],IY[s][0],IX[i][1],IY[s][1]),False),(28,30,32)[s],.8,32) for s in range(3) for i in(0,1)]
    q,P=quant(ic,seed=SD);R['I']=(q,P)
    for i,a in enumerate(q):W.paste(im(a,P,5),(i*190,1260))
    for i,a in enumerate(q):W.paste(im(a,P,2),(i*90,1450))
    pickle.dump(R,open('r.pkl','wb'));W.save('/tmp/fr/n3.png');dbg.save('/tmp/fr/n3d.png')
