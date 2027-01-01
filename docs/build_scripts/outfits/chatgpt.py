"""The outfit pictures AllSmoke made with ChatGPT: battle front, battle back and mugshot. The three throwing frames are fitted to them."""
import itertools,pickle,numpy as np
from PIL import Image
R='/home/claude/repo/docs/build_scripts/outfits/chatgpt/'
D=dict(casual='Everyday',frost='Frost_Nova',rift='Rift_Runner',agent='Dark_Agent',star='Star_Walker')
b=pickle.load(open('/home/claude/w/outfits/battle_base.pkl','rb'));mug={};b0=dict(b)
def rd(n,g,k):
    i=Image.open(f'{R}{D[n]}/{"Boy" if g=="male" else "Girl"}_{k}.png');return np.array(i),np.array(i.getpalette()[:48]).reshape(16,3)
def facemug(a,q,h,n):
    """the same colour numbers as the neutral face, so all faces work with it"""
    i=Image.open(f'/home/claude/repo/graphics/mugshots/{h}_neutral.png');f=np.array(i);p=np.array(i.getpalette()[:48]).reshape(16,3).copy()
    free=(2,5) if h=='girl' else (5,6);bg=f[0,0];p[list(free)]=(999,999,999)
    dist=lambda c,P:np.abs(P-c).sum(1)+2*np.abs((P-P.mean(1,keepdims=True))-(c-c.mean())).sum(1)
    t={0:bg};left=[]
    for c in np.unique(a[40:]):
        if c==0:continue
        d=np.abs(p[1:]-q[c]).sum(1)
        if d.min()==0:t[c]=1+d.argmin()
        elif tuple(q[c])==(80,16,64):t[c]=3
        else:left.append(c)
    best=None
    for keep in itertools.combinations(left,min(2,len(left))):
        P=p.copy()
        for e,c in zip(free,keep):P[e]=q[c]
        r={c:1+int(dist(q[c],P[1:]).argmin()) for c in left};cost=sum((a==c).sum()*dist(q[c],P[1:]).min() for c in left)
        if best is None or cost<best[0]:best=(cost,P,r)
    _,p,r=best;t.update(r);p[p>255]=0
    print(n,h,[(tuple(map(int,q[c])),tuple(map(int,p[e]))) for c,e in r.items() if (q[c]!=p[e]).any()])
    o=np.array([t.get(c,0) for c in range(16)])[a];o[:40]=f[:40]
    return o,p
SK=[(136,80,64),(200,136,96),(232,176,128)]
for (n,g),(f,k,p) in list(b.items()):
    if n=='cape':continue
    F,q=rd(n,g,'Front');B,_=rd(n,g,'Back');p=np.array(p).astype(int);old=np.array(k[0]);t=np.zeros(16,int)
    for i in range(1,16):
        d=np.abs(q[1:]-p[i]).sum(1);t[i]=1+d.argmin()
        if i in(6,7,8) and not(n in('agent','star') and i==8):
            v,c=np.unique(B[(old==i)&(B>0)],return_counts=True);t[i]=v[c.argmax()]
    out=[B]
    for j,a in enumerate(k[1:]):
        a=np.array(a);o=t[a];Y,X=np.mgrid[0:64,0:64]
        if n in('agent','star'):       # his design has no stripes on the sleeves: keep collar, cuffs and hem
            sk=np.isin(o,[1+np.abs(q[1:]-s).sum(1).argmin() for s in SK]);near=sk.copy()
            for _ in range(3):
                z=np.pad(near,1);near=z[1:-1,1:-1]|z[:-2,1:-1]|z[2:,1:-1]|z[1:-1,:-2]|z[1:-1,2:]
            keep=((Y<=33)&(X>=20)&(X<=(33 if j==2 else 40)))|(near&(Y>33)&(j<2))|((n=='star')&(j<2)&(Y>=52)&(Y<=56)&(X<44))
            o[(a==8)&~keep]=t[7]
            if n=='star':              # the mark on the back
                gold=1+np.abs(q[1:]-(240,192,88)).sum(1).argmin();dy,dx=[(0,3),(0,3),(3,-4)][j] if g=='male' else [(0,3),(0,3),(3,-4)][j]
                for y,x in np.argwhere((B==gold)&(Y>=34)&(Y<=48)&(X<38)):
                    if a[y+dy,x+dx] in(6,7):o[y+dy,x+dx]=gold
        if n=='casual' and g=='male':  # light on the jacket where the other outfits have it
            fr=np.array(b0['frost',g][1][j+1]);o[(a==7)&(fr==8)&(Y>36)]=1+np.abs(q[1:]-(108,140,156)).sum(1).argmin()
        out.append(o)
    from scipy.optimize import linear_sum_assignment as L      # the game's own colour order (the trainer card relies on it)
    c=np.abs(p[1:,None].astype(int)-q[None,1:].astype(int)).sum(2);ro,co=L(c);to=np.zeros(16,int);to[co+1]=ro+1
    nq=q.copy();nq[to[1:]]=q[1:];F=to[F];out=[to[v] for v in out];q=nq;print(n,g,'moved colours not identical:',int((np.abs(q[1:]-p[1:]).sum(1)>0).sum()))
    b[n,g]=(F,out,q);h='boy' if g=='male' else 'girl';mug[n,h]=facemug(*rd(n,g,'Mugshot'),h,n)
pickle.dump(b,open('/home/claude/w/outfits/battle.pkl','wb'));pickle.dump(mug,open('/home/claude/w/outfits/mug.pkl','wb'))
