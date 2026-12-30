from pal import *
def taper(pts,w):
    """tapered strand polygon through pts (list), max half width w"""
    P=np.array(pts,float);t=np.linspace(0,1,len(P));u=np.linspace(0,1,24)
    X=np.interp(u,t,P[:,0]);Y=np.interp(u,t,P[:,1])
    dx=np.gradient(X);dy=np.gradient(Y);n=np.hypot(dx,dy);wd=w*np.sin(np.pi*np.clip(u*.8+.12,0,1))
    a=list(zip(X-dy/n*wd,Y+dx/n*wd));b=list(zip(X+dy/n*wd,Y-dx/n*wd));return a+b[::-1]
def strand(g,ok,pts,w,light=-1):
    hh,ww=g.shape
    m=poly(taper(pts,w),ww,hh,96)&ok
    c=poly(taper(pts,w*.5),ww,hh,60)&m
    g[m]=T2;g[c]=T3;return m
def spike(g,H,a,b,tip,cu=.5):
    hh,ww=g.shape
    m=poly([a,tip,b],ww,hh,90);new=m&~H
    lo=poly([((a[0]+b[0])/2,(a[1]+b[1])/2),tip,b],ww,hh,90)
    t=new|(m&(g==OUT))|(m&(g==H1))
    g[t]=H3;g[t&lo]=H2;H|=m
def ray(g,H,c,ang,r,w,base=9):
    a=np.radians(ang);u=np.array([np.cos(a),-np.sin(a)]);v=np.array([u[1],-u[0]]);c=np.array(c,float)
    p,q=c+u*base+v*w,c+u*base-v*w
    if p[1]>q[1]:p,q=q,p
    spike(g,H,tuple(p),tuple(q),tuple(c+u*r))
def dots(g,d,L):
    for (x,y),v in L.items():
        if 0<=x+d[0]<g.shape[1]:g[y+d[1],x+d[0]]=v
EYEB={(41,44):S1,(42,44):OUT,(43,44):OUT,(41,45):OUT,(42,45):W,(43,45):OUT,(41,46):S1,(42,46):W,(43,46):OUT,(41,47):S1,(42,47):W,(43,47):OUT,(42,48):W,(43,48):T2,(42,49):S2,(43,49):S2}
EYEG={(41,44):S1,(42,44):S1,(41,45):OUT,(42,45):OUT,(43,45):OUT,(40,45):OUT,(41,46):OUT,(42,46):W,(43,46):OUT,(41,47):S2,(42,47):W,(43,47):OUT,(41,48):S2,(42,48):W,(43,48):T2,(41,49):S2,(42,49):S2,(43,49):S2}
EYEBF={(42,17):S2,(43,16):S0,(44,16):S0,(36,17):S1,(37,17):OUT,(38,17):OUT,(37,18):OUT,(38,18):W,(37,19):T2,(38,19):W,(43,17):OUT,(44,17):OUT,(43,18):OUT,(44,18):W,(43,19):T2,(44,19):W}
EYEGF={(40,15):OUT,(41,15):OUT,(42,15):OUT,(41,16):OUT,(42,16):W,(43,16):S2,(41,17):T2,(42,17):W,(46,15):S2,(47,15):OUT,(48,15):OUT,(47,16):OUT,(48,16):W,(47,17):T2,(48,17):W,(46,17):S2}
def outline(g,H):
    s=g>0;p=np.pad(s,1);inn=p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]
    g[H&s&~inn]=OUT
def despur(g,rows):
    for _ in range(3):
        p=np.pad(g>0,1);n=p[:-2,1:-1].astype(int)+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:]
        m=(g==OUT)&(n<=1);m[rows:]=0
        if not m.any():break
        g[m]=0
def boyback(g,H,d):
    dx,dy=d;f=lambda *P:[(x+dx,y+dy) for x,y in P]
    dots(g,d,EYEB)
    c=(35+dx,41+dy)
    for an,r,w in((62,16,3.5),(84,16.5,3.5),(122,18.5,4),(146,20,4.2),(170,20.5,4)):ray(g,H,c,an,r,w)
    outline(g,H)
    ok=H&(g!=OUT)
    strand(g,ok,f((42,37),(45,40),(47.5,43.5),(49.5,48.5)),1.45)
    strand(g,ok|(H&(g==OUT)),f((39.5,37),(37.2,40.5),(36.6,44),(38,49)),1.45)
def girlback(g,H,d,k):
    dx,dy=d;f=lambda *P:[(x+dx,y+dy) for x,y in P]
    dots(g,d,EYEG)
    outline(g,H)
    ok=H&(g!=OUT)
    strand(g,ok|(H&(g==H1)),f((40,33),(37,36),(35.5,40),(37,45),(38,49)),2)
    ys,xs=np.where(H);tail=(xs<20.5+dx)&(ys>43+dy)
    ax,ay=20+dx,47+dy;r=np.hypot(xs-ax,ys-ay);mx=r[tail].max()
    for y,x,q,t in zip(ys,xs,r,tail):
        if t and g[y,x]!=OUT and q>mx*.55:g[y,x]={H3:T3 if q>mx*.72 else T2,H2:T2,H1:T1}.get(g[y,x],g[y,x])
    # hair tie
    for x,y,c in((19,45,OUT),(20,45,T2),(19,46,T3),(20,46,T3),(18,47,OUT),(19,47,T3),(20,47,T2),(19,48,T2),(20,48,T2),(20,49,T1)):
        X,Y=x+dx,y+dy
        if 0<=X<g.shape[1]:g[Y,X]=c
