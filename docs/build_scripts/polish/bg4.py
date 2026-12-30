"""Battle backgrounds: Mountain Road, Crystal Cavern, Emberline, Neon City streets"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w'];ARG=sys.argv[1:];sys.argv=['x']
from arenas import *
import env
c8=lambda h:tuple(v//8*8 for v in C(h))
SP=((176,67,62,13),(62,114,68,16))
TX=np.arange(W)*2*np.pi/256
def ridge(base,amp,sd,ks):
    r=np.random.RandomState(sd);f=sum(np.sin(TX*k+r.rand()*6.3)*amp/(1+k*.3) for k in ks);return base+f
def stone(sd,cw,ch,P=64,Q=64):                                   # weathered rock: cells with a dark crack below right and a lit edge above left
    r=np.random.RandomState(sd);pts=[((i+r.uniform(.15,.85))*cw+(j%2)*cw/2,(j+r.uniform(.2,.8))*ch) for j in range(Q//ch) for i in range(P//cw)]
    y,x=np.mgrid[0:Q,0:P];D=[]
    for px,py in pts:
        dx=(x-px+P/2)%P-P/2;dy=(y-py+Q/2)%Q-Q/2;D.append(np.hypot(dx/cw,dy/ch))
    L=np.argmin(D,0);dn=np.roll(L,-1,0)!=L;rt=np.roll(L,-1,1)!=L;up=np.roll(L,1,0)!=L;lf=np.roll(L,1,1)!=L
    o=np.zeros((Q,P),int);o[up|(lf&(y%3>0))]=1;o[dn|rt]=-1;return np.tile(o,(H//Q+1,W//P))
def rag(q,x,y):return q+.02*np.sin(x*1.3)+.018*np.sin(x*.47+y)+.012*np.sin(x*2.9+y*2)
def pad(a,cols,crumb=None):                                      # a worn patch of ground with a lit rim and a thick shadow side
    dk,side,rim,top,mid=[c8(q) for q in cols]
    for cx,cy,rx,ry in SP:
        for y in range(cy-ry-3,min(H,cy+ry+8)):
            for x in range(cx-rx-5,cx+rx+6):
                if x<0:continue
                q=rag(np.hypot((x-cx)/rx,(y-cy)/ry),x,y);q2=rag(np.hypot((x-cx)/rx,(y-cy-4)/ry),x,y)
                if q<.62 and np.sin(x*.55+y*1.9)+np.sin(x*.23-y*1.1)>.9:a[y,x]=mid
                elif (q<.5 or (1-q)*np.hypot(x-cx,y-cy)/q>2.6):a[y,x]=top
                elif q<1:a[y,x]=rim if y<cy+ry*.45 else dk
                elif q2<1:a[y,x]=side
                elif q2<1.05 and y>cy:a[y,x]=dk
def both(d,f):
    for bx in(-256,0,256,512):f(d,bx)
def rock(d,X,Y,w,h,cols):                                        # a boulder with three faces
    k,dk,md,lt=[c8(q) for q in cols];P=[(X-w,Y),(X-w*.8,Y-h*.6),(X-w*.25,Y-h),(X+w*.45,Y-h*.85),(X+w*.95,Y-h*.35),(X+w,Y)]
    d.polygon([(x+(1 if x>X else -1),y+(1 if y>=Y else -1)) for x,y in P],fill=k);d.polygon(P,fill=md);d.polygon([P[1],P[2],P[3],(X-w*.05,Y-h*.55)],fill=lt);d.polygon([P[3],P[4],P[5],(X+w*.4,Y),(X+w*.1,Y-h*.5)],fill=dk)
def mountain():
    a=np.zeros((H,W,3),np.uint8);yy=np.arange(H)[:,None]
    for y0,c in((0,'78b8e8'),(14,'90c8f0'),(26,'a8d8f8'),(36,'c8e8f8')):a[y0:]=c8(c)
    for y,c in((13,'90c8f0'),(25,'a8d8f8'),(35,'c8e8f8')):a[y,::2]=c8(c)
    I=Image.fromarray(a);d=ImageDraw.Draw(I)
    def cl(d,bx):
        for cx,cy,s in((70,9,.8),(196,14,1.),(128,20,.6)):
            for dx,dy,q in((-14,2,7),(-4,-2,9),(8,0,8),(17,3,5)):ell(d,bx+cx+dx*s,cy+dy*s,q*s,q*s*.7,c8('f0f8f8'))
    both(d,cl)
    def peaks(d,bx):                                              # snow on the far summits
        for X,Y,w in((20,10,40),(112,5,52),(214,12,44),(160,20,34),(66,22,30)):
            X+=bx;d.polygon([(X-w,52),(X,Y),(X+w,52)],fill=c8('90a0c0'));d.polygon([(X,Y),(X+w,52),(X+w*.2,52),(X+w*.12,Y+14)],fill=c8('7888b0'))
            q=(52-Y)*.32;s=w/(52-Y);d.polygon([(X,Y),(X-q*s,Y+q),(X-q*s*.55,Y+q*.75),(X-q*s*.2,Y+q*1.25),(X+q*s*.25,Y+q*.8),(X+q*s*.6,Y+q*1.2),(X+q*s,Y+q)],fill=c8('f0f8f8'));d.polygon([(X,Y),(X+q*s*.25,Y+q*.8),(X+q*s*.6,Y+q*1.2),(X+q*s,Y+q)],fill=c8('c8d8e8'))
    both(d,peaks);a=np.array(I)
    ST=stone(2,16,8);h=ridge(36,5,4,(2,3,7));hh=ridge(44,2,7,(3,5,11))
    for x in range(W):                                            # brown hills, then a cliff with its layers
        a[int(h[x]):58,x]=c8('a88868');a[int(h[x]),x]=c8('c8a880')
        if np.sin(TX[x]*40+np.sin(TX[x]*7)*3)>.6:a[int(h[x])+3:58,x]=c8('987858')
        t=int(hh[x]);a[t:58,x]=c8('805c40');a[t:t+2,x]=c8('98c050');a[t+2,x]=c8('609038')
        for y in range(t+3,57):
            v=ST[y,x];a[y,x]=c8('a07850') if v>0 else c8('604430') if v<0 else c8('805c40')
    a[56:58]=c8('604430')
    for y in range(58,H):                                         # sandy ground, stripes follow the slope
        for x in range(W):
            v=np.sin(TX[x]*5+y*.6)+np.sin(TX[x]*13-y*1.2);a[y,x]=c8('c8a478') if v>1.35 else c8('d8b888') if v>-1.3 else c8('e0c498')
    I=Image.fromarray(a);d=ImageDraw.Draw(I);R_=('503828','886040','b08860','d8b890')
    def th(d,bx):
        for X,Y,w,q in((12,66,12,12),(96,62,8,8),(246,68,13,14),(158,58,5,5)):ell(d,bx+X+3,Y+1,w+3,2,c8('a88868'));rock(d,bx+X,Y,w,q,R_)
        for X,Y in((40,70),(110,84),(232,90),(6,92),(148,100),(196,102)):
            ell(d,bx+X,Y+1,7,2,c8('b0c860'))
            for k in(-4,-1,2,5):d.line((bx+X+k,Y,bx+X+k+(1 if k>0 else -1),Y-4),fill=c8('80a840' if k%2 else '609038'))
        for X,Y in((78,74),(128,92),(242,104),(20,82),(214,86)):d.line((bx+X,Y,bx+X+2,Y),fill=c8('a88868'));d.point((bx+X+1,Y-1),fill=c8('f0d8b0'))
    both(d,th);a=np.array(I);pad(a,('805c40','a07850','f0d8b0','e0c498','c8a478'));return a
def crystal(d,X,Y,h,w,hue,glow):
    K,dk,md,lt=[c8(q) for q in hue]
    for g,cc in((w+15,glow[0]),(w+8,glow[1])):ell(d,X,Y,g,max(2,g//4),c8(cc))
    for lean,dx,hh in((-.32,-w*1.05,h*.6),(.34,w*1.05,h*.68),(-.1,-w*.45,h*.82),(.05,w*.15,h)):
        q=w*.52;tx=X+dx+lean*hh;b=X+dx*.8
        d.polygon([(b-q-1,Y+1),(tx-q-1,Y-hh*.8),(tx+lean*4,Y-hh-1),(tx+q+1,Y-hh*.8),(b+q+1,Y+1)],fill=K);d.polygon([(b-q,Y),(tx-q,Y-hh*.79),(tx+lean*4,Y-hh),(tx+q,Y-hh*.79),(b+q,Y)],fill=md);d.polygon([(b-q,Y),(tx-q,Y-hh*.79),(tx+lean*4,Y-hh),(tx-q*.1,Y-hh*.72),(b-q*.1,Y)],fill=lt);d.polygon([(b+q*.45,Y),(tx+q*.45,Y-hh*.77),(tx+q,Y-hh*.79),(b+q,Y)],fill=dk)
def cavern():
    a=np.full((H,W,3),0,np.uint8);a[:]=c8('201828')
    for (b,amp,sd,ks,c1,c2,cd) in((6,4,1,(1,3,6),'302838','40344a','281e30'),(20,6,3,(2,5,9),'483c44','5c4c54','382e38')):
        f=ridge(b,amp,sd,ks);ST=stone(sd,16 if sd==1 else 21.4 and 16,8 if sd==1 else 16)
        for x in range(W):
            y0=max(0,int(f[x]));a[y0:58,x]=c8(c1);a[y0:y0+2,x]=c8(c2)
            for y in range(y0+2,58):
                v=ST[y,x]
                if v>0:a[y,x]=c8(c2)
                elif v<0:a[y,x]=c8(cd)
    a[50:55]=c8('183c60')                                          # the underground lake at the back
    a[50]=c8('58a0c0')
    for x in range(W):
        for y in(51,53):
            if np.sin(TX[x]*14+y*2)>.55:a[y,x]=c8('3878a0')
    a[55:57]=c8('201828')
    for y in range(57,H):
        for x in range(W):v=np.sin(TX[x]*6+y*.7)+np.sin(TX[x]*14-y*1.3);a[y,x]=c8('5c4c54') if v>1.45 else c8('483c44') if v>-1.2 else c8('40344a')
    I=Image.fromarray(a);d=ImageDraw.Draw(I)
    P=('301850','6838a8','9860d8','d8b0f8');M=('501838','a83070','e05898','f8b0d0')
    def st(d,bx):
        for X,l in((8,14),(30,9),(74,17),(140,12),(168,8),(206,16),(236,10)):d.polygon([(bx+X-5,0),(bx+X+5,0),(bx+X+1,l),(bx+X,l)],fill=c8('483c44'));d.line((bx+X-3,0,bx+X,l-2),fill=c8('5c4c54'))
        for X,Y,h,w,hu,g in((112,52,34,8,P,('30284c','44306c')),(226,53,24,6,P,('30284c','44306c')),(38,53,20,5,M,('40243c','5c2c4c')),(160,53,13,3,M,('40243c','5c2c4c'))):crystal(d,bx+X,Y,h,w,hu,g)
        # the old cart track runs along the lake
        for X in range(0,256,12):d.rectangle((bx+X,59,bx+X+5,62),fill=c8('6c4c34'));d.line((bx+X,62,bx+X+5,62),fill=c8('382820'))
        d.line((bx,59,bx+255,59),fill=c8('b0b4c0'));d.line((bx,60,bx+255,60),fill=c8('585c6c'));d.line((bx,62,bx+255,62),fill=c8('b0b4c0'));d.line((bx,63,bx+255,63),fill=c8('201828'))
        for X,Y,w,q in((14,72,9,9),(244,76,11,11)):ell(d,bx+X+3,Y+1,w+3,2,c8('382e38'));rock(d,bx+X,Y,w,q,('201828','40344a','70606c','a090b8'))
        crystal(d,bx+116,88,9,3,P,('30284c','44306c'));crystal(d,bx+216,96,8,3,M,('40243c','5c2c4c'))
    both(d,st);r=np.random.RandomState(6)
    for _ in range(20):
        i,y=r.randint(0,256),r.randint(4,46);[d.point((i+q,y),fill=c8('d8b0f8')) for q in(0,256)]
    a=np.array(I);pad(a,('201828','40344a','a090b8','70606c','5c4c54'));return a
def ember():
    a=np.zeros((H,W,3),np.uint8)
    for y0,c in((0,'582838'),(9,'783440'),(18,'a04840'),(27,'c86840')):a[y0:]=c8(c)
    for y,c in((8,'783440'),(17,'a04840'),(26,'c86840')):a[y,::2]=c8(c)
    ST=stone(4,16,16);S2=stone(7,16,8);h=ridge(14,6,5,(1,3,7));h2=ridge(26,3,9,(2,5,9))
    for x in range(W):                                              # the crater wall, two steps of it
        a[int(h[x]):58,x]=c8('5c3838');a[int(h[x]):int(h[x])+2,x]=c8('805048')
        for y in range(int(h[x])+2,58):
            if ST[y,x]<0:a[y,x]=c8('482c30')
        t=int(h2[x]);a[t:58,x]=c8('70443c');a[t:t+2,x]=c8('a87860')
        for y in range(t+2,58):
            v=S2[y,x]
            if v>0:a[y,x]=c8('8c5848')
            elif v<0:a[y,x]=c8('503030')
    LV=[c8(q) for q in('b02818','e85020','f89028','f8d048','f8f0a0')]
    for bx in(0,256):                                               # falls into a lake of lava
        for X,w in((40,9),(118,14),(228,10)):
            for x in range(X-w-2,X+w+3):
                xx=bx+x;top=int(h2[xx%W])+1 if w<14 else int(h[xx%W])+1
                for y in range(top,50):
                    e=abs(x-X)/w;v=np.sin(x*1.7)+.7*np.sin(x*.8+y*.16)
                    a[y,xx%W]=c8('401820') if e>1.12 else LV[0] if e>.95 else LV[4] if v>1.25 else LV[3] if v>.35 else LV[2] if v>-.7 else LV[1]
    for x in range(W):
        for y in range(47,57):
            v=np.sin(TX[x]*9+y*1.1)+np.sin(TX[x]*4-y*.8+1);a[y,x]=LV[4] if v>1.6 else LV[3] if v>.8 else LV[2] if v>-.7 else LV[1]
        a[46,x]=LV[0];a[57,x]=LV[0];a[58,x]=c8('401820')
    for y in range(59,H):                                           # ash and basalt
        for x in range(W):
            v=np.sin(TX[x]*5+y*.6)+np.sin(TX[x]*12-y*1.2);a[y,x]=c8('8c5c50') if v>1.4 else c8('7c4c44') if v>-1.2 else c8('70443c')
    I=Image.fromarray(a);d=ImageDraw.Draw(I)
    def th(d,bx):
        for X,Y,L in((92,74,20),(222,86,18),(2,90,16),(146,96,20)):  # cracks that still glow
            pts=[(bx+X+i*5,Y+(-2,1,-1,2,0)[i%5]) for i in range(L//4)];d.line(pts,fill=LV[0],width=3);d.line(pts,fill=LV[2])
        for X,Y,w,q in((14,68,12,13),(98,64,8,8),(246,70,12,13)):ell(d,bx+X+3,Y+1,w+3,2,c8('503030'));rock(d,bx+X,Y,w,q,('281820','482c30','70443c','a87860'))
    both(d,th);r=np.random.RandomState(3)
    for _ in range(26):
        i,y=r.randint(0,256),r.randint(3,44);[d.point((i+q,y),fill=LV[3]) for q in(0,256)]
    a=np.array(I);pad(a,('401820','583840','f89028','a08080','8c7074'));return a
def street():
    a=np.zeros((H,W,3),np.uint8);a[:]=c8('100c28')
    for y0,c in((0,'100c28'),(14,'201440'),(26,'381858'),(36,'582068')):a[y0:]=c8(c)
    for y,c in((13,'201440'),(25,'381858'),(35,'582068')):a[y,::2]=c8(c)
    I=Image.fromarray(a);d=ImageDraw.Draw(I);PK,CY,YE=c8('f048a8'),c8('48d8f8'),c8('f0c048');r=np.random.RandomState(8)
    S=[(r.randint(0,256),r.randint(1,30),r.randint(3)) for _ in range(26)]
    far=[(i*13+r.randint(-3,3),r.randint(9,30),r.randint(8,13)) for i in range(20)];win=[(r.randint(0,99),) for _ in range(900)]
    near=((0,20,40,PK),(46,30,34,CY),(84,12,30,YE),(122,24,42,PK),(170,16,34,CY),(210,26,40,YE))
    def city(d,bx):
        for x,y,c in S:d.point((bx+x,y),fill=(c8('a4b0cc'),c8('f8f8f8'),c8('8878c8'))[c])
        for X,Y,w in far:d.rectangle((bx+X,Y,bx+X+w,50),fill=c8('28205c'));[d.point((bx+X+i,j),fill=c8('6858b8')) for i in range(2,w-1,3) for j in range(Y+3,48,4) if (X*7+i*3+j*5)%4<2]
        for n,(X,Y,w,c) in enumerate(near):
            Z=bx+X;d.rectangle((Z-1,Y-1,Z+w+1,50),fill=c8('100c18'));d.rectangle((Z,Y,Z+w,50),fill=c8('383850'));d.rectangle((Z,Y,Z+2,50),fill=c8('585c7c'));d.rectangle((Z+w-2,Y,Z+w,50),fill=c8('282838'));d.line((Z,Y,Z+w,Y),fill=c)
            for j in range(Y+5,40,6):
                for i in range(6,w-5,6):d.rectangle((Z+i,j,Z+i+2,j+2),fill=(YE if (n+i+j)%5<2 else c8('282838')))
        for X,Y,w,c in((10,41,28,CY),(52,41,24,PK),(128,41,30,CY),(174,41,24,YE),(214,41,30,PK)):  # shop signs
            Z=bx+X;d.rectangle((Z,Y,Z+w,Y+7),fill=c8('100c18'));d.rectangle((Z+1,Y+1,Z+w-1,Y+6),outline=c);[d.line((Z+q,Y+3,Z+q+2,Y+4),fill=c) for q in range(4,w-4,5)]
        for X,Y,c in((60,24,PK),(150,18,CY)):                      # flying cars with their light trails
            Z=bx+X;d.line((Z+12,Y+1,Z+34,Y+1),fill=c);d.rectangle((Z,Y,Z+12,Y+3),fill=c8('100c18'));d.rectangle((Z+1,Y,Z+11,Y+2),fill=c8('a4b0cc'));d.rectangle((Z+3,Y-2,Z+8,Y),fill=c8('585c7c'));d.point((Z,Y+1),fill=YE)
        d.rectangle((bx,50,bx+255,51),fill=c8('100c18'));d.line((bx,52,bx+255,52),fill=PK);d.line((bx,53,bx+255,53),fill=c8('901860'))
    both(d,city)
    for y in range(54,H):
        t=(y-54)/58;c=np.array(C('282838'))*(1-t)+np.array(C('404458'))*t;d.line((0,y,W,y),fill=tuple(int(v)//8*8 for v in c))
    y=54.;s=3.
    while y<H:d.line((0,int(y),W,int(y)),fill=c8('202030'));y+=s;s*=1.45
    for bx in(0,256):
        for k in range(-9,10):
            if abs(k*34)<=128:d.line((bx+128+k*15,54,bx+128+k*34,H),fill=c8('202030'))
    def refl(d,bx):                                                  # wet ground: the signs shine in it
        for X,w,c in((14,18,'205878'),(54,18,'701850'),(134,20,'205878'),(178,16,'685028'),(218,20,'701850')):
            for y in range(55,72,2):q=(y//2%3)*2;d.line((bx+X+q,y,bx+X+w-q,y),fill=c8(c))
    both(d,refl)
    for (cx,cy,rx,ry),c,h in zip(SP,(CY,PK),(c8('186888'),c8('901860'))):
        ell(d,cx,cy+5,rx,ry,c8('100c18'));ell(d,cx,cy+3,rx-1,ry-1,h);ell(d,cx,cy,rx,ry,c8('100c18'));ell(d,cx,cy,rx-1,ry-1,c);ell(d,cx,cy,rx-3,ry-2,c8('585c7c'));ell(d,cx,cy,rx-14,ry-4,c8('6c7090'));ell(d,cx,cy,rx-17,ry-5,c8('585c7c'))
    return np.array(I)
A=dict(mountain_road=mountain,crystal_cavern=cavern,emberline=ember,neon_street=street)
if __name__=='__main__':
    night=lambda p:p*np.array([.42,.47,.72]);eve=lambda p:p*np.array([1.0,.76,.64])+np.array([10,0,0])
    ns=ARG or list(A);X=Image.new('RGB',(720*2+6,336*((len(ns)+1)//2)+6))
    for i,n in enumerate(ns):
        save(A[n](),n,seed=dict(mountain_road=1,crystal_cavern=14,emberline=11,neon_street=10)[n],extra={'night.pal':night,'evening.pal':eve} if n=='mountain_road' else {});X.paste(Image.fromarray(env.rd(n)[:112,:240]).resize((720,336),0),(i%2*726,i//2*340))
    X.save('/tmp/fr/env.png')
