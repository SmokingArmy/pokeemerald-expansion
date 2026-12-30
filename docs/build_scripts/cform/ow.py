from back import *
import go
from go import seg,sample
SRC={k:seg(k) for k in F}
def side(n,v,size):
    q,m=SRC[n,v];p=max(m.shape)/size;o=sample(q,m,p,P[n,v]);o=clean(np.pad(o,1))[1:-1,1:-1];return o
class S:                                             # 32x32, drawn on the left half and mirrored; colours by role
    def __init__(s,c):s.z=np.zeros((32,32),int);s.c=c
    def e(s,cx,cy,rx,ry,i,clip=False):
        y,x=np.mgrid[0:32,0:32];m=((x-cx)/rx)**2+((y-cy)/ry)**2<=1
        if clip:m&=s.z>0
        s.z[m]=s.c[i];return s
    def p(s,pts,i,clip=False):
        m=Image.new('1',(32,32));ImageDraw.Draw(m).polygon(pts,fill=1,outline=1);m=np.array(m)
        if clip:m&=s.z>0
        s.z[m]=s.c[i];return s
    def d(s,l,i):
        for x,y in l:
            if 0<=x<32 and 0<=y<32:s.z[y,x]=s.c[i]
        return s
    def mir(s):s.z[:,16:]=s.z[:,:16][:,::-1];return s
    def line(s,i='k'):
        b=s.z>0;o=nd.binary_dilation(b)&~b;s.z[o]=s.c[i];return s
# role -> palette index, for normal and cosmic
K={('bird','n'):dict(k=4,a=9,s=13,l=2,m=8,w=3,x=5,b=3,y=15,f=11,g=3,h=9,t=2,e=7),('bird','c'):dict(k=3,a=10,s=2,l=4,m=12,w=2,x=11,b=12,y=6,f=6,g=13,h=9,t=15,e=8),
('shroom','n'):dict(k=12,a=1,s=13,l=4,m=10,f=6,b=7,c=11,e=4,g=5,h=4),('shroom','c'):dict(k=2,a=4,s=8,l=1,m=9,f=6,b=10,c=3,e=14,g=15,h=14),
('gecko','n'):dict(k=3,a=4,s=2,l=9,m=14,f=13,b=11,e=3,g=5,h=5,t=9),('gecko','c'):dict(k=13,a=1,s=12,l=8,m=4,f=9,b=12,e=14,g=10,h=14,t=6),
('hare','n'):dict(k=1,a=4,s=3,l=2,m=8,f=2,b=10,e=1,g=7,h=2,t=12),('hare','c'):dict(k=2,a=3,s=5,l=1,m=14,f=1,b=7,e=2,g=8,h=11,t=14),
('ray','n'):dict(k=13,a=8,s=6,l=2,m=10,f=12,b=15,e=9,g=11,h=2,t=7),('ray','c'):dict(k=5,a=3,s=12,l=2,m=10,f=1,b=8,e=4,g=6,h=4,t=14)}
def bird(v,up,st):
    s=S(K['bird',v]);y=st
    s.e(16,17+y,8.6,8.6,'a');s.e(16,21+y,7.6,5.4,'m' if not up else 's');
    if not up:
        s.e(16,19+y,6,6.5,'l' if v=='n' else 'a');s.e(16,11+y,7.4,3.6,'h' if v=='n' else 'a')
        s.p([(12,13+y),(16,15+y),(16,18+y),(12,17+y)],'a' if v=='n' else 's')
        if v=='c':s.e(16,22+y,4.6,3.4,'t')
    else:s.e(16,13+y,7,5,'h' if v=='n' else 'a');s.e(16,20+y,6,5,'s');s.p([(15,23+y),(16,23+y),(16,28+y),(13,28+y)],'w')
    s.mir();s.p([(7,15+y),(9,17+y),(10,22+y),(7,24+y),(6,20+y)],'w');s.d([(8,22+y),(8,23+y),(9,22+y)],'x')
    if v=='c':
        s.p([(7,15+y),(3,12+y),(2,14+y),(5,19+y),(3,20+y),(6,23+y)],'x');s.d([(4,13+y),(6,17+y),(7,19+y)],'g')
        for a,b,c in((16,3,1),(13,5,1),(10,8,1)):s.p([(a,b+y),(a-1,b+6+y),(a+3,b+6+y)],'h')
        s.p([(14,9+y),(16,8+y),(16,11+y),(12,11+y)],'t')
    s.mir();s.line()
    if not up:
        s.d([(11,16+y),(11,17+y),(12,16+y),(12,17+y)],'k' if v=='n' else 'e');s.d([(11,16+y)],'e');s.p([(15,17+y),(16,17+y),(16,20+y)],'b');s.d([(14,18+y),(15,20+y),(14,17+y)],'k')
        if v=='c':s.d([(12,17+y)],'k')
    elif v=='c':s.d([(12,17+y),(13,18+y),(13,19+y),(14,20+y),(14,21+y)],'g')
    s.mir();L=[(12,27),(12,28),(12,29),(11,30),(13,30)];R_=[(31-a,b) for a,b in L]
    if st:L=[(12,28),(11,29),(13,29)]
    s.d([(a,b) for a,b in L],'k');s.d(R_,'k');s.d([(12,28),(19,28)],'y');return s.z
