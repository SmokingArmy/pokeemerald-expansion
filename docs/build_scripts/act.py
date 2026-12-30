import sys;sys.path.insert(0,'/home/claude/w')
from cape import *
def full(s):
    a=cape[s];o=conv(a,s,'char');top=np.where(a.any(1))[0][0]
    v=np.zeros((32,32),bool);v[:top+15]=True
    if s in(2,7,8): v[:,17:]=False; v[top+14:]=False
    if s in(1,5,6): v[:]=False
    o[v&(a==5)]=9;o[v&(a==6)]=8;o[v&(a==7)]=7
    o[~v&(a==5)]=10;o[~v&(a==6)]=5;o[~v&(a==7)]=4;o[~v&(a==8)]=3
    # helmet highlight: upper-left run just inside the outline
    d=0 if s in(0,3,4) else 1 if s in(1,5,6) else 2
    for dy,(l,r) in ((2,(1,5)),(3,(1,4)),(4,(1,2))):
        y=top+dy;xs=np.where(o[y]==3)[0]
        if len(xs):
            x0=xs[0]
            for x in range(x0+l,x0+r):
                if o[y,x]==3:o[y,x]=4
    # --- clean colour placement: accent only on the cape and the visor ---
    d=0 if s in(0,3,4) else 1 if s in(1,5,6) else 2
    o[o==12]=1
    hb=top+(13 if d==1 else 12)                       # rows below this can hold the cape
    m=((a==1)|(a==2)|((a==4)&(np.arange(32)[:,None]>hb)))&(np.arange(32)[:,None]>=hb)
    if d==0: m[:,12:]=False                           # front: the cape is the piece flying out on the left
    if d==2: m[:,:16]=False                           # side: it trails behind
    lab=[];seen=np.zeros((32,32),bool)
    for y,x in zip(*np.nonzero(m)):
        if seen[y,x]:continue
        st=[(y,x)];seen[y,x]=True;c=[]
        while st:
            p,q=st.pop();c.append((p,q))
            for e,f in((0,1),(1,0),(0,-1),(-1,0)):
                if 0<=p+e<32 and 0<=q+f<32 and m[p+e,q+f] and not seen[p+e,q+f]:seen[p+e,q+f]=True;st.append((p+e,q+f))
        lab.append(c)
    lab.sort(key=len);cl=set(lab[-1]) if lab else set()
    for y in range(32):
        for x in range(32):
            if (y,x) in cl:
                # one flat colour, one shadow: under the helmet and along the lower hem
                o[y,x]=6 if (y-1,x) not in cl or (y+1,x) not in cl and d==1 else 7
            elif a[y,x] in(1,2) and y>=top+11: o[y,x]=3 if a[y,x]==1 else 2
    vis=[(y,x) for y in range(32) for x in range(32) if o[y,x] in(7,8,9) and (y,x) not in cl]
    gl=[p for p in vis if o[p]==9][:2]
    for p in vis:
        if d==0 and p[1]>21 or d==1: o[p]=3
        else: o[p]=9 if p in gl else 8
    if d==1:                                          # soften the seam on the back of the helmet
        for y in range(top+2,top+11):
            for x in range(11,21):
                if o[y,x]==1: o[y,x]=2
    return o
