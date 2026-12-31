"""The Nexus cape, own design: our two heroes in a long star cape. Draws every frame from their own sheets."""
import numpy as np,sys
from PIL import Image
P='/home/claude/repo/graphics/object_events/pics/people/'
V1,V2,V0=(64,48,120),(104,80,176),(40,32,80)
PAL={'male':[(248,0,248),(16,0,0),(104,72,88),(72,48,64),(32,40,48),(24,88,112),(16,136,152),(40,208,224),(248,208,184),(216,160,120),(104,114,124),(232,232,224),(56,72,88),(168,48,48),V1,V2],
'female':[(248,0,248),(16,0,0),(104,72,96),(80,56,72),(32,40,48),(120,24,88),(208,56,160),(248,88,200),(248,208,184),(216,160,120),(144,112,128),(232,232,224),(56,72,88),(168,48,48),V1,V2]}
K,DK,LO,MID,HI,WH,ST,A,B=1,4,5,6,7,11,12,14,15
VIEW={'normal':'FBSFFBBSSFBSFFBBSS','machbike':'FBSFFBBSS','surfing':'FFBBSS','jet':'FFBBSS','fieldmove':'FFFFF','fishing':'SSSSBBBBFFFF'}
def load(g,k):
    i=Image.open(P+f'multiverse_test/multiverse_{g}_{k}.png');a=np.array(i);p=np.array(i.getpalette()[:48]).reshape(-1,3);q=np.array(PAL[g])
    G={(80,88,96):12,(104,112,120):10 if g=='male' else 12,(144,176,168):10 if g=='male' else 11,(88,96,104):12,(120,128,136):12,(184,120,80):9,(88,32,24):4}
    m=np.array([0]+[G.get(tuple(int(z) for z in p[j]),0) or int(((q[1:14]-p[j])**2).sum(1).argmin())+1 if j<len(p) else 0 for j in range(1,16)]);a=np.where(a>0,m[a],0)
    return [a[:,x:x+32] for x in range(0,a.shape[1],32)]
def shift(a,dx,dy):
    o=np.zeros_like(a);h,w=a.shape
    o[max(dy,0):h+min(dy,0),max(dx,0):w+min(dx,0)]=a[max(-dy,0):h+min(-dy,0),max(-dx,0):w+min(-dx,0)];return o
def headoff(t,f):
    best=None
    for dy in range(-6,8):
        for dx in range(-5,6):
            s=shift(t,dx,dy);n=((s!=f)&(s>0)).sum()+abs(dx)*.1+abs(dy)*.1
            if best is None or n<best[0]:best=(n,dx,dy)
    return best[1:]
def spans(o,rows,over=None):
    """rows {y:[(x0,x1)..]}: a mask"""
    m=np.zeros((32,32),bool)
    for y,l in rows.items():
        if 0<=y<32:
            for a,b in l:m[y,max(a,0):min(b+1,32)]=1
    return m
def edge(m):
    n=np.zeros_like(m);n[1:]|=m[:-1];n[:-1]|=m[1:];n[:,1:]|=m[:,:-1];n[:,:-1]|=m[:,1:];return n&~m
def paint(m,cx,cy,folds,hem,stars):
    c=np.zeros((32,32),int);c[m]=A
    for y,x in zip(*np.nonzero(m)):
        if (x-cx)*1.0 in folds(y-cy):c[y,x]=B
    # neon hem: the lowest cell of each column, for the bottom rows only
    for x in range(32):
        ys=np.nonzero(m[:,x])[0]
        if len(ys) and ys[-1]-cy>=hem:c[ys[-1],x]=MID
    for x,y,v in stars:
        X,Y=x+cx,y+cy
        if 0<=X<32 and 0<=Y<32 and m[Y,X] and c[Y,X] in(A,B):c[Y,X]=v
    c[edge(m)&(c==0)]=K
    return c