def shroom(v,up,st):
    s=S(K['shroom',v]);y=st
    for a,b in((6,25),(11,27)):s.e(a,b-(st if a==6 else 0),1.8,3,'c' if v=='c' else 'c')
    s.e(16,22+y,8,5,'f');s.mir();s.line();q=S(K['shroom',v]);q.e(16,18+y,12.6,11,'a');q.z[19+y:]=0;q.e(16,18+y,13,2.4,'a');q.e(16,19+y,12,2,'s',True)
    q.e(16,11+y,4,2.3,'l');q.e(8,15+y,2,1.8,'l');q.e(12,17+y,1.5,1,'m')
    q.mir()
    if v=='n':q.p([(3,18+y),(5,16+y),(9,17+y),(12,19+y),(9,20+y),(4,20+y)],'g',True)
    else:
        q.p([(20,7+y),(31,5+y),(31,14+y),(24,14+y),(20,11+y)],'k');q.z[(q.z==q.c['k'])&(np.add.outer(np.arange(32),-np.arange(32))<-12)]=0
        q.line();q.e(24,12+y,2.6,2.2,'g');q.d([(24,12+y),(23,12+y)],'h');q.d([(20,8+y),(20,9+y),(21,10+y),(20,11+y),(21,13+y),(21,14+y),(22,15+y),(24,15+y)],'g')
        f=S(K['shroom',v]);f.p([(21,3),(24,2),(26,3),(23,5)],'a');f.d([(23,4),(24,4)],'g');f.p([(28,7),(29,6),(29,9)],'m');f.line();m=(q.z==0)&(f.z>0);q.z[m]=f.z[m]
    if v=='n':q.line()
    m=q.z>0;s.z[m]=q.z[m]
    if not up:s.d([(12,22+y),(12,23+y),(19,22+y),(19,23+y)],'e')
    else:s.d([(14,23+y),(17,23+y),(15,23+y),(16,23+y)],'b')
    return s.z
def gecko(v,up,st):
    s=S(K['gecko',v]);y=0
    if not up:
        if v=='n':s.e(22,8,4.4,4.4,'t');s.e(22,8,1.4,1.6,'s');s.p([(17,12),(19,9),(21,12),(18,16)],'s')
        for a,b in((7,25-st),(24,25-1+st)):s.p([(a-3 if a<16 else a-1,b),(a+1 if a<16 else a+3,b-1),(a+1 if a<16 else a+3,b+2),(a-3 if a<16 else a-1,b+2)],'f')
        s.e(16,21,6.4,6,'b');s.e(16,24,4,3,'m');s.line();h=S(K['gecko',v]);h.e(16,15+st,8.4,6.4,'a');h.e(16,19+st,7,2.6,'m',True);h.e(16,11+st,4,1.6,'l',True);h.d([(11,13+st),(20,13+st),(12,12+st)],'l')
        if v=='c':
            for a,b,w in((16,2,2),(11,5,1),(21,5,1)):h.p([(a,b+st),(a-w,b+8+st),(a+w,b+8+st)],'f');h.d([(a,b+1+st),(a,b+2+st)],'h')
        h.line();m=h.z>0;s.z[m]=h.z[m];s.d([(a,b+st) for a in(9,10,11,20,21,22) for b in(13,14,15)],'k');s.d([(a,b+st) for a in(10,21) for b in(13,14)],'h')
        if v=='c':s.d([(14,22),(15,23),(15,24),(16,25),(17,25)],'g')
        s.d([(a,18+st) for a in range(12,20)],'b' if v=='n' else 's')
    else:
        s.e(16,11+st,7.6,6,'a');s.e(16,8+st,4,2,'l',True);s.d([(11,12+st),(20,11+st),(19,12+st)],'l');s.line();b=S(K['gecko',v])
        for a,c in((7,24-st),(24,23+st)):b.p([(a-3 if a<16 else a-1,c),(a+1 if a<16 else a+3,c-1),(a+1 if a<16 else a+3,c+2),(a-3 if a<16 else a-1,c+2)],'f')
        b.e(16,20,6.6,6,'s');b.e(16,18,4.4,4,'a',True);b.d([(13,17),(14,17),(18,20),(17,20)],'l');b.line();m=b.z>0;s.z[m]=b.z[m]
        t=S(K['gecko',v])
        if v=='n':t.p([(14,22),(17,22),(18,26),(15,28),(13,25)],'t');t.e(17,26,3.8,3,'t');t.e(17,26,1.2,1,'s');t.line()
        else:
            for a,b_,w in((16,9,2),(16,14,2),(16,19,1)):t.p([(a,b_-3),(a-w,b_+3),(a+w,b_+3)],'f');t.d([(a,b_-1),(a,b_)],'h')
            t.line();u=S(K['gecko',v]);u.e(16,25,2.4,1.6,'t');u.e(19,28,1.8,1.3,'t');u.e(23,30,1.3,.8,'t');u.line();m=u.z>0;t.z[m]=u.z[m];t.d([(11,18),(12,19),(12,20),(13,21),(20,19),(19,20),(19,21)],'g')
        m=t.z>0;s.z[m]=t.z[m]
    return s.z