def squash(g,target,lo,hi):
    ys=np.where((g>0).any(1))[0];g=g[ys[0]:ys[-1]+1];lo-=ys[0];hi-=ys[0]
    while g.shape[0]>target:
        n=[((g[y]!=g[y+1]).sum(),y) for y in range(lo,min(hi,g.shape[0]-7))]
        y=min(n)[1];g=np.delete(g,y,0);hi-=1
        lo,hi=(lo,hi)
    return g
def fit(g):
    xs=np.where((g>0).any(0))[0];g=g[:,xs[0]:xs[-1]+1];o=np.zeros((64,64),int);x=(64-g.shape[1])//2
    o[64-g.shape[0]:,x:x+g.shape[1]]=g;return o
def boyfront():
    (g,),(H,)=build('mf');dots(g,(0,0),EYEBF)
    c=(41,16)
    for an,r,w in((22,13.5,2.6),(48,14,2.8),(74,13,2.6),(102,12,2.8),(130,14.5,2.8),(156,15,2.8),(180,14,2.4)):ray(g,H,c,an,r,w,6.5)
    outline(g,H)
    ok=(H&(g!=OUT));skin=np.isin(g,(S1,S2))&(np.arange(80)[:,None]<16)
    strand(g,ok|skin,[(37.5,10.5),(35.3,13),(34.2,16),(34.5,20)],1.25)
    strand(g,ok|skin,[(42.5,9.5),(45,12),(46.6,15),(46.6,19.5)],1.25)
    strand(g,ok|skin,[(42.5,9.5),(41,12),(39,15)],1.1)
    despur(g,20)
    return g
def girlfront():
    (g,),(H,)=build('ff');dots(g,(0,0),EYEGF);outline(g,H)
    ok=(H&(g!=OUT));skin=np.isin(g,(S1,S2))&(np.arange(80)[:,None]<13)
    strand(g,ok|skin,[(43,7.5),(39,9.5),(36.5,12.5),(35.5,17)],1.7)
    ys,xs=np.where(H)
    for y,x in zip(ys,xs):
        if x<35 and y>=15 and g[y,x]!=OUT:g[y,x]={H3:T3,H2:T2,H1:T1}.get(g[y,x],g[y,x])
    for x,y,c in((35,6,T3),(36,6,T2),(34,7,T3),(35,7,T2),(34,8,T2),(35,8,T1),(33,9,T2),(34,9,T1)):g[y,x]=c
    return g
CX={'mb':[2,1,4,15],'fb':[8,0,5,14]};CY={'mb':26,'fb':30}
def backs(k):
    G,HH=build(k);o=[]
    a=np.argwhere(HH[0])
    for i in range(4):
        # head offset from the matching front fringe
        b=HH[i];best=None
        A=(HH[0][36:50,30:52])
        for dy in range(-4,8):
            for dx in range(-20,24):
                x0=30+dx
                if x0<0 or x0+22>87:continue
                n=((G[0][36:50,30:52]==G[i][36+dy:50+dy,x0:x0+22])&A).sum()
                if best is None or n>best[0]:best=(n,dx,dy)
        d=best[1:]
        (boyback(G[i],HH[i],d) if k=='mb' else girlback(G[i],HH[i],d,i))
        despur(G[i],48)
        # hand ball keeps white; crop
        c=CX[k][i];o.append(G[i][CY[k]:CY[k]+64,c:c+64])
    return o
def lines(g):
    return g
if __name__=='__main__':
    B={'mb':(backs('mb'),BOY),'fb':(backs('fb'),GIRL)}
    F={'mf':(fit(squash(boyfront(),64,48,68)),BOY),'ff':(fit(squash(girlfront(),64,44,68)),GIRL)}
    from PIL import Image
    W_=Image.new('RGB',(1880,1420),(24,28,40))
    def put(g,x,y,z,p):
        q=np.array([(120,150,170)]+p[1:],np.uint8);W_.paste(Image.fromarray(q[g]).resize((g.shape[1]*z,g.shape[0]*z),0),(x,y))
    for r,(k,(L,p)) in enumerate(B.items()):
        for i,g in enumerate(L):put(g,10+i*330,10+r*330,5,p)
    put(F['mf'][0],10,680,11,BOY);put(F['ff'][0],730,680,11,GIRL);W_.crop((0,0,1450,1400)).save('/tmp/fr/fin.png')
    import pickle;pickle.dump((B,F),open('fin.pkl','wb'))

    from PIL import Image as I
    def save(g,pal,p):
        im=I.fromarray(g.astype(np.uint8),'P');im.putpalette(sum(map(list,pal),[])+[0]*(768-48));im.save(p,bits=4)
    R='/home/claude/repo/graphics/trainers/'
    for n,b,f,p in(('brendan','mb','mf',BOY),('may','fb','ff',GIRL)):
        save(np.concatenate(B[b][0]),p,R+'back_pics/%s.png'%n);save(F[f][0],p,R+'front_pics/%s.png'%n)