def lay(o,c,mask=None):
    m=c>0
    if mask is not None:m&=mask
    o[m]=c[m]
def frame(g,k,n,f,T):
    o,v,dx,dy=body_(g,k,n,f,T);helmet(o,g,k,v,f,T[v],dx,dy);return o
def body_(g,k,n,f,T):
    v=VIEW[k][n];dx,dy=headoff(T[v],f);o=np.zeros((32,32),int);cy=19+dy
    sway={'normal':[0,0,0,1,-1,1,-1,1,2,0,0,2,1,-1,1,-1,3,3],'machbike':[0,0,0,1,-1,1,-1,0,1],'surfing':[0,1]*3,'jet':[0,1]*3,'fieldmove':[0,0,1,1,1],'fishing':[0]*12}[k][n]
    feet=np.nonzero(f.any(1))[0][-1];Y=np.arange(32)[:,None];X=np.arange(32)[None]
    body=f.copy();sel=(Y>=cy);  # the suit: dark, the neon stays on the shoes
    sel=sel&(Y<feet-3)
    body[sel&(f==MID)]=ST;body[sel&(f==LO)]=DK
    hd=shift(T[v],dx,dy)>0
    low=feet-2;bot=min(low,cy+8)
    if k=='machbike':bot=cy+4
    if k=='jet':bot=min(low+1,cy+4)
    L=max(bot-cy,2)
    if v=='B':
        cx=15+dx;r={}
        for y in range(cy-1,bot+1):
            t=(y-cy)/L;w=[4,6,7,7][min(max(y-cy+1,0),3)]+(1 if t>.55 else 0)
            if k in('machbike','jet'):w=min(w,6 if k=='jet' else 7)
            s=round(sway*max(t,0));r[y]=[(cx-w+1+s,cx+w+s)]
        s=sway;w=7 if k not in('machbike','jet') else 5
        r[bot+1]=[(cx-w+1+s,cx-2+s),(cx+3+s,cx+w+s)]
        m=spans(o,r);lay(o,body)
        c=paint(m,cx,cy,lambda y:(-4,-1,3,6) if y>0 else (-2,-1,2,3),L-1,[(-3,3,WH),(1,2,HI),(4,5,WH),(0,5,WH),(-5,6,HI),(5,2,HI)])
        lay(o,c)
        # collar: a lit line under the hair
        for x in range(cx-3,cx+5):
            if m[cy-1,x]:o[cy-1,x]=HI if x in(cx,cx+1) else MID
        keep=hd|((f>0)&(Y<cy-1))
        o[keep&(f>0)]=f[keep&(f>0)]
        if k=='jet':
            q=((X<=8)|(X>=22))&(Y>=19)&(f>0);o[q]=f[q]
        if k=='fishing':   # the rod and the hand that holds it
            q=(f>0)&(~m)&((X>=24)|(Y<cy));o[q]=f[q]
    elif v=='F':
        cx=15+dx;r={}
        for y in range(cy,bot+2):
            t=(y-cy)/L;w=8+round(2.4*min(t,1));s=round(sway*t);r[y]=[(cx-w+1+s,cx+w+s)]
        l,h=r[bot+1][0];r[bot]=[(l,cx-3),(cx+4,h)];r[bot+1]=[(l+1,cx-5),(cx+6,h-1)]
        if k in('jet','machbike'):r={y:[(cx-8,cx+9)] for y in range(cy,bot)}
        m=spans(o,r);c=paint(m,cx,cy,lambda y:(-9,-8,9,10),L-1,[(-8,4,WH),(9,6,WH),(10,3,HI)]);lay(o,c);lay(o,body)
        for y,xs in((cy,(4,5,6)),(cy+1,(3,4,5,6,7)),(cy+2,(2,3))):   # the mantle over the shoulders
            for x in xs:
                for X0 in(cx+1-x,cx+x):
                    if f[y,X0]>0 and not(k in('fishing','fieldmove') and f[y,X0] in(8,9,WH,13)):o[y,X0]=B if y==cy or x==3 else A
        for x in(1,0):
            if f[cy+1,cx+x]>0:o[cy+2 if k!='surfing' else cy+1,cx+x]=HI
        o[hd]=f[hd]
        if k=='jet':
            q=((X<=8)|(X>=22))&(Y>=19)&(f>0);o[q]=f[q]
    else:
        cx=19+dx;fl={'normal':.35,'machbike':1.3,'surfing':.4,'jet':.5,'fieldmove':0,'fishing':.3}[k]+.25*sway;r={}
        if k=='machbike':bot=cy+4
        if k=='jet':bot=cy+5
        L=max(bot-cy,2)
        for y in range(cy-1,bot+1):
            t=y-cy;r[y]=[(cx-1+round(max(t,0)*fl*.45),cx+2+round(max(t,0)*(fl*.75+.12)))]
        a,b=r[bot][0];r[bot+1]=[(b-2,b+(1 if fl>.5 else 0))]
        m=spans(o,r);lay(o,body)
        c=paint(m,cx,cy,lambda y:(1+round(y*fl*.6),),L-1,[(1,3,WH),(3,6,HI),(2,1,HI),(3,4,WH)]);lay(o,c)
        for x in range(cx-4,cx+2):
            if body[cy-1,x]>0 and not hd[cy-1,x]:o[cy-1,x]=MID
        o[hd]=f[hd]
        if k=='jet':
            q=(X>=22+dx)&(Y>=20)&(f>0)&(c==0);o[q]=f[q]
        if k=='machbike':
            q=(Y>=cy+4)&(f>0);o[q]=f[q]
    return o,v,dx,dy