def hare(v,up,st):
    s=S(K['hare',v]);y=st
    s.e(16,23,6.4,5.6,'s');s.e(16,24,4,4,'l' if not up and v=='n' else 'b');s.mir();s.line()
    f=S(K['hare',v]);f.e(12,29-(st),2.4,1.6,'f');f.e(19,29,2.4,1.6,'f');f.line();m=f.z>0;s.z[m]=f.z[m]
    h=S(K['hare',v]);h.e(16,14+y,7.4,5.6,'a')
    for a,b in((6,13),(6,16),(7,19)):h.p([(a,b+y),(a+5,b-2+y),(a+5,b+3+y)],'a')
    h.mir();ears=[(12,1,1)]+([(19,1,-1)] if v=='n' else [])
    for a,b,k in ears:h.e(a,b+5+y,2.1,5.6,'a');h.e(a,b+5+y,.8,3.6,'g')
    h.line()
    if v=='c':
        g=S(K['hare',v]);g.p([(19,8+y),(20,6+y),(22,7+y),(20,10+y)],'g');g.p([(22,3+y),(24,2+y),(24,5+y),(22,5+y)],'b');g.p([(26,1),(27,0),(27,2)],'b');g.line();m=(g.z>0)&(h.z==0);h.z[m]=g.z[m]
    m=h.z>0;s.z[m]=h.z[m]
    if not up:
        s.e(16,15+y,5.4,3.8,'l');s.d([(12,14+y),(12,15+y),(19,14+y),(19,15+y)],'e');s.d([(15,17+y),(16,17+y)],'b');s.e(16,20+y,5.4,1.6,'l' if v=='n' else 'm')
        if v=='c':s.e(16,24,2.4,2.4,'g');s.d([(15,24),(16,23),(16,24)],'h')
        else:s.d([(13,21+y),(18,21+y),(16,22+y)],'m')
    else:
        s.e(16,20+y,5.6,1.4,'l' if v=='n' else 'm');s.d([(13,14+y),(18,14+y),(16,15+y),(15,12+y)],'s');t=S(K['hare',v]);t.e(16,25,2.8,2.6,'t');t.line();m=t.z>0;s.z[m]=t.z[m]
        if v=='c':s.d([(18,10+y),(17,12+y),(18,13+y),(17,15+y),(18,17+y)],'g')
    if v=='c':
        g=S(K['hare',v]);g.p([(5,20),(7,18),(9,23),(7,24)],'g');g.d([(7,20)],'h');g.line();m=(g.z>0)&(s.z==0);s.z[m]=g.z[m]
    return s.z
