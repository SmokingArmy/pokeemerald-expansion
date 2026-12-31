"""Battle pictures (front and throwing) in every costume. One palette per hero and costume; only slots 6, 7 and 8 change."""
import numpy as np,pickle,sys
from PIL import Image,ImageDraw
P='/home/claude/repo/graphics/trainers/';F={'male':'brendan','female':'may'}
def rd(f):i=Image.open(f);return np.array(i),np.array(i.getpalette()[:48]).reshape(16,3)
SL={'casual':{'male':[(46,46,58),(80,80,94),(108,140,156)],'female':[(64,88,108),(148,92,132),(188,140,180)]},'agent':[(40,40,56),(68,68,86),(156,68,212)],
'star':[(36,38,52),(58,62,80),(240,192,88)],'frost':[(48,60,80),(84,108,140),(164,188,208)],'rift':[(96,56,72),(120,82,98),(152,112,128)]}
def comps(m):
    m=m.copy();out=[]
    while m.any():
        s=[tuple(np.argwhere(m)[0])];m[s[0]]=0;c=[]
        while s:
            y,x=s.pop();c.append((y,x))
            for dy in(-1,0,1):
                for dx in(-1,0,1):
                    q=(y+dy,x+dx)
                    if 0<=q[0]<m.shape[0] and 0<=q[1]<m.shape[1] and m[q]:m[q]=0;s.append(q)
        out.append(c)
    return out
def ln(o,pts,v,ok=None,w=1):
    m=Image.new('1',(o.shape[1],o.shape[0]));ImageDraw.Draw(m).line(pts,fill=1,width=w);m=np.array(m)
    if ok is not None:m&=ok
    o[m]=v
def pg(o,pts,v,ok=None,K=None):
    m=Image.new('1',(o.shape[1],o.shape[0]));ImageDraw.Draw(m).polygon(pts,fill=1);m=np.array(m)
    if K:
        e=np.pad(m,1);r=(e[:-2,1:-1]|e[2:,1:-1]|e[1:-1,:-2]|e[1:-1,2:])&~m&(o==0);o[r]=1
    if ok is not None:m&=ok
    o[m]=v;return m
SKIN=(12,13,14)
# grey (6,7,8) of coat and trousers for each costume
def coat(n,g):
    if n=='casual':return {6:6,7:7,8:8 if g=='female' else 7}
    if n in('agent','star'):return {6:6,7:6,8:7}
    return {6:6,7:7,8:8}
def legs(n,g):
    if n=='casual':return {6:9,7:9,8:8} if g=='male' else {6:2,7:6,8:6}
    if n in('agent','star'):return {6:1,7:6,8:6}
    return {6:2,7:6,8:6} if n=='frost' else {6:1,7:2,8:2}
def remap(o,a,m,t):
    for k,v in t.items():o[m&(a==k)]=v
def ball(a):
    """the grey dots of the ball are not cloth"""
    a=a.copy()
    for c in comps(np.isin(a,(6,7,8))):
        if len(c)<=6 and any(a[max(0,y-2):y+3,max(0,x-2):x+3].ravel().tolist().count(5) for y,x in c):
            for q in c:a[q]=15 if a[q]==8 else 2
    return a
