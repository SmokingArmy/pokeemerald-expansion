from nat2 import *
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf,label
R=pickle.load(open('/home/claude/w/five/r.pkl','rb'))
K=lambda *a:np.array(a,int)
CAN={
0:dict(ink=(24,16,32),b=(88,72,96),r=(224,40,40),o=(248,152,0),t=(240,112,112),w=(248,248,240),bh=(136,120,152),bl=(56,44,68),rh=(255,112,80),rl=(168,24,40),oh=(255,216,88),ol=(208,96,8),ro=(96,16,32),cl=(208,196,216)),
1:dict(ink=(16,12,28),b=(64,56,88),g=(240,112,40),w=(255,240,184),bh=(112,96,144),bl=(40,32,60),gl=(184,64,32),wl=(255,200,96),wd=(232,144,48),wo=(136,64,16),e=(136,240,255)),
2:dict(ink=(8,16,28),q=(0,48,56),b=(16,104,112),n=(24,192,136),nl=(8,128,96),m=(136,248,216),y=(248,216,80),yl=(184,136,40),bh=(48,152,152),bl=(8,72,84),ml=(72,208,176),nh=(112,240,184),mo=(16,112,104),yo=(104,72,16)),
3:dict(ink=(40,16,56),k2=(80,48,104),s=(248,236,252),l=(216,176,240),v=(168,24,232),p=(240,120,240),d=(176,128,216),c=(144,236,248),u=(88,64,216),y=(255,232,120),yl=(224,168,64),c2=(112,176,248),pl=(224,144,240),so=(128,88,160)),
4:dict(ink=(8,8,20),n=(32,40,56),n2=(64,76,100),y=(248,208,32),yh=(255,244,160),yl=(216,152,8),yd=(120,72,0),w=(232,232,244),wl=(192,196,220),g=(136,144,180),gd=(80,88,120),c=(64,232,240),co=(24,128,168)),
}
BASE={0:'ink b r o t w'.split(),1:'ink b g w'.split(),2:'ink q b n nl m y yl'.split(),3:[k for k in CAN[3] if k!='so'],4:[k for k in CAN[4] if k!='co']}
SRC0=dict(ink=(16,8,16),b=(72,56,72),r=(232,40,40),o=(248,152,0),t=(240,112,112),w=(248,248,240))
SRC1=dict(ink=(16,16,16),b=(72,72,80),g=(160,160,168),w=(240,240,232))   # the pencil greys on the sheet
def snap(s,pal,i,extra=None):
    nm=list(CAN[i]);P=np.array([({0:SRC0,1:SRC1}.get(i,CAN[i])).get(k,(0,0,0)) for k in nm]);use=[nm.index(k) for k in BASE[i]];t=[0]
    for c in pal:
        d=((P[use]-c)**2*np.array([2,4,2])).sum(1);j=use[int(d.argmin())]
        t.append(j+1)
    return np.array(t)[s]
def ix(i,k):return list(CAN[i]).index(k)+1
def speck(o,i,keep):                                   # single stray pixels take the colour around them
    n=o.copy();H,W=o.shape
    for y in range(1,H-1):
        for x in range(1,W-1):
            if o[y,x]==0 or o[y,x] in keep:continue
            nb=[o[y-1,x],o[y+1,x],o[y,x-1],o[y,x+1]]
            if o[y,x] not in nb and o[y-1:y+2,x-1:x+2].tolist() and (o[y-1:y+2,x-1:x+2]==o[y,x]).sum()==1:
                v=[q for q in nb if q];
                if v:n[y,x]=max(set(v),key=v.count)
    return n
def shade(o,i,base,hi,lo,minr=2.2,th=.34,tl=.30,area=14):
    m=o==ix(i,base);l,k=label(m);h=np.zeros(o.shape);out=o.copy()
    solid=(o!=ix(i,'ink'))&(o>0)                       # form comes from the ink-bounded shape
    d=edt(np.pad(m,1))[1:-1,1:-1];hh=gf(np.sqrt(np.clip(d,0,5)),1.0);gy,gx=np.gradient(hh);L=-(gx*(-.62)+gy*(-.78))*-1
    L=(gx*.62+gy*.78)                                  # rises away from the upper left edge: lit
    for j in range(1,k+1):
        r=l==j
        if r.sum()<area:continue
        if hi:out[r&(L>th)&(d>=1)&(d<=2.9)]=ix(i,hi)
        if lo:out[r&(L<-tl)&(d<=2.1)]=ix(i,lo)
    # keep only clusters of three or more
    for q in(hi,lo):
        if not q:continue
        l2,k2=label((out==ix(i,q))&m,np.ones((3,3)))
        for j in range(1,k2+1):
            if (l2==j).sum()<3:out[l2==j]=ix(i,base)
    return out