def ray(v,up,st):
    s=S(K['ray',v]);y=0;w=st*2
    t=S(K['ray',v])
    if not up:t.p([(15,3),(17,3),(17,11),(15,11)],'b');t.p([(16,0),(18,2),(16,5),(14,2)],'t' if v=='n' else 'g')
    else:t.p([(15,20),(17,20),(17,27),(15,27)],'b');t.p([(16,25),(19,28),(16,31),(13,28)],'t' if v=='n' else 'g')
    t.line();s.z=t.z.copy();b=S(K['ray',v]);c=14
    b.p([(16,8),(9,10),(2,11+w),(1,15+w),(7,19),(12,22),(16,23)],'a');b.p([(2,12+w),(1,15+w),(7,19),(12,22),(12,20),(7,17),(3,14+w)],'l' if not up else 's')
    b.p([(16,9),(12,11),(11,16),(16,22)],'s' if up else 'a');b.e(16,20,4,2.6,'l' if not up and v=='n' else 'a',True);b.mir()
    if v=='c':                                       # the torn wing
        b.p([(19,13),(27,9+w),(31,6+w),(31,12+w),(27,17+w),(21,18)],'b');b.d([(20,13),(21,13),(22,12),(23,12),(24,11+w),(25,11+w),(26,10+w),(27,9+w),(28,8+w),(22,15),(23,15),(24,16+w)],'g')
    b.line();m=b.z>0;s.z[m]=b.z[m]
    if v=='n':s.d([(6,13+w),(7,13+w),(9,14),(24,13+w),(26,14+w),(22,13),(13,12),(18,13)],'g')
    else:s.d([(5,13+w),(8,14),(13,12),(26,13+w),(28,12+w)],'h');s.d([(17,10),(17,11),(18,12),(18,13)],'g')
    fin=S(K['ray',v]);fin.p([(16,9),(17,9),(17,14),(16,15),(15,13)] if up else [(16,5),(18,8),(17,12),(15,12)],'f');fin.line();m=fin.z>0;s.z[m]=fin.z[m]
    if not up:s.d([(12,17),(12,18),(19,17),(19,18)],'k' if v=='n' else 'h');s.d([(12,17),(19,17)],'h')
    return s.z
def center(o,bottom=31):
    z=np.zeros((32,32),int);h,w=o.shape;x=(32-w)//2;y=bottom-h;z[y:y+h,x:x+w]=o;return z
SZ=dict(bird=27,shroom=28,gecko=29,hare=30,rock=29,ray=30)
def bob(z,n):                                        # second step: walkers sink a row at the hip, floaters drift up
    if n in('rock','ray'):return np.vstack([z[1:],z[:1]*0])
    h=np.nonzero(z.any(1))[0];t=h[0];c=t+int((h[-1]-t)*.72);o=z.copy();o[t+1:c+1]=z[t:c];o[t]=0;return o
def sheet(n,v):
    L=center(side(n,v,SZ[n]));
    if n=='rock':
        D=L;q=side(n,v,SZ[n]);U=center(np.where(np.isin(q,(3,) if v=='c' else (11,)),{'n':3,'c':1}[v],q)) if 0 else D.copy()
        e=np.array(P[n,v]).sum(1);ys,xs=np.mgrid[0:32,0:32];br=np.isin(U,[int(e.argsort()[-1])+1,int(e.argsort()[-2])+1])&(ys>12)&(ys<22)&(abs(xs-15.5)<4.5);U[br]={'n':3,'c':1}[v]
        LL=L.copy();r=br;LL[r]={'n':3,'c':1}[v];yy,xx=np.nonzero(r);k=xx<16
        if k.any():LL[yy[k],np.clip(xx[k]-1,0,31)]=L[yy[k],xx[k]];LL[yy[~k],np.clip(xx[~k]-2,0,31)]=L[yy[~k],xx[~k]]
        fr=[D,bob(D,n),U,bob(U,n),LL,bob(LL,n)]
    else:
        f=globals()[n];fr=[f(v,0,0),f(v,0,1),f(v,1,0),f(v,1,1),L,bob(L,n)]
    return np.hstack(fr)
if __name__=='__main__':
    O={k:sheet(*k) for k in F};pickle.dump(O,open('/home/claude/w/cform/ow.pkl','wb'));Z=5
    W=Image.new('RGB',(192*Z+20+192*Z,6*33*Z),(110,170,110))
    for i,n in enumerate(N):
        for j,v in enumerate('nc'):
            z=O[n,v];a=np.full(z.shape+(3,),(110,170,110),np.uint8);a[z>0]=P[n,v][z[z>0]-1];W.paste(Image.fromarray(a).resize((192*Z,32*Z),0),(j*(192*Z+20),i*33*Z))
    W.save('/tmp/fr/ow.png')