HELM={'F': ['........KK........', '.......KVVK.......', '....KKKKVVKKKK....', '...KSSSSVVSSSSK...', '..KSGGSSVVSSSSDK..', '..KSGSSSVVSSSSDK..', '.KSGSSSSVVSSSSSDK.', '.KSSSSSSVVSSSSSDK.', '.KSSSSSSVVSSSSSDK.', '.KSSSSSDVVDSSSSDK.', '.KSSSDDDVVDDDSSDK.', '.KDKKKDDDDDDKKKDK.', '.KVKHWHKKKKHHHKVK.', '.KVKHWHHHHHHHHKVK.', '.KDKMHHHHHHHHMKDK.', '..KDKMMMMMMMMKDK..', '..KDDKKKKKKKKDDK..', '...KKDDSVVSDDKK...'], 'B': ['........KK........', '.......KVVK.......', '....KKKKVVKKKK....', '...KSSSSVVSSSSK...', '..KSGGSSVVSSSSDK..', '..KSGSSSVVSSSSDK..', '.KSGSSSSVVSSSSSDK.', '.KSSSSSSVVSSSSSDK.', '.KSSSSSSVVSSSSSDK.', '.KSSSSSSVVSSSSSDK.', '.KSSSSSSVVSSSSSDK.', '.KSSSSDDVVDDSSSDK.', '.KVDSSSDKKDSSSDVK.', '.KVDDSSSSSSSSDDVK.', '.KDDDKKKKKKKKDDDK.', '..KDKMHHHHHHMKDK..', '..KDDKKKKKKKKDDK..', '...KKKKKKKKKKKK...'], 'S': ['...........KKKK...', '........KKKVVVVK..', '......KKVVVVVVK...', '.....KSVVVVVVKK...', '....KSSSSSVVVVVK..', '...KSGSSSSSSSVVK..', '..KSGSSSSSSSSSKK..', '..KSSSSSSSSSSSDK..', '.KSSSSSSSSSSSSDK..', '.KSSSSSSSKKKSSDK..', '.KSSSSDDKVVVKSDK..', '.KKKKDDDKVHVKSDK..', '.KHHHKKDKVVVKDDK..', '.KWHHHHKDKKKDDDK..', '.KHHHHHMKDSSDDK...', '..KMMMMMKDSSDDK...', '..KDKKKKDDDDDK....', '...KKDDDDDDKK.....']}
CO=dict(K=K,D=DK,S=ST,G=10,M=MID,H=HI,W=WH,V=B)
def helmet(o,g,k,v,f,t,dx,dy):
    """our own star-knight helm where the head was; her ponytail stays out"""
    s=shift(t,dx,dy);old=(s>0)&(o==s);keep=np.zeros((32,32),bool);X=np.arange(32)[None];Y=np.arange(32)[:,None]
    if g=='female' and v=='S':keep=(X>=21+dx)&(Y<=17+dy)
    if g=='female' and v=='B':keep=(Y>=16+dy)&(X>=11+dx)&(X<=20+dx)
    o[old&~keep]=0
    act=k in('fishing','fieldmove');cy=19+dy
    if not act:o[(Y<cy-3)&~keep]=0
    else:o[(Y<cy-3)&np.isin(f,(2,3,5,6,7,10))&(X>5+dx)&(X<26+dx)&~keep]=0
    # what a raised hand holds stays in front
    hand=np.zeros((32,32),bool)
    if act and v!='B':
        hand=np.isin(f,(8,9,WH,13))&(s==0)&((X>=20+dx)|(X<=9+dx));hand|=edge(hand)&(f==K)&(s==0)
    for r,l in enumerate(HELM[v]):
        for c,q in enumerate(l):
            y,x=2+r+dy,7+c+dx
            if q!='.' and 0<=y<32 and 0<=x<32 and not hand[y,x]:o[y,x]=CO[q]
    if v!='B':   # the neck is covered
        n=np.isin(o,(8,9))&(Y>=cy-2)&(Y<=cy+2)&(X>=(11 if v=='F' else 10)+dx)&(X<=(20 if v=='F' else 18)+dx);o[n]=DK
        n=(o==9)&(Y>=cy)&(Y<=cy+4)&(X>=12+dx)&(X<=18+dx);o[n]=DK
