from fin2 import *
from done import holes
def pat(g,L):
    for y,x,s in L:
        for i,c in enumerate(s):
            if c!=' ':g[y,x+i]=D_[c]
D_={c:i for i,c in enumerate(CH)}
def smooth(g,y0,y1):
    """quiet cloth: lone pixels join the tone around them; stray black dots inside a leg become dark cloth"""
    for _ in range(3):
        n=g.copy()
        for y in range(y0,y1):
            for x in range(1,g.shape[1]-1):
                v=g[y,x]
                if v not in(OUT,C1,C2,C3,W,T1,H1,H2,H3):continue
                q=g[y-1:y+2,x-1:x+2] if y+2<=g.shape[0] else g[y-1:,x-1:x+2]
                if (q==0).any():continue
                c4=[g[y-1,x],g[min(y+1,g.shape[0]-1),x],g[y,x-1],g[y,x+1]]
                cl=[t for t in q.ravel() if t in(C1,C2,C3)]
                if len(cl)<5:continue
                same=(q==v).sum()-1
                if v in(OUT,) and c4.count(OUT)<=1 and same<=2:n[y,x]=C1
                elif v in(C1,C2,C3) and same<=2:n[y,x]=max((C1,C2,C3),key=cl.count)
                elif v in(W,T1,H1,H2,H3) and same<=1:n[y,x]=max((C1,C2,C3),key=cl.count)
        g=n
    return g
def clean(w):
    g=np.load(w+'big.npy');neck=21 if w=='b' else 25
    for y in range(g.shape[0]):
        for x in range(g.shape[1]):
            v=g[y,x]
            if y<neck:g[y,x]=HR.get(v,v)
            else:
                g[y,x]=CL.get(v,v)
                if w=='g' and x<10 and y<34 and v in(H1,H2,H3):g[y,x]=W
    if w=='b':
        pat(g,[(14,17,'1h000hHHh000zh0'),(15,17,'1khW00HH00Whyh0'),(16,17,'0khWaHHHHaWhkh0'),(17,17,'0kHHHHHHHHHHh0'),(18,23,'kk')])
        legs,shoe=48,73
    else:
        pat(g,[(16,20,'yyyy22hyyyyk'),(17,20,'y00yHhHy00yk'),(18,20,'yW0yyyyy0Wyh'),(19,20,'yWayHHHyaWyh'),(20,20,'yyyyHHHyyyyh'),(22,24,'kk'),(24,21,'0')])
        legs,shoe=52,78
    for y in range(neck,legs):                    # jacket: only the zip and pull stay bright white
        for x in range(12,g.shape[1]):
            if g[y,x]==W and not(23<=x<=26 and y<36):g[y,x]=C3
    g=holes(g);g=smooth(g,neck+3,shoe)
    # thigh pockets
    P=[(53,15),(53,30)] if w=='b' else [(57,16),(57,31)]
    for (y,x),s in zip(P,(-1,1)):
        for j in range(6):
            sx=x-(j//3 if s<0 else -(j//3))
            for i in range(4):
                if g[y+j,sx+i] in(C1,C2,C3,OUT) and g[y+j,sx+i]!=0 and (g[y+j,sx+i]!=OUT):g[y+j,sx+i]=C3 if j==1 else C1 if (i in(0,3) or j in(0,5)) else C2
    # soles and shoes: white sole, accent upper, no stray cloth
    for y in range(shoe,g.shape[0]):
        for x in range(1,g.shape[1]-1):
            if g[y,x] in(C1,C2,C3,H1,H2,H3) and y>shoe+2:g[y,x]=T1 if y<g.shape[0]-3 else W
    # one unbroken zip, no lone accent dots on the cloth
    zx,z0,z1=(24,31,45) if w=='b' else (26,36,49)
    g[z0:z1,zx]=T3
    for y in range(neck+3,legs):
        for x in range(1,g.shape[1]-1):
            if g[y,x] in(T1,T2,T3) and x!=zx:
                q=g[y-1:y+2,x-1:x+2]
                if np.isin(q,(T1,T2,T3)).sum()<=2 and not(y>legs-14):g[y,x]=C3
    for x in range(26,36):
        for y in range(24,30):
            if w=='b' and g[y,x] in(T1,T2,T3) and x>29:g[y,x]=C3
    if w=='g':
        for y in range(18,25):
            for x in range(38,45):
                if g[y,x]==W:g[y,x]=T3
    for _ in range(2):                            # outline bumps
        p=np.pad(g>0,1);n=p[:-2,1:-1].astype(int)+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:]
        m=(g==OUT)&(n<=1);m[:26]=False;g[m]=0
    if w=='g':g[29,0]=0
    return holes(g)
def short(g,w,target=64):
    """same head, arms and shoes; rows come out of the waist and legs"""
    lo,hi=((32,45),(52,72)) if w=='b' else ((36,49),(56,77))
    g=g.copy();n=g.shape[0]-target;nt=n//3+(1 if w=='g' else 0)
    def cut(g,a,b,k):
        for _ in range(k):
            c=[((g[y]!=g[y+1]).sum()+(.6*abs(y-(a+b)/2)/(b-a)),y) for y in range(a,b)]
            y=min(c)[1];g=np.delete(g,y,0);b-=1
        return g
    k=3 if w=='g' else 0
    g=cut(g,hi[0],hi[1],n-nt-k);g=cut(g,lo[0],lo[1],nt);g=cut(g,2,12,k);o=np.zeros((64,64),int);x=(64-g.shape[1])//2;o[:,x:x+g.shape[1]]=g;return o
if __name__=='__main__':
    PL={'b':BOY,'g':GIRL};W_=Image.new('RGB',(1560,1040),(120,168,200));x=0
    for w in 'bg':
        g=clean(w);s=short(g,w);np.save(w+'full.npy',g);np.save(w+'short.npy',s);c=lambda a:Image.fromarray(np.array(PL[w],np.uint8)[a])
        W_.paste(c(g).resize((g.shape[1]*12,g.shape[0]*12),0),(x,0));x+=g.shape[1]*12+10
        W_.paste(c(s).resize((256,256),0),(x-60,0) if 0 else (x,0 if w=='b' else 300)) if 0 else None
    for i,w in enumerate('bg'):W_.paste(Image.fromarray(np.array(PL[w],np.uint8)[np.load(w+'short.npy')]).resize((448,448),0),(1090,i*470))
    W_.save('/tmp/fr/f3.png')