boy_=lambda g:g=='male'
def front(n,g):
    a,_=rd('/home/claude/repo/docs/build_scripts/outfits/brendan_base.png' if boy_(g) else P+f'front_pics/{F[g]}.png');a=ball(a);o=a.copy();Y,X=np.mgrid[0:64,0:64];boy=g=='male';ct=coat(n,g);lg=legs(n,g)
    hip=37;suit=np.isin(a,(6,7,8));top=suit&(Y<hip)&(Y>=15);low=suit&(Y>=hip)
    remap(o,a,top,ct);remap(o,a,low,lg)
    neon=np.isin(a,(9,10,11));hx=neon&(Y>=(16 if boy else 17))&(Y<hip)
    if not boy:hx&=(X>=28)
    if boy:hx&=~((Y<17)&(X<30))
    mid,dk,lt=ct[7],ct[6],ct[8]
    cx=33 if boy else 37;body=(a!=0)&(Y<hip)&~np.isin(a,SKIN)
    if n in('casual','rift','frost'):o[hx]=mid if n!='frost' else 7
    if n=='star':o[hx]=mid
    if n=='agent':o[hx]=mid
    arm=np.zeros((64,64),bool)
    if not boy:arm=(Y<=30)                      # her arms are crossed in front
    ok=body&~arm&(a!=1)
    if boy:
        ok&=(X>=28)&(X<=40)
        L=[(31,20),(31,29),(30,36)];Rr=[(36,20),(36,29),(36,36)];inn=[(32,20),(35,20),(35,37),(31,37)]
    else:L=[(35,18),(35,30),(36,36)];Rr=[(41,18),(40,30),(40,36)];inn=[(36,18),(40,18),(39,37),(37,37)]
    if n=='casual':
        pg(o,inn,15,ok);ln(o,L,dk if boy else 2,ok);ln(o,Rr,dk if boy else 2,ok);
        ln(o,[(inn[1][0],24),(inn[2][0],36)],14 if 0 else 8 if boy else 13,ok&(o==15)&(X>=inn[1][0]))
    if n=='agent':
        pg(o,inn,1,ok);ln(o,[(L[0][0]-1,L[0][1]-1)]+L[1:],8,ok);ln(o,[(Rr[0][0]+1,Rr[0][1]-1)]+Rr[1:],8,ok)
    if n=='star':
        pg(o,inn,1,ok);ln(o,L,8,ok);ln(o,Rr,8,ok);ln(o,[(24,36),(50,36)],8,body&(o!=1)&(Y==36)&~((X>inn[0][0]-1)&(X<inn[1][0]+1)))
        for x,y in(((38,24),(40,26),(38,29)) if boy else ((33,32),(35,34),(32,34))):
            if ok[y,x]:o[y,x]=8
    if n=='rift':
        pg(o,inn,2,ok);ln(o,L,1,ok);ln(o,Rr,1,ok);ln(o,[(38,24),(37,27),(39,29),(37,33)] if boy else [(41,31),(40,33),(42,35)],11,ok)
    if n=='frost':
        ln(o,[(cx+(0 if boy else 1),20),(cx+(0 if boy else 1),36)],1,ok);ln(o,[(24,35),(50,35)],7,body&(o==8));ln(o,[(24,34),(50,34)],1,body&(o!=1)&(Y==34)&~hx&False)
    # cuffs, hems and coat tails
    edge_=lambda:None
    if n in('agent','star'):
        sk=np.isin(a,SKIN)&(Y>18)&(Y<41)&(X>26)
        for y,x in np.argwhere(sk):
            for dy,dx in((-1,0),(0,1),(0,-1),(1,0)):
                q=(y+dy,x+dx)
                if suit[q] and q[0]<hip+2:o[q]=8
    if n in('rift','star','agent'):
        end={'rift':49,'star':42,'agent':39}[n];w=(X<cx-3)|(X>cx+3)
        if not boy:w=(X<cx-2)|(X>cx+2)
        t=low&(Y<end)&w;remap(o,a,t,ct);t=low&(Y==end)&w
        o[t]=8 if n=='star' else 1
        if n=='star':pass
        ln(o,[(24,hip),(50,hip)],mid,(np.isin(a,(1,6,7,8)))&(Y==hip)&w&(np.roll(a,1,0)!=0)&(np.roll(a,-1,1)!=0)&(np.roll(a,1,1)!=0))
    elif n=='casual':
        pass
    # shoes
    if n=='star':o[(a==15)&(Y>=54)]=8
    # collar
    bg=lambda pts,v,K=1:pg(o,pts,v,~((np.isin(a,SKIN)|np.isin(a,(2,3,4)))&(Y<(17 if boy else 19)))&~((neon)&(Y<17)),K)
    if n=='frost':
        c=[(27,18),(30,16),(33,19),(36,18),(40,16),(44,18),(42,22),(37,23),(33,23),(28,22)] if boy else [(30,20),(32,17),(36,20),(41,19),(43,17),(44,20),(42,23),(37,24),(32,23)]
        m=bg(c,15);o[m&((X*3+Y*5)%7==0)]=8
        c=[(30,18),(33,21),(37,20),(40,17),(39,21),(35,23),(31,21)] if boy else [(33,18),(37,21),(42,18),(41,21),(38,23),(34,21)]
        bg(c,10,0);ln(o,[(c[0][0]+1,19),(c[1][0]+1,22),(c[2][0]+1,21)],11)
        t=[(36,22),(39,21),(40,31),(37,31)] if boy else [(39,22),(41,21),(42,23),(40,23)]
        pg(o,t,10);ln(o,[(t[0][0]+1,23),(t[3][0]+1,t[3][1]-1)],11);ln(o,[t[3],(t[2][0],t[2][1])],9)
        if boy:ln(o,[(35,23),(36,31)],1)
    if n=='rift':
        c=[(28,18),(31,17),(35,20),(41,16),(43,18),(41,22),(35,24),(30,22)] if boy else [(31,18),(33,17),(37,20),(42,17),(44,19),(42,22),(37,24),(32,22)]
        t=[(41,18),(47,16),(53,18),(57,17),(55,22),(48,21),(43,23)] if boy else [(43,18),(48,16),(53,18),(58,16),(56,21),(49,21),(43,23)]
        bg(t,10);ln(o,[(43,19),(48,18),(55,19)],11);bg(c,10);ln(o,[(c[0][0]+1,19),(c[2][0],22),(c[3][0]-1,18)],11);ln(o,[(c[7][0],22),(c[6][0],24),(c[5][0],22)],9)
    if n=='agent':
        sk=np.isin(a,SKIN)&((Y>=(12 if boy else 14))&(Y<=(18 if boy else 20)))&(X>=28)&(X<=46);o[sk]=6;o[sk&(Y<=(13 if boy else 15))&(X<=(38 if boy else 40))]=7
    return o