out={}
for g in PAL:
    N=load(g,'normal');Y=np.arange(32)[:,None];T={}
    for i,v in enumerate('FBS'):
        t=N[i].copy();t[Y[:,0]>18]=0
        if v!='B':t[18][(t[18]!=8)&(t[18]!=9)&(t[18]!=10)]=0
        if g=='female' and v=='B':
            t[19]=np.where(np.isin(N[i][19],(2,3,5,6)),N[i][19],0);t[20]=0
        if v=='S' and g=='female':
            pass
        T[v]=t
    for k in VIEW:out[g,k]=[frame(g,k,n,f,T) for n,f in enumerate(load(g,k))]
def im(g,fs):
    i=Image.fromarray(np.concatenate(fs,1).astype(np.uint8));i.putpalette(sum(map(list,PAL[g]),[]));return i
if len(sys.argv)>1:
    for (g,k),fs in out.items():im(g,fs).save(P+f'costumes/nexus_cape_{g}_{k}.png',bits=4)
S=[]
for g in PAL:
    for k,a,b in(('normal',0,9),('normal',9,18),('machbike',0,9),('fieldmove',0,5),('fishing',0,12),('jet',0,6),('surfing',0,6)):
        S.append(im(g,out[g,k][a:b]).convert('RGB'))
z=5;R=[(0,),(1,),(2,),(3,5),(4,),(6,)]
W=Image.new('RGB',(12*32*z,12*32*z),(90,150,90))
for gi in(0,1):
    for r,l in enumerate(R):
        x=0
        for j in l:
            i=S[gi*7+j];i=i.resize((i.width*z,i.height*z),0);q=np.array(i);q[(q==(248,0,248)).all(2)]=(110,165,105);W.paste(Image.fromarray(q),(x,(gi*6+r)*32*z));x+=i.width
W.save('/tmp/fr/d.png')