def patch(o,i,x0,y0,rows,mp):
    for y,r in enumerate(rows):
        for x,ch in enumerate(r):
            if ch!='~':o[y0+y,x0+x]=ix(i,mp[ch])
def build():
    O={}
    for (i,r,c),(s,pal) in R.items():
        o=snap(s,pal,i)
        o=speck(o,i,keep=[ix(i,k) for k in ({0:'w r t'.split(),1:['w','g','ink'],2:['m','y'],3:['v','p','c'],4:['c','yh']}[i])] if r==0 else [])
        if i==0:
            o=shade(o,i,'b','bh','bl',th=.27);o=shade(o,i,'r','rh','rl',th=.3);o=shade(o,i,'o','oh','ol',th=.36,area=8)
        if i==1:o=shade(o,i,'b','bh','bl',th=.26);o=shade(o,i,'w',None,'wl',tl=.16);o=shade(o,i,'wl',None,'wd',tl=.3,area=10);o=shade(o,i,'g',None,'gl',tl=.3)
        if i==2:o=shade(o,i,'b','bh','bl',th=.27,tl=.24);o=shade(o,i,'m',None,'ml',tl=.28);o=shade(o,i,'n','nh',None,th=.42)
        O[i,r,c]=o
    M1=dict(E='e',K='ink',d='b',W='w',g='g')
    patch(O[1,0,0],1,1,12,['dKKddddKKdd','dKEKddKEKEd','dKEKddKEKEd','dKEKddKEKEd','WKKKddKKKWd','WWKWddWKKWW','WWWWKKWWWWW','~~~WKgKWWW~'],M1)
    for c,L in((1,[(9,16),(9,17),(9,18),(9,19),(15,17),(15,18),(17,16),(17,17),(17,18)]),(2,[(13,21),(13,22),(22,21),(20,22),(21,22),(22,22),(24,21),(24,22)])):
        for x,y in L:
            if O[1,0,c][y,x]!=ix(1,'ink'):O[1,0,c][y,x]=ix(1,'e')
    M4=dict(K='ink',C='c',Y='y')
    patch(O[4,0,0],4,12,18,['C','C'],M4);patch(O[4,0,2],4,24,26,['C','C','C'],M4);patch(O[4,0,1],4,15,20,['C','C','C'],M4)
    M3=dict(K='ink',V='v',P='p',W='s',L='s',l='l',**{'.':'s'})
    patch(O[3,0,0],3,15,7,['.VVVV.','VWWLlV','VWWllV','VLllPV','.VPPV.','......'],M3)
    for x in(10,20):patch(O[3,0,0],3,x,14,['.KKKK.','KKVVKK','KVWPVK','KVWPVK','.KVVK.'],M3)
    patch(O[3,0,1],3,20,7,['.VVVV.','VWWLlV','VWWllV','VlllPV','.VVVV.','......'],M3)
    for x in(16,25):patch(O[3,0,1],3,x,13,['.KKK.','KKKKK','KVWVK','KVWPK','.KKK.'],M3)
    patch(O[3,0,2],3,27,12,['.VVVV.','VWWLlV','VWWllV','VlllPV','.VVVV.'],M3)
    for x in(24,32):patch(O[3,0,2],3,x,17,['KKKK','KVWK','KVPK','lKKl'],M3)
    patch(O[3,0,2],3,29,21,['KK'],M3)
    # ---- facing and back views
    O[2,0,0]=O[2,0,0][:,::-1].copy()                    # looked the wrong way for an opponent
    b=O[1,1,2];neck=[y for y in range(b.shape[0]) if y>12][0]
    return O