FULL=[full(s) for s in range(9)]
def rgb(k):
    im=Image.open(P+k+'.png');a=np.array(im);p=np.array(im.getpalette()[:48]).reshape(-1,3);r=p[a].astype(int);r[a==0]=-1
    return [r[:,i*32:i*32+32] for i in range(a.shape[1]//32)]
N=rgb('normal')
HAIR=[H(x) for x in('684858','483040','282030')];SK=[H(x) for x in('d8a078','f8d0b8','b87850')];AC=[H(x) for x in('108898','185870','28d0e0')]
isin=lambda f,cs:np.any([np.all(f==c,-1) for c in cs],0)
def sh(a,dx,dy,fill=0):
    o=np.full_like(a,fill);h,w=a.shape[:2]
    ys=slice(max(0,dy),min(h,h+dy));xs=slice(max(0,dx),min(w,w+dx));yt=slice(max(0,-dy),min(h,h-dy));xt=slice(max(0,-dx),min(w,w-dx))
    o[ys,xs]=a[yt,xt];return o
NECK={0:21,1:21,2:21}
def bodymap(f):
    o=np.zeros((32,32),np.uint8)
    T={'100000':1,'684858':3,'483040':2,'282030':2,'108898':3,'202830':2,'185870':2,'384858':3,'d8a078':3,'f8d0b8':4,'b87850':2,'28d0e0':4,'e8e8e0':9,'505860':4,'687078':5,'90b0a8':10,'a83030':11}
    for k,v in T.items(): o[np.all(f==H(k),-1)]=v
    assert not ((f[...,0]>=0)&(o==0)).any();return o
def align(f,d):
    st=N[d];hm=np.zeros((32,32),bool);hm[:NECK[d]]=isin(st,HAIR+SK+AC)[:NECK[d]]
    best=None
    for dy in range(-5,6):
        for dx in range(-6,7):
            m=sh(hm,dx,dy,False);s=(np.all(sh(st,dx,dy,-1)==f,-1)&m).sum()
            if best is None or s>best[0]:best=(s,dx,dy)
    return best,hm.sum()
def helm(d):
    o=FULL[d].copy();y={0:20,1:19,2:20}[d];o[y+1:]=0
    if d==0: o[17:,:8]=0;o[16:,23:]=0
    if d==1: o[15:,:8]=0
    if d==0: o[:,24:]=0
    return o
def cloth(d):
    o=FULL[d].copy();a=cape[d];m=np.zeros((32,32),bool)
    if d==0: m[17:25,3:9]=True
    if d==1: m[17:28,9:28]=True; m[20:,:12]&=(a[20:,:12]!=0)&False
    if d==2: m[19:30,17:27]=True
    o[~m]=0
    return o
NB=((0,1),(1,0),(0,-1),(-1,0))
def nb(o,y,x): return [int(o[y+j,x+i]) if 0<=y+j<32 and 0<=x+i<32 else 0 for j,i in NB]
def comps(o):
    seen=np.zeros((32,32),int);L=[]
    for y,x in zip(*np.nonzero(o)):
        if seen[y,x]:continue
        st=[(y,x)];seen[y,x]=1;c=[]
        while st:
            a,b=st.pop();c.append((a,b))
            for j in(-1,0,1):
                for i in(-1,0,1):
                    p,q=a+j,b+i
                    if 0<=p<32 and 0<=q<32 and o[p,q] and not seen[p,q]:seen[p,q]=1;st.append((p,q))
        L.append(c)
    return sorted(L,key=len,reverse=True)
def clean(o):
    o=o.copy()
    for _ in range(2):
        for y in range(32):
            for x in range(32):
                n=nb(o,y,x)
                if not o[y,x] and sum(v>0 for v in n)>=3:o[y,x]=1
    L=comps(o)
    for c in L[1:]:
        if len(c)<4:
            if not any(y<9 or x<4 or x>27 for y,x in c):
                for q in c:o[q]=0
                continue
        # bridge a rod piece to the figure
        (a,b)=min(((p,q) for p in c for q in L[0]),key=lambda s:(s[0][0]-s[1][0])**2+(s[0][1]-s[1][1])**2)
        n=max(abs(a[0]-b[0]),abs(a[1]-b[1]))
        vert=abs(a[0]-b[0])>=abs(a[1]-b[1])
        for k in range(1,n):
            y=round(a[0]+(b[0]-a[0])*k/n);x=round(a[1]+(b[1]-a[1])*k/n)
            for (yy,xx),v in (((y,x),2),((y,x+1) if vert else (y+1,x),1)):
                if 0<=yy<32 and 0<=xx<32 and not o[yy,xx]:o[yy,xx]=v
    for y in range(32):
        for x in range(32):
            if o[y,x]==1 and y<22 and x>21 and sum(v>0 for v in nb(o,y,x))<2:o[y,x]=0
            if o[y,x] in(6,7,12) and sum(v>0 for v in nb(o,y,x))<2:o[y,x]=1
    return o
def comp(f,d,cl=True):
    (sc,dx,dy),tot=align(f,d)
    b=bodymap(f);hair=isin(f,HAIR);st=N[d];nk=NECK[d]+dy
    head=np.zeros((32,32),bool);stH=sh((st[...,0]>=0)&(np.arange(32)[:,None]<NECK[d]),dx,dy,False)
    same=np.all(sh(st,dx,dy,-1)==f,-1)&stH
    up=np.arange(32)[:,None]<nk
    kill=same|(up&hair)|(up&isin(f,AC))|(up&isin(f,SK[:3])&stH)
    b[kill]=0
    # drop outline pixels left floating in the old hair area
    for _ in range(4):
        for y in range(max(0,nk)):
            for x in range(32):
                if b[y,x] in(1,2):
                    n=[(y+j,x+i) for j,i in((0,1),(1,0),(0,-1),(-1,0)) if 0<=y+j<32 and 0<=x+i<32]
                    if sum(b[q]>0 for q in n)<2: b[y,x]=0
    h=sh(helm(d),dx,dy);c=sh(cloth(d),dx+(1 if d==2 else 0),dy-(2 if d==2 else 0)) if cl else np.zeros((32,32),np.uint8)
    if d==1: o=b.copy();o[c>0]=c[c>0]
    else: o=c.copy();o[b>0]=b[b>0]
    o[h>0]=h[h>0]
    return clean(o),(sc,tot,dx,dy),b
D={'machbike':[0,1,2,0,0,1,1,2,2],'surfing':[0,0,1,1,2,2],'fieldmove':[0]*5,'fishing':[2]*4+[1]*4+[0]*4}
def build():
    out={}
    run=N[9:];out['normal']=FULL+[comp(f,[0,1,2,0,0,1,1,2,2][i])[0] for i,f in enumerate(run)]
    for k,ds in D.items(): out[k]=[comp(f,d)[0] for f,d in zip(rgb(k),ds)]
    return out
if __name__=='__main__':
    for i,f in enumerate(N[9:]): print('run',i,comp(f,[0,1,2,0,0,1,1,2,2][i])[1])
    for k,ds in D.items(): print(k,[comp(f,d)[1] for f,d in zip(rgb(k),ds)])
    O2=build()
    for g in('male','female'):
        W=Image.new('RGB',(12*132,6*132),(120,170,120));y=0
        for k,fs in O2.items():
            for r in ([fs[:9],fs[9:]] if k=='normal' else [fs]):
                for i,f in enumerate(r):
                    im=img(f,g).resize((128,128),0);W.paste(im,(i*132,y),im)
                y+=132
        W.save(f'act_{g}.png')
