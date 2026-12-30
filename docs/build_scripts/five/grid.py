from PIL import Image
import numpy as np
from collections import deque
D='/tmp/five/sprite_family_handoff/'
F=['01_Fire_Drake','02_Rift_Spirit','03_Mourilume','04_Psychic','05_Electric']
def sheet(i,k):return np.array(Image.open(f"{D}{F[i]}/{['02_Battle_Front_Back_Review','03_Overworld_Review','04_Party_Icon_Review'][k]}.png").convert('RGB')).astype(int)
def mask(a):                                           # everything that is not the flat green behind it
    h,w=a.shape[:2];s=a[::4,::4];g=(s[...,1]>s[...,0]+12)&(s[...,1]>s[...,2]+12)
    from scipy.ndimage import label
    G=(a[...,1]>a[...,0]+10)&(a[...,1]>a[...,2]+10)&(a.min(2)>90)&(a[...,1]>150);G[0]=G[-1]=1
    G|=(a[...,1]>135)&(a[...,0]>110)&(a[...,2]>95)&(a[...,1]>a[...,0]+8)&(a[...,1]>a[...,2]+8)
    G&=~((a[...,2]>170)&(a[...,0]<150))
    l,n=label(G);c=np.bincount(l.ravel());c[0]=0
    edge=set(np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]])))-{0}
    bg=np.isin(l,list(edge|{i for i in range(1,n+1) if c[i]>60}));return ~bg
def pitch(a,m,lo=3.6,hi=10.5):
    ys,xs=np.where(m);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;b=a[y0:y1,x0:x1].astype(float);b[~m[y0:y1,x0:x1]]=(150,190,140)
    out=[]
    for ax in(0,1):
        e=np.abs(np.diff(b,axis=ax)).sum(2);e=(e>90).sum(1-ax).astype(float);n=len(e);t=np.arange(n);P=np.arange(lo,hi,.01);e=e-np.convolve(e,np.ones(21)/21,'same')
        v=np.array([abs((e*np.exp(-2j*np.pi*t/q)).sum()) for q in P]);k=[]
        for _ in range(3):
            q=v.argmax();k.append((round(P[q],2),int(v[q])));v[max(0,q-40):q+40]=0
        out.append(k)
    return (x1-x0,y1-y0),out
if __name__=='__main__':
    for i in range(5):
        a=sheet(i,0);m=mask(a);W3=a.shape[1]//3;H2=a.shape[0]//2
        # split columns/rows by empty gaps
        cx=np.where(m.sum(0)<2)[0]
        for r in range(2):
            cut=[430,H2,560][0] if 0 else None
        ys=m.sum(1)<2;mid=[y for y in range(400,640) if ys[y]];yc=mid[len(mid)//2] if mid else 490
        xs=m.sum(0)<2;g=[x for x in range(380,520) if xs[x]];x1=g[len(g)//2] if g else 430;g=[x for x in range(790,980) if xs[x]];x2=g[len(g)//2] if g else 880
        print(F[i],'cuts',yc,x1,x2)
        for r,(ya,yb) in enumerate(((0,yc),(yc,1024))):
            for c,(xa,xb) in enumerate(((0,x1),(x1,x2),(x2,1536))):
                print(' ',r,c,pitch(a[ya:yb,xa:xb],m[ya:yb,xa:xb]))