def back(n,g):
    A,_=rd(P+f'back_pics/{F[g]}.png');out=[]
    for k in range(4):
        a=ball(A[k*64:k*64+64]);o=a.copy();Y,X=np.mgrid[0:64,0:64];ct=coat(n,g);suit=np.isin(a,(6,7,8))&((Y>=26)|((k==3)&(X>40)));belt=57
        if n in('agent','star'):ct={6:1,7:6,8:7}
        remap(o,a,suit,ct)
        if g=='female':o[np.isin(a,(6,7,8))&(Y<26)&(X<30)]=4
        ne=np.isin(a,(9,10,11))&(Y>=22);hood=np.zeros((64,64),bool);trim=np.zeros((64,64),bool)
        for c in comps(np.isin(a,(9,10))&(Y>=(31 if g=='male' or k>=2 else 32))&(Y<44)&~((g=='female')&(k>=2)&(X<17))):
            if len(c)>=14:
                for q in c:hood[q]=1
        hair=np.zeros((64,64),bool)
        if g=='female':
            hair=np.isin(a,(9,10,11))&((Y<33)&(X<(26,34,36,26)[k]))&(Y>20)&~((k==2)&(X<16)&(Y>26));hair|=(np.isin(a,(9,10,11))&(Y<27)&((X<41)|(k<3)))
            if k>=2:hair&=~((Y>=31)&(X>=(23 if k==2 else 16)))
        else:hair=np.isin(a,(9,10,11))&(Y<26)
        hood&=~hair;trim=ne&~hood&~hair
        mid,dk=(7,6) if n not in('agent','star') else (6,1);ys=np.argwhere(hood);t0=ys[:,0].min();x0=ys[:,1].min();x1=ys[:,1].max()
        hb=hood&(a==9)
        o[trim]={'casual':mid,'agent':8,'star':8,'frost':7,'rift':6}[n]
        if n=='casual':o[hood]=7;o[hb]=6 if g=='male' else 7;o[hood&~hb]=7 if g=='male' else 8
        if n=='agent':o[hood]=7;o[hb]=6
        if n=='star':
            o[hood]=7;o[hb]=6;u=hood&~np.roll(hood,1,0);o[u]=8
        if n=='frost':
            o[hood]=15;o[hb&((X*3+Y*5)%4<2)]=8;o[hood&~hb&((X*3+Y*5)%7==0)]=8
            s=hood&(Y<=t0+2);o[s]=10;o[s&(Y==t0+1)]=11
        if n=='rift':
            o[hood]=10;o[hb]=9;ln(o,[(x0+3,t0+2),((x0+x1)//2,t0+3),(x1-2,t0+2)],11,hood)
            y=t0+3;tl=[(x0+1,y-1),(x0-5,y-3),(x0-11,y),(x0-15,y-2),(x0-14,y+4),(x0-9,y+5),(x0-4,y+3),(x0+1,y+5)]
            free=(a==0);m=Image.new('1',(64,64));ImageDraw.Draw(m).polygon(tl,fill=1);m=np.array(m)&free;e=np.pad(m,1)
            r=(e[:-2,1:-1]|e[2:,1:-1]|e[1:-1,:-2]|e[1:-1,2:])&~m&free;o[r]=1;o[m]=10;ln(o,[(x0,y),(x0-5,y-1),(x0-10,y+2),(x0-13,y)],11,m);ln(o,[(x0,y+4),(x0-5,y+2),(x0-9,y+4)],9,m)
            bx={'male':[24,34,30,17],'female':[31,34,30,19]}[g][k];ln(o,[(bx+3,42),(bx,45),(bx+3,47),(bx,52)],11,np.isin(o,(6,7,8))&~trim)
        if n=='star':
            bx={'male':[24,34,30,17],'female':[31,34,30,19]}[g][k]
            c=[(bx,50),(bx+2,46),(bx+4,43)]
            for x,y in c:o[y,x]=8
        # trousers
        b=(Y>=belt)&np.isin(a,(6,7,8,9,10,11))&((X>=(20 if k<3 else 14))&(X<=(47 if k!=2 else 36)))
        if k==3:b&=(X>=15)&(X<=24)
        if n in('casual','frost'):remap(o,a,b,legs(n,g));o[b&np.isin(a,(9,10,11))]=legs(n,g)[7]
        if n=='star':o[(Y==belt-1)&np.isin(o,(6,7))&(X>=20)&(X<=44)&(k<2)]=8
        # cuffs
        if n in('agent','star'):
            for y,x in np.argwhere(np.isin(a,SKIN)&(Y>28)):
                for dy,dx in((-1,0),(0,1),(0,-1),(1,0),(-2,0),(0,-2),(2,0),(0,2)):
                    q=(min(63,max(0,y+dy)),min(63,max(0,x+dx)))
                    if suit[q] and not(k==3 and x<16) and abs(dy)+abs(dx)<(3 if k<3 else 2):o[q]=8
        if n=='agent':
            fx={'male':[34,42,42,30],'female':[36,42,42,28]}[g][k];yy=26 if g=='male' else 27
            sk=np.isin(a,SKIN)&(Y>=yy)&(Y<=33)&(X>=fx-4)&(X<=fx+12)&~((k==3)&(X>38));o[sk]=6;o[sk&(Y==yy)]=7
            ln(o,[(fx-6,yy-2),(fx-3,yy)],6,np.isin(a,SKIN))
        out.append(o)
    return out
if __name__=='__main__':
    res={}
    for g in F:
        _,p=rd(P+f'front_pics/{F[g]}.png')
        for n in SL:
            q=p.copy();q[6:9]=SL[n][g] if isinstance(SL[n],dict) else SL[n];res[n,g]=(front(n,g),back(n,g),q)
    pickle.dump(res,open('/home/claude/w/outfits/battle.pkl','wb'))
    z=int(sys.argv[2]) if len(sys.argv)>2 else 5;g=sys.argv[1] if len(sys.argv)>1 else 'male'
    W=Image.new('RGB',(5*64*z,5*64*z))
    for r,n in enumerate(SL):
        f,b,q=res[n,g];q=q.copy();q[0]=(120,168,200)
        for c,a in enumerate([f]+b):W.paste(Image.fromarray(q[a].astype(np.uint8)).resize((64*z,64*z),0),(c*64*z,r*64*z))
    W.save('/tmp/fr/d.png')