OUT={0:dict(b='ink',r='ro',o='ro',t='ro',w='ink'),1:dict(b='ink',g='bl',w='wo'),2:dict(q='q',b='q',n='nl',m='mo',y='yo'),3:dict(s='so',l='so',d='k2',p='k2',v='k2',c='k2',u='k2',y='yl'),4:dict(n='ink',y='yd',w='gd',g='n',c='co')}
LIT={0:dict(b='ink',r='rl',o='ol'),1:dict(b='ink',g='gl',w='wd'),2:dict(b='bl',q='bl',n='nl',m='mo',y='yl'),3:dict(s='d',l='so',d='so',p='so',v='k2',c='so',u='k2',y='yl'),4:dict(n='n',y='yd',w='g',g='gd',c='co')}
INN={0:dict(b='ink',r='ro',o='ol'),1:dict(b='bl',g='gl',w='wd'),2:dict(b='q',q='q',n='nl',m='mo',y='yl'),3:dict(s='d',l='d',d='so',p='so',v='k2',c='u',u='k2',y='yl'),4:dict(n='ink',y='yd',w='g',g='gd',c='co')}
MAT={0:dict(b='b',bh='b',bl='b',r='r',rh='r',rl='r',o='o',oh='o',ol='o',t='t',w='w'),1:dict(b='b',bh='b',bl='b',g='g',gl='g',w='w',wl='w',wd='w'),2:dict(q='q',b='b',bh='b',bl='b',n='n',nl='n',nh='n',m='m',ml='m',y='y',yl='y'),3:dict(s='s',l='l',d='d',p='p',pl='p',v='v',c='c',c2='c',u='u',y='y',yl='y'),4:dict(n='n',n2='n',y='y',yh='y',yl='y',w='w',wl='w',g='g',c='c')}
def line(o,i,keep=None,small=False):
    """native linework: one pixel wide, tinted by what it encloses, lighter where the light falls"""
    H,W=o.shape;z=np.zeros((H+4,W+4),o.dtype);z[2:-2,2:-2]=o;kp=np.zeros(z.shape,bool)
    if keep is not None:kp[2:-2,2:-2]=keep
    inks=[ix(i,'ink')]+([ix(i,'k2')] if i==3 else [ix(i,'n')] if 0 else []);isk=np.isin(z,inks)
    core=edt(isk&(z>0))>2.3;core=np.isin(label(isk)[0]*0+1,[1])&core                          # big black areas (a hood's dark inside) stay black
    from scipy.ndimage import binary_dilation as bd
    core=bd(core,iterations=2)&isk
    N4=((-1,0),(1,0),(0,-1),(0,1))
    if not small:
        for _ in range(2):
            rm=[]
            for y,x in zip(*np.where(isk&~kp)):
                nb=[(y+a,x+b) for a,b in N4];op=[q for q in nb if z[q]]
                if len(op)==4 or len(op)<2:continue
                if all(isk[q] for q in op):rm.append((y,x))
            for y,x in rm:
                op=[(y+a,x+b) for a,b in N4 if z[y+a,x+b]]
                if len(op)>=2 and all(isk[q] for q in op):
                    # keep the drawing in one piece
                    w=z[y-1:y+2,x-1:x+2]>0;w=w.copy();w[1,1]=False
                    if label(w,np.ones((3,3)))[1]==1:z[y,x]=0;isk[y,x]=False
        for _ in range(3):                             # corner dots that touch no colour
            rm=[(y,x) for y,x in zip(*np.where(isk&~kp)) if not any(z[y+a,x+b] and not isk[y+a,x+b] for a,b in N4) and any(z[y+a,x+b]==0 for a in(-1,0,1) for b in(-1,0,1)) and sum(z[y+a,x+b]>0 for a in(-1,0,1) for b in(-1,0,1))<=6]
            for y,x in rm:
                w=(z[y-1:y+2,x-1:x+2]>0).copy();w[1,1]=False
                if label(w,np.ones((3,3)))[1]<=1:z[y,x]=0;isk[y,x]=False
    nm=list(CAN[i]);mat={nm.index(k)+1:v for k,v in MAT[i].items()};q=z.copy()
    for y,x in zip(*np.where(isk&~kp)):
        cn={}
        for a in(-1,0,1):
            for b in(-1,0,1):
                v=z[y+a,x+b]
                if v in mat and not isk[y+a,x+b]:cn[mat[v]]=cn.get(mat[v],0)+(2 if a==0 or b==0 else 1)
        up,dn,lf,rt=z[y-1,x]==0,z[y+1,x]==0,z[y,x-1]==0,z[y,x+1]==0;outer=up or dn or lf or rt
        if not cn:continue
        if (core[y,x] or (small and i==2)) and not outer:continue
        M=max(cn,key=cn.get)
        if small:k=OUT[i].get(M) if outer else (INN[i].get(M) if len(cn)==1 else OUT[i].get(M))
        elif outer:k=(LIT if (up or lf) and not(dn or rt) else OUT)[i].get(M)
        elif len(cn)==1:k=INN[i].get(M)
        else:k=OUT[i].get(min(cn,key=lambda m:{'b':0,'n':0,'q':0}.get(m,1)))
        if k:q[y,x]=ix(i,k)
    if not small:                                  # nothing smaller than a spark may float on its own
        l,k=label(q>0,np.ones((3,3)))
        for j in range(1,k+1):
            if (l==j).sum()<4:q[l==j]=0
    if not small:
        for _ in range(3):
            c=sum(np.roll(np.roll(q>0,a,0),b,1).astype(int) for a in(-1,0,1) for b in(-1,0,1))-1
            q[(q>0)&(c<=1)&~kp]=0
    q=q[2:-2,2:-2];ys,xs=np.where(q);return q[ys.min():ys.max()+1,xs.min():xs.max()+1] if not small else q
if __name__=='__main__':
    O=build();pickle.dump(O,open('o.pkl','wb'));ims=[]
    for i in range(5):
        P=np.array(list(CAN[i].values()))
        for r in(0,1):
            for c in range(3):ims.append((O[i,r,c],P))
    show(ims[:12],'/tmp/fr/a.png',z=5,cols=6);show(ims[12:],'/tmp/fr/b.png',z=5,cols=6)
